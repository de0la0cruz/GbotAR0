# Chaos SOPs — efficacy drills (not invention)

Law: Mini SoT · box one-way · INJECTED ≠ DONE · restore-and-bind.

## 1. Wrong catalog refuse

Standing C1 is S15B CU. Play / CRITICAL_PATH C1 is S13B.
`gbotar0 lane-send C1 --dry-run` against an S13B play/CP pin must refuse
`SECTOR_PIN_MISMATCH` **before** TTY write. Do not rewrite `WAVE.STANDING.json`.

## 2. Delete one ER → who_owes

Remove one ExecutionReceipt on an OPEN or STANDING lane.
`gbotar0 summon` first line must still read `who_owes=N · er_stale=N · unrecorded=N`.
Chase glance names the owed lane. Do not bury owed-ER behind a capsule age-out.

## 3. HOLDS JSON is SoT

`config/holds` / Owner HOLDS JSON is the hold source. Prose in manuals is not.
S12A `GREEN_HELD_NO_REMINT` stays a lawful hold. Do not remint.

## 4. Zip-only S13B must not claim prefix 06

If the only on-disk S13B predicate is the archive zip (`fd83c55d…` / PRESENT),
measure state is `STAGED_01`, next is `S13B-02`. Never `ARCHIVE_PRESENT`.
Never `HOST_06` or `BLOCKED_07` from zip presence alone.
Capsules (`S13B_WF_CAPSULE`) are mail, not assets.

## 5. Human holdout is parked

`state/owner/waits/S13B-07.json` parks Face. Wake only on holdout sha or Owner yes.
Do not escalate C0-08. Do not jump 07→08 on a capsule.
