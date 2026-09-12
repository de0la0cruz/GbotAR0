# Relay — GbotAR0 application (pointer)

Grok Bot **looks** through FastMCP. The kernel **writes**. Same graph. Not the hot path.

**Canon card (this tower):** `cards/RELAY.md`  
**Bind:** `config/relay.bind.json`  
**SoT long form:** `docs/operations/WRITE_FORWARD.MCP.md`  
**Name:** `relay`  
**CLI:** `gbotar0 relay`

Worktree `.agng/cards/WF.MCP.md` is a pointer here. Do not mint a second socket on AG:NG-2.

| Plane | SoT |
|---|---|
| Socket | `lib/wf/mcp_http.py` · `gbotar0 wf mcp` |
| Mini Grok | `~/.grok/config.toml` `[mcp_servers.relay]` |
| Grok Bot | Plugins `relay` |

Do not paste the bearer. Do not expose inject.
