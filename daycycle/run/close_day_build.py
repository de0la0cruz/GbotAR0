#!/usr/bin/env python3
"""Build close-day archive + RESUME_ANYTIME handoff (close-only rhythm)."""
from __future__ import annotations

import json
import os
import shutil
from datetime import datetime, timedelta, date as date_cls
from pathlib import Path
from zoneinfo import ZoneInfo


def read_text(p: Path, limit=None) -> str:
    if not p.exists():
        return ""
    t = p.read_text(encoding="utf-8", errors="replace")
    return t if limit is None else t[:limit]


def parse_json_blob(raw: str) -> dict:
    if not raw or not raw.strip():
        return {}
    i = raw.find("{")
    if i < 0:
        return {}
    try:
        data = json.loads(raw[i:])
    except Exception:
        return {}
    return data if isinstance(data, dict) else {}


def resolve_worktree(home: Path) -> Path | None:
    wt = Path(os.environ.get("GBOTAR0_WORKTREE") or "")
    if wt.exists():
        return wt
    bind = home / "config" / "worktree.bind.json"
    if bind.exists():
        try:
            wb = json.loads(bind.read_text(encoding="utf-8"))
        except Exception:
            wb = {}
        cand = Path(wb.get("worktree") or wb.get("path") or "")
        if cand.exists():
            return cand
    return None


def snapshot_holds(home: Path) -> list[str]:
    hj = home / "state" / "HOLDS.json"
    if not hj.exists():
        return []
    try:
        data = json.loads(hj.read_text(encoding="utf-8"))
    except Exception:
        return []
    out = []
    for h in data.get("holds") or []:
        if not isinstance(h, dict):
            continue
        if h.get("effective") is True or h.get("status") == "binding":
            hid = str(h.get("id") or "").strip()
            if hid:
                out.append(hid)
    return out


def snapshot_pulse(home: Path, raw: str = "") -> dict:
    data = parse_json_blob(raw)
    if not data:
        last = home / "state" / "wave" / "LAST_PULSE.json"
        if last.exists():
            try:
                data = json.loads(last.read_text(encoding="utf-8"))
            except Exception:
                data = {}
    classes = data.get("classes") if isinstance(data, dict) else None
    if not isinstance(classes, dict):
        classes = {}
    slim = {}
    for key in (
        "stall",
        "gate",
        "green-claim",
        "auth",
        "moving",
        "waiting",
        "spooled",
        "typed",
        "unsent",
        "addressed",
    ):
        vals = classes.get(key) or []
        if vals:
            slim[key] = list(vals)
    return {
        "at": data.get("at") if isinstance(data, dict) else None,
        "ok": data.get("ok") if isinstance(data, dict) else None,
        "escalate": bool(data.get("escalate")) if isinstance(data, dict) else False,
        "classes": slim,
    }


def snapshot_cp(raw: str = "") -> dict:
    data = parse_json_blob(raw)
    row = data.get("row") if isinstance(data.get("row"), dict) else {}
    return {
        "cp": data.get("cp"),
        "state": row.get("state"),
        "title": row.get("title"),
    }


def snapshot_dirty(worktree: Path | None) -> dict:
    if not worktree or not (worktree / ".git").exists():
        return {"n": None, "note": "no git worktree"}
    import subprocess

    try:
        p = subprocess.run(
            ["git", "-C", str(worktree), "status", "--porcelain"],
            capture_output=True,
            text=True,
            timeout=20,
        )
    except Exception as exc:
        return {"n": None, "note": str(exc)[:120]}
    lines = [ln for ln in (p.stdout or "").splitlines() if ln.strip()]
    return {"n": len(lines), "sample": [ln[:120] for ln in lines[:5]]}


def fmt_classes(classes: dict) -> str:
    if not classes:
        return "(none parsed)"
    parts = [f"{k}={','.join(v)}" for k, v in classes.items() if v]
    return "; ".join(parts) if parts else "(idle / empty classes)"


def main() -> None:
    home = Path(os.environ["DAYCYCLE_HOME"])
    dry = os.environ.get("DAYCYCLE_DRY", "0") == "1"
    et = ZoneInfo("America/Detroit")
    now = datetime.now(et)
    ts_et = now.strftime("%Y-%m-%d %H:%M %Z")
    date = os.environ.get("DAYCYCLE_CLOSE_DATE") or now.strftime("%Y-%m-%d")
    try:
        y, m, d = map(int, date.split("-"))
        tomorrow = (date_cls(y, m, d) + timedelta(days=1)).strftime("%Y-%m-%d")
    except Exception:
        tomorrow = (now.date() + timedelta(days=1)).strftime("%Y-%m-%d")

    cap_dir = home / "daycycle" / "capsules" / date
    archive = home / "daycycle" / "archive" / date
    capsules = sorted(cap_dir.glob("CAPSULE_*ET*.md")) if cap_dir.exists() else []
    capsules_json = sorted(cap_dir.glob("CAPSULE_*ET*.json")) if cap_dir.exists() else []

    measure: dict = {}
    mj = home / "state" / "measure" / "LATEST.json"
    if mj.exists():
        try:
            measure = json.loads(mj.read_text(encoding="utf-8"))
        except Exception:
            measure = {}
    measure_digest = (measure.get("digest") or "")[:16]
    measure_at = measure.get("measured_at") or "(absent)"
    rows = measure.get("rows") or []
    spotlight_ids = {"S12", "S13", "S13A", "S13B", "S14", "S14.2", "S16", "S17", "S25"}
    sector_lines = []
    for r in rows:
        rid = r.get("id") or ""
        if rid in spotlight_ids:
            sector_lines.append(
                f"- **{rid}** `{r.get('name')}` · `{r.get('state')}` · "
                f"next=`{r.get('next_act')}` · owner=`{r.get('next_act_owner')}`"
            )

    triad_note = "(unchecked)"
    triad_green = False
    triad_raw = read_text(Path("/tmp/gbotar0-close-triad.out"), 200000)
    if triad_raw.strip():
        try:
            i = triad_raw.find("{")
            if i >= 0:
                td = json.loads(triad_raw[i:])
                triad_note = (
                    td.get("sentence")
                    or td.get("status")
                    or triad_raw.strip().splitlines()[0][:240]
                )
                holdout = td.get("holdout") or []
                # Prefer explicit face fields over substring GREEN in holdout text
                if "green" in td:
                    triad_green = bool(td.get("green")) and not holdout
                else:
                    triad_green = (not holdout) and (
                        "GREEN" in str(triad_note).upper()
                        and "NOT_GREEN" not in str(triad_note).upper()
                    )
            else:
                triad_note = triad_raw.strip().splitlines()[0][:240]
                triad_green = "GREEN" in triad_note.upper()
        except Exception:
            triad_note = triad_raw.strip().splitlines()[0][:240]
            triad_green = "GREEN" in triad_note.upper()

    summon_raw = read_text(Path("/tmp/gbotar0-close-summon.out"), 12000)
    who_owes = []
    last_send = "(unparsed)"
    do_now = []
    for line in summon_raw.splitlines():
        if "WHO_OWES" in line or "who_owes" in line.lower():
            who_owes.append(line.strip(" -*"))
        if "LAST_SEND" in line and "=" in line:
            last_send = line.strip(" -*")
        if line.strip().startswith("1.") and (
            "LAST_ACTIVITY" in line or "RELAY" in line or "LAST_SEND" in line
        ):
            do_now.append(line.strip())
    alerts = []
    in_alerts = False
    for line in summon_raw.splitlines():
        if line.startswith("## Alerts"):
            in_alerts = True
            continue
        if in_alerts:
            if line.startswith("##"):
                break
            if line.strip().startswith("-"):
                alerts.append(line.strip().lstrip("- ").strip()[:200])

    open_asks = []
    lj = home / "ose" / "state" / "LATEST.json"
    if lj.exists():
        try:
            open_asks = json.loads(lj.read_text(encoding="utf-8")).get("owner_asks") or []
        except Exception:
            open_asks = []

    next_cu = "unknown"
    reg = home / "sessions" / "DESKTOP_CU_SESSION_REGISTRY.md"
    if reg.exists():
        for line in reg.read_text(encoding="utf-8").splitlines():
            if "Next to run" in line:
                next_cu = (
                    line.split("Next to run:", 1)[-1]
                    .replace("**", "")
                    .strip()
                    .split()[0]
                )
                break

    pulse_snap = snapshot_pulse(home, read_text(Path("/tmp/gbotar0-close-pulse.out"), 200000))
    cp_snap = snapshot_cp(read_text(Path("/tmp/gbotar0-close-cp.out"), 200000))
    holds_effective = snapshot_holds(home)
    dirty = snapshot_dirty(resolve_worktree(home))

    prior_receipt = None
    for ddir in sorted((home / "daycycle" / "archive").glob("20*"), reverse=True):
        if ddir.name == date or ddir.name.startswith("_"):
            continue
        cr = ddir / "CLOSE_RECEIPT.json"
        if cr.exists():
            try:
                prior_receipt = json.loads(cr.read_text(encoding="utf-8"))
                prior_receipt["_archive"] = ddir.name
                break
            except Exception:
                pass

    day_delta_lines = []
    if prior_receipt:
        day_delta_lines.append(
            f"Prior close: `{prior_receipt.get('_archive')}` "
            f"digest=`{(prior_receipt.get('measure_digest') or '')[:16] or 'n/a'}`"
        )
        prev_d = (prior_receipt.get("measure_digest") or "")[:16]
        if prev_d and measure_digest and prev_d == measure_digest:
            day_delta_lines.append(
                "Measure digest **unchanged** vs prior close "
                "(map may still have moved outside measure)."
            )
        elif measure_digest:
            day_delta_lines.append(
                f"Measure digest moved → `{measure_digest}` @ {measure_at}"
            )
    else:
        day_delta_lines.append("No prior CLOSE_RECEIPT — close-only baseline.")
    if sector_lines:
        day_delta_lines.append("Spotlight (from fresh measure):")
        day_delta_lines.extend(sector_lines[:12])
    else:
        day_delta_lines.append(
            "Spotlight sectors: (none in measure rows — see summon sector reality)"
        )
    if "## Sector reality" in summon_raw:
        day_delta_lines.append("Summon sector reality (tool ≠ GREEN):")
        grab = False
        for line in summon_raw.splitlines():
            if line.startswith("## Sector reality"):
                grab = True
                continue
            if grab:
                if line.startswith("##"):
                    break
                if line.strip().startswith("- **S") or line.strip().startswith(
                    "- **Gate"
                ):
                    day_delta_lines.append(line.strip()[:220])

    # Pin newest S13 constitutional LIVE stamp if present on worktree (informational)
    try:
        import hashlib
        wt = Path(os.environ.get("GBOTAR0_WORKTREE") or "")
        if not (wt and wt.exists()):
            bind = home / "config" / "worktree.bind.json"
            if bind.exists():
                wb = json.loads(bind.read_text(encoding="utf-8"))
                wt = Path(wb.get("worktree") or wb.get("path") or "")
        live_dir = (wt / ".agng" / "state" / "G0" / "s13b") if (wt and wt.exists()) else None
        if live_dir and live_dir.exists():
            lives = sorted(live_dir.glob("LIVE_SECTOR13_G_RAG_OP_CONSTITUTIONAL_CORE.*.v1.json"))
            if lives:
                lp = lives[-1]
                sha = hashlib.sha256(lp.read_bytes()).hexdigest()[:16]
                day_delta_lines.append(f"S13 LIVE stamp present: `{lp}` sha `{sha}` (stamp ≠ Gate4 lift)")
    except Exception:
        pass

    first_look = "`gbotar0 resume-check` — honor `next` / flags; do not re-wave"
    if triad_green:
        first_verb = (
            "`gbotar0 look summon` then act only on BLOCKED/ASK from handoff — "
            "do not blind-run full OSE / morning"
        )
    else:
        first_verb = (
            "`gbotar0 mcp-pane-reload` (dry) → `--act` if needed → "
            "`gbotar0 triad-status`. Relay does not attest. Mini GREEN ≠ product GREEN"
        )
    pulse_line = fmt_classes(pulse_snap.get("classes") or {})
    cp_line = (
        f"`{cp_snap.get('cp') or 'absent'}`"
        + (f" state=`{cp_snap.get('state')}`" if cp_snap.get("state") else "")
        + (f" — {cp_snap.get('title')}" if cp_snap.get("title") else "")
    )
    holds_line = ", ".join(holds_effective) if holds_effective else "(none effective)"
    dirty_n = dirty.get("n")
    dirty_line = (
        f"n={dirty_n}"
        if dirty_n is not None
        else f"unparsed ({dirty.get('note') or 'n/a'})"
    )

    capsule_policy = (
        f"MD={len(capsules)} JSON={len(capsules_json)}. "
        "Zero/thin capsules are **valid** when OSE hourly is paused; "
        "fat final sample is the day ledger."
    )
    if open_asks:
        asks_md = "".join(
            f"- #{a.get('id')} {a.get('title')}: {a.get('ask')} [{a.get('detail')}]\n"
            for a in open_asks
        )
    else:
        asks_md = (
            "- (none hard-gated in ose/state/LATEST.json — "
            "OSE may be stale if hourly paused)\n"
        )
    alerts_md = "\n".join(f"- {a}" for a in alerts[:8]) if alerts else "- (none parsed)"
    who_md = "\n".join(f"- {w}" for w in who_owes[:5]) if who_owes else "- (none parsed)"
    do_now_md = "\n".join(f"- {x}" for x in do_now[:5]) if do_now else f"- {last_send}"
    delta_md = "\n".join(day_delta_lines)

    handoff_body = f"""# Handoff — closed {date} → RESUME_ANYTIME (next touch)

_Closed: {ts_et}_
_Mode: close-only day OK — morning boot not required_

## Day archive
`daycycle/archive/{date}/`

## Capsules
{capsule_policy}

## Fat final sample
- measure: ok={os.environ.get('DAYCYCLE_MEASURE_OK')} digest=`{measure_digest or 'absent'}` at `{measure_at}`
- triad-status: ok={os.environ.get('DAYCYCLE_TRIAD_OK')} · {triad_note}
- summon: ok={os.environ.get('DAYCYCLE_SUMMON_OK')}
- wf cp: ok={os.environ.get('DAYCYCLE_CP_OK')} · {cp_line}
- lane-pulse: ok={os.environ.get('DAYCYCLE_PULSE_OK')} · {pulse_line}

## At close (pulse / CP / HOLDs / dirty)
- CP: {cp_line}
- Pulse: {pulse_line}
- HOLDs effective: {holds_line}
- Dirty: {dirty_line} — do not lift a HOLD from close

## Day delta (not blocker paste)
{delta_md}

## DO NOW / debt at close
{do_now_md}

### Who owes / alerts (parsed)
{who_md}

{alerts_md}

## Triad
{triad_note}

## OSE Owner asks still open
{asks_md}
## CU rotation next
**{next_cu}**

## First look next touch
{first_look}

## First verb (only if resume-check `next` ≠ `NO_OWNER_ACTION`)
{first_verb}

## Resume anytime (not morning wake)
1. Read this handoff (`daycycle/handoff/LATEST.md` + `RESUME_ANYTIME.md`)
2. {first_look} — or `gbotar0 sequence gap` after a long absence
3. Honor `next`: already_running / NO_OWNER_ACTION = stop; triad_holdout = First verb; measure_stale = look measure
4. Run the **First verb** only when step 3 says so
5. Act only on BLOCKED / ACTION / ASK — do not re-derive the field
6. Optional: `gbotar0 ose` or routine `morning` — not a boot gate

_Spelling: OSE. Never OSC. Ad-hoc fanin ≠ close. Close when you leave the seat; 23:50 is safety net only. Mini GREEN ≠ product GREEN._
"""

    resume_body = f"""# RESUME_ANYTIME — cold reopen (close-only rhythm)

Owner may skip morning boot. Next touch uses this card, not a full wake ritual.

## First look
{first_look}

`gbotar0 sequence gap` is the fuller read-only triad after a long absence.

## First verb (only if `next` ≠ `NO_OWNER_ACTION`)
{first_verb}

## Read
- `daycycle/handoff/LATEST.md` (day delta + debt + pulse/CP/HOLDs)
- `state/NOW.md` (skim)
- Spotlight blockers only if named in day delta

## Then
1. Honor `resume-check` `next` / flags — do not re-wave
2. Fresh `gbotar0 look measure` if `measure_stale`
3. Act only on BLOCKED / ACTION / ASK from handoff
4. CU next: **{next_cu}**
5. Optional OSE / optional `morning` — not a boot gate

## At close
- CP: {cp_line}
- Pulse: {pulse_line}
- HOLDs: {holds_line}

## Pointers
- Handoff: `daycycle/handoff/LATEST.md`
- Dated: `daycycle/handoff/HANDOFF_{date}_for_NEXT.md`
- Archive: `daycycle/archive/{date}/`
- Measure digest at close: `{measure_digest or 'absent'}`

_Closed {ts_et}. Next calendar hint: {tomorrow} (informational only)._
"""

    receipt = {
        "schema": "gbotar0.close_receipt.v2",
        "closed_et": ts_et,
        "date": date,
        "next_date": tomorrow,
        "capsules_md": len(capsules),
        "capsules_json": len(capsules_json),
        "zero_capsules_ok": True,
        "measure_digest": measure.get("digest"),
        "measured_at": measure_at,
        "triad_note": triad_note,
        "triad_green": triad_green,
        "first_look": first_look,
        "first_verb": first_verb,
        "cp": cp_snap.get("cp"),
        "cp_state": cp_snap.get("state"),
        "pulse_classes": pulse_snap.get("classes") or {},
        "pulse_escalate": pulse_snap.get("escalate"),
        "holds_effective": holds_effective,
        "dirty_n": dirty.get("n"),
        "next_cu": next_cu,
        "open_asks": open_asks,
        "fat_sample": {
            "measure_ok": os.environ.get("DAYCYCLE_MEASURE_OK") == "1",
            "triad_ok": os.environ.get("DAYCYCLE_TRIAD_OK") == "1",
            "summon_ok": os.environ.get("DAYCYCLE_SUMMON_OK") == "1",
            "cp_ok": os.environ.get("DAYCYCLE_CP_OK") == "1",
            "pulse_ok": os.environ.get("DAYCYCLE_PULSE_OK") == "1",
        },
        "dry": dry,
        "archive": f"daycycle/archive/{date}/",
        "resume": "RESUME_ANYTIME",
    }

    # Evidence-backed reports only; close never invents usage or an audit.
    try:
        import sys
        sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "lib"))
        from lean.front_run import close_report
        from tower.storage import read_json, identifier
        index = home / "state/lean/WATCHES.json"
        ids = read_json(index).get("chaseIds", []) if index.is_file() else []
        if not isinstance(ids, list) or len(ids) > 256:
            raise ValueError("WATCH_INDEX_INVALID")
        runs = sorted({read_json(home / "state/lean/chases" / f"{identifier(cid)}.json")["runId"] for cid in ids})
        receipt["efficiency"] = close_report(run_ids=runs, db=home / "state/efficiency/events.sqlite3")
    except Exception as exc:
        receipt["efficiency"] = {"ok": False, "reason": type(exc).__name__, "totalTokens": None, "savingsClaimed": False}

    fanin_src = None
    for cand in [
        cap_dir / f"FANIN_{date}.md",
        *sorted(
            (home / "daycycle" / "archive" / "_staging").glob(f"FANIN_DRAFT_{date}_*.md"),
            reverse=True,
        ),
    ]:
        if cand.exists():
            fanin_src = cand
            break

    if dry:
        staging = home / "daycycle" / "archive" / "_staging"
        staging.mkdir(parents=True, exist_ok=True)
        (staging / f"CLOSE_RECEIPT_DRY_{date}.json").write_text(
            json.dumps(receipt, indent=2) + "\n", encoding="utf-8"
        )
        (staging / f"HANDOFF_DRY_{date}.md").write_text(handoff_body, encoding="utf-8")
        (staging / f"RESUME_ANYTIME_DRY_{date}.md").write_text(
            resume_body, encoding="utf-8"
        )
        fat = staging / f"fat_sample_dry_{date}"
        fat.mkdir(parents=True, exist_ok=True)
        for name in ("measure", "triad", "summon", "cp", "pulse"):
            src = Path(f"/tmp/gbotar0-close-{name}.out")
            if src.exists():
                (fat / f"{name}.out").write_text(
                    src.read_text(encoding="utf-8", errors="replace")[:200000],
                    encoding="utf-8",
                )
        print(f"[DRY] capsules={len(capsules)} digest={measure_digest}")
        print(str(staging / f"CLOSE_RECEIPT_DRY_{date}.json"))
        return

    archive.mkdir(parents=True, exist_ok=True)
    dest_caps = archive / "capsules"
    if dest_caps.exists():
        shutil.rmtree(dest_caps)
    if cap_dir.exists():
        shutil.copytree(cap_dir, dest_caps)
    if fanin_src:
        (archive / "FANIN.md").write_text(
            fanin_src.read_text(encoding="utf-8"), encoding="utf-8"
        )
    else:
        (archive / "FANIN.md").write_text(
            f"# FANIN thin/missing at close — {ts_et}\n\n"
            "Zero/thin capsules valid under close-only law. Fat sample is SoT.\n",
            encoding="utf-8",
        )
    (archive / "HANDOFF.md").write_text(handoff_body, encoding="utf-8")
    (archive / "RESUME_ANYTIME.md").write_text(resume_body, encoding="utf-8")
    # Persist fat-sample command outs for forensics
    fat = archive / "fat_sample"
    fat.mkdir(parents=True, exist_ok=True)
    for name in ("measure", "triad", "summon", "cp", "pulse"):
        src = Path(f"/tmp/gbotar0-close-{name}.out")
        err = Path(f"/tmp/gbotar0-close-{name}.err")
        if src.exists():
            (fat / f"{name}.out").write_text(src.read_text(encoding="utf-8", errors="replace")[:200000], encoding="utf-8")
        if err.exists() and err.stat().st_size:
            (fat / f"{name}.err").write_text(err.read_text(encoding="utf-8", errors="replace")[:50000], encoding="utf-8")

    (archive / "CLOSE_RECEIPT.json").write_text(
        json.dumps(receipt, indent=2) + "\n", encoding="utf-8"
    )

    hand = home / "daycycle" / "handoff"
    hand.mkdir(parents=True, exist_ok=True)
    (hand / "LATEST.md").write_text(handoff_body, encoding="utf-8")
    (hand / f"HANDOFF_{date}_for_NEXT.md").write_text(handoff_body, encoding="utf-8")
    (hand / "RESUME_ANYTIME.md").write_text(resume_body, encoding="utf-8")
    (hand / "WAKE_NEXT.md").write_text(
        resume_body + "\n\n---\n_Compat alias: former WAKE_NEXT. Morning boot is optional._\n",
        encoding="utf-8",
    )

    st_path = home / "daycycle" / "state" / "daycycle.json"
    st = {}
    if st_path.exists():
        try:
            st = json.loads(st_path.read_text(encoding="utf-8"))
        except Exception:
            st = {}
    st["last_close"] = {
        "ts_et": ts_et,
        "date": date,
        "archive": f"daycycle/archive/{date}/",
        "next": tomorrow,
        "measure_digest": measure.get("digest"),
        "resume": "RESUME_ANYTIME",
        "first_look": first_look,
        "first_verb": first_verb,
        "cp": cp_snap.get("cp"),
    }
    st["close_only"] = True
    st_path.write_text(json.dumps(st, indent=2) + "\n", encoding="utf-8")
    print(str(archive / "CLOSE_RECEIPT.json"))
    print(str(hand / "LATEST.md"))
    print(str(hand / "RESUME_ANYTIME.md"))


if __name__ == "__main__":
    main()
