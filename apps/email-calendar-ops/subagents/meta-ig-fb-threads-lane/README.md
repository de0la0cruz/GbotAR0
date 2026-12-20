# meta-ig-fb-threads-lane — Child 2 of GbotE1 · Email (Series 9)

- **Parent agent:** GbotE1 · Email
- **Child:** Child 2 `meta-ig-fb-threads-lane`
- **Series:** Series 9 — Teatro Lluvia (50/60) & Listening Hall Podcasts (Les Bonheurs / Not Loves)
- **Created:** 2026-12-20 ~10:25 AM ET (America/Detroit), box VM `/workspace`
- **Mode:** READ-ONLY STAGING. Zero live public posting. WRITE_FORWARD only (new files only; nothing deleted or overwritten).
- **Canonical SOPs:** `/workspace/GbotAR0/SOP-Agent-and-Subagent-Activity-Logs-and-Reflections.md`, `/workspace/GbotAR0/SOP-Working-With-Edgar.md` (v1.0.2, §10.3, §13), `/workspace/GbotAR0/500p-summary-playable/`

## Role
Stage (never publish) the Meta legs of Series 9: inventory what is already on each Meta account, record standing stops and rate limits, set out the differentiated frame and caption rules per account, prepare the per-account duplicate-check, the receipt chain, and the screen-recording and step-log paths, and list the decisions Edgar still owes.

## Scope and accounts
| Leg | Account | Frame (SOP §13.3) | State found 2026-12-20 (details in the runbook) |
|---|---|---|---|
| (1) Facebook | AntiGod NotGod page | Essay frame | Teatro 10/10 EXISTING (receipts, re-checked today) |
| (2) Instagram 1 | `@pure_atheologist` | Archive frame | Teatro 10/10 EXISTING from Nov 27; Dec 7 01–09 are second copies (Edgar: "Keep both for now") |
| (3) Instagram 2 | `@edgar.dela.cruz` | Visitor frame | Teatro 0/10 — BLOCKED (LOGIN): Edgar's own sign-in; protocol override `instagram_2` = NO_ROUTE |
| (5) Threads | via Facebook/Meta cross-post; `@pure_atheologist` / `@edgar.dela.cruz` identities | Aphorism frame | STOPPED since Dec 11 11:35 AM ET (protocol override `threads`); Teatro has no Threads leg in its 6-account set |

## Host coordination
- This child opened no browser on any host. Studio Chrome is off-limits while `studio-chrome.lock` is held (the brief names GbotV1 · Voice as holder; GbotV1's FB/Threads/IG1 child logged at 10:21 AM ET that two Codex `lease.py` processes held it since 9:40/9:47 AM ET, with Chrome showing a Codex debugging banner). Either way: do not drive Studio Chrome.
- Historical drivers: Teatro Facebook and IG `@pure_atheologist` were driven from the Air, then the Mac Mini after the Dec 7 ~2:30 PM ET handover; IG `@edgar.dela.cruz` is the Mini's account. The Mini was offline to local-exec today (per GbotV1 child 3).
- Any future Meta leg needs one named driver per account and the shared Chrome lock on that host.

## Files in this folder
- `README.md` — this file
- `staging-runbook-2026-12-20.md` — inventory, standing stops, pre-flight duplicate-check lists, frame/caption rules, capture paths, browser coordination, pending rulings, approval gate
- `receipts-cosmos.jsonl` — append-only Cosmos-style receipt chain (genesis only, 0 posted legs)
- `verify_receipts.py` — read-only chain verifier
- `2026-12-20-1013-session-log.md` — playable activity log + brief reflections
- `recordings/` — screen recordings of future posting runs (empty: no posting run happened)
- `step-logs/` — step logs of future posting runs (empty)

## Hard gates
- Live public posting stays on HOLD until Edgar's direct, explicit "post" in his own words. A relayed order is not that approval.
- Standing account STOPs (Threads, IG2 NO_ROUTE, Mini Facebook STOP) are not bypassed by a posting go.
- Never claim GREEN or LIVE. Status words: COMPLETE, EXISTING, PENDING, REPORTED, BLOCKED, HOLD.
