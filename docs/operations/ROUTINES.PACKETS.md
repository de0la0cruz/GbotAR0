# ROUTINES — action names

Canon: `docs/operations/EIGHT.ROUTINES.md` · `gbotar0 operating`  
Card: `cards/ROUTINES.md` · CLI: `gbotar0 routine <name>`  
Mac runs (`lib/routines/cli.py`). Bot names. `lane_send` / `lane_wave` / `lane_pulse` are the lever.

```
morning  gbotar0 morning         FIRE triad-fire + lane-wave  STOP dirty|triad-land-fail|land-fail|decide
steer    gbotar0 steer           FIRE lane-pulse             STOP stall|gate|join
decide   gbotar0 decide          FIRE none                   STOP Owner yes/no
wave     gbotar0 routine wave    FIRE lane-wave              STOP land-rollup
pulse    gbotar0 pulse           FIRE stall-only             STOP stall|gate|green-claim|auth
join     gbotar0 join            FIRE lane-join              STOP mark-one + predicate
attest   gbotar0 attest          FIRE triad-fire             STOP GREEN|holdout|land-fail
         gbotar0 attest-hour     hourly if worktree active   skip when inactive
close    gbotar0 close           FIRE lane-pulse             STOP Owner close-day
```

Automation SoT: `config/instructions/WAVE.STANDING.json`  
Not a DM. Nine coded TTYs. Concurrent start. Join on ExecutionReceipt.  
Speak only on escalate or the STOP line.
