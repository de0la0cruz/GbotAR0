# FastMCP — GbotAR0 infrastructure reference

**Name:** `fastmcp` · **Card:** `cards/FASTMCP.md` · **CLI:** `gbotar0 fastmcp`

The look-only MCP **process** on this Mini. It wraps the WRITE_FORWARD kernel. It does not write worktrees.

## What it is

| Field | Value |
|---|---|
| Library | FastMCP 4.x in `lib/wf/.venv` (Python 3.12) |
| Module | `lib/wf/mcp_http.py` |
| Control | `lib/wf/mcp_ctl.py` · `wf mcp start\|stop\|status\|serve` |
| Bind | `127.0.0.1:8787/mcp` — loopback only |
| Auth | `StaticTokenVerifier` · Bearer from `state/wf/mcp.bearer` |
| Transport | Streamable HTTP, **sessionful** (`stateless_http=False`) |
| Why sessionful | Grok Bot `user-relay` opens **GET /mcp** (SSE). Stateless advertises POST+DELETE only → GET **405** → `failed_to_load`. Mini `grok mcp doctor` POSTs only and can look healthy while Bot is blind. |
| Keep-alive | uvicorn `timeout_keep_alive=75` — default 5s closed idle SSE and flapped Bot. |
| Health | GET `/` and `/health` → 200. Funnel GET `/` 404 looked like Mini down. |
| Mini vs Bot | Mini CLI = `127.0.0.1:8787/mcp`. Bot = Funnel. Hairpin DELETE flaps Bot. |
| Host guard | `edgars-mac-mini.tail9ff217.ts.net` allowed (Funnel Host header) |

Tools (16): `cp_status` · `wf_status` · `list_ready` · `approve_gate` · `measure_tree` · `lane_send` · `lane_receipt` · `lane_wave` · `lane_pulse` · `lane_join` · `triad_status` · `triad_fire` · `receipt_gap` · `state_delta` · `successor_preview` · `resume_check`  
`measure_tree` is last-measure LOOK, not a fresh `gbotar0 measure`.

Forbidden handlers: `inject` · `write_forward` · `run_shell` · file bodies.

## Instruction

1. Name `fastmcp`. Do not re-explain the library.
2. If the Bot is blind: `gbotar0 wf mcp status`. After reboot: `gbotar0 wf mcp start`.
3. 401 without Bearer is correct. 200 + 5 tools is healthy.
4. launchd `com.gbotar0.wf-mcp` hung on first bind — user-session daemon is the live path.
5. Do not bind `0.0.0.0`. Do not add tools. Do not call a model from this process.

Twin: `REMOTE_SERVER.md` — how Grok reaches this process.
