# Item 05 - parallel agents (2026-12-05, America/Detroit)

**Ask:** Spawn as many agents and sub-agents as the host allows (by research, limits and tests), build a git tree for it, coordinate and steer them under the parallel SOP.

## Done

- Host measured: 30 cores (10P+20E), 96 GB (36% free), 47 GB disk free. Claude Code allows at least 20 concurrent sub-agents (lane L5, from the docs). SOP-Parallelism caps active workstreams at 4-6, so 6 active (coordinator + 5) with a work-stealing tail.
- Lanes: L1 bridge review, L2 Cosmos chain audit (150/150 VALID), L3 pointer/feed audit (1 bug, fixed), L4 git hygiene audit, L5 research and runbooks; tail T1 dedup integrity (PASS), T2 decision dry run, T3 merge to main.
- Lane tree: `00-Olympus/lanes/2026-12-05-claude-parallel/` (LANES.md on `main` at 01734bfc; reports follow).

**Cosmos:** lane/* (Cosmos tasks)

Recorded by the coordinator (Claude Code, Mac Studio) under SOP-Parallelism and the Standing Git-Tree Update Rule. Every step is also on Cosmos (`claude-bridge-ledger-1`, task registry `state/claude-tasks.studio.json`, untracked). Write-forward only, zero deletions, no force-push.

## Update 2 (2026-12-05 22:02 America/Detroit)

- Round 2 lanes: L1 re-verification (closed, every gap fixed), T2 dry run (done, fixes installed), and L6 (topology of the owner's source and its model links, for item 7) plus L7 (environment drift sweep), both read-only and running.
- Active lanes stay within the SOP-Parallelism cap of 4-6, and each lane's result is acted on by the coordinator.
