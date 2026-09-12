# Remote Server — GbotAR0 infrastructure reference

**Name:** `remote` · **Card:** `cards/REMOTE.md` · **CLI:** `gbotar0 remote`

How Grok (cloud + phone) reaches FastMCP on this Mini. Not how work moves.

## What it is

| Field | Value |
|---|---|
| Publish | Tailscale Funnel on this Mini |
| Public URL | `https://edgars-mac-mini.tail9ff217.ts.net/mcp` |
| Origin | `http://127.0.0.1:8787` (FastMCP) |
| MagicDNS | `edgars-mac-mini.tail9ff217.ts.net` · tailnet `tail9ff217.ts.net` |
| Why Funnel | Grok rejects localhost and RFC1918. `100.x` is not a Grok URL. |
| Auth header | `Authorization: Bearer` + `state/wf/mcp.bearer` |
| Mini Grok | `~/.grok` `[mcp_servers.relay]` → **loopback** `http://127.0.0.1:8787/mcp` |
| Grok Bot | Settings → Plugins → name `relay` — Funnel URL. Different store. Reload after tool-count change. |

Proved: public `initialize` + `tools/list` + `cp_status` → 200 with token, 401 without. Mini Grok `--single` returned `cp=WO-PICKUP state=done`.

Mini doctor healthy ≠ Bot healthy. Bot `user-relay` needs sessionful GET /mcp (SSE) on Funnel. Do not treat POST 200 as the load proof. Mini must not hairpin the Funnel URL.

## Instruction

1. Name `remote` or `relay`. Do not paste the URL after the name exists.
2. Add Grok Bot once: Plugins → `relay` → that URL → Bearer from `cat state/wf/mcp.bearer`. Not Cursor `mcp.json`.
3. Funnel persists in Tailscale. The daemon does not. After reboot: `gbotar0 wf mcp start`.
4. Mac asleep → Bot is blind and the writer is asleep.
5. `tailscale funnel reset` drops the public HTTPS. Do not do that unless Owner asked.
6. Do not expose `inject` on this URL. Do not give Grok `100.127.206.115`.

Twin: `FASTMCP.md` — the process Funnel fronts.
