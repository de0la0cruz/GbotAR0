# Staging runbook — Series 9 YouTube & podcasts — 2026-12-20

Child 4 `youtube-podcast-lane` · parent GbotE1 · Email · written ~10:20 AM ET · **staging only, 0 uploads**.

## 1. Inventory snapshot (read-only, 2026-12-20 ~10:15–10:19 AM ET)

### Teatro Lluvia on YouTube @Daidalos_Zeus — 10/10 EXISTING (receipted Dec 7, re-checked today)
Source of receipts: private repo `de0la0cruz/teatro-lluvia`, `data/receipts.jsonl` (58 rows, last commit `e44ecf2`, 2026-12-08 7:24 AM ET). Public oEmbed check today 10:18 AM ET: all 10 return HTTP 200 with the expected title and channel owner.

| Ch | Title | YouTube permalink | Receipt (ET) |
|---|---|---|---|
| 01 | A Ticket for the Rain | https://youtu.be/Jmi6uGZnB54 | 2026-12-07 9:55 AM |
| 02 | The Woman in Seat Nine | https://youtu.be/cRDHE0GTdRE | 2026-12-07 10:29 AM |
| 03 | The Bank with the Wet Floor | https://youtu.be/DR442OfhgpQ | 2026-12-07 10:35 AM |
| 04 | Three Turns of the Key | https://youtu.be/UpmRGITTlsc | 2026-12-07 10:41 AM |
| 05 | The Road Behind the Screen | https://youtu.be/oeHPZOG0saM | 2026-12-07 10:46 AM |
| 06 | The Bride with No Groom | https://youtu.be/cARmse8j6kA | 2026-12-07 10:52 AM |
| 07 | A Broadcast Made of Shoes | https://youtu.be/iFD5-C7QwWE | 2026-12-07 10:59 AM |
| 08 | The Last Boat Takes No Cash | https://youtu.be/iMdGqPYh_C8 | 2026-12-07 11:03 AM |
| 09 | The Trial of the Puddle | https://youtu.be/gu05u2Tj9qM | 2026-12-07 11:03 AM |
| 10 | A Roof That Knows Our Names | https://youtu.be/Asy0WSY4Ia4 | 2026-12-07 11:05 AM |

- Receipt note on ch 01: "public, AI disclosure Yes, not for kids, checks clean; 3:01 so regular video not Short".
- Teatro rule (`POSTING.md`): full 03:00 film with original sound, **no cut-downs**, AI label on, no duplicates.
- **YouTube owes 0 Teatro legs.** Nothing is staged for upload here.
- The "50/60" in the assignment matches the Dec 8 state of the teatro-lluvia README: Bluesky 10, YouTube 10, X 10, Facebook 10, Instagram @pure_atheologist 10 (Nov 27 originals; Dec 7 01–09 are second copies, kept per Edgar "Keep both for now"), and **Instagram @edgar.dela.cruz 0/10**, blocked on Edgar's own sign-in on the Mac Mini. That owed leg is an Instagram leg, not a YouTube one.
- Air `~/teatro-lluvia-publication-pending.jsonl` (4,309 B, sha256 `b8e82580…a8a8`, mtime Dec 7 11:15 AM ET, 8 rows): 1 Air-verified Facebook ch 04 row + 7 mini-reported Bluesky rows (ch 04–10). It holds no YouTube rows. Despite the name, it is a partial receipt copy, not a remainder list.

### Les Bonheurs (Listening Hall)
- RSS `les-bonheurs-feed/feed.xml`: 15 items, all `audio/mpeg`, newest "Ensayo 15" dated 2026-11-30. The Listening Hall log (Dec 1) records a GUID-preserving 58-item rebuild staged but "not landed".
- Master task list, Dec 1 ~5:20 PM ET scoreboard (stale): 60 released; Spotify 47 verified; Apple 15; YouTube 1 live / 41 owed.
- Dec 15 dump via Brief §5 (stale): 63 of a planned 15,000 released.
- Strict language rotation; captions are the full verbatim transcript.
- Current per-platform state is **PENDING re-verification**; no fresh ledger was found on the box.

### Not Loves
- Brief §5 (Dec 15 dump): "podcast Ep 1 published Dec 3 … social legs owed for early episodes".
- No Not Loves feed, ledger, or YouTube record found under `/workspace/`. State **PENDING inventory** on the owning host.

## 2. Shorts vs Long decision rules (proposed; Edgar has not ruled for Series 9)
1. **Teatro Lluvia:** always the full 3:00 film as a regular (long-form) video. Receipts record 3:01, "regular video not Short". No Shorts cut-downs (no cut-downs rule). YouTube is already 10/10, so no action.
2. **Podcast episodes (Les Bonheurs, Not Loves):** the podcast leg is a **long-form podcast video** on the show's YouTube podcast playlist (Brief §6.2 / §10.2 video-podcast frame; SOP §10.3 "YouTube = both Podcasts and Reels").
3. **Short:** only as a separate additional leg when (a) the item is vertical 9:16, (b) it is ≤ 3:00, and (c) the governing lane SOP asks for a Short. `podcast-posting-system/SOP-podcast-posting.md` (Dec 10, voice-memo podcasts) requires **two separate YouTube posts: a Short and a podcast video**, never one standing in for the other. Whether that pair applies to Les Bonheurs / Not Loves is **PENDING Edgar**.
4. **Conflict to flag:** `voice-memo-bot/CONTEXT-FORK.md` says YouTube voice memos are "Regular videos, never Shorts", while the Dec 10 podcast SOP and today's channel feed (Shorts excerpts published 10:03–10:07 AM ET) show Shorts in use. Do not pick a side for Series 9 without Edgar.
5. Older voice-memo rule "regular videos, never Shorts" does not by itself govern Teatro or the podcasts.

## 3. Pre-flight duplicate check (before any future leg)
1. Confirm Edgar's direct approval for this exact leg (see §6). No approval → stop after staging.
2. Read this child's `receipts-cosmos.jsonl` and the owning ledger (teatro-lluvia `data/receipts.jsonl`, Listening Hall / podcast-posting-system ledgers).
3. YouTube: channel search on @Daidalos_Zeus for the exact title, all time (teatro `check.sh` pattern); also read the public channel feed `https://www.youtube.com/feeds/videos.xml?channel_id=UCu8m4hZOpTtpmazTa3WffRg`.
4. Podcasts: read back the show page on Apple, Spotify and the RSS item list; same show name and episode order across twins.
5. A timeout or unknown outcome is reconciled by read-back, never retried blind.
6. Record the duplicate-check result in the leg's receipt block (`duplicate_check`).
7. Privacy screen: no excluded people or private details in frames, captions or descriptions.

## 4. Screen-recording and step-log capture paths
No posting run has happened, so both folders are empty.
- Screen recordings: `/workspace/GbotAR0/apps/email-calendar-ops/subagents/youtube-podcast-lane/recordings/<YYYY-MM-DD-HHMM>-<series>-<item>-<destination>.mp4`
- Step logs: `/workspace/GbotAR0/apps/email-calendar-ops/subagents/youtube-podcast-lane/step-logs/<YYYY-MM-DD-HHMM>-<series>-<item>-<destination>-steps.md`
- Each receipt block carries `screen_recording_path` and `step_log_path`. A leg without a recording path is recorded as `recording: missing`, never back-filled.
- Recording host: the host whose browser drives the leg. Studio Chrome is excluded for this child while GbotV1 holds `studio-chrome.lock`; teatro YouTube was historically driven from the Mac Mini.

## 5. Pending Edgar rulings and blockers (YouTube / podcasts)
| # | Item | State |
|---|---|---|
| P1 | Apple Podcasts: Brief §6.2 Dec 15 "RSS video into Apple Podcasts and Spotify" vs Dec 4 / SOP §10.3 "direct upload only, no RSS" (SOP §13.9) | PENDING EDGAR. Hold any Apple RSS change. |
| P2 | Shorts vs long-form for Les Bonheurs / Not Loves: podcast video only, or the Dec 10 Short + podcast-video pair | PENDING EDGAR |
| P3 | Spotify for Creators signed out in Studio Chrome (GbotV1 report, Dec 20); needs Edgar's own sign-in (passkey) | BLOCKED (LOGIN) |
| P4 | Instagram @edgar.dela.cruz 0/10 for Teatro Lluvia, needs Edgar's sign-in on the Mac Mini (Mac Mini offline to this box today) | BLOCKED (LOGIN) — sibling Instagram lane |
| P5 | Apple Podcasts Connect 2FA = full stop; never ask Edgar for a code (Listening Hall SOP) | Standing rule |
| P6 | Live public posting approval for Series 9 from Edgar directly | PENDING EDGAR |
| P7 | Les Bonheurs live Apple mirror shows 15 items while later records say 60–63 released; feed rebuild not landed | PENDING verification |
| P8 | GitHub push on the re-registered Studio fails (`gh` login expired, per Master Team 2); commits stay local | BLOCKED — Edgar's sign-in; not needed for this staging |

## 6. Approval gate
- Nothing in this folder authorizes an upload. Every leg needs Edgar's direct "post" in his own words, naming the series and destination or clearly covering it.
- After approval: pre-flight (§3) → record screen + step log (§4) → upload via the owning app → read back the public permalink → append one receipt block to `receipts-cosmos.jsonl` → report one rundown per item across all destinations, never single-platform pings.
