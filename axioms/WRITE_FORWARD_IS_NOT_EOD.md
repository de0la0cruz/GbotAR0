# Write-forward is not EOD · Watch is not LIVE

CERG-R(ASe)LDLOMLAN is **WRITE_FORWARD**. GbotAR0 may fan in worktree writes as they happen. That is not the same as daycycle fan-in, and it is not activation.

1. **Witness** (`state/writeforward/LEDGER.json` · `DELTA.md`) — what path actually changed. M01.
2. **Light fan-in** — witness + delta always. If the write is probe-relevant (`WORKFLOWS/`, `aen/`, `.sector12/`, `AGENTS.md`, …) and M06 admits, queue a detached measure (which also refreshes the last-state mirror). Ordinary writes stay at witness. The watch loop does not wait on measure.
3. **M06 admit** — load, free memory, debounce, cooldown. Deferred is a legal state. It is not ABSENT.
4. **M07 firewall** — do not watch GbotAR0’s own home. Do not watch `graphify-out`. First scan is a baseline, not a created-storm. Ledger is capped and compacted.
5. **Not EOD** — `gbotar0 fanin` still rolls capsules. The watch does not.
6. **Not LIVE** — writes do not stamp S13, remint S12A, start Path-1, or lift HOLDs. Decoupled from Path-1 LIVE (Owner 2026-09-02).

Measure remains the truth of predicates. Mirror remains last state. Jump remains go-there, not act.
