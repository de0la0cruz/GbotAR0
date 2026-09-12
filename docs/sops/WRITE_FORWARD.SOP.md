# SOP — write-forward watch (CERG-R(ASe)LDLOMLAN)

Two planes share the name WRITE_FORWARD. This SOP is the **watch**.
The **kernel** (packets / CAS / drain) is `WRITE_FORWARD.KERNEL.SOP.md` · `gbotar0 wf`.

Owner 2026-09-02: CERG is WRITE_FORWARD. Fan in worktree writes as they happen.

**DO NOW:** `gbotar0 watch status` — if stopped, `gbotar0 watch start`. Then `gbotar0 play`.  
**REFER:** `state/writeforward/DELTA.md` · `config/writeforward.bind.json` · `axioms/WRITE_FORWARD_IS_NOT_EOD.md`

1. This was **not** baked into 1.6.0. Measure was pull + 900s TTL. Daycycle fan-in was manual / EOD.
2. `gbotar0 watch start` runs a shallow poller on the bound worktree. `GbotAR0.command` starts it.
3. After debounce (12s quiet) or max-batch (30s of continuous writes) the watch:
   - records a delta (M01 witness) immediately — this is the fan-in;
   - queues `measure --force` in a detached child only when a probe-relevant path changed and M06 admits (load / free RAM / cooldown);
   - never blocks the watch loop on measure or a full git inventory. Mirror refresh rides with that queued measure.
4. `gbotar0 watch once` is a one-shot. `--force` skips cooldown, still honors load/memory.
5. `gbotar0 watch status` / `stop`. Ledger: `state/writeforward/`.
6. Optional keep-alive: `launchctl load config/launchd/com.gbotar0.writeforward.plist`.
7. EOD `fanin` is unchanged. Watch ≠ capsule rollup. Watch ≠ LIVE stamp.
8. Axiom: `axioms/WRITE_FORWARD_IS_NOT_EOD.md`.
