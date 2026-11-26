# SOP — Daycycle (Owner voice)

## Intent
Keep the day **aware** without thrashing the app. Capsules file when OSE hour runs; EOD close always fat-samples and archives. Next touch is resume, not a mandatory morning.

## Hourly (optional — piggyback OSE)
When OSE hour succeeds, `capsule-write.sh` drops capsules under `daycycle/capsules/$DATE/`.
If Owner Sector Expeditor / OSE hourly is **paused**, expect **zero or thin capsules**. That is valid. Do not fake hourly ledger.

**Do not** rewrite topology / sectors / ose POINTS from a capsule.

## Ad-hoc fan-in (any time)
`gbotar0 fanin` / `update-app` (optional `--adhoc`): organizes today's capsules if any. Does **not** replace nightly/Owner close.

## End-of-day close (Owner leave-seat OR ~23:50 ET safety net)
See `SOP_CLOSE.md`. Routine `close` (looks) → Owner `close-day` (fat sample + archive + RESUME_ANYTIME).

## Next touch
See `SOP_RESUME.md` (primary): `gbotar0 resume-check` then honor `next`. `SOP_WAKE.md` / routine `morning` is optional full open.

## Bandwidth rule
Default ledger = (optional hourly capsules) + one close fat sample. Do not double-ledger every action unless Owner requests real-time app update.

_Refreshed: 2026-09-09 9:30 PM EDT_
