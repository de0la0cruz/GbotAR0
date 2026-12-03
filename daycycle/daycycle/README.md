# Daycycle — optional capsules + close-only EOD

Owner lock (close-only rhythm):

1. **Hourly capsules** piggyback OSE when it runs. Paused OSE → thin/zero capsules is **OK**.
2. **Close** is two steps: routine `gbotar0 close` (looks: pulse / CP) then Owner `gbotar0 close-day`. Close-day always takes a **fat final sample** (measure + triad + summon + `wf cp` + `lane-pulse`), fans in what exists, archives the day, writes **RESUME_ANYTIME** (day delta, first look, first verb, pulse/CP/HOLDs/dirty). Run when you leave the seat; 23:50 ET is safety net only.
3. **Ad-hoc fan-in** never substitutes for close.
4. **Next touch** = `gbotar0 resume-check` (or `sequence gap`). Not a mandatory morning wake / full OSE boot. Name `morning` only if you intend triad-fire + lane-wave.

## Tree
```
daycycle/
  README.md
  SOP_DAYCYCLE.md
  SOP_CLOSE.md
  SOP_RESUME.md
  SOP_WAKE.md          # optional morning
  capsules/YYYY-MM-DD/
  archive/YYYY-MM-DD/  # HANDOFF RESUME_ANYTIME FANIN capsules fat_sample CLOSE_RECEIPT
  handoff/LATEST.md RESUME_ANYTIME.md WAKE_NEXT.md(compat) HANDOFF_*_for_NEXT.md
  state/daycycle.json
  run/capsule-write.sh fanin.sh close-day.sh close_day_build.py wake-check.sh
```

## CLI
- `gbotar0 close`                 → routine looks (STOP: Owner close-day)
- `gbotar0 close-day` | `eod` | `handover`
- `gbotar0 resume-check`          → close vs live
- `gbotar0 sequence gap`          → strongest read-only after absence
- `gbotar0 wake` | `wake-check`   → resume card + one resume-check
- `gbotar0 capsule` | `unload-hour`
- `gbotar0 fanin` | `update-app`

Spelling: **OSE** (never OSC). Mini GREEN ≠ product GREEN. Close ≠ LIVE.

_Refreshed: 2026-09-09 9:30 PM EDT_
