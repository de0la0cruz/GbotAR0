# WRITE_FORWARD Remote MCP (Tailscale Funnel)

**Name:** `relay` · **Card:** `cards/RELAY.md` · **CLI:** `gbotar0 relay`  
**Infra:** `docs/infrastructure/INSTRUCTION.md` · names `fastmcp` + `remote`  
Refer the name. Do not paste this file.

Same kernel. Not a second graph. Not the hot path.

**URL:** `https://edgars-mac-mini.tail9ff217.ts.net/mcp`  
**Bind:** `127.0.0.1:8787/mcp`  
**Auth:** `Authorization: Bearer` — token file `state/wf/mcp.bearer` (mode 0600)  
**Tools (16):** look + `approve_gate` + `lane_send` + `lane_receipt` + `lane_wave` + `lane_pulse` + `lane_join` + `triad_status` + `triad_fire` + `receipt_gap` + `state_delta` + `successor_preview` + `resume_check`  
**Forbidden on this socket:** kernel `inject` · `write_forward` · `run_shell` · file bodies  
`lane_send` is IR (name a card → Mac codes TTY). Not kernel `wf inject`. INJECTED ≠ DONE.  
GET `/` and `/health` return 200. Mini CLI uses `http://127.0.0.1:8787/mcp`. Grok Bot uses Funnel.

Funnel is public HTTPS. Grok rejects localhost and RFC1918. `100.x` Tailscale IPs would also fail. `*.ts.net` via Funnel is the leverage.

## Connected on this Mini

`~/.grok/config.toml` `[mcp_servers.relay]` is **loopback** `http://127.0.0.1:8787/mcp`.  
`[mcp_servers.user-relay]` is Funnel — that is the Grok Bot plugin name.  
Mini must not hairpin Funnel (DELETE on the public URL flaps Bot sessions).  
`grok mcp doctor relay` POST-only ≠ Bot `user-relay` loaded. Prove with `gbotar0 wf mcp prove` (GET `/mcp` without session must finish as JSON 200). Infinite SSE on that GET is Bot `DeadlineExceeded`. Reload Plugins `relay` after a bounce.

Grok **Build** (this Mini) is on the socket. Grok **Bot.app** is a different store — add `relay` once in Settings → Plugins (below). Plugins are account-wide after that.

## Add in Grok Bot (once)

1. Settings → Plugins → add custom MCP server.
2. Name: `relay`
3. URL: `https://edgars-mac-mini.tail9ff217.ts.net/mcp`
4. Header: `Authorization` = `Bearer ` + contents of `state/wf/mcp.bearer`
5. Not Cursor `mcp.json`. Plugins are account-wide — keep this tool list.

Then: `cp_status`. Speak only when escalate is true.

## Mac controls

```
gbotar0 wf mcp status
gbotar0 wf mcp start    # daemon + funnel
gbotar0 wf mcp stop     # daemon; funnel stays until `tailscale funnel reset`
```

After reboot: `gbotar0 wf mcp start`. Keep the Mac awake. If it sleeps, the Bot is blind and the writer is asleep.

`cat /Users/edgardelacruz/Desktop/GbotAR0/state/wf/mcp.bearer` — do not commit that file. Do not paste it into chat, maps, or the Bot packet.

The ping bridge is not this socket. Card `cards/BRIDGE.md`. Play `gbotar0 bridge`. Path `/bridge/mcp` on the same bind. Do not add `ping_cursor` to the relay tool list.
