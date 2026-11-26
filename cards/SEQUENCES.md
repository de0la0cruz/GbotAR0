# sequence

Canon: `docs/operations/SEQUENCES.md` · `gbotar0 operating sequences`

`→` = inspect the preceding result. Not a pipe. Not a routine.

```
orient     measure_tree → cp_status → lane_pulse
recover    … → lane_receipt → lane_join → cp_status
repair     … → lane_receipt → lane_pulse   then one branch
gate-check … → lane_receipt → approve_gate   STOP Owner
attest     triad_status → triad_fire → triad_status
dispatch   … → lane_receipt → lane_send → lane_receipt
slack      measure_tree → cp_status → list_ready
gap        state_delta → receipt_gap → successor_preview
complete   lane_receipt → lane_join → cp_status
ir-tty     stamp → route send --file → tty-inject → land
spine-verify  pin → land → receipt_gap
lane-close    land → pin evidence → complete
write-chase   write_inject → land
front-run     clock look → named lean watches → exact receipt → one notification
spine-advance stamp-on-disk → ir-tty → land
```

LOOK: `receipt_gap` · `state_delta` · `successor_preview` · `resume_check`  
`--act` = one exact next. repair/dispatch may auto-act when the whitelist holds. Never `lane_wave`. G1 never-auto.
