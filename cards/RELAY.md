# RELAY — FastMCP + remote MCP (GbotAR0 SoT, ≤40 lines)

**Name at rest:** `relay`  
**Home is this tower.** Worktree card is a pointer. Do not paste this file. Do not paste the bearer.

| Vertex | Path | Role |
|---|---|---|
| Kernel | `lib/wf/mcp_http.py` · `gbotar0 wf mcp` | LOOK socket. Same graph. |
| Mini Grok | `~/.grok` `[mcp_servers.relay]` → `127.0.0.1:8787/mcp` | Loopback. Doctor ≠ Bot loaded. |
| Grok Bot | Plugins `user-relay` (Funnel) | GET `/mcp` first. Reload after bounce. |

```
https://edgars-mac-mini.tail9ff217.ts.net/mcp
127.0.0.1:8787  ← Funnel. Not 100.x. Not localhost to the Bot.
```

**Tools (20):** look + IR + `follow_through` + `grill_me` + `execution_plan` + `update_card`  
Every tool returns `after` (inspect → continue or STOP). `execution_plan` is awareness, not a gate.  
**Forbidden:** kernel `inject` · `write_forward` · `run_shell` · file bodies · compose `WORK_ORDER.md` · attest  
`lane_send` is IR: name a card, Mac codes TTY. INJECTED ≠ DONE. Relay does not attest.  
GET `/` and `/health` are 200 probes. GET `/mcp` without a session is finite JSON (Bot Add). Sessionful GET is SSE. Mini stays on loopback.

```
gbotar0 relay           # this card + socket status
gbotar0 wf mcp start    # after reboot
```

Bearer: `state/wf/mcp.bearer` (0600). Owner cats once into Bot Plugins. Never commit.  
Sessionful HTTP (GET+POST+DELETE). SSE keep-alive 75s. Mini doctor POST-only ≠ Bot `user-relay` load.  
Mac asleep → blind + writer asleep. Speak only when escalate is true.

Infra names: `fastmcp` · `remote` · `gbotar0 infra`  
Worktree pointer: `{AG:NG-2}/.agng/cards/WF.MCP.md`
