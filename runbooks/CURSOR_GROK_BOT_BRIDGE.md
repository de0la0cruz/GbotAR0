# Runbook — two-way MCP bridge (play, fix, debug)

Cursor on this Mini and Grok Bot.app chat **GbotAR0 · Agentastic Relay**.

This is not `cards/RELAY.md`. Relay stays look + lane + triad on `/mcp`.  
This is not Muse Quartermaster (`mcp.qmtasks.com`).

`PASTE_POSTED` ≠ sent. `COMPOSER_STAGED` ≠ sent. A chat line ≠ a ping.  
The ping to Cursor is `inbox-outbox/FROM_GROK_BOT.txt` with first line `hi`.  
Do not paste the bearer. Do not hairpin Funnel. Do not `osascript` Grok Bot.

## Play

```bash
gbotar0 bridge doctor
gbotar0 bridge start          # reloads the local daemon only if /bridge is down
gbotar0 ping-cursor --from "GbotAR0 · Agentastic Relay"
gbotar0 bridge ping-grok --dry
gbotar0 bridge ping-grok      # one paste. not proof of send
```

MCP tools, only on this socket: `ping_cursor`, `ping_grok`, `bridge_status`, `read_cursor_ping`.

| Who | URL |
|---|---|
| Cursor on this Mini | `http://127.0.0.1:8787/bridge/mcp` |
| Grok Bot plugin `user-bridge` | `https://edgars-mac-mini.tail9ff217.ts.net/bridge/mcp` |

Cursor can also spawn stdio with no secret. Project file: `.cursor/mcp.json` server `gbotar0-bridge`.

Fourth party: Codex Desktop chat Capp0. Server `gbotar0-bridge` in `~/.codex/config.toml`, same stdio command, no secret. Reload MCP in that chat. Not Quartermaster.

Grok Bot, once: Settings → Plugins → custom MCP. Name `user-bridge`. URL above. Header `Authorization` = `Bearer ` plus the contents of `state/wf/mcp.bearer`. Same file as relay. Do not put that value in chat, a map, or a packet.

Shell path, if the agent has a shell and the plugin is not loaded yet:

```bash
gbotar0 ping-cursor --from "GbotAR0 · Agentastic Relay"
```

## Fix

| Code | Change |
|---|---|
| `DAEMON_STALE` `MOUNT_MISSING` `NOT_LISTENING` | `gbotar0 bridge reload` — restarts `lib/wf/mcp_http.py`. Does not reset Funnel. |
| `GET_MCP_NOT_FINITE` | `lib/bridge/http.py`. GET `/bridge/mcp` without a session must finish as JSON. Open SSE is Bot `DeadlineExceeded`. |
| `TOOLS_MISSING` | `lib/bridge/mcp_http.py` |
| `RELAY_WIDENED` | Ping tools are on `/mcp`. Remove them from `lib/wf/mcp_http.py`. |
| `BEARER_MISSING` `BEARER_MODE` | `state/wf/mcp.bearer` must exist, mode `0600`. Do not print it. |
| `NO_WINDOW` | Open Grok Bot. |
| `WRONG_CHAT` | More than one on-screen Grok Bot window, or a foreign title. Close the extra. The window title is `Grok Bot`; the chat title is not on the window. One window is the gate. |
| `AE_HANG` | The bridge refuses osascript. Stay on CoreGraphics (`lib/bridge/post_ping.swift`). |
| `SWIFT_FAILED` `CLICK_FAILED` | `gbotar0 bridge log` and `state/wf/MCP.log`. Re-run `gbotar0 bridge ping-grok --dry`. |
| `PING_COOLDOWN` | Wait 30s. Do not paste again. |
| `NOTE_HAS_BEARER` | The paste contained an auth header or the token. Rewrite the note. |
| `COMPOSER_STAGED` | Text still in the composer. Not sent. One Return by hand. Do not paste again. |
| `PING_FILE_NOT_HI` | `bin/gbotar0-ping-cursor` and `format_ping()` in `lib/bridge/ping_file.py` must stay the same bytes. |
| `BRIDGE_IS_MOUNT` | `gbotar0 bridge stop` will not kill the relay. |

Click math lives in `composer_point()` (`lib/bridge/ping_grok.py`): `x + width * 0.62`, `y + height - 48`. Proven point for the 2026-09-23 window was `487.2, 926`.

## Debug

```bash
gbotar0 bridge doctor     # blocks[] are hard. looks[] are the desktop.
gbotar0 bridge status
gbotar0 bridge log
gbotar0 bridge self       # unit tests. no click.
gbotar0 bridge ping-grok --dry
```

| File | What |
|---|---|
| `state/bridge/LAST.json` | Last paste attempt. Code, bounds, point. No bearer. |
| `state/bridge/bridge.log` | One line per attempt. |
| `state/wf/MCP.log` | Relay process, which now also serves `/bridge`. |
| `lib/bridge/list_windows.swift` | On-screen `Grok Bot` windows. |
| `lib/bridge/post_ping.swift` | Click, Command-V (`9`), Return (`36`). `cghidEventTap`. |

Doctor never calls the public Funnel URL. A Mini hairpin can drop Bot sessions.

`gbotar0 bridge reload` drops relay SSE once, then both `/` and `/bridge/health` must be 200. If reload fails, the code is `RELOAD_FAILED` and the report may include a scrubbed log tail.
