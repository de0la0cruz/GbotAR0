#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
# shellcheck disable=SC1091
source "$ROOT/lib/common.sh"
export DAYCYCLE_HOME="$GBOTAR0_HOME"
export PYTHONPATH="${GBOTAR0_HOME}/lib${PYTHONPATH:+:$PYTHONPATH}"
python3 - <<'PY'
from pathlib import Path
import os
import sys
from datetime import datetime
from zoneinfo import ZoneInfo

home = Path(os.environ["DAYCYCLE_HOME"])
now = datetime.now(ZoneInfo("America/Detroit"))
ts = now.strftime("%Y-%m-%d %H:%M %Z")
latest = home / "daycycle" / "handoff" / "LATEST.md"
resume = home / "daycycle" / "handoff" / "RESUME_ANYTIME.md"
wake_next = home / "daycycle" / "handoff" / "WAKE_NEXT.md"

print(f"# Resume check — {ts}")
print()
print("## Close-only checklist (SOP_RESUME)")
print("1. Read handoff: daycycle/handoff/LATEST.md + RESUME_ANYTIME.md")
print("2. First look: gbotar0 resume-check (or sequence gap after a long absence)")
print("3. Honor next / flags — already_running / NO_OWNER_ACTION = stop")
print("4. First verb from receipt only if next is not NO_OWNER_ACTION")
print("5. look measure if measure_stale")
print("6. Act only on BLOCKED/ACTION/ASK")
print("7. Optional ose / morning — not a boot gate")
print("8. Honor CU rotation next-to-run")
print()
print("## Presence")
print(f"- LATEST.md: {'PRESENT' if latest.exists() else 'MISSING'}")
print(f"- RESUME_ANYTIME.md: {'PRESENT' if resume.exists() else 'MISSING'}")
print(f"- WAKE_NEXT.md (compat): {'PRESENT' if wake_next.exists() else 'MISSING'}")
print()

lib = str(home / "lib")
if lib not in sys.path:
    sys.path.insert(0, lib)
close = None
look = None
try:
    from router.look import last_close_receipt, resume_check

    close = last_close_receipt()
    look = resume_check()
except Exception as exc:
    print(f"## resume-check")
    print(f"- LOOK failed: {exc}")
    print()

if close:
    print("## Last CLOSE_RECEIPT")
    print(f"- date: {close.get('date')} · {close.get('closed_et')}")
    print(f"- first look: {close.get('first_look') or 'gbotar0 resume-check'}")
    print(f"- first verb: {close.get('first_verb') or '(absent — pre-v2 receipt)'}")
    print(f"- CP: {close.get('cp') or '(not persisted)'}")
    classes = close.get("pulse_classes") or {}
    if classes:
        bits = [f"{k}={','.join(v)}" for k, v in classes.items() if v]
        print(f"- pulse: {'; '.join(bits) if bits else '(idle)'}")
    holds = close.get("holds_effective") or []
    if holds:
        print(f"- HOLDs: {', '.join(holds)}")
    print()

if look:
    print("## resume-check (look)")
    print(f"- next: {look.get('next')}")
    print(f"- flags: {', '.join(look.get('flags') or []) or '(none)'}")
    live = look.get("live") or {}
    print(f"- live CP: {live.get('cp')}")
    print(f"- live triad_green: {live.get('triad_green')}")
    print("- LOOK only. Do not treat this as a fire.")
    print()

src = resume if resume.exists() else latest
if src.exists():
    print(f"## {src.name} (head)")
    print("```")
    print("\n".join(src.read_text(encoding="utf-8").splitlines()[:50]))
    print("```")
print()
print("Morning boot optional. Spelling: OSE. Mini GREEN ≠ product GREEN.")
PY
