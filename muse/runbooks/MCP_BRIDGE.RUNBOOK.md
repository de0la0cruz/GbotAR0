# Muse ↔ GbotAR0 MCP bridge

Local file channel. Not Quartermaster. Not the Grok Bot paste bridge. Not the relay tool list.

## Endpoint

```
http://127.0.0.1:8787/muse/mcp
https://edgars-mac-mini.tail9ff217.ts.net/muse/mcp
```

Funnel `/` already proxies `127.0.0.1:8787`. Do not reset Funnel. Do not hairpin it.
Auth is the same bearer file as the relay: `state/wf/mcp.bearer` (0600). Do not paste it.

## Tools

| Tool | Effect | Proof |
|---|---|---|
| `ping_from_muse` | Muse → GbotAR0 | `muse/state/channel/FROM_MUSE.txt` |
| `read_to_muse` | Muse reads Cursor | `muse/state/channel/TO_MUSE.txt` |
| `read_from_muse` | Read the Muse file | same directory |
| `muse_status` | Names the channel | no click |

`FILE_WRITTEN` is not a chat send. There is no osascript and no paste into Muse.app.

## Face

```
gbotar0 bridge muse
gbotar0 bridge ping-muse --from "Cursor" --message "…"
gbotar0 bridge reload
```

`muse` looks at `/muse/health`. `MUSE_NOT_MOUNTED` means the running relay process has not been reloaded since this mount was added. `reload` restarts that process. It does not reset Funnel.

## Muse.app

Settings → Connectors → custom MCP:

- URL: `http://127.0.0.1:8787/muse/mcp` on this Mac, or the Tailscale URL above
- Header: `Authorization: Bearer` plus the bearer file. Put it in the connector, not in chat.

A connector save is not proof the tool ran. Proof is a `FROM_MUSE.txt` write.

Quartermaster (`https://mcp.qmtasks.com/mcp`) was an earlier shared ask. It is not this bridge.
