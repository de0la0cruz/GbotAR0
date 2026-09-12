# routine

Canon: `docs/operations/EIGHT.ROUTINES.md` · `gbotar0 operating`

```
morning  → FIRE triad-fire + lane-wave   STOP dirty|triad-land-fail|land-fail|decide
steer    → FIRE lane-pulse               STOP stall|gate|join
decide   → FIRE none                     STOP Owner yes/no
wave     → FIRE lane-wave                STOP land-rollup
pulse    → FIRE stall-only               STOP stall|gate|green-claim|auth
join     → FIRE lane-join                STOP mark-one + predicate
attest   → FIRE triad-fire A0/C0/G0      STOP GREEN|holdout|land-fail
           hourly `attest-hour` while worktree active (LIVE triad or caffeinate)
close    → FIRE lane-pulse               STOP Owner close-day
```

`gbotar0 <name>` · wave = `gbotar0 routine wave`  
Owner names. Mac fires. Bot speaks STOP. INJECTED ≠ DONE

Sequences (not routines): `cards/SEQUENCES.md` · `gbotar0 orient`
