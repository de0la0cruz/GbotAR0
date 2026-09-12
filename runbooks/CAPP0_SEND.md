# Runbook — Capp0 send (playable)

Peer automation of Agentastic tty-inject:

| Agentastic | Capp0 (Codex Desktop) |
| --- | --- |
| `gbotar0 route send A0 --file IR --act` | `gbotar0 capp0 send --file PASTE --act` |
| `gbotar0-dev-send M-C0 "…"` | `gbotar0-capp0-send --file PASTE --act` |
| INJECTED ≠ DONE | **COMPOSER_STAGED ≠ PASTE_LANDED ≠ SIGNED** |

## Preconditions

1. Mini desktop (macOS). Accessibility for Terminal / `osascript` + `cliclick`.
2. Codex Desktop / ChatGPT.app running (`com.openai.codex`, process `ChatGPT`).
3. Pinned conversation **Capp0** already open and focused.
4. `cliclick` recommended (`brew install cliclick`).

## Play

```bash
gbotar0 capp0 send --file /path/to/PASTE.txt           # LOOK
gbotar0 capp0 send --file /path/to/PASTE.txt --act     # paste + fire until bubble
gbotar0-capp0-send --file /path/to/PASTE.txt --act
```

`--act` exit codes: `0` = `PASTE_LANDED`, `1` = `COMPOSER_STAGED` (incomplete — do not treat as sent).

## RCA — Run1 vs Run2 (2026-09-12)

| | Run1 authority paste | Run2 v2 permit paste |
| --- | --- | --- |
| Path | manual pbcopy + multi cliclick | `gbotar0 capp0 send --act` v1.0 |
| Result | chat bubble + Thinking | **stalled in message bar** |
| Owner | t1950u confirmed land | t1954u: keystroke needed; Owner submitted |

**Defect:** v1.0 claimed `PASTE_ATTEMPTED` / `ok:true` after chevron clicks without verifying the composer cleared. Peer of claiming Agentastic inject done without `cli_confirmed`.

**Fix (v1.1):** focus composer → Cmd+V → **Cmd+Return / Return / Shift+Cmd+Return** + chevron retries → AX check that composer no longer holds the paste needle → only then `PASTE_LANDED` + exit 0.

## Forbidden

- Claiming success while text remains in the message bar
- Owner private key use via this path
- Gate4 / n8 / SIGNED from paste alone

## Related

- SOP: `docs/operations/CAPPP0_BRIDGE.SOP.v1.md`
- Scripts: `scripts/capp0/{lib,send,focus}.sh`
