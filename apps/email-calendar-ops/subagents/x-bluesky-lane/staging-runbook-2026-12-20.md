# Staging runbook — Series 9 X & Bluesky — 2026-12-20

Child 3 `x-bluesky-lane` · parent GbotE1 · Email · written ~10:28 AM ET · **staging only, 0 posts, 0 drafts**.

## 1. Inventory snapshot (read-only, 2026-12-20 ~10:15–10:25 AM ET)

### Teatro Lluvia — X @pornotheologist 10/10 EXISTING · Bluesky 10/10 EXISTING
Receipt source: private repo `de0la0cruz/teatro-lluvia` (read-only `gh api`), `data/receipts.jsonl` (58 rows, sha256 `d0564304…7217551`) and `README.md` (state 2026-12-08 ~07:15 ET, sha256 `e0f5e27e…afb85a`).
Re-check today: all 10 X permalinks return HTTP 200 via public X oEmbed with author "• AntiGod_ : ⁻⁻NotGod •" and the expected title; X full-archive search `from:pornotheologist "Teatro Lluvia"` returns exactly these 10 posts (one copy each, 180 s video). Bluesky public feed `getAuthorFeed` (1,200 posts read back to 2026-11-24): exactly 10 "Teatro Lluvia" posts, 01–10, each once, all matching the receipts.

| Ch | Title | X permalink | X driver | Bluesky permalink |
|---|---|---|---|---|
| 01 | A Ticket for the Rain | https://x.com/pornotheologist/status/2129957705372864724 | air | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n43ldp3vbk23 |
| 02 | The Woman in Seat Nine | https://x.com/pornotheologist/status/2129961545354678335 | air | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n43nd5oxe22l |
| 03 | The Bank with the Wet Floor | https://x.com/pornotheologist/status/2129963863399338057 | air | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n43ngxdzi22l |
| 04 | Three Turns of the Key | https://x.com/pornotheologist/status/2129970985000472995 | air | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n43nkta24c27 |
| 05 | The Road Behind the Screen | https://x.com/pornotheologist/status/2129996938070143100 | air | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n43nshr6fs2q |
| 06 | The Bride with No Groom | https://x.com/pornotheologist/status/2129998542790107507 | air | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n43nwyayd22v |
| 07 | A Broadcast Made of Shoes | https://x.com/pornotheologist/status/2130002073370673243 | air | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n43o6p3m6k27 |
| 08 | The Last Boat Takes No Cash | https://x.com/pornotheologist/status/2130003648470294630 | air | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n43odnns7c27 |
| 09 | The Trial of the Puddle | https://x.com/pornotheologist/status/2130005301537468818 | air | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n43oqenxnc2i |
| 10 | A Roof That Knows Our Names | https://x.com/pornotheologist/status/2130273447532229072 | mini (Dec 8 7:09 AM ET) | https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n43ovv76zs2i |

- **X owes 0 Teatro legs. Bluesky owes 0 Teatro legs.** Nothing is staged for posting on either account.
- The "50/60" in the assignment matches the Dec 8 state: the 10 missing placements are **Instagram @edgar.dela.cruz 01–10**, blocked on Edgar's own sign-in on the Mac Mini (sibling Meta lane). It is not an X or Bluesky gap.
- Sibling Child 4 reports the Air file `~/teatro-lluvia-publication-pending.jsonl` (8 rows) holds 1 Facebook row and 7 Bluesky rows (ch 04–10) that are receipt copies, not a remainder list. This child did not open the Air file itself.

### Les Bonheurs (Listening Hall) — public read today
**X** (full-archive search `from:pornotheologist "Les Bonheurs"`, since Nov 20): 40 hits.
- Nov 28 "Les Bonheurs is live." announcement; Nov 29–30 Essay/Essai/Ensayo 1–17 videos; Nov 30 Essay twenty-five (text); Dec 1 about 11 numbered essay videos (e.g. 1791, 1370, 7299, 6822, 14948, 1893, 13740, 5808, 14808, 13919, 11874).
- Dec 19: four text-only posts (Essai 10886, Essai 14828, Ensaio 13260, Essay 833), each ~278–280 characters and ending mid-sentence, with no media — they look truncated; plus one video post (Ensayo 7419, 790 s).
- **Bluesky** (public feed, 1,200 posts back to Nov 24): 16 "Bonheurs" posts — Nov 28 announcement, Nov 29–Dec 1 essays (mostly text), and Dec 19 five posts (Essai 10886, Ensaio 13260, Essai 14828, Essay 833, Ensayo 7419), where the Dec 19 text posts continue as self-reply threads of ~280-character parts.
- Les Bonheurs is released by plan number "N of 15,000" (rhizomic), so "next episode" is not sequential. The per-platform owed list for X and Bluesky is **PENDING**: no current Listening Hall release ledger was found on the box.

### Not Loves
- X search `from:pornotheologist "Not Loves"` returned only today's Daily Briefing Episode Thirteen (a mention, not a Not Loves episode). Bluesky feed scan found no "Not Loves" / "Listening Hall" posts. **PENDING inventory** on the owning host.

## 2. Standing X and Bluesky rules gathered
- **X standalone-then-overflow** (skill `x-standalone-then-overflow-thread`): one standalone post is preferred; threads only as overflow. If a cap disables Post or truncates the paste, chop at the last clean paragraph/sentence, post that as root, thread only the remainder in as few replies as the cap allows; never rewrite or add filler. Paste via clipboard, never type long bodies. The X MCP is read-only for writing. Verify opening and closing lines; capture the live `https://x.com/pornotheologist/status/ID`.
- **X engine SOP** (`voice-memo-bot/docs/engine-sop/sop/1-X.md`): one single post = video + verbatim caption, no added hashtags; duplicate check = look at the profile first, log SKIPPED if present; verify by opening and playing the post; any rate limit / "try again later" / spam warning → RATE_LIMITED and the platform stops. Never sign in or switch accounts. Historically runs on Mac Mini Chrome.
- **X Teatro procedure** (teatro-lluvia README): attach video, caption `NN-short.txt`, Content disclosure → Made with AI; wait for "Ready"; the first Post click often does not register — wait ~45 s and reload the profile, click again only if absent. Pacing: never post in the Studio's reserved windows :03–:08 and :28–:33.
- **Bluesky engine SOP** (`voice-memo-bot/docs/engine-sop/sop/5-Bluesky.md`): threading minimal, ≤300 characters per part, numbered (i/n), video on part 1, verbatim; video < 100 MB; if `canUpload` is false or `remainingDailyVideos` is 0 → RATE_LIMITED, STOP; duplicate guard checks recent public feed posts for the same opening text; pacing 100 posts then an 8-hour break. Observed Dec 19 Les Bonheurs threads use ~280-character parts.
- **Bluesky Teatro procedure**: video into composer, caption `NN-short.txt`, confirm with `app.bsky.feed.getAuthorFeed` (lags a few seconds).
- **Teatro POSTING.md rules:** full 03:00 film with original sound, no cut-downs; no payment, no promotion, no duplicates; AI label on where offered; check the account for an earlier upload before each post; receipt = platform permalink, append-only.
- **Les Bonheurs:** strict language rotation; captions are the full verbatim transcript; verbatim transcript threaded in the fewest posts possible on X and Bluesky (Master task list Item 49 addendum #2 caption rule). Keep Edgar's idiolect as written (SOP §14).
- **Captions generally (SOP §10.3):** no @mentions, no public numbering beyond the series' own title convention, no operational/system text as content.
- **Duplicate check before every leg** (SOP §13.4). A timeout is not a failure receipt. "Posted" is a receipt state, not a memory. Proof = a link Edgar can open (§13.5).
- **Rate limit / block (SOP §10.3):** stop that platform, archive its remaining queue with exact error, no retry; after lift, 10/day for 6 days.
- **Privacy (G8):** never Lionel, Samantha, Christine Stevens, Judge Tricia Dare or Joy Dominick in posts or visuals; no court/co-parenting/health/PII.

## 3. Pre-flight duplicate check (before any future leg)
1. Confirm Edgar's direct approval for this exact leg (§6). No approval → stop after staging.
2. Bluesky: confirm no Bluesky STOP is in force (§5). If in force → BLOCKED, stop.
3. Read this child's `receipts-cosmos.jsonl`, the owning ledger (teatro-lluvia `data/receipts.jsonl`; Listening Hall release log), and sibling lane ledgers.
4. X: full-archive search `from:pornotheologist "<series title or episode number>"` plus a profile read back past the series' first release date. X oEmbed on any candidate permalink.
5. Bluesky: public `getAuthorFeed` for `edgarinthemoment.bsky.social` back past the series' first release date (the SOP's "last 100" is not enough when other lanes post heavily — today 37 Bluesky posts), matching title and opening text; open thread replies for duplicates hidden in threads.
6. Compare asset hashes (`media_sha256`) where the ledger records them.
7. Unknown outcome or timeout → reconcile by read-back; never re-post blind.
8. Record method + result in the receipt block (`duplicate_check`).
9. Privacy screen on frames and caption.

## 4. Screen-recording and step-log capture paths
No posting run has happened, so both folders are empty.
- Screen recordings: `/workspace/GbotAR0/apps/email-calendar-ops/subagents/x-bluesky-lane/recordings/<YYYY-MM-DD-HHMM>-<series>-<item>-<x|bluesky>.mp4`
- Step logs: `/workspace/GbotAR0/apps/email-calendar-ops/subagents/x-bluesky-lane/step-logs/<YYYY-MM-DD-HHMM>-<series>-<item>-<x|bluesky>-steps.md`
- Each receipt block carries `screen_recording_path` and `step_log_path`; a leg without a recording is recorded as `missing`, never back-filled.
- Recording host = the host whose session drives the leg. Studio Chrome excluded while GbotV1 holds `studio-chrome.lock`. X ran historically on Mini/Air Chrome; Bluesky via Studio API adapter or Mini browser.

## 5. Stops, blockers and pending rulings (X / Bluesky)
| # | Item | State |
|---|---|---|
| B1 | **Bluesky STOP on file**: `state/control/STOP_bluesky` created Dec 5, 9:41 PM ET after the daily video limit; Edgar Dec 5 9:48 PM ET "keep posting … except Bluesky". Dec 11 activity records list "Clear the Bluesky STOP file, or keep it?" as an open Edgar decision; GbotV1 daily log Dec 17 and Master Team 2 (Dec 20) list the Bluesky STOP as still in effect. No record of it being cleared was found. | BLOCKED until Edgar rules |
| B2 | Bluesky daily video limit (`daily_vid_limit_exceeded`, Nov 24 and Nov 27 records). Public feed shows Bluesky video posts on Dec 15–20 (36 video posts today), so the quota appears to have recovered, but the STOP (B1) is separate. | REPORTED recovered; recheck `getUploadLimits` once before any leg |
| B3 | `STOP_x` existed (cleared by Edgar's approval Dec 5, 6:30 AM ET per the 500p summary). No current X stop found. | EXISTING (cleared, dated) |
| B4 | X signed out in the Mini's Chrome (teatro README, Dec 7 ~2:30 PM ET). Current sign-in state not checked (no browser opened). | PENDING verification |
| B5 | Live public posting approval for Series 9 from Edgar directly | PENDING EDGAR |
| B6 | Les Bonheurs / Not Loves owed list for X and Bluesky | PENDING inventory |
| B7 | Dec 19 X Les Bonheurs text posts appear truncated at ~280 characters | REPORTED observation for the owning lane; not changed |
| B8 | Studio Chrome off-limits (GbotV1 lock) | Standing for this child |

## 6. Approval gate
- Nothing in this folder authorizes a post. Every leg needs Edgar's direct "post" in his own words, naming the series and platform or clearly covering it. A relayed order is not approval.
- Bluesky additionally needs Edgar's ruling on the Bluesky STOP (B1).
- After approval: pre-flight (§3) → start screen recording + step log (§4) → post through the owning app/driver → read back the public permalink → append one receipt block to `receipts-cosmos.jsonl` → report one rundown per item across all platforms, never single-platform pings.
- Receipt states: STAGED, POSTED (only with read-back permalink), DUPLICATE_SKIP, BLOCKED.
