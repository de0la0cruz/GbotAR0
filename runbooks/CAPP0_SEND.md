# Runbook — Capp0 send (playable)

Peer automation of Agentastic tty-inject:

| Agentastic | Capp0 (Codex Desktop) |
| --- | --- |
| `gbotar0 route send A0 --file IR --act` | `gbotar0 capp0 send --file PASTE --act` |
| `gbotar0-dev-send M-C0 "…"` | `gbotar0-capp0-send --file PASTE --act` · `gbotar0 capp0 fire --file PASTE` |
| INJECTED ≠ DONE | **COMPOSER_STAGED ≠ PASTE_LANDED ≠ VERIFIED_BUBBLE ≠ SIGNED** |

## Preconditions

1. Mini desktop (macOS). Accessibility for Terminal / `osascript` + `cliclick`.
2. Codex Desktop / ChatGPT.app running (`com.openai.codex`, process `ChatGPT`).
3. Pinned conversation **Capp0** already open and focused.
4. `cliclick` recommended (`brew install cliclick`).
5. Bubble verify: `swift` (Vision OCR) and/or `tesseract`; else shot exists + Owner visual until OCR lands.

## Play

```bash
gbotar0 capp0 send --file /path/to/PASTE.txt           # LOOK
gbotar0 capp0 send --file /path/to/PASTE.txt --act     # paste + fire + verify
gbotar0 capp0 fire --file /path/to/PASTE.txt           # alias → send --act (t2083u)
gbotar0-capp0-send --file /path/to/PASTE.txt --act
gbotar0 capp0 verify --needle "first line…"            # positive bubble check
gbotar0 capp0 verify --needle "…" --shot PATH/after_send.png
```

`--act` / `fire` exit codes:

| Exit | lifecycle | meaning |
| --- | --- | --- |
| `0` | `VERIFIED_BUBBLE` | needle evidenced in chat shot/AX/OCR · still ≠ SIGNED |
| `1` | `COMPOSER_STAGED` | text still in message bar (incomplete) |
| `1` | `FALSE_PASTE_LANDED` | composer cleared but bubble **not** evidenced |

Do **not** treat empty composer alone as success.

## Law — FALSE_PASTE_LANDED (Owner t2084u / RCA b6ff89ad…)

`capp0_verify_landed` historically only checked that the composer no longer held the needle. That is **insufficient**.

- **PASTE_LANDED** = intermediate (composer clear)
- **VERIFIED_BUBBLE** = shot / OCR / AX shows needle (or distinctive tokens) in the **chat thread** region
- Else → `lifecycle=FALSE_PASTE_LANDED`, `ok=false`, exit nonzero

After every `--act` that clears the composer, `send.sh` calls `scripts/capp0/verify.sh`. Receipts land under `state/capp0/VERIFY.*.v1.json` and `var/capp0-courier/`.

## RCA — Run1 vs Run2 (2026-09-12)

| | Run1 authority paste | Run2 v2 permit paste |
| --- | --- | --- |
| Path | manual pbcopy + multi cliclick | `gbotar0 capp0 send --act` v1.0 |
| Result | chat bubble + Thinking | **stalled in message bar** |
| Owner | t1950u confirmed land | t1954u: keystroke needed; Owner submitted |

**Defect:** v1.0 claimed `PASTE_ATTEMPTED` / `ok:true` after chevron clicks without verifying the composer cleared. Peer of claiming Agentastic inject done without `cli_confirmed`.

**Fix (v1.1):** focus composer → Cmd+V → **Cmd+Return / Return / Shift+Cmd+Return** + chevron retries → AX check that composer no longer holds the paste needle → only then `PASTE_LANDED` + exit 0.

**Fix (v1.2 / t2084u):** after `PASTE_LANDED`, require `gbotar0 capp0 verify` positive evidence → `VERIFIED_BUBBLE` or `FALSE_PASTE_LANDED`.

## Forbidden

- Claiming success while text remains in the message bar
- Claiming success on empty composer alone (`FALSE_PASTE_LANDED`)
- Owner private key use via this path
- Gate4 / n8 / SIGNED from paste alone

## Related

- SOP: `docs/operations/CAPPP0_BRIDGE.SOP.v1.md`
- Face law: `docs/operations/GBOTAR0_FIRST_THEN_SCRIPT.SOP.v1.md` (t2084u)
- Scripts: `scripts/capp0/{lib,send,verify,focus}.sh` · `scripts/capp0/ocr_shot.swift`
