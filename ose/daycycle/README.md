# OSE ↔ daycycle

OSE participates in **hourly context capsules**. On successful `ose/run/ose-run.sh`, the runner best-effort calls `daycycle/run/capsule-write.sh` (capsule failure must not fail OSE).

- Capsules = awareness filing (raw). Do not restructure app/OSE POINTS mid-day from a capsule.
- **EOD fan-in** (`daycycle/run/close-day.sh` → fanin) recalibrates OSE POINTS/state too — touches `ose/state/CALIBRATION_NOTE.md` and may refresh LATEST pointers after synthesis.
- Spelling: **OSE** (never OSC).

See `daycycle/SOP_DAYCYCLE.md`.

_Refreshed: 2026-09-01 5:43 PM EDT_
