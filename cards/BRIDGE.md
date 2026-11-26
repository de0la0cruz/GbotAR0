# BRIDGE — two-way ping (GbotAR0 SoT, ≤40 lines)

**Name at rest:** `bridge`  
**Not** `relay`. Not Quartermaster. Relay tools stay on `/mcp`.

| Hop | Tool | Proof |
|---|---|---|
| Grok Bot → Cursor | `ping_cursor` | `inbox-outbox/FROM_GROK_BOT.txt` first line `hi` |
| Cursor → Grok Bot | `ping_grok` | `PASTE_POSTED` ≠ sent |

```
http://127.0.0.1:8787/bridge/mcp
https://edgars-mac-mini.tail9ff217.ts.net/bridge/mcp
```

Funnel `/` already proxies `127.0.0.1:8787`. Do not reset Funnel. Do not hairpin it.  
Bearer file: `state/wf/mcp.bearer` (0600). Same file as relay. Do not paste it.

```
gbotar0 bridge doctor
gbotar0 bridge start
gbotar0 bridge reload
gbotar0 ping-cursor --from "GbotAR0 · Agentastic Relay"
gbotar0 bridge ping-grok --dry
```

`DAEMON_STALE` → `gbotar0 bridge reload`. Reload does not touch Funnel.  
`AE_HANG` → do not osascript. `WRONG_CHAT` → more than one Grok Bot window.  
`RELAY_WIDENED` → ping tools leaked onto `/mcp`. Take them off.  
Runbook: `runbooks/CURSOR_GROK_BOT_BRIDGE.md`
