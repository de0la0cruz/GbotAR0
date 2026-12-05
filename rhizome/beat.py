#!/usr/bin/env python3
"""rhizome/beat.py - tiny write-forward heartbeat CLI for agents and sub-agents.

Appends ONE JSON line per beat to a JSONL file (never edits or deletes anything).
  agent beat:      beat.py agent  gbotr1 --host studio --task "weekly digest"
  sub-agent beat:  beat.py sub    gbotr1 --host mini --n 2 --task "scan feed" [--started-at ISO]
  finish:          beat.py sub    gbotr1 --host mini --n 2 --state DONE
  read-only view:  beat.py status [--now ISO]

Fields: parent_id, child_id, host, task, started_at, last_beat, state.
Agents: child_id = agent id, parent_id = null.  Sub-agents: child_id = <parent>--<host>--<n>, n in 1..4 (beats@2 helper id).
Explicit states written by a process: RUNNING | DONE | DOWN | ASLEEP.  `status` derives the effective state:
  DONE stays DONE; DOWN stays DOWN; RUNNING with no beat for > 10 min -> ASLEEP (Mac asleep or off; never GREEN,
  still counts against LIVE); no beat for > 6 h -> DOWN.   Matches edgardaiappswebsite b703dbe.
Env: RHIZOME_BEATS (default ~/.rhizome/beats.jsonl, per host, never tracked in git), RHIZOME_POST (optional URL base of the Worker to also POST the beat).
Nothing here ever prints GREEN or LIVE.
"""
import argparse, datetime as dt, json, os, sys, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
HOSTS = ("box", "studio", "mini", "air")
STATES = ("RUNNING", "ASLEEP", "DONE", "DOWN")
ASLEEP_SEC, DOWN_SEC = 600, 6 * 3600
PRIVATE = "private-seat"
ROSTER = {a["id"]: a for a in json.load(open(os.path.join(HERE, "agents.json")))["agents"]}
PER_HOST_CAP = 4


def now_iso():
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def parse(s):
    return dt.datetime.fromisoformat(s.replace("Z", "+00:00"))


def beats_path():
    return os.environ.get("RHIZOME_BEATS") or os.path.expanduser("~/.rhizome/beats.jsonl")


def label(task, agent):  # private-seat helpers log host, state and heartbeat only
    t = " ".join((task or "").split())
    if agent == PRIVATE:  # private seat: the task is never recorded; the Worker also strips it at ingest
        return ""
    return t[:120]


def append(beat):
    p = beats_path()
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "a", encoding="utf-8") as f:  # append-only
        f.write(json.dumps(beat, ensure_ascii=False, separators=(",", ":")) + "\n")
    base = os.environ.get("RHIZOME_POST")
    if base:  # optional, best effort; the local line is already written
        slug = beat["child_id"]
        body = {"kind": "subagent" if beat["parent_id"] else "agent", "host": beat["host"], "task": beat["task"]}  # beats@2 wire format
        if beat["parent_id"]:
            body.update(parent=beat["parent_id"], started=beat["started_at"])
            if beat["state"] == "DONE":
                body["ended"] = beat["last_beat"]  # a beat with `ended` frees the slot
            if beat["state"] == "DOWN":
                body["error"] = "reported DOWN"
        req = urllib.request.Request(base.rstrip("/") + "/agents/app-heartbeat-agent/" + slug + "/beat", data=json.dumps(body).encode(),
                                     headers={"content-type": "application/json", "user-agent": "rhizome-beat/1"}, method="POST")
        try:
            urllib.request.urlopen(req, timeout=8).read()
        except Exception as e:
            print("post skipped:", e, file=sys.stderr)


def load():
    p = beats_path()
    if not os.path.exists(p):
        return []
    return [json.loads(l) for l in open(p, encoding="utf-8") if l.strip()]


def started_for(child, given):
    if given:
        return given
    for b in reversed(load()):  # keep the original start while the same job continues
        if b["child_id"] == child and b["state"] in ("RUNNING", "ASLEEP"):
            return b["started_at"]
    return now_iso()


def effective(b, now):
    if b["state"] in ("DONE", "DOWN"):
        return b["state"]
    age = (now - parse(b["last_beat"])).total_seconds()
    return "DOWN" if age > DOWN_SEC else "ASLEEP" if age > ASLEEP_SEC else b["state"]


def cmd_beat(a):
    if a.parent not in ROSTER:
        sys.exit("unknown agent: " + a.parent)
    if a.host not in HOSTS:
        sys.exit("host must be one of " + ", ".join(HOSTS))
    if a.kind == "agent":
        child, parent = a.parent, None
    else:
        if a.n < 1:
            sys.exit("n must be 1 or more")
        if a.n > PER_HOST_CAP:  # write-forward: the Worker accepts a 5th helper and stores it with overLimit:true
            print("warning: n=%d is over the per-host cap of %d; it will be flagged overLimit, not dropped" % (a.n, PER_HOST_CAP), file=sys.stderr)
        child, parent = "%s--%s--%d" % (a.parent, a.host, a.n), a.parent
    t = now_iso()
    beat = {"parent_id": parent, "child_id": child, "host": a.host, "task": label(a.task, a.parent), "started_at": started_for(child, a.started_at),
            "last_beat": t, "state": a.state}
    append(beat)
    print(json.dumps(beat, ensure_ascii=False))


def cmd_status(a):
    now = parse(a.now) if a.now else dt.datetime.now(dt.timezone.utc)
    last = {}
    for b in load():
        last[b["child_id"]] = b
    run = {h: 0 for h in HOSTS}
    for cid, b in sorted(last.items()):
        s = effective(b, now)
        if s == "RUNNING" and b["parent_id"]:
            run[b["host"]] += 1
        print("%-22s %-8s %-7s %-6s last_beat=%s task=%s" % (cid, "agent" if not b["parent_id"] else "sub", s, b["host"], b["last_beat"], b["task"]))
    print("running sub-agents per host:", json.dumps(run), "(heartbeat seen is not GREEN; asleep counts against LIVE)")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    for k in ("agent", "sub"):
        p = sp.add_parser(k)
        p.add_argument("parent", help="agent id, e.g. gbotr1 or private-seat")
        p.add_argument("--host", required=True, choices=HOSTS)
        p.add_argument("--task", default="")
        p.add_argument("--state", default="RUNNING", choices=STATES)
        p.add_argument("--started-at")
        p.add_argument("--n", type=int, default=1, help="sub-agent slot 1..4 on that host")
        p.set_defaults(func=cmd_beat, kind=k)
    p = sp.add_parser("status")
    p.add_argument("--now")
    p.set_defaults(func=cmd_status)
    a = ap.parse_args()
    a.func(a)


if __name__ == "__main__":
    main()
