# SOP — AEN triad GREEN

- Live book: Mini `~/.aen-mesh/state/aen-continuity.sqlite3`
- Mini **seats** (tower labels): M-A0, M-C0, M-G0
- AEN **legal roots**: **C0, A0, G0 only**. `M-*` is not an identity.
- **Pane-first startup:** on an Agentastic root pane, `mcp-server` takes identity from `AGENTASTIC_TERMINAL_ID` → `LANE_PANES` (`C0`/`A0`/`G0`). Shared Codex config must **not** set `AEN_ROOT_ID=C0` (C1/C2 bleed). Codex replaces MCP child env, so `aen-triad` launches through `bin/aen-triad-codex-launch.mjs`, which recovers `AGENTASTIC_TERMINAL_ID` from the Codex parent. Child servers keep `AEN_CHILD_ID`. Child panes starting `aen-triad` fail closed. Untagged zsh still needs an explicit legal `AEN_ROOT_ID` or fail-closes.
- **Ruling:** on the same Agentastic pane, the AEN-legal root is ruling. A current `C0` attest on pane `6C4A3432…` clears Mini seat `M-C0`. Same for A0/M-A0 and G0/M-G0.
- Bare A0/C0/G0 on a **different** pane (Air / other host) never decide Mini GREEN.
- Dual binding on one pane is expected: ledger may have both `C0` and `M-C0`. Face reads the ruling root. Do not treat a stale `M-C0` timestamp as “card lying.”
- Attest ceremony: `AEN_ROOT_ID=C0` (not `M-C0`). Tower fire lands `IR.C0.…` ATTEST. Cards carry the current legal-root `endpoint_subject` from `machine/aen-endpoints.json` (workspace `0BF27119…` + live pane + A0|C0|G0). Route-live may still end in `M-*`; AEN refuses that tail. Host `AEN_ROOT_ID` stays unset. Existing Aug-22 key only. INJECTED ≠ DONE.
- Air roots are hexad bonus; Air down never makes Mini triad NOT_GREEN by itself
- Status: `env -u AEN_ROOT_ID node WORKFLOWS/aen-triad-mcp-workflow/src/cli.js status`
- GbotAR0 rouses roots to attest; **does not attest**
- Morning: `gbotar0 morning` triad-fires A0/C0/G0 before the 9-lane wave
- Hourly: `gbotar0 attest-hour` (launchd `com.gbotar0.aen-attest`, 3600s) only if worktree active
- Named: `gbotar0 attest` · MCP `triad_fire` / `triad_status`
- Owner stamps from untagged zsh (see OWNER_STAMP_ZSH.SOP)
- No AEN work order begins without attestation + triad GREEN (Owner law)

## mcp-pane-reload / PANE_MISMATCH

- Endpoint subjects: `agentastic://{workspace|instance}/{terminal_id}/{ROOT}`.
- **PANE_MISMATCH root cause:** `pane_key` once took the **first** UUID (workspace/instance). Registry and `LANE_PANES` bind the **terminal** UUID (second). Workspace UUID ≠ terminal UUID → false mismatch and Mini GREEN refused.
- Fix: `pane_key` returns the terminal UUID for `agentastic://…` forms; fail closed if that form cannot yield a terminal UUID.
- Face to reload triad MCP on an **existing** root pane (no mint, no Agentastic restart): `gbotar0 mcp-pane-reload [--lanes A0,G0] [--act] [--attest]`.
- Default dry-run. `--act` kills only the agent child, relaunches recovered argv, waits for `aen-triad-mcp-workflow` with matching `AEN_ROOT_ID` + `AGENTASTIC_TERMINAL_ID`. `--attest` types a short two-call ask; **Relay does not attest**. INJECTED ≠ DONE.
- Bridge: `WORKFLOWS/gbotar0-mcp-pane-reload/bin/mcp-pane-reload` · ops note: `docs/operations/MCP_PANE_RELOAD.SOP.md` (ag-ng-2).
