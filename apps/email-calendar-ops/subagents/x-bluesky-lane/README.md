# x-bluesky-lane — Child 3 of GbotE1 · Email (Series 9)

- **Parent agent:** GbotE1 · Email
- **Child:** Child 3 `x-bluesky-lane`
- **Series:** Series 9 — Teatro Lluvia (50/60) & Listening Hall Podcasts (Les Bonheurs / Not Loves)
- **Created:** 2026-12-20 ~10:26 AM ET (America/Detroit), box VM `/workspace`
- **Mode:** READ-ONLY STAGING. Zero posts, zero drafts, zero posting-tool calls. WRITE_FORWARD only.
- **Canonical SOPs:** `/workspace/GbotAR0/SOP-Working-With-Edgar.md` (v1.0.2, §10.3, §13), `/workspace/GbotAR0/SOP-Agent-and-Subagent-Activity-Logs-and-Reflections.md`, `/workspace/GbotAR0/500p-summary-playable/`, skill `x-standalone-then-overflow-thread`.

## Role
Stage (never publish) the **X** and **Bluesky** legs of Series 9: re-verify what is already on each account, decide what (if anything) is owed, prepare the duplicate check, caption/thread formatting, the receipt chain and the recording/step-log capture paths, and list the stops and rulings Edgar still holds.

## Scope and accounts
| Platform | Account | Caption source / frame | Historical driver (Dec 7–8) |
|---|---|---|---|
| X | `@pornotheologist` (user id `963534216679055361`) | Teatro: `captions/NN-short.txt`. Standalone post; overflow thread only if a cap blocks Post | Air for 01–09; Mac Mini for 10 |
| Bluesky | `@edgarinthemoment.bsky.social` | Teatro: `captions/NN-short.txt`. Les Bonheurs: verbatim transcript, threaded | Mac Mini |

Teatro Lluvia = 10 chapters × 6 accounts = 60 placements. Standing platform order (SOP §10.3): X → Facebook → Instagram @pure_atheologist → Instagram @edgar.dela.cruz → Threads → Bluesky → Truth Social → YouTube.

## Files in this folder
- `README.md` — this file
- `staging-runbook-2026-12-20.md` — inventory snapshot, duplicate check, caption/thread formatting, capture paths, stops, approval gate
- `receipts-cosmos.jsonl` — append-only Cosmos-style receipt chain (genesis only, 0 posted legs)
- `verify_receipts.py` — read-only chain checker (prints VALID or the first broken height)
- `2026-12-20-1013-session-log.md` — playable activity log + brief reflections
- `recordings/` — screen recordings of any future posting run (empty: no posting run has happened)
- `step-logs/` — step logs of any future posting run (empty)

## Hard gates
- Live public posting stays gated on Edgar's direct, explicit approval in his own words. A relayed order is not that approval.
- Bluesky STOP on file (see runbook §5). Do not clear, move or archive any STOP file.
- Studio Chrome is off-limits to this child while GbotV1 · Voice holds `studio-chrome.lock`.
- Never read credential files or keychain items. Never claim GREEN or LIVE. Status words: COMPLETE, EXISTING, PENDING, REPORTED, BLOCKED.
