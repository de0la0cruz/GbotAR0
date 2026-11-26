#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
# shellcheck disable=SC1091
source "$ROOT/lib/common.sh"
# DRY: DAYCYCLE_DRY=1 skips archive/handoff mutations (smoke)
export DAYCYCLE_HOME="$GBOTAR0_HOME"
export DAYCYCLE_DRY="${DAYCYCLE_DRY:-0}"
export GBOTAR0_WORKTREE="${WT:-}"
# Owner may close any time they leave the seat. 23:00-23:50 ET is the safety-net window only.
python3 - <<'PY'
from datetime import datetime
from zoneinfo import ZoneInfo
now = datetime.now(ZoneInfo("America/Detroit"))
hm = now.hour * 60 + now.minute
in_safety = 23 * 60 <= hm <= 23 * 60 + 50
mode = "safety-net window" if in_safety else "Owner-triggered / early-or-late close"
print(f"[daycycle] close-day mode={mode}; now {now.strftime('%H:%M %Z')} — proceeding")
PY

DATE="$(TZ=America/Detroit date '+%Y-%m-%d')"
export DAYCYCLE_CLOSE_DATE="$DATE"

# (0) FAT FINAL SAMPLE — required even when hourly capsules are empty/paused
# Looks only. Do not --repair, triad-fire, or lane-wave from close-day.
log "close-day: fat sample (measure + triad-status + summon + wf cp + lane-pulse)"
MEASURE_OK=0
TRIAD_OK=0
SUMMON_OK=0
CP_OK=0
PULSE_OK=0
if GBOTAR0_LOOK=1 "$GBOTAR0_HOME/bin/gbotar0" measure >/tmp/gbotar0-close-measure.out 2>/tmp/gbotar0-close-measure.err; then
  MEASURE_OK=1
else
  log "close-day: measure warn (continuing with last LATEST if present)"
fi
if "$GBOTAR0_HOME/bin/gbotar0" triad-status >/tmp/gbotar0-close-triad.out 2>/tmp/gbotar0-close-triad.err; then
  TRIAD_OK=1
elif "$GBOTAR0_HOME/bin/gbotar0" triad >/tmp/gbotar0-close-triad.out 2>/tmp/gbotar0-close-triad.err; then
  TRIAD_OK=1
else
  log "close-day: triad-status warn"
fi
if GBOTAR0_LOOK=1 "$GBOTAR0_HOME/bin/gbotar0" summon >/tmp/gbotar0-close-summon.out 2>/tmp/gbotar0-close-summon.err; then
  SUMMON_OK=1
else
  log "close-day: summon warn"
fi
if "$GBOTAR0_HOME/bin/gbotar0" wf cp >/tmp/gbotar0-close-cp.out 2>/tmp/gbotar0-close-cp.err; then
  CP_OK=1
else
  log "close-day: wf cp warn (continuing with last kernel status if present)"
fi
if "$GBOTAR0_HOME/bin/gbotar0" lane-pulse >/tmp/gbotar0-close-pulse.out 2>/tmp/gbotar0-close-pulse.err; then
  PULSE_OK=1
else
  log "close-day: lane-pulse warn (look only; not --repair; using LAST_PULSE if present)"
fi
# Look pin for box hunt. Not AGNG2. Does not ship or CopyToBox. Hunt ≠ act.
if PYTHONPATH="$GBOTAR0_HOME/lib${PYTHONPATH:+:$PYTHONPATH}" python3 "$GBOTAR0_HOME/lib/look/pin.py" >/tmp/gbotar0-close-lookpin.out 2>/tmp/gbotar0-close-lookpin.err; then
  log "close-day: look pin wrote config/look.pin.json (box hunt card; not a tree shard)"
else
  log "close-day: look pin warn (continuing)"
fi

export DAYCYCLE_MEASURE_OK="$MEASURE_OK"
export DAYCYCLE_TRIAD_OK="$TRIAD_OK"
export DAYCYCLE_SUMMON_OK="$SUMMON_OK"
export DAYCYCLE_CP_OK="$CP_OK"
export DAYCYCLE_PULSE_OK="$PULSE_OK"

# DRY short-circuit: fat sample already taken; build staging only — no capsule/fanin/manifest
if [[ "$DAYCYCLE_DRY" == "1" ]]; then
  log "close-day: DRY — skip capsule/fanin/manifest; build staging handoff only"
  python3 "$GBOTAR0_HOME/daycycle/run/close_day_build.py"
  log "close-day done (dry)"
  exit 0
fi

# (1) final capsule if none this hour (optional ledger; zero-capsule days are valid)
HHMM="$(TZ=America/Detroit date '+%H%M')"
CAP_DIR="$GBOTAR0_HOME/daycycle/capsules/$DATE"
NEED_CAP=1
if [[ -d "$CAP_DIR" ]]; then
  if ls "$CAP_DIR"/CAPSULE_${HHMM}ET*.md >/dev/null 2>&1; then
    NEED_CAP=0
  fi
fi
if [[ "$NEED_CAP" -eq 1 ]]; then
  log "close-day: writing final capsule for hour $HHMM (fat sample already on disk)"
  "$GBOTAR0_HOME/daycycle/run/capsule-write.sh" "EOD final capsule (close-only ok)" || log "capsule-write warn"
else
  log "close-day: capsule already present this hour"
fi

# (2) fanin — may be thin; does not replace fat sample
log "close-day: fanin"
"$GBOTAR0_HOME/daycycle/run/fanin.sh" "$DATE" || log "fanin warn"

# (3) archive + RESUME_ANYTIME handoff
python3 "$GBOTAR0_HOME/daycycle/run/close_day_build.py"

# MANIFEST refresh (best-effort; live close only)
log "close-day: refreshing MANIFEST.sha256"
(
  cd "$GBOTAR0_HOME"
  find . -type f \
    ! -path './daycycle/archive/_staging/*' \
    ! -path './var/*' \
    ! -name 'MANIFEST.sha256' \
    ! -name '.DS_Store' \
    ! -name '._*' \
    -print0 | sort -z | xargs -0 shasum -a 256 > MANIFEST.sha256
) || log "manifest refresh warn"
log "close-day done"
