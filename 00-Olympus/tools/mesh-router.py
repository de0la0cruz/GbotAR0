#!/usr/bin/env python3
"""mesh-router.py: cross-repo discerner + two-way applier for the GbotAR0 git mesh (extends tools/git-mesh-sync.sh).

git-mesh-sync.sh already keeps every linked repo identical on the Studio, Mini, Air and box (pull fast-forward,
push clean local commits, park diverged work). This adds the cross-repo half: when a commit lands in any linked repo
(from any host), the discerner reads its changed paths and commit message, routes each path with the explicit rules in
tools/mesh-links.json, and the applier writes the routed update into the target repos as a normal commit.
git-mesh-sync then pushes those commits (fast-forward, secret-scanned) and fans them out to every host.

One writer: --apply runs only on the host named single_writer_host (the Studio), from its existing 5-minute hook.
Every other host may only --dry-run. Per-host cursor state lives outside the repos (~/.git-mesh/mesh-router.<host>.json).

Safety contract: zero deletions (upstream deletions are never propagated), never force-push, never rebase or reset,
never touches AG_NG_GITHUB_TOKEN (unset), never routes private paths or private names (fail closed without the
host-local deny file), a carrier is updated only if its copy equals the source's previous version (three-way check);
anything else is a conflict: logged, nothing written, the router stops for that change.

Usage:
  mesh-router.py --dry-run [--repo NAME] [--since SHA]     # route and print, write nothing
  mesh-router.py --simulate REPO PATH [--msg "..."]       # route a hypothetical change, write nothing
  mesh-router.py --apply                                  # Studio only: route new commits since the cursor
  mesh-router.py --register                               # Studio only: add manifest_additions to the mesh manifest
"""
import hashlib, json, os, re, socket, subprocess, sys
from datetime import datetime
try:
    from zoneinfo import ZoneInfo
    TZ = ZoneInfo("America/Detroit")
except Exception:
    TZ = None

for k in ("AG_NG_GITHUB_TOKEN", "GH_TOKEN", "GITHUB_TOKEN", "GH_ENTERPRISE_TOKEN", "GITHUB_ENTERPRISE_TOKEN"):
    os.environ.pop(k, None)
os.environ["GIT_TERMINAL_PROMPT"] = "0"

TOOLS = os.path.dirname(os.path.abspath(__file__))
OLY = os.path.dirname(TOOLS)
GBOTAR0 = os.path.dirname(OLY)
LINKS = os.path.join(TOOLS, "mesh-links.json")
MANIFEST = os.environ.get("MESH_MANIFEST") or os.path.join(OLY, "state", "git-mesh-manifest.json")
MESHDIR = os.path.expanduser(os.environ.get("GITMESH_HOME", "~/.git-mesh"))
SECRET_RE = re.compile(r"(gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}|(^|[^A-Za-z0-9_-])sk-[A-Za-z0-9_-]{20,}|AKIA[0-9A-Z]{16}|xox[baprs]-[A-Za-z0-9-]{10,}|-----BEGIN [A-Z ]*PRIVATE KEY|AIza[0-9A-Za-z_-]{35}|xai-[A-Za-z0-9]{20,}|AG_NG_GITHUB_TOKEN\s*=\s*\S|(api[_-]?key|secret|token|passwd|password|bearer)[\"' ]*[:=][\"' ]*[A-Za-z0-9_/+=-]{24,})", re.I)
TRAILER = "Mesh-Routed-From:"
ARGS = sys.argv[1:]


def host_id():
    h = socket.gethostname().lower()
    if os.path.isdir("/workspace") and sys.platform.startswith("linux"): return "box"
    for k, v in (("studio", "studio"), ("mini", "mini"), ("air", "air"), ("macbook", "air")):
        if k in h: return v
    return re.sub(r"[^a-z0-9-]", "-", h)[:30]


HOST = host_id()
BASE = "/workspace" if HOST == "box" else os.path.join(os.path.expanduser("~"), "Desktop")
ROOTS = {"{gbotar0}": GBOTAR0, "{botrepos}": os.path.join(BASE, "bot-repos"), "{base}": BASE}
LOG = os.path.join(MESHDIR, "mesh-router.log")
CURSOR = os.path.join(MESHDIR, "mesh-router.%s.json" % HOST)


def now_et():
    return (datetime.now(TZ) if TZ else datetime.now()).strftime("%Y-%m-%d %H:%M:%S ET")


def log(msg):
    os.makedirs(MESHDIR, exist_ok=True)
    with open(LOG, "a") as f: f.write("%s [%s] %s\n" % (now_et(), HOST, msg))


def git(args, cwd):
    p = subprocess.run(["git"] + args, cwd=cwd, capture_output=True, timeout=180)
    return p.returncode, p.stdout.decode("utf-8", "replace").strip(), p.stderr.decode("utf-8", "replace").strip()


def git_raw(args, cwd):
    p = subprocess.run(["git"] + args, cwd=cwd, capture_output=True, timeout=180)
    return p.returncode, p.stdout


def load(p, d):
    try:
        with open(p) as f: return json.load(f)
    except Exception: return d


def save(p, obj):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    tmp = p + ".tmp-%d" % os.getpid()
    with open(tmp, "w") as f: json.dump(obj, f, indent=2); f.write("\n")
    os.replace(tmp, p)


def resolve(path):
    for k, v in ROOTS.items(): path = path.replace(k, v)
    return os.path.expanduser(path)


CFG = load(LINKS, {})
NEVER_SHA = set(CFG.get("never_link_repo_sha256", []))
PRIVATE_CLASSES = ("private", "local-only")


def sha256_name(name): return hashlib.sha256((name or "").lower().encode()).hexdigest()


def slug(url): return re.sub(r"\.git$", "", (url or "").rstrip("/")).rsplit("/", 1)[-1]


def node_class(name): return (CFG.get("nodes", {}).get(name) or {}).get("class", "public-repo")
SKIPPED = {}


def repos():
    """Linked repos from the git-mesh manifest (single registry) plus this map's additions; private corpus excluded."""
    m = load(MANIFEST, {"repos": []})
    by = {r["name"]: r for r in m.get("repos", [])}
    for r in CFG.get("manifest_additions", []): by.setdefault(r["name"], r)
    out = {}
    for n, r in by.items():
        if sha256_name(n) in NEVER_SHA or sha256_name(slug(r.get("url", ""))) in NEVER_SHA or not r.get("link", True) or r.get("status") == "pending": continue
        if node_class(n) in PRIVATE_CLASSES or (CFG.get("nodes", {}).get(n) or {}).get("status") == "pending": continue
        out[n] = dict(r, abspath=resolve(r["path"]))
    return out


def deny_patterns():
    p = os.path.expanduser(CFG.get("private_deny_file", "~/.git-mesh/private-deny.txt"))
    if not os.path.isfile(p): return None
    pats = []
    for line in open(p, encoding="utf-8", errors="replace"):
        line = line.strip()
        if line and not line.startswith("#"):
            try: pats.append(re.compile(line, re.I))
            except re.error: pass
    return pats


def blob(repo, rev, path):
    rc, out, _ = git(["rev-parse", "-q", "--verify", "%s:%s" % (rev, path)], repo)
    return out if rc == 0 else ""


def in_scope(name):
    sc = (CFG.get("route_scope") or {}).get("repos")
    return True if sc is None else name in sc


def may_receive(name):
    nc = CFG.get("node_classes", {}).get(node_class(name), {})
    return nc.get("may_receive_routed_content", True) is not False and in_scope(name)


def discern(repo_name, path, msg, status, all_repos, ref_blob=""):
    """Scope gate (route_scope + node_classes) around discern_rules: out-of-scope sources route nowhere,
    content only goes to in-scope targets that may receive it, and the hub never logs pointers to itself."""
    rid, act, tg, why = discern_rules(repo_name, path, msg, status, all_repos, ref_blob)
    if act in ("carriers", "named"):
        if not in_scope(repo_name): return rid, "local", [], why + " | source outside route_scope: kept local"
        dropped = [t for t in tg if not may_receive(t)]
        tg = [t for t in tg if may_receive(t)]
        if dropped: SKIPPED.setdefault(path, []).extend("%s(out-of-scope)" % t for t in dropped)
    elif act == "pointer":
        if repo_name == CFG.get("hub_repo", "GbotAR0") or not in_scope(repo_name): return rid, "local", [], why + " | hub self-pointer or out-of-scope spoke: not logged"
    return rid, act, tg, why


def discern_rules(repo_name, path, msg, status, all_repos, ref_blob=""):
    """Return (rule_id, action, targets, why) for one changed path. Pure: reads git objects only."""
    if status.startswith("D"):
        return "R-del", "local", [], "deletion: never propagated (zero-deletion rule)"
    for rule in CFG.get("rules", []):
        pr, mr = rule.get("path_re"), rule.get("msg_re")
        if pr and not re.search(pr, path): continue
        m = re.search(mr, msg or "") if mr else None
        if mr and not m: continue
        act = rule["action"]
        if act in ("hold", "local"): return rule["id"], act, [], rule["why"]
        if act == "pointer": return rule["id"], act, [CFG.get("hub_repo", "GbotAR0")], rule["why"]
        if act == "carriers":
            return rule["id"], act, carriers(repo_name, path, all_repos, ref_blob), rule["why"]
        if act == "named":
            names = [x.strip() for x in m.group(1).split(",") if x.strip()]
            if names == ["carriers"]: tg = carriers(repo_name, path, all_repos, ref_blob)
            else: tg = [n for n in names if n in all_repos and n != repo_name]
            return rule["id"], act, tg, rule["why"]
    return "R9-default", "local", [], "no rule matched"


def carriers(src, path, all_repos, ref_blob=""):
    """Repos on this host that track the same path AND hold the source's previous version (were in sync).
    Carriers that had already diverged are left alone (reported in the dry-run as skipped)."""
    out = []
    for n, r in sorted(all_repos.items()):
        if n == src: continue
        if not os.path.isdir(os.path.join(r["abspath"], ".git")): continue
        b = blob(r["abspath"], "HEAD", path)
        if b and (not ref_blob or b == ref_blob): out.append(n)
        elif b: SKIPPED.setdefault(path, []).append(n)
    return out


def changes(repo, rng):
    rc, out, _ = git(["log", "--reverse", "--no-merges", "--format=%H%x1f%B%x1e", rng], repo)
    if rc != 0: return []
    res = []
    for rec in out.split("\x1e"):
        rec = rec.strip()
        if not rec: continue
        sha, _, msg = rec.partition("\x1f")
        if TRAILER in msg: continue   # loop guard: never re-route a routed commit
        _, ns, _ = git(["diff-tree", "--no-commit-id", "-r", "--no-renames", "--name-status", "--root", sha], repo)
        files = [tuple(l.split("\t", 1)) for l in ns.splitlines() if "\t" in l]
        res.append((sha, msg, files))
    return res


def plan_for(repo_name, sha, msg, files, all_repos, deny):
    src = all_repos[repo_name]["abspath"]
    plan = []
    for st, path in files:
        SKIPPED.pop(path, None)
        rid, act, targets, why = discern(repo_name, path, msg, st, all_repos, blob(src, sha + "^", path))
        item = {"repo": repo_name, "commit": sha[:12], "path": path, "rule": rid, "action": act, "targets": targets, "why": why}
        if SKIPPED.get(path): item["skipped_diverged_carriers"] = SKIPPED[path]
        if act in ("carriers", "named", "pointer"):
            _, data, _ = git(["cat-file", "-p", "%s:%s" % (sha, path)], src)
            hay = path + "\n" + data
            if any(p.search(hay) for p in (deny or [])) or SECRET_RE.search(hay):
                item.update(action="hold", targets=[], rule="R0-private-content", why="private name or secret pattern in content: held")
        plan.append(item)
    return plan


def apply_item(item, sha, all_repos):
    src = all_repos[item["repo"]]["abspath"]; path = item["path"]
    new = blob(src, sha, path); old = blob(src, sha + "^", path)
    results = []
    if item["action"] == "pointer":
        hub = all_repos.get(CFG.get("hub_repo", "GbotAR0"), {}).get("abspath", GBOTAR0)
        rel = CFG.get("hub_pointer_log", "00-Olympus/links/pointer-events.jsonl")
        p = os.path.join(hub, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "a") as f:
            f.write(json.dumps({"at": now_et(), "repo": item["repo"], "commit": sha, "path": path, "blob": new, "rule": item["rule"]}) + "\n")
        sinks = CFG.get("private_sinks") or {}   # receive-only: a host-local record per private node, no content, no commit into any private repo
        if sinks.get("mode") == "host-local-pointer-log":
            sd = os.path.expanduser(sinks.get("dir", "~/.git-mesh/pointer-in")); os.makedirs(sd, exist_ok=True)
            rec = json.dumps({"at": now_et(), "repo": item["repo"], "commit": item["commit"], "path": path, "rule": item["rule"]})
            for sid in sinks.get("ids", []):
                with open(os.path.join(sd, sid + ".jsonl"), "a") as sf: sf.write(rec + "\n")
        return [("hub-pointer-log", "appended")]   # the hub's own 5-minute hook commits it (one writer per repo)
    data = git_raw(["cat-file", "blob", new], src)[1]
    ready = []
    for t in item["targets"]:   # phase 1: check every target; any conflict stops the whole change before a write
        dst = all_repos[t]["abspath"]
        if not os.path.isdir(os.path.join(dst, ".git")): results.append((t, "missing-on-host")); continue
        _, head, _ = git(["rev-parse", "HEAD"], dst); _, orig, _ = git(["rev-parse", "-q", "--verify", "refs/remotes/origin/main"], dst)
        # The hub on the single-writer host may receive local commits even when
        # main is deliberately unpushed or behind origin. Other targets still stop.
        if orig and head != orig and git(["merge-base", "--is-ancestor", orig, head], dst)[0] != 0:
            if not (t == CFG.get("hub_repo", "GbotAR0") and HOST == CFG.get("single_writer_host", "studio")):
                results.append((t, "CONFLICT behind/diverged from origin: stopped")); continue
        cur = blob(dst, "HEAD", path)
        fp = os.path.join(dst, path)
        wb = git(["hash-object", "--", path], dst)[1] if os.path.isfile(fp) else ""
        if cur == new and wb == new: results.append((t, "already-current")); continue
        if cur != old or (wb and wb != cur):
            results.append((t, "CONFLICT carrier copy differs from previous version or has local edits: stopped")); continue
        ready.append((t, dst, fp))
    if any(str(x[1]).startswith("CONFLICT") for x in results):
        return results + [(t, "not written (change stopped)") for t, _, _ in ready]
    for t, dst, fp in ready:     # phase 2: write + normal commit of that one path
        with open(fp, "wb") as f: f.write(data)
        git(["add", "--", path], dst)
        rc, _, err = git(["commit", "-q", "-m", "mesh(route): %s from %s@%s [%s]\n\n%s %s@%s" % (path, item["repo"], sha[:8], item["rule"], TRAILER, item["repo"], sha), "--", path], dst)
        results.append((t, "committed (git-mesh-sync pushes it fast-forward)" if rc == 0 else "commit-failed: " + err[:120]))
    return results


def main():
    all_repos = repos()
    deny = deny_patterns()
    if "--register" in ARGS:
        if HOST != CFG.get("single_writer_host", "studio"): sys.exit("register: only on %s" % CFG.get("single_writer_host"))
        m = load(MANIFEST, {"repos": []}); names = {r["name"] for r in m["repos"]}
        add = [r for r in CFG.get("manifest_additions", []) if r["name"] not in names]
        if add: m["repos"].extend(add); save(MANIFEST, m)
        log("REGISTER added=%s" % [r["name"] for r in add]); print("added", [r["name"] for r in add]); return
    if "--simulate" in ARGS:
        i = ARGS.index("--simulate"); repo, path = ARGS[i + 1], ARGS[i + 2]
        msg = ARGS[ARGS.index("--msg") + 1] if "--msg" in ARGS else ""
        rid, act, tg, why = discern(repo, path, msg, "M", all_repos, blob(all_repos[repo]["abspath"], "HEAD", path) if repo in all_repos else "")
        if deny is not None and act in ("carriers", "named", "pointer") and any(p.search(path) for p in deny): rid, act, tg, why = "R0-private-name", "hold", [], "private name in path"
        print(json.dumps({"repo": repo, "path": path, "msg": msg, "rule": rid, "action": act, "targets": tg, "skipped_diverged_carriers": SKIPPED.get(path, []), "why": why}))
        return
    dry = "--apply" not in ARGS
    if not dry:
        if HOST != CFG.get("single_writer_host", "studio"): sys.exit("apply: refused on %s (single writer is %s)" % (HOST, CFG.get("single_writer_host")))
        if deny is None: log("APPLY refused: private deny file missing (fail closed)"); sys.exit("apply: private deny file missing")
        lockd = os.path.join(MESHDIR, "mesh-router.lock")
        try: os.makedirs(lockd)
        except FileExistsError: log("tick skipped: lock held"); return
    try:
        cur = load(CURSOR, {})
        only = ARGS[ARGS.index("--repo") + 1] if "--repo" in ARGS else None
        since = ARGS[ARGS.index("--since") + 1] if "--since" in ARGS else None
        out = []
        for n, r in sorted(all_repos.items()):
            if only and n != only: continue
            p = r["abspath"]
            if not os.path.isdir(os.path.join(p, ".git")): continue
            _, head, _ = git(["rev-parse", "HEAD"], p)
            last = since or cur.get(n)
            if not last:
                cur[n] = head; continue   # first sight: set cursor, no backfill
            if last == head: continue
            for sha, msg, files in changes(p, "%s..%s" % (last, head)):
                plan = plan_for(n, sha, msg, files, all_repos, deny)
                stop = False
                for it in plan:
                    if not dry and it["action"] in ("carriers", "named", "pointer") and it["targets"]:
                        it["result"] = apply_item(it, sha, all_repos)
                        if any(str(x[1]).startswith("CONFLICT") for x in it["result"]):
                            log("CONFLICT %s %s %s -> %s" % (n, sha[:8], it["path"], it["result"])); stop = True
                    out.append(it)
                if stop: break
                cur[n] = sha
            else:
                cur[n] = head
        if not dry: save(CURSOR, cur)
        routed = [o for o in out if o["targets"]]
        if not dry: log("APPLY changes=%d routed=%d" % (len(out), len(routed)))
        print(json.dumps({"host": HOST, "mode": "dry-run" if dry else "apply", "changes": out}, indent=1))
    finally:
        if not dry:
            try: os.rmdir(os.path.join(MESHDIR, "mesh-router.lock"))
            except Exception: pass


if __name__ == "__main__":
    main()
