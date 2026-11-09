# Runbook — Cursor ping Grok Bot (playable)

Cursor chat on this Mini → Grok Bot.app chat **GbotAR0 · Agentastic Relay** → one-line file back.

Proven 2026-09-23. Owner asked Cursor to ping that chat, name the return path, and have the chat say hi. The file came back `hi`. The agent row `lastEntry` named the same path.

This is not the FastMCP `relay` card (`cards/RELAY.md`). That socket is LOOK. This runbook is a desktop ping.

The two-way MCP socket is `runbooks/CURSOR_GROK_BOT_BRIDGE.md`. Play: `gbotar0 bridge doctor`. Tool `ping_cursor` is this file. Tool `ping_grok` is the paste below. `PASTE_POSTED` ≠ sent.

`COMPOSER_STAGED` ≠ sent. Empty composer ≠ sent. File without `lastEntry` ≠ sent. `lastEntry` without the file ≠ sent.  
Saying hi inside the Grok Bot chat ≠ pinging Cursor. The file is the ping.

## Play from Grok Bot

Any agent in Grok Bot.app, on this Mini, runs one command. No click. No Apple Event.

```bash
gbotar0 ping-cursor --from "GbotAR0 · Agentastic Relay"
```

Omit `--from` and the name is `grok-bot`. Same command for every agent in that app; the name is the only difference.

That writes `inbox-outbox/FROM_GROK_BOT.txt`:

```text
hi
from: GbotAR0 · Agentastic Relay
at: 2026-09-23T18:27:00Z
```

First line is exactly `hi`. Cursor reads that file. The command prints `PING_CURSOR` plus the path. Quote that line back in the Grok Bot chat so the human sees it. The chat line is not the ping.

Stop after one write. Do not write the file by hand if this command is available.

The 2026-09-23 proof used `inbox-outbox/FROM_AGENTASTIC_RELAY.txt` before this command existed. New pings go to `FROM_GROK_BOT.txt`.

## Reference

| What | Value |
|---|---|
| App | `/Applications/Grok Bot.app` |
| Process | `Grok Bot` |
| Chat name | `GbotAR0 · Agentastic Relay` (middle dot, not a hyphen) |
| Agent id | `3995d7b1-122f-4cc4-bf5c-62affc0f9dfa` |
| Remote store | `/home/box/sand-data/agents/3995d7b1-122f-4cc4-bf5c-62affc0f9dfa/store.db` |
| Local cache | `~/Library/Application Support/Grok Bot/sand-client-persistence/*.blob` |
| Play command | `gbotar0 ping-cursor [--from NAME]` · `bin/gbotar0-ping-cursor` |
| Return file | `/Users/edgardelacruz/Desktop/GbotAR0/inbox-outbox/FROM_GROK_BOT.txt` |
| Return line | first line exactly `hi` |
| Proof file (2026-09-23, before the command) | `inbox-outbox/FROM_AGENTASTIC_RELAY.txt` |

Cursor has no inbound socket from Grok Bot. The return path is that file. The agent writes it. Cursor reads it.

Do not print `sand-secrets.json`. Do not treat the local blob as the store of record until `lastEntry` changes after the send.

## Preconditions

1. Mini desktop. Grok Bot already running. The Agentastic Relay chat is the open conversation.
2. Resolve the window each time. Do not reuse a frozen origin.
3. Do **not** `osascript` `activate` Grok Bot or drive it through System Events. `AESendMessage` hangs, and System Events is one queue (a Muse Settings click blocks every other click).
4. Post the click with CoreGraphics (`CGEvent` / `CGWindowListCopyWindowInfo`). `swift` is enough. No extra brew tool.

## Play

1. **Bounds.** On-screen window whose owner is `Grok Bot`. Record `X Y Width Height`.
2. **Clipboard.** `pbcopy` the ping. It must say all of:
   - Edgar asked Cursor to do this.
   - Say hi back.
   - Write one line to the return file.
   - The line is exactly `hi`.
3. **Click.** Composer, not the sidebar. From the live bounds: `x + width * 0.62`, `y + height - 48`. Left-down, left-up, on `cghidEventTap`.
4. **Paste and send.** Key `V` with Command (virtual key `9`), then Return (virtual key `36`). One paste. One Return.
5. **Proof.** Both of these, after the send:
   - Return file text is `hi`.
   - Agent row `lastEntry.text` for id `3995d7b1-122f-4cc4-bf5c-62affc0f9dfa` names that file (or says it wrote `hi`).

Stop. Do not send a second ping if both proofs are already true.

## Bounds (swift)

```swift
import CoreGraphics
let info = CGWindowListCopyWindowInfo(.optionOnScreenOnly, kCGNullWindowID) as! [[String: Any]]
for w in info {
  let owner = w["kCGWindowOwnerName"] as? String ?? ""
  if owner == "Grok Bot" {
    print(owner, w["kCGWindowBounds"] ?? "")
  }
}
```

## Send (swift)

Replace `x` and `y` with the composer point from the live bounds. Clipboard must already hold the ping.

```swift
import CoreGraphics
import Foundation
let p = CGPoint(x: x, y: y)
for type in [CGEventType.leftMouseDown, CGEventType.leftMouseUp] {
  CGEvent(mouseEventSource: nil, mouseType: type, mouseCursorPosition: p, mouseButton: .left)!
    .post(tap: .cghidEventTap)
}
Thread.sleep(forTimeInterval: 0.2)
func key(_ code: CGKeyCode, _ flags: CGEventFlags) {
  let d = CGEvent(keyboardEventSource: nil, virtualKey: code, keyDown: true)!
  let u = CGEvent(keyboardEventSource: nil, virtualKey: code, keyDown: false)!
  d.flags = flags
  u.flags = flags
  d.post(tap: .cghidEventTap)
  u.post(tap: .cghidEventTap)
}
key(9, .maskCommand)
Thread.sleep(forTimeInterval: 0.25)
key(36, [])
```

## Confirm the row

The agent list blob is the cache object whose JSON has `"name":"GbotAR0 · Agentastic Relay"`. Read `lastEntry.text`. Do not grep the whole support folder into chat.

## Fail closed

| See | Call it | Do |
|---|---|---|
| Apple Event never returns | `AE_HANG` | Kill that `osascript`. Do not retry System Events. Use CoreGraphics. |
| Text still in the composer | `COMPOSER_STAGED` | Not sent. One Return, then re-proof. Do not paste again. |
| Composer empty, file absent, `lastEntry` unchanged | `NOT_SENT` | Stop. Look. Do not loop clicks. |
| File is `hi`, `lastEntry` still the previous sentence | `FILE_ONLY` | Wait once for the cache. Still missing → not proven. |
| `lastEntry` claims the write, file missing or not `hi` | `ENTRY_ONLY` | Not proven. |
| Wrong chat is front | `WRONG_CHAT` | Stop. Do not type. |


## Two-way open message (Owner t2348u–t2350u)

Messages are free both ways. Do **not** default to `hi`.

| Direction | Playable | File | MCP |
|---|---|---|---|
| Grok → Cursor | `gbotar0 ping-cursor --from NAME --message "…"` | `inbox-outbox/FROM_GROK_BOT.txt` | `ping_cursor(message=)` |
| Cursor → Grok (file) | `gbotar0 ping-from-cursor --from NAME --message "…"` | `inbox-outbox/FROM_CURSOR.txt` | `ping_from_cursor(message=)` |
| Cursor → Grok (paste) | MCP `ping_grok(note=…)` | (composer paste) | `ping_grok` |
| Read | `gbotar0 read-channel grok\|cursor` | either file | `read_cursor_ping` / `read_from_cursor` |

Chat lines are never the channel. File without a real `--message` body is refused.
