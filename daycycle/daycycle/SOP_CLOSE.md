# SOP — Close / unload (close-only rhythm)

## Intent
Leave-seat unload that works **even when morning boot and hourly OSE are skipped**. Fat final sample is the day ledger. Capsules are optional awareness crumbs. Next touch is [SOP_RESUME.md](SOP_RESUME.md), not a mandatory `morning`.

## When to run
- **Owner-triggered:** any time you leave the seat.
- **Safety net:** weekday ~23:50 ET if you forgot.
- Outside 23:00–23:50 ET is normal, not a warn-as-error.

## Two steps (do not collapse)

1. **Routine `close`** (looks only): `gbotar0 close`  
   measure → `wf cp` → `wf status` → play → incoming/inboxes → `lane-pulse`  
   No `--repair`. No triad-fire. No lane-wave. STOP: Owner `close-day`.

2. **Owner `close-day`** (`eod` / `handover`): fat sample + archive + RESUME_ANYTIME.  
   If you skip the routine, `close-day` still re-takes the looks it needs (measure, triad-status, summon, `wf cp`, `lane-pulse`). It does **not** fire `--repair`.

Ad-hoc `fanin` ≠ close. Naming `close` without `close-day` leaves no archive.

## Fat sample (`gbotar0 close-day`)
Looks only. Persist what you already have; do not invent GREEN.

1. `look measure` → `triad-status` → `look summon` → `wf cp` → `lane-pulse` (no `--repair`)
2. Final capsule if none this hour (optional). **Zero capsules are valid** when OSE hourly is paused.
3. Fan-in for today — may be thin; does not replace the fat sample.
4. Archive → `daycycle/archive/YYYY-MM-DD/`:
   - `capsules/` (may be empty/thin)
   - `FANIN.md`
   - `HANDOFF.md` (day **delta**, not blocker paste)
   - `RESUME_ANYTIME.md`
   - `fat_sample/` (command outs)
   - `CLOSE_RECEIPT.json` (schema `gbotar0.close_receipt.v2`)
5. Handoff:
   - `daycycle/handoff/LATEST.md`
   - `daycycle/handoff/HANDOFF_YYYY-MM-DD_for_NEXT.md`
   - `daycycle/handoff/RESUME_ANYTIME.md` (primary cold reopen)
   - `daycycle/handoff/WAKE_NEXT.md` (compat alias → same resume card)
6. Refresh `MANIFEST.sha256` (best-effort).

## HANDOFF must include
- Day archive path + capsules policy (zero OK)
- Fat sample: measure digest, triad sentence, summon ok, **CP**, **pulse classes**
- **HOLDs** still effective + **dirty** count (do not lift a HOLD here)
- **Day delta** (spotlight S12/S13/S13A/S13B/Gate4 + digest vs prior close) — **not** raw blocker paste
- DO NOW / who owes / alerts at close
- Triad note + **First look** (`resume-check`) + **First verb** (only if `next` ≠ `NO_OWNER_ACTION`)
- OSE Owner asks (may be stale if hourly paused)
- CU rotation next
- Resume-anytime steps (morning boot **not** required)

## Laws
- Ad-hoc fan-in ≠ close.
- Close ≠ product GREEN / LIVE stamp / Gate4 lift.
- Relay does not attest. Mini GREEN ≠ product GREEN.
- Do not remint, Path-1, or expand `NEXT_VERBS`.
- Next touch = [SOP_RESUME.md](SOP_RESUME.md). Name `morning` only if you intend triad-fire + lane-wave.

_DRY:_ `DAYCYCLE_DRY=1` writes under `daycycle/archive/_staging/` only. Staging is not a live close.

_Refreshed: 2026-09-09 9:30 PM EDT_

## Playable box mirror (Owner t2040u)

After fat sample / archive (step Owner `close-day`), run the day-close box hop so the box mirror receives **today's** updates:

```bash
# Mini
gbotar0 look sequence box-mirror-day          # look
scripts/daycycle/box-mirror-day-close.sh      # or: gbotar0 look sequence box-mirror-day --act
# Face CopyToBox Desktop/GbotAR0-dayclose-mirror.tgz → /workspace/mirrors/gbotar0-dayclose-mirror.tgz
# Box
scripts/daycycle/box-apply-dayclose-mirror.sh
```

Canon: `docs/operations/DAYCLOSE_BOX_MIRROR.SOP.v1.md`. `COPYTOBOX≠DONE` until pull receipt.
