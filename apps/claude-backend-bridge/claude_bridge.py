#!/usr/bin/env python3
"""
GbotAR0 Claude Backend Bridge
Ties Claude Code CLI hooks (UserPromptSubmit, PostToolUse, Stop) into every app
and sub-app in real time across Mac Studio, Mac Mini, MacBook Air, and Box.
Write-forward only, zero deletions, stdlib-only.
"""
import hashlib
import json
import os
import platform
import re
import socket
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

CHAIN_ID = "claude-bridge-ledger-1"
GENESIS_PREV = "0" * 64
HOOK_CMD = str(Path.home() / ".local" / "bin" / "claude-backend-hook")
SECRET_RE = re.compile(
    r"(sk-[A-Za-z0-9_\-]{12,}|ghp_[A-Za-z0-9]{12,}|github_pat_[A-Za-z0-9_]{12,}|xox[baprs]-[A-Za-z0-9\-]{10,}|Bearer\s+[A-Za-z0-9\.\-_]{12,})",
    re.IGNORECASE,
)


def detect_host() -> str:
    sysname = platform.system().lower()
    if sysname == "linux":
        return "box"
    hn = socket.gethostname().lower()
    if "studio" in hn:
        return "studio"
    if "mini" in hn:
        return "mini"
    if "air" in hn:
        return "air"
    # Fallback via ComputerName on macOS
    try:
        out = subprocess.check_output(
            ["scutil", "--get", "ComputerName"], text=True, stderr=subprocess.DEVNULL
        ).strip().lower()
        if "studio" in out:
            return "studio"
        if "mini" in out:
            return "mini"
        if "air" in out:
            return "air"
    except Exception:
        pass
    return hn or "unknown"


def get_roots(host: str) -> dict:
    home = Path.home()
    if host == "box":
        return {
            "gbotar0": Path("/workspace/GbotAR0"),
            "chaucer": Path("/workspace/chaucer"),
            "bot_repos": Path("/workspace/bot-repos"),
            "fotos_fam": Path("/home/box/Fotos - Fam"),
        }
    desktop = home / "Desktop"
    return {
        "gbotar0": desktop / "GbotAR0",
        "chaucer": desktop / "Chaucer",
        "bot_repos": desktop / "bot-repos",
        "fotos_fam": desktop / "Fotos - Fam",
    }


def sanitize(text: str, max_len: int = 240) -> str:
    if not text:
        return ""
    cleaned = SECRET_RE.sub("[REDACTED]", str(text))
    cleaned = " ".join(cleaned.split())
    if len(cleaned) > max_len:
        cleaned = cleaned[: max_len - 3] + "..."
    return cleaned


def canonical_hash(obj: dict) -> str:
    payload = {k: v for k, v in obj.items() if k != "hash"}
    raw = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(raw).hexdigest()


def _last_line(path: Path) -> str:
    """Last non-empty line, read backwards from the end (the ledger grows by every Claude action)."""
    with path.open("rb") as f:
        f.seek(0, os.SEEK_END)
        pos = f.tell()
        buf = b""
        while pos > 0:
            step = min(65536, pos)
            pos -= step
            f.seek(pos)
            buf = f.read(step) + buf
            lines = [l for l in buf.split(b"\n") if l.strip()]
            if len(lines) > 1 or (lines and pos == 0):
                return lines[-1].decode("utf-8")
    return ""


def read_chain_tip(ledger_path: Path):
    if not ledger_path.exists():
        return -1, GENESIS_PREV
    last_line = _last_line(ledger_path).strip()
    if not last_line:
        return -1, GENESIS_PREV
    block = json.loads(last_line)
    return int(block["height"]), str(block["hash"])


HOOK_EVENTS = ("UserPromptSubmit", "PostToolUse", "Stop", "SubagentStop", "Notification",
               "SessionStart", "SessionEnd", "PreCompact")
QUIET_EVENTS = ("UserPromptSubmit", "SessionStart")  # their stdout would be added to Claude's context


def tool_detail(evt: dict) -> str:
    """One short, sanitized line saying WHAT a tool call did (descriptions and paths, never file contents)."""
    ti = evt.get("tool_input") if isinstance(evt.get("tool_input"), dict) else {}
    name = str(evt.get("tool_name") or "")
    pick = None
    if name == "Bash":
        pick = ti.get("description") or ti.get("command")
    elif name in ("Read", "Write", "Edit", "NotebookEdit"):
        pick = ti.get("file_path") or ti.get("notebook_path")
    elif name in ("Agent", "Task", "Monitor"):
        pick = ti.get("description")
    elif name == "Skill":
        pick = ti.get("skill")
    elif name in ("Grep", "Glob"):
        pick = ti.get("pattern")
    elif name in ("WebFetch", "WebSearch"):
        pick = ti.get("url") or ti.get("query")
    elif name.startswith("mcp__"):
        pick = name.split("__")[-1] + "(" + ",".join(sorted(ti)[:6]) + ")"
    if not pick:
        for k in ("source", "trigger", "reason", "agent_type"):
            if evt.get(k):
                pick = f"{k}={evt.get(k)}"
                break
    return sanitize(pick or "", 160)


def append_double_ledger(ledger_path: Path, action_obj: dict, summary_text: str):
    """Append one action+summary pair. Holds an exclusive lock on the ledger from reading the tip to the write, so
    hooks fired at the same moment (parallel tool calls, several sessions) cannot fork the chain."""
    import fcntl
    ledger_path.parent.mkdir(parents=True, exist_ok=True)
    with ledger_path.open("a", encoding="utf-8") as lockf:
        fcntl.flock(lockf, fcntl.LOCK_EX)
        try:
            return _append_pair_locked(ledger_path, lockf, action_obj, summary_text)
        finally:
            fcntl.flock(lockf, fcntl.LOCK_UN)


def _append_pair_locked(ledger_path: Path, out, action_obj: dict, summary_text: str):
    height, prev_hash = read_chain_tip(ledger_path)
    ts = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    action_id = action_obj.get("actionId") or f"act-claude-{datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')}"

    b1 = dict(action_obj)
    b1.update(
        {
            "actionId": action_id,
            "actor": "claude-backend-bridge",
            "chain_id": CHAIN_ID,
            "entry_type": "action",
            "height": height + 1,
            "prev_hash": prev_hash,
            "timestamp": ts,
        }
    )
    b1["hash"] = canonical_hash(b1)

    b2 = {
        "actionId": action_id,
        "actor": "claude-backend-bridge",
        "chain_id": CHAIN_ID,
        "entry_type": "summary",
        "height": height + 2,
        "prev_hash": b1["hash"],
        "summary": summary_text,
        "timestamp": ts,
    }
    b2["hash"] = canonical_hash(b2)

    out.write(json.dumps(b1, sort_keys=True) + "\n" + json.dumps(b2, sort_keys=True) + "\n")
    out.flush()
    return b1, b2


def verify_ledger(ledger_path: Path) -> dict:
    if not ledger_path.exists():
        return {"status": "EMPTY", "height": -1, "blocks": 0, "tip": GENESIS_PREV}
    """VALID = one unbroken chain. VALID-FORKED = every hash reproduces and every block links to an earlier block, but
    concurrent writers (before the append lock existed) forked it at the listed lines; nothing was rewritten.
    INVALID = a hash does not reproduce or a block links to nothing earlier."""
    prev = GENESIS_PREV
    tip = GENESIS_PREV
    count = 0
    seen = {GENESIS_PREV}
    forks = []
    with ledger_path.open("r", encoding="utf-8") as f:
        for line in f:
            s = line.strip()
            if not s:
                continue
            b = json.loads(s)
            if b.get("hash") != canonical_hash(b):
                return {"status": "INVALID", "reason": f"hash mismatch at line {count + 1}"}
            if b.get("prev_hash") != prev:
                if b.get("prev_hash") not in seen:
                    return {"status": "INVALID", "reason": f"prev_hash links to no earlier block at line {count + 1}"}
                forks.append({"line": count + 1, "timestamp": b.get("timestamp")})
            prev = b["hash"]
            seen.add(prev)
            tip = prev
            count += 1
    out = {"status": "VALID" if not forks else "VALID-FORKED", "height": count - 1, "blocks": count, "tip": tip}
    if forks:
        out.update({"forks": len(forks), "last_fork": forks[-1]})
    return out


def discover_app_dirs(roots: dict) -> list:
    targets = []
    g = roots["gbotar0"]
    if g.is_dir():
        targets.append(("GbotAR0", g))
        apps_dir = g / "apps"
        if apps_dir.is_dir():
            for child in sorted(apps_dir.iterdir()):
                if child.is_dir() and not child.name.startswith("."):
                    targets.append((f"GbotAR0/apps/{child.name}", child))
    c = roots["chaucer"]
    if c.is_dir():
        targets.append(("Chaucer", c))
        if (c / "Apps").is_dir():
            targets.append(("Chaucer/Apps", c / "Apps"))
    br = roots["bot_repos"]
    if br.is_dir():
        for child in sorted(br.iterdir()):
            if child.is_dir() and not child.name.startswith("."):
                targets.append((f"bot-repos/{child.name}", child))
    ff = roots["fotos_fam"]
    if ff.is_dir():
        targets.append(("Fotos - Fam", ff))
    return targets


def _rel(target: Path, start: Path) -> str:
    return os.path.relpath(str(target), str(start)).replace(os.sep, "/")


def host_state_path(roots: dict, host: str) -> Path:
    """Per-host, UNTRACKED live state (root .gitignore ignores state/)."""
    return roots["gbotar0"] / "state" / f"claude-backend.{host}.json"


def write_host_state(host: str, roots: dict, last_event: dict) -> None:
    sp = host_state_path(roots, host)
    try:
        sp.parent.mkdir(parents=True, exist_ok=True)
        # keep the per-host state untracked even if the root .gitignore is edited/truncated
        exc = roots["gbotar0"] / ".git" / "info" / "exclude"
        if exc.parent.is_dir():
            cur = exc.read_text(encoding="utf-8") if exc.exists() else ""
            if "state/claude-backend.*.json" not in cur:
                with exc.open("a", encoding="utf-8") as ef:
                    ef.write(("" if cur.endswith("\n") or not cur else "\n") + "state/claude-backend.*.json\n")
        payload = {
            "schema": "gbotar0.claude-backend-host-state/v1",
            "host": host,
            "updated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "last_action": last_event,
            "feed": "00-Olympus/bridge/claude-actions.jsonl",
        }
        sp.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    except Exception:
        pass


def write_app_pointers(host: str, roots: dict, last_event: dict = None) -> int:
    """Tracked pointer files carry FIXED content (relative paths, no host name, no timestamp);
    live events go to the bridge feed and the per-host untracked state file. A pointer is
    rewritten only when its content actually changes."""
    g = roots["gbotar0"].resolve()
    count = 0
    for name, path in discover_app_dirs(roots):
        ptr_file = path / "claude-backend.json"
        # relative paths are computed from the folder the pointer really lives in: an app linked into
        # bot-repos/ by a symlink keeps its pointer in the link's target, elsewhere on the Desktop
        base = path.resolve()
        payload = {
            "schema": "gbotar0.claude-backend-pointer/v2",
            "app": name,
            "enabled": True,
            "bridge_app": _rel(g / "apps" / "claude-backend-bridge", base),
            "rhizome_bridge": _rel(g / "00-Olympus" / "bridge" / "RHIZOME-BRIDGE.json", base),
            "realtime_feed": _rel(g / "00-Olympus" / "bridge" / "claude-actions.jsonl", base),
            "cosmos_ledger": _rel(g / "apps" / "claude-backend-bridge" / "ledger" / "cosmos_chain.jsonl", base),
            "host_state_template": _rel(g / "state", base) + "/claude-backend.{host}.json",
            "chain_id": CHAIN_ID,
        }
        text = json.dumps(payload, indent=2) + "\n"
        try:
            if ptr_file.exists() and ptr_file.read_text(encoding="utf-8") == text:
                count += 1
                continue
            ptr_file.write_text(text, encoding="utf-8")
            count += 1
        except Exception:
            pass
    if last_event is not None:
        write_host_state(host, roots, last_event)
    return count


def maybe_trigger_studio_sync(host: str, roots: dict):
    if host != "studio":
        return
    sync_script = roots["gbotar0"] / "apps" / "icloud-sync-app" / "sync_icloud.py"
    if not sync_script.exists():
        return
    stamp = Path("/tmp/claude_bridge_last_sync")
    now = time.time()
    try:
        if stamp.exists() and (now - stamp.stat().st_mtime) < 60:
            return
        stamp.write_text(str(now), encoding="utf-8")
        subprocess.Popen(
            [sys.executable, str(sync_script)],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            start_new_session=True,
        )
    except Exception:
        pass


def cmd_hook():
    host = detect_host()
    roots = get_roots(host)
    g = roots["gbotar0"]
    raw = ""
    try:
        if not sys.stdin.isatty():
            raw = sys.stdin.read()
    except Exception:
        raw = ""
    try:
        evt = json.loads(raw) if raw.strip() else {}
    except Exception:
        evt = {"raw": sanitize(raw, 200)}

    hook_name = sanitize(evt.get("hook_event_name") or evt.get("event") or "ClaudeAction", 64)
    tool_name = sanitize(evt.get("tool_name") or "", 64)
    session_id = sanitize(evt.get("session_id") or "", 64)
    cwd = sanitize(evt.get("cwd") or os.getcwd(), 180)
    prompt_snip = sanitize(evt.get("prompt") or evt.get("message") or "", 160)
    ts = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    today = ts[:10]

    what = tool_detail(evt)
    action_obj = {
        "action": f"claude_hook_{hook_name.lower()}",
        "cwd": cwd,
        "hook_event": hook_name,
        "host": host,
        "prompt_preview": prompt_snip,
        "session_id": session_id,
        "tool_detail": what,
        "tool_name": tool_name,
    }
    if tool_name:
        detail = f"tool={tool_name}" + (f": {what[:120]}" if what else "")
    elif prompt_snip:
        detail = f"prompt='{prompt_snip[:80]}'"
    else:
        detail = what or f"cwd={cwd}"
    summary = f"On {today}, Claude Code on {host} triggered {hook_name} ({detail}) and propagated the event across all wired apps."

    ledger_path = g / "apps" / "claude-backend-bridge" / "ledger" / "cosmos_chain.jsonl"
    b1, _ = append_double_ledger(ledger_path, action_obj, summary)

    feed_path = g / "00-Olympus" / "bridge" / "claude-actions.jsonl"
    feed_path.parent.mkdir(parents=True, exist_ok=True)
    feed_entry = {
        "actionId": b1["actionId"],
        "timestamp": ts,
        "host": host,
        "hook_event": hook_name,
        "tool_name": tool_name,
        "session_id": session_id,
        "cwd": cwd,
        "summary": summary,
        "tool_detail": what,
    }
    with feed_path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(feed_entry, sort_keys=True) + "\n")

    write_app_pointers(host, roots, last_event=feed_entry)
    maybe_trigger_studio_sync(host, roots)
    if hook_name not in QUIET_EVENTS:
        print(json.dumps({"ok": True, "actionId": b1["actionId"], "host": host}))


def tasks_state_path(roots: dict, host: str) -> Path:
    """Per-host, UNTRACKED registry of long-running tasks (state/ is git-ignored)."""
    return roots["gbotar0"] / "state" / f"claude-tasks.{host}.json"


def cmd_log(argv: list):
    """Record a task-level event (a running job's milestone, a decision, a result) on the Cosmos double-ledger,
    the shared feed and the per-host task registry, then refresh every app pointer.
    usage: claude_bridge.py log --task ID --status STATUS --summary TEXT [--session SID] [--cwd DIR] [--detail JSON]"""
    import argparse
    ap = argparse.ArgumentParser(prog="claude_bridge.py log")
    ap.add_argument("--task", required=True)
    ap.add_argument("--status", required=True)
    ap.add_argument("--summary", required=True)
    ap.add_argument("--session", default="")
    ap.add_argument("--cwd", default="")
    ap.add_argument("--detail", default="")
    a = ap.parse_args(argv)
    host = detect_host()
    roots = get_roots(host)
    g = roots["gbotar0"]
    try:
        extra = json.loads(a.detail) if a.detail else {}
        if not isinstance(extra, dict):
            extra = {"value": extra}
    except Exception:
        extra = {"text": a.detail}
    extra = {sanitize(k, 40): sanitize(json.dumps(v) if not isinstance(v, str) else v, 200) for k, v in list(extra.items())[:12]}
    task, status = sanitize(a.task, 80), sanitize(a.status, 32)
    text = sanitize(a.summary, 300)
    ts = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    action_obj = {
        "action": "claude_task_" + re.sub(r"[^a-z0-9]+", "_", status.lower()).strip("_"),
        "cwd": sanitize(a.cwd or os.getcwd(), 180),
        "detail": extra,
        "hook_event": "TaskEvent",
        "host": host,
        "session_id": sanitize(a.session, 64),
        "task": task,
        "task_status": status,
    }
    summary = f"On {ts[:10]}, Claude Code on {host} recorded task {task} as {status}: {text}"
    ledger_path = g / "apps" / "claude-backend-bridge" / "ledger" / "cosmos_chain.jsonl"
    b1, _ = append_double_ledger(ledger_path, action_obj, summary)
    feed_entry = {"actionId": b1["actionId"], "timestamp": ts, "host": host, "hook_event": "TaskEvent",
                  "tool_name": "", "session_id": action_obj["session_id"], "cwd": action_obj["cwd"],
                  "task": task, "task_status": status, "summary": summary}
    with (g / "00-Olympus" / "bridge" / "claude-actions.jsonl").open("a", encoding="utf-8") as f:
        f.write(json.dumps(feed_entry, sort_keys=True) + "\n")
    tp = tasks_state_path(roots, host)
    try:
        st = json.loads(tp.read_text(encoding="utf-8")) if tp.exists() else {}
    except Exception:
        st = {}
    tasks = st.get("tasks", {})
    t = tasks.get(task, {"first_seen": ts, "events": []})
    t.update({"status": status, "updated_at": ts, "last_summary": text, "session_id": action_obj["session_id"]})
    t["events"] = (t.get("events", []) + [{"at": ts, "status": status, "summary": text, "actionId": b1["actionId"]}])[-25:]
    tasks[task] = t
    tp.parent.mkdir(parents=True, exist_ok=True)
    tp.write_text(json.dumps({"schema": "gbotar0.claude-tasks/v1", "host": host, "updated_at": ts,
                              "tasks": tasks}, indent=2) + "\n", encoding="utf-8")
    write_app_pointers(host, roots, last_event=feed_entry)
    print(json.dumps({"ok": True, "actionId": b1["actionId"], "task": task, "status": status}))


def cmd_install_hooks():
    host = detect_host()
    roots = get_roots(host)
    bridge_script = roots["gbotar0"] / "apps" / "claude-backend-bridge" / "claude_bridge.py"

    # 1. Install executable hook wrapper in ~/.local/bin/claude-backend-hook
    bin_dir = Path.home() / ".local" / "bin"
    bin_dir.mkdir(parents=True, exist_ok=True)
    hook_bin = bin_dir / "claude-backend-hook"
    hook_bin.write_text(
        f"""#!/usr/bin/env bash
set -uo pipefail
exec python3 "{bridge_script}" hook || true
""",
        encoding="utf-8",
    )
    hook_bin.chmod(0o755)

    # 2. Safely merge hooks into ~/.claude/settings.json
    claude_dir = Path.home() / ".claude"
    claude_dir.mkdir(parents=True, exist_ok=True)
    settings_file = claude_dir / "settings.json"
    settings = {}
    if settings_file.exists():
        try:
            settings = json.loads(settings_file.read_text(encoding="utf-8"))
        except Exception:
            settings = {}

    hooks = settings.setdefault("hooks", {})
    hook_entry = {
        "matcher": "",
        "hooks": [{"type": "command", "command": str(hook_bin)}],
    }
    for ev in HOOK_EVENTS:
        existing_list = hooks.get(ev, [])
        if not isinstance(existing_list, list):
            existing_list = []
        already = any(
            isinstance(item, dict)
            and any(
                isinstance(h, dict) and h.get("command") == str(hook_bin)
                for h in item.get("hooks", [])
            )
            for item in existing_list
        )
        if not already:
            existing_list.append(hook_entry)
        hooks[ev] = existing_list

    settings_file.write_text(json.dumps(settings, indent=2) + "\n", encoding="utf-8")

    # 3. Update ~/.claude/CLAUDE.md with non-destructive fenced bridge block
    claude_md = claude_dir / "CLAUDE.md"
    start_marker = "<!-- GBOTAR0-CLAUDE-BACKEND-BRIDGE:START -->"
    end_marker = "<!-- GBOTAR0-CLAUDE-BACKEND-BRIDGE:END -->"
    block = f"""{start_marker}
## GbotAR0 Real-Time Backend Bridge (Host: `{host}`)
- Hub & Bridge manifest: `{roots['gbotar0'] / '00-Olympus' / 'bridge' / 'RHIZOME-BRIDGE.json'}`
- Shared real-time Claude action feed: `{roots['gbotar0'] / '00-Olympus' / 'bridge' / 'claude-actions.jsonl'}`
- Claude bridge double-ledger (`{CHAIN_ID}`): `{roots['gbotar0'] / 'apps' / 'claude-backend-bridge' / 'ledger' / 'cosmos_chain.jsonl'}`
- Lifecycle hooks (`UserPromptSubmit`, `PostToolUse`, `Stop`) automatically log every Claude action write-forward and refresh `claude-backend.json` across `GbotAR0`, `GbotAR0/apps/*`, `Chaucer`, `bot-repos/*`, and `Fotos - Fam`.
- Guardrails: write-forward only, zero deletions, never touch `AG_NG_GITHUB_TOKEN` or merge private `AGNG2` history into public repos.
{end_marker}"""

    prev_md = claude_md.read_text(encoding="utf-8") if claude_md.exists() else ""
    if start_marker in prev_md and end_marker in prev_md:
        pattern = re.compile(re.escape(start_marker) + r".*?" + re.escape(end_marker), re.DOTALL)
        new_md = pattern.sub(block, prev_md)
    else:
        new_md = (prev_md.rstrip() + "\n\n" + block + "\n") if prev_md.strip() else (block + "\n")
    claude_md.write_text(new_md, encoding="utf-8")

    # 4. Wire app pointers
    wired = write_app_pointers(host, roots)
    print(
        json.dumps(
            {
                "host": host,
                "hook_bin": str(hook_bin),
                "settings_file": str(settings_file),
                "claude_md": str(claude_md),
                "wired_apps": wired,
            },
            indent=2,
        )
    )


def cmd_wire_apps():
    host = detect_host()
    roots = get_roots(host)
    wired = write_app_pointers(host, roots)
    print(json.dumps({"host": host, "wired_apps": wired}))


def cmd_verify():
    host = detect_host()
    roots = get_roots(host)
    ledger_path = roots["gbotar0"] / "apps" / "claude-backend-bridge" / "ledger" / "cosmos_chain.jsonl"
    v = verify_ledger(ledger_path)
    settings_file = Path.home() / ".claude" / "settings.json"
    hooks_ok = False
    if settings_file.exists():
        try:
            s = json.loads(settings_file.read_text(encoding="utf-8"))
            h = s.get("hooks", {})
            hooks_ok = all(ev in h for ev in ("UserPromptSubmit", "PostToolUse", "Stop"))
            missing = [ev for ev in HOOK_EVENTS if ev not in h]
        except Exception:
            hooks_ok = False
    targets = discover_app_dirs(roots)
    wired = sum(1 for _, p in targets if (p / "claude-backend.json").exists())
    tp = tasks_state_path(roots, host)
    try:
        tasks = json.loads(tp.read_text(encoding="utf-8")).get("tasks", {}) if tp.exists() else {}
    except Exception:
        tasks = {}
    print(
        json.dumps(
            {
                "host": host,
                "hook_bin_exists": Path(HOOK_CMD).exists(),
                "settings_hooks_ok": hooks_ok,
                "hook_events_missing": locals().get("missing", list(HOOK_EVENTS)),
                "wired_apps": wired,
                "total_discovered_apps": len(targets),
                "tasks_tracked": {k: t.get("status") for k, t in tasks.items()},
                "ledger": v,
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    sub = sys.argv[1] if len(sys.argv) > 1 else "verify"
    if sub == "hook":
        cmd_hook()
    elif sub == "install-hooks":
        cmd_install_hooks()
    elif sub == "wire-apps":
        cmd_wire_apps()
    elif sub == "verify":
        cmd_verify()
    elif sub == "log":
        cmd_log(sys.argv[2:])
    else:
        print(f"Unknown subcommand: {sub}", file=sys.stderr)
        sys.exit(2)
