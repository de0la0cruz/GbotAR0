#!/bin/bash
# git-mesh-sync.sh — GbotAR0 4-host Git replication & repo-creation watcher (GAR-94, t3850u, 2026-12-03 ET)
#
# Hosts: Mac Studio, Mac Mini, MacBook Air, box (/workspace). Hub: GitHub de0la0cruz.
# Every cycle (default 60 s in --loop):
#   1. merges the shared registry (branch `git-mesh` of de0la0cruz/GbotAR0, file manifest.json) with the local copy
#      00-Olympus/state/git-mesh-manifest.json (union by repo name; higher `rev` wins), and auto-registers any new
#      de0la0cruz repo it finds under bot-repos/ on this host -> pushed to `git-mesh`, so every host clones it next cycle;
#   2. for every linked repo: clones it if missing (disk-floor check), links an existing non-git folder
#      (init + fetch + reset --mixed + restore only files that are missing), fast-forwards when behind,
#      pushes clean local-only commits fast-forward after a secret scan, and parks diverged work on mesh/<host>-<sha>;
#   3. writes a live receipt 00-Olympus/state/git-mesh-parity.json (repo count + HEAD SHA per repo per host),
#      publishing this host's part to `git-mesh:parity/<host>.json`.
# Safety contract (never relaxed): zero deletions (no rm, no clean, no reset --hard, no checkout of existing files
# except fast-forwarding files untouched locally via `merge --ff-only`), never force-push, never rewrite history,
# never reads AG_NG_GITHUB_TOKEN (unset below; auth = existing gh/keychain helper), never commits secrets,
# 5 GiB free-disk floor on every host (Mini included), repos over max_clone_kb skipped on lean hosts.
# Usage: git-mesh-sync.sh [--once|--loop] [--interval 60] [--dry-run]
set -u
export PATH="/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin:$PATH"
unset AG_NG_GITHUB_TOKEN GH_TOKEN GITHUB_TOKEN GH_ENTERPRISE_TOKEN GITHUB_ENTERPRISE_TOKEN
export GIT_TERMINAL_PROMPT=0 LC_ALL=C
SELF_DIR="$(cd "$(dirname "$0")" && pwd)"
exec /usr/bin/env python3 - "$SELF_DIR" "$@" <<'PY'
import json, os, re, shutil, socket, subprocess, sys, tempfile, time
from datetime import datetime
try:
    from zoneinfo import ZoneInfo
    TZ = ZoneInfo("America/Detroit")
except Exception:
    TZ = None

SELF_DIR = sys.argv[1]
ARGS = sys.argv[2:]
DRY = "--dry-run" in ARGS
LOOP = "--loop" in ARGS
INTERVAL = 60
if "--interval" in ARGS:
    INTERVAL = int(ARGS[ARGS.index("--interval") + 1])

HOME = os.path.expanduser("~")
GBOTAR0 = os.path.abspath(os.path.join(SELF_DIR, "..", ".."))
OLY = os.path.join(GBOTAR0, "00-Olympus")
STATE = os.path.join(OLY, "state")
MANIFEST = os.path.join(STATE, "git-mesh-manifest.json")
PARITY = os.path.join(STATE, "git-mesh-parity.json")
LOG = os.path.join(STATE, "git-mesh-sync.log")
MESH_BRANCH = "git-mesh"
FLOOR = 5 * 1024 ** 3
SECRET_RE = re.compile(r"(gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}|(^|[^A-Za-z0-9_-])sk-[A-Za-z0-9_-]{20,}|AKIA[0-9A-Z]{16}|xox[baprs]-[A-Za-z0-9-]{10,}|-----BEGIN [A-Z ]*PRIVATE KEY|AIza[0-9A-Za-z_-]{35}|xai-[A-Za-z0-9]{20,}|AG_NG_GITHUB_TOKEN\s*=\s*\S|(api[_-]?key|secret|token|passwd|password|bearer)[\"' ]*[:=][\"' ]*[A-Za-z0-9_/+=-]{24,})", re.I)
NOTED = {}
BUNDLES = os.path.expanduser(os.environ.get("GITMESH_BUNDLES", "~/.git-mesh/bundles"))
BLOCK_PATH_RE = re.compile(r"(^|/)(\.env($|\.)|\.credentials/|id_rsa|id_ed25519|.*\.pem$|.*\.p12$|.*\.key$|\.npmrc$|\.netrc$)", re.I)

def host_id():
    h = socket.gethostname().lower()
    if os.path.isdir("/workspace") and sys.platform.startswith("linux"):
        return "box"
    if "studio" in h: return "studio"
    if "mini" in h: return "mini"
    if "air" in h or "macbook" in h: return "air"
    return re.sub(r"[^a-z0-9-]", "-", h)[:30]

HOST = host_id()
BASE = "/workspace" if HOST == "box" else os.path.join(HOME, "Desktop")
ROOTS = {"{gbotar0}": GBOTAR0, "{botrepos}": os.path.join(BASE, "bot-repos"), "{base}": BASE}

def now_et():
    d = datetime.now(TZ) if TZ else datetime.now()
    return d.strftime("%Y-%m-%d %H:%M:%S ET")

def log(msg):
    line = "%s [%s%s] %s\n" % (now_et(), HOST, " DRY" if DRY else "", msg)
    try:
        with open(LOG, "a") as f: f.write(line)
    except Exception:
        pass

def git(args, cwd, timeout=120, env=None, check=False):
    e = dict(os.environ); e.update(env or {})
    try:
        p = subprocess.run(["git"] + args, cwd=cwd, capture_output=True, text=True, timeout=timeout, env=e)
        if check and p.returncode != 0:
            raise RuntimeError("git %s: %s" % (" ".join(args[:3]), p.stderr.strip()[:300]))
        return p.returncode, p.stdout.strip(), p.stderr.strip()
    except subprocess.TimeoutExpired:
        return 124, "", "timeout"

def resolve(path):
    for k, v in ROOTS.items():
        path = path.replace(k, v)
    return os.path.expanduser(path)

def load_json(p, default):
    try:
        with open(p) as f: return json.load(f)
    except Exception:
        return default

def write_json(p, obj):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    tmp = p + ".tmp-%d" % os.getpid()
    with open(tmp, "w") as f: json.dump(obj, f, indent=2, sort_keys=False); f.write("\n")
    os.replace(tmp, p)

def merge_manifests(a, b):
    out = dict(a or {}); out.setdefault("repos", [])
    byname = {r["name"]: r for r in out["repos"]}
    for r in (b or {}).get("repos", []):
        cur = byname.get(r["name"])
        if cur is None or int(r.get("rev", 1)) > int(cur.get("rev", 1)):
            byname[r["name"]] = r
    for k, v in (b or {}).items():
        if k != "repos" and k not in out: out[k] = v
    out["repos"] = sorted(byname.values(), key=lambda r: (r.get("order", 999), r["name"]))
    return out

def secret_hits(repo, rng):
    rc, out, _ = git(["diff", "--text", "-U0", rng], repo, timeout=60)
    if rc != 0: return ["diff-failed"]
    hits = []; cur = None
    for line in out.splitlines():
        if line.startswith("+++ b/"):
            cur = line[6:]
            if BLOCK_PATH_RE.search(cur): hits.append(cur + ":blocked-path")
        elif line.startswith("+") and not line.startswith("+++") and SECRET_RE.search(line):
            hits.append("%s:secret-pattern" % cur)
    return hits

def free_bytes(path):
    p = path
    while not os.path.exists(p): p = os.path.dirname(p) or "/"
    return shutil.disk_usage(p).free

def safe_ff(path, old, new):
    """Fast-forward when `merge --ff-only` refuses only because of dirty files: proceeds only if every path changed
    upstream is either untouched locally, missing locally, or already identical to upstream. Moves HEAD with
    reset --mixed (worktree untouched), then writes only the untouched/missing paths. Never deletes anything."""
    rc, out, _ = git(["diff", "--name-status", "-z", "--no-renames", old, new], path, timeout=120)
    if rc != 0: return False, 0, ["diff-failed"]
    parts = [x for x in out.split("\0")]
    todo, conflicts = [], []
    i = 0
    while i + 1 < len(parts):
        st, f = parts[i], parts[i + 1]; i += 2
        if not st: break
        if st.startswith("D"): continue   # upstream deletion: local file is kept (zero-deletion rule)
        fp = os.path.join(path, f)
        _, nb, _ = git(["rev-parse", "%s:%s" % (new, f)], path)
        if not os.path.lexists(fp): todo.append(f); continue
        if os.path.isdir(fp) and not os.path.islink(fp): conflicts.append(f); continue
        _, wb, _ = git(["hash-object", "--", f], path)
        if wb == nb: continue
        _, ob, _ = git(["rev-parse", "-q", "--verify", "%s:%s" % (old, f)], path)
        if ob and wb == ob: todo.append(f)
        else: conflicts.append(f)
    if conflicts: return False, 0, conflicts
    git(["reset", "-q", "--mixed", new], path, check=True)
    for k in range(0, len(todo), 200):
        git(["checkout", new, "--"] + todo[k:k + 200], path, check=True)
    return True, len(todo), []

def sync_repo(r, online, settings):
    name = r["name"]; path = resolve(r["path"]); url = r["url"]; branch = r.get("branch", "main")
    res = {"path": r["path"], "url": url}
    if r.get("status") == "pending" or not r.get("link", True):
        res["status"] = "pending:" + r.get("pending_reason", "not linked yet"); return res
    if HOST in r.get("exclude_hosts", []):
        res["status"] = "excluded-on-host"; return res
    size = int(r.get("size_kb", 0)) * 1024
    lean = HOST in settings.get("lean_hosts", [])
    bundle = os.path.join(BUNDLES, name + ".bundle")
    have_bundle = os.path.isfile(bundle) and git(["bundle", "verify", "-q", bundle], GBOTAR0, timeout=120)[0] == 0
    if not os.path.exists(os.path.join(path, ".git")):
        if not online and have_bundle and not os.path.exists(path) and not DRY and free_bytes(path) - 2 * size >= FLOOR:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            rc, _, err = git(["clone", "--quiet", "--branch", branch, bundle, path], os.path.dirname(path), timeout=600)
            if rc == 0:
                git(["remote", "set-url", "origin", url], path)
                git(["fetch", "-q", bundle, "+refs/heads/%s:refs/remotes/origin/%s" % (branch, branch)], path, timeout=300)
                git(["branch", "-q", "-u", "origin/" + branch], path)
            log("CLONED-FROM-BUNDLE (GitHub unreachable) %s rc=%s %s" % (name, rc, err[:160]))
        if not os.path.exists(os.path.join(path, ".git")) and not online:
            res["status"] = "missing-offline"; return res
        if lean and r.get("size_kb", 0) > settings.get("max_clone_kb", 51200):
            res["status"] = "skipped-lean-host-size"; return res
        if free_bytes(path) - 2 * size < FLOOR:
            res["status"] = "skipped-disk-floor"; return res
        if DRY:
            res["status"] = "would-clone-or-link"; return res
        if not os.path.exists(path):
            os.makedirs(os.path.dirname(path), exist_ok=True)
            rc, _, err = git(["clone", "--quiet", "--branch", branch, url, path], os.path.dirname(path), timeout=600)
            log("CLONED %s rc=%s %s" % (name, rc, err[:200])); 
            if rc != 0: res["status"] = "clone-failed"; return res
        else:
            git(["init", "-q", "-b", branch], path, check=True)
            git(["remote", "add", "origin", url], path)
            rc, _, err = git(["fetch", "-q", "origin"], path, timeout=600)
            if rc != 0: res["status"] = "link-fetch-failed"; return res
            git(["reset", "-q", "--mixed", "origin/" + branch], path, check=True)
            git(["branch", "-q", "-u", "origin/" + branch], path)
            rc, missing, _ = git(["ls-files", "-d", "-z"], path)
            files = [f for f in missing.split("\0") if f]
            if files: git(["checkout", "--"] + files, path)
            log("LINKED existing folder %s -> %s (restored %d missing files, nothing overwritten)" % (path, url, len(files)))
    if not online and have_bundle:
        git(["fetch", "-q", bundle, "+refs/heads/%s:refs/remotes/origin/%s" % (branch, branch)], path, timeout=300)
        res["via"] = "bundle-fallback"
    if online:
        rc, _, err = git(["fetch", "-q", "--no-tags", "origin", "+refs/heads/%s:refs/remotes/origin/%s" % (branch, branch)], path, timeout=180)
        if rc != 0: res["fetch_error"] = err[:160]
    _, head, _ = git(["rev-parse", "HEAD"], path)
    _, orig, _ = git(["rev-parse", "-q", "--verify", "refs/remotes/origin/" + branch], path)
    _, dirty, _ = git(["status", "--porcelain", "--untracked-files=no"], path, timeout=120)
    res.update({"head": head[:40], "origin": orig[:40], "dirty_tracked": len([l for l in dirty.splitlines() if l.strip()])})
    if not orig or not head:
        res["status"] = "no-origin-ref"; return res
    if head == orig:
        res["status"] = "in-sync"; return res
    anc_ho = git(["merge-base", "--is-ancestor", head, orig], path)[0] == 0
    anc_oh = git(["merge-base", "--is-ancestor", orig, head], path)[0] == 0
    if anc_ho:
        if DRY: res["status"] = "would-ff"; return res
        rc, _, err = git(["merge", "-q", "--ff-only", "refs/remotes/origin/" + branch], path, timeout=180)
        if rc == 0:
            _, head, _ = git(["rev-parse", "HEAD"], path); res["head"] = head; res["status"] = "fast-forwarded"
            log("FF %s -> %s" % (name, head[:8]))
        else:
            ok, n_upd, conflicts = safe_ff(path, head, orig)
            if ok:
                _, head, _ = git(["rev-parse", "HEAD"], path); res["head"] = head; res["status"] = "fast-forwarded-safe"
                log("SAFE-FF %s -> %s (%d unmodified/missing file(s) refreshed; local edits kept)" % (name, head[:8], n_upd))
            else:
                res["status"] = "behind-ff-blocked-by-local-edits"; res["conflicts"] = conflicts[:10]
                log("FF-BLOCKED %s (%d genuinely edited file(s) also changed upstream; nothing touched): %s" % (name, len(conflicts), conflicts[:5]))
        return res
    if anc_oh:
        if not online: res["status"] = "ahead-offline"; return res
        hits = secret_hits(path, "%s..%s" % (orig, head))
        if hits:
            res["status"] = "ahead-held-secret-scan"; log("HOLD %s: secret scan flagged %d item(s) (names only): %s" % (name, len(hits), hits[:5])); return res
        if DRY: res["status"] = "would-push"; return res
        rc, _, err = git(["push", "--porcelain", "origin", "HEAD:refs/heads/" + branch], path, timeout=180)
        res["status"] = "pushed-ff" if rc == 0 else "push-failed"
        log("PUSH %s rc=%s %s" % (name, rc, err[:200]))
        if rc == 0: res["origin"] = head
        return res
    if not online or DRY: res["status"] = "diverged"; return res
    side = "mesh/%s-%s" % (HOST, head[:7])
    rc, _, _ = git(["ls-remote", "--exit-code", "origin", "refs/heads/" + side], path, timeout=60)
    if rc != 0 and not secret_hits(path, "%s...%s" % (orig, head)):
        git(["push", "--porcelain", "origin", "HEAD:refs/heads/" + side], path, timeout=180)
        log("DIVERGED %s: local work parked on %s (main untouched, never forced)" % (name, side))
    res["status"] = "diverged-parked:" + side
    return res

def discover(manifest):
    added = []
    names = {r["name"] for r in manifest["repos"]}
    urls = {r["url"].rstrip("/").removesuffix(".git") if hasattr(str, "removesuffix") else r["url"] for r in manifest["repos"]}
    root = ROOTS["{botrepos}"]
    if not os.path.isdir(root): return added
    for d in sorted(os.listdir(root)):
        p = os.path.join(root, d)
        if d in names or not os.path.isdir(os.path.join(p, ".git")): continue
        rc, url, _ = git(["remote", "get-url", "origin"], p)
        if rc != 0 or "github.com/de0la0cruz/" not in url: continue
        manifest["repos"].append({"name": d, "url": url, "path": "{botrepos}/" + d, "branch": "main", "kind": "bot-repo",
                                  "link": True, "rev": 1, "added_by": HOST, "added_at": now_et(), "order": 500})
        added.append(d)
    return added

def mesh_publish(manifest, receipt, online):
    """Write manifest.json + parity/<host>.json onto branch git-mesh via plumbing (temp index; never touches HEAD/worktree)."""
    if not online or DRY: return False
    for attempt in range(3):
        git(["fetch", "-q", "--no-tags", "origin", "+refs/heads/%s:refs/remotes/origin/%s" % (MESH_BRANCH, MESH_BRANCH)], GBOTAR0, timeout=90)
        _, tip, _ = git(["rev-parse", "-q", "--verify", "refs/remotes/origin/" + MESH_BRANCH], GBOTAR0)
        if tip:
            _, rm, _ = git(["show", "%s:manifest.json" % tip], GBOTAR0)
            try: manifest = merge_manifests(manifest, json.loads(rm))
            except Exception: pass
        fd, idx = tempfile.mkstemp(prefix="gitmesh-idx-"); os.close(fd); os.unlink(idx)
        env = {"GIT_INDEX_FILE": idx}
        try:
            if tip: git(["read-tree", tip], GBOTAR0, env=env, check=True)
            else: git(["read-tree", "--empty"], GBOTAR0, env=env, check=True)
            for rel, obj in (("manifest.json", manifest), ("parity/%s.json" % HOST, receipt)):
                data = json.dumps(obj, indent=2) + "\n"
                p = subprocess.run(["git", "hash-object", "-w", "--stdin"], cwd=GBOTAR0, input=data, capture_output=True, text=True)
                git(["update-index", "--add", "--cacheinfo", "100644,%s,%s" % (p.stdout.strip(), rel)], GBOTAR0, env=env, check=True)
            _, tree, _ = git(["write-tree"], GBOTAR0, env=env, check=True)
            if tip and tree == git(["rev-parse", tip + "^{tree}"], GBOTAR0)[1]:
                return True
            cenv = {"GIT_AUTHOR_NAME": "git-mesh-sync", "GIT_AUTHOR_EMAIL": "git-mesh@gbotar0.local",
                    "GIT_COMMITTER_NAME": "git-mesh-sync", "GIT_COMMITTER_EMAIL": "git-mesh@gbotar0.local"}
            args = ["commit-tree", tree, "-m", "git-mesh(%s): registry + parity receipt @ %s [GAR-94]" % (HOST, now_et())]
            if tip: args[2:2] = ["-p", tip]
            _, commit, _ = git(args, GBOTAR0, env=cenv, check=True)
            rc, _, err = git(["push", "--porcelain", "origin", "%s:refs/heads/%s" % (commit, MESH_BRANCH)], GBOTAR0, timeout=120)
            if rc == 0: return True
            if "could not read Username" in err or "Authentication failed" in err or "403" in err:
                if not NOTED.get("noauth"): log("mesh publish skipped: no GitHub push credential on this host (receipt kept locally)")
                NOTED["noauth"] = True
                return False
            log("mesh publish retry %d: %s" % (attempt + 1, err[:160]))
        finally:
            for f in (idx, idx + ".lock"):
                try: os.unlink(f)
                except Exception: pass
    return False

def combined_parity(local_receipt, online):
    hosts = {HOST: local_receipt}
    _, tip, _ = git(["rev-parse", "-q", "--verify", "refs/remotes/origin/" + MESH_BRANCH], GBOTAR0)
    if tip:
        _, ls, _ = git(["ls-tree", "--name-only", tip, "parity/"], GBOTAR0)
        for f in ls.splitlines():
            h = os.path.basename(f)[:-5]
            if h == HOST: continue
            _, body, _ = git(["show", "%s:%s" % (tip, f)], GBOTAR0)
            try: hosts[h] = json.loads(body)
            except Exception: pass
    repos = {}
    for h, rc in hosts.items():
        for n, info in rc.get("repos", {}).items():
            repos.setdefault(n, {})[h] = info.get("head", "")[:12] or str(info.get("status", "?")).split(":")[0]
    table = {}
    for n, per in repos.items():
        heads = {v for v in per.values()}
        table[n] = {"hosts": per, "identical": len(heads) == 1 and len(per) == len(hosts)}
    counts = {h: sum(1 for i in rc.get("repos", {}).values() if i.get("head")) for h, rc in hosts.items()}
    return {"schema": "gbotar0.git-mesh-parity/v1", "generated_by": HOST, "generated_at": now_et(),
            "hosts_reporting": sorted(hosts), "host_receipt_times": {h: rc.get("at") for h, rc in hosts.items()},
            "linked_repo_count_per_host": counts, "all_identical": all(t["identical"] for t in table.values()) and len(set(counts.values())) == 1,
            "repos": table}

def cycle():
    lock = os.path.join(tempfile.gettempdir(), "git-mesh-sync.lock")
    try:
        os.mkdir(lock)
    except FileExistsError:
        try:
            pid = int(open(os.path.join(lock, "pid")).read().strip()); os.kill(pid, 0)
            return
        except Exception:
            pass
    open(os.path.join(lock, "pid"), "w").write(str(os.getpid()))
    try:
        online = git(["ls-remote", "--exit-code", "https://github.com/de0la0cruz/GbotAR0.git", "HEAD"], GBOTAR0, timeout=25)[0] == 0
        manifest = load_json(MANIFEST, {"repos": []})
        if online:
            git(["fetch", "-q", "--no-tags", "origin", "+refs/heads/%s:refs/remotes/origin/%s" % (MESH_BRANCH, MESH_BRANCH)], GBOTAR0, timeout=90)
            _, tip, _ = git(["rev-parse", "-q", "--verify", "refs/remotes/origin/" + MESH_BRANCH], GBOTAR0)
            if tip:
                _, rm, _ = git(["show", "%s:manifest.json" % tip], GBOTAR0)
                try: manifest = merge_manifests(manifest, json.loads(rm))
                except Exception as e: log("remote manifest unreadable: %s" % e)
        added = discover(manifest)
        if added: log("REGISTERED new repo(s) found on %s: %s" % (HOST, added))
        settings = manifest.get("settings", {})
        receipt = {"host": HOST, "at": now_et(), "online_github": online,
                   "free_gib": round(free_bytes(BASE) / 1024 ** 3, 1), "repos": {}}
        for r in manifest["repos"]:
            try:
                receipt["repos"][r["name"]] = sync_repo(r, online, settings)
            except Exception as e:
                receipt["repos"][r["name"]] = {"status": "error", "error": str(e)[:200]}
        receipt["linked_repo_count"] = sum(1 for i in receipt["repos"].values() if i.get("head"))
        if not DRY:
            write_json(MANIFEST, manifest)
            write_json(os.path.join(STATE, "git-mesh-parity.%s.json" % HOST), receipt)
        published = mesh_publish(manifest, receipt, online)
        par = combined_parity(receipt, online); par["published_to_github"] = published
        if not DRY: write_json(PARITY, par)
        log("cycle done online=%s linked=%d published=%s all_identical=%s" % (online, receipt["linked_repo_count"], published, par["all_identical"]))
        if "--print" in ARGS or not LOOP: print(json.dumps(par, indent=2))
    finally:
        for f in (os.path.join(lock, "pid"),):
            try: os.unlink(f)
            except Exception: pass
        try: os.rmdir(lock)
        except Exception: pass

if "--make-bundles" in ARGS:
    out_dir = ARGS[ARGS.index("--make-bundles") + 1] if len(ARGS) > ARGS.index("--make-bundles") + 1 else BUNDLES
    os.makedirs(out_dir, exist_ok=True)
    for r in load_json(MANIFEST, {"repos": []})["repos"]:
        pth = resolve(r["path"])
        if r.get("link", True) and r.get("status") != "pending" and os.path.exists(os.path.join(pth, ".git")):
            br = r.get("branch", "main")
            _, o, _ = git(["rev-parse", "-q", "--verify", "refs/remotes/origin/" + br], pth)
            _, b, _ = git(["rev-parse", "-q", "--verify", "refs/heads/" + br], pth)
            if o and o == b:
                rc, _, err = git(["bundle", "create", "-q", os.path.join(out_dir, r["name"] + ".bundle"), br], pth, timeout=600)
                print(r["name"], "bundle", "ok" if rc == 0 else err[:120])
    sys.exit(0)

if LOOP:
    while True:
        try: cycle()
        except Exception as e: log("cycle error: %s" % e)
        time.sleep(INTERVAL)
else:
    cycle()
PY
