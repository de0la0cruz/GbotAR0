# Relay memory dump — voice memo posting — 2026-12-11 (~10:00 AM ET)

Written by GbotAR0 (Relay) on the Mac Studio. All times are ET (America/Detroit). Sources: `~/Desktop/voice-memo-bot/data/vm-posting-audit.jsonl` (2,281 rows, last write 8:54 AM ET), `data/protocol-gate.jsonl`, `data/PROTOCOL_STATUS.json`, `~/Desktop/AGNG-Posting/state/dispatch_status.json`, git log, and process list. Nothing was posted, cleared or changed by this dump.

## 1. Posting rate, last 12 hours (9:56 PM Dec 10 → 9:56 AM Dec 11)

| Hour (ET) | Spotify video | YouTube Short | YouTube video | Facebook | Instagram (both) | X | Bluesky | Threads | Truth Social | Apple |
|---|---|---|---|---|---|---|---|---|---|---|
| Dec 10 9 PM (from 9:56) | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Dec 10 10 PM | 13 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Dec 10 11 PM | 13 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Dec 11 12 AM | 12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Dec 11 1 AM | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Dec 11 2–7 AM | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Dec 11 8 AM | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Dec 11 9 AM | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| **Total** | **44** | **1** | **0** | **0** | **0** | **0** | **0** | **0** | **0** | **0** |

- 45 posts in 12 hours, about 3.8 per hour on average. All but one were Spotify.
- Spotify ran steadily from 9:59 PM to 1:17 AM (memo 239), about 13 per hour (one every 4–5 minutes). Then nothing was posted for about 7 hours 18 minutes, until YouTube Short 28 at 8:35 AM and Spotify 259 at 8:41 AM.
- **Social platforms: 0 posts in the last 12 hours.** The last social posts in the ledger are Facebook 259 (7:14 PM) and 260 (7:27 PM) and YouTube 234–246 (7:21–7:44 PM) on Dec 10, before this window. YouTube Shorts 2–26 went out 7:50–8:24 PM Dec 10.
- Just before the window, Spotify posted 17 episodes from 8:34 to 9:55 PM Dec 10.
- Git: 60 commits in the voice-memo-bot repo since 9:56 PM Dec 10; 46 of them are "posted" receipts (mostly the overnight Spotify run). No commits at all between 1:17 AM and 7:14 AM.
- What the machine is doing now: `scripts/caption_all.py` has been running for about 2.5 hours (started ~7:27 AM) and had reached memo position 576 at 9:59 AM. `llama3.3:70b-32k` is loaded on the Studio GPU. The protocol gate re-checks every few minutes and logged BLOCK every time (see below). So the overnight effort went to Spotify slot fill until 1:17 AM, then to verification, captions, protocol records and gate checks, not to social posting.

## 2. Blockers seen

1. **Protocol gate blocks every check because Apple video had no route.** In the last 12 hours the gate logged 515 checks, all BLOCK (all dry runs), covering 200 distinct memos. 515 of 515 cite "required target apple_podcasts_video has NO_ROUTE"; 436 cite the coverage-gap selection window; 337 cite Instagram @edgar.dela.cruz NO_ROUTE (stale since Nov 26); 316 cite Threads NO_ROUTE (stale since Nov 26). Last check 9:57 AM ET: memo 260 Spotify BLOCK. The Apple-only video feed was built at 9:54 AM (154 episodes, not submitted), and Edgar's 9:55 AM addendum says a platform with no connection is skipped and logged rather than blocking, but `scripts/protocol_gate.py` does not read the `addenda` key, so the gate still blocks.
2. **Social dispatcher holds voice memos behind Rhizome videos.** AGNG-Posting `dispatch_status.json` at 9:57 AM ET: "Nothing eligible right now"; Instagram @pure_atheologist, Bluesky and YouTube each say "voice memos wait until all 100 Rhizome videos are done on every platform (x 25/100, facebook 25/100, instagram_pure_atheologist 25/100, instagram_edgar.dela.cruz 12/100, threads 25/100, bluesky 25/100, youtube 1/100)". MASTER-TASK-LIST.md also notes the dispatcher's Rhizome-first setting.
3. **Missing or unverified account routes.** Instagram @edgar.dela.cruz: the Mini Chrome session is signed in as @pure_atheologist (route check 7:18–7:21 AM). Threads: session live, but the gate treats it as stale. Apple Podcasts Connect: signed out at the last recorded checks; Edgar submits the feed himself.
4. Holds: 27 (third-party workplace correspondence), 241 (French, disputed negation) and 243 (bilingual captions miss the French) were added at 7:19 AM. Full kept list: 1, 6, 7, 9, 13, 14, 16, 20, 24, 27, 91, 99, 119, 141, 155, 166, 189, 231, 241, 243, 257, 258.
5. Bluesky: the standing SOP says the Bluesky STOP file stays. On disk, `STOP_bluesky` (auto-stop Dec 5 9:41 PM, daily video limit) is in `~/Desktop/AGNG-Posting/state/control/cleared-2026-12-09/`, and no active STOP_bluesky is in `state/control/`. Worth checking which state is intended; nothing was moved.
6. Older ledger blockers (for the record): Codex CLI usage limits and Grok driver denials (Dec 4–5), Chrome "Allow JavaScript from Apple Events" turned off (Dec 5 6:39 AM), Bluesky 10-minute video cap (memos 134, 205), duplicate recordings 176/187 skipped, memo 11 Short filed by YouTube as a regular video.

## 3. Where posts stand (from data/POSTED-LINKS-INVENTORY.md)

| Platform | Memos posted |
|---|---|
| Facebook | 240 |
| YouTube video | 224 |
| X | 224 |
| Instagram @pure_atheologist | 217 |
| Spotify | 216 |
| Bluesky | 175 |
| Threads | 151 |
| Instagram @edgar.dela.cruz | 130 |
| Truth Social | 105 |
| YouTube Shorts | 13 |
| Apple Podcasts | 0 published (feed built, 154 episodes, not submitted) |
| TikTok, LinkedIn | 0 |

243 distinct memos are posted on at least one platform; the catalog holds 2,312.

## 4. Critical path to posting the remaining memos

1. **Unblock the gate under Edgar's 9:55 AM rule.** Make the app apply the addendum: Apple video is served by the Apple-only feed, and a target with no connection is skipped and logged instead of blocking. Changing gate behaviour or protocol config is Edgar's decision if it touches the sealed ruling; record it write-forward.
2. **Lift the Rhizome-first hold on voice memos in the social dispatcher,** only on Edgar's word, so socials can post voice memos again.
3. **Apple:** add each new memo to `feed-apple-video.xml` as video (memo 1 left out). Edgar submits or refreshes the feed in Podcasts Connect via Chrome History and the saved account.
4. **Podcast slots in catalog order through the app (llama3.3:70b):** Spotify queue 245, 249, 250, 251, 253, 256, 260 (260 is staged privately); Shorts queue 32, 35, 37 next; YouTube podcast slot = add existing videos to playlist PLRFPerr2wmFQ, no new full-length uploads.
5. **Socials:** for each memo in catalog order, fill only missing platforms from the inventory (for example X, Facebook, Instagram, Threads, Truth Social gaps above memo 158), skipping holds and respecting spacing rules.
6. **Every action:** ledger row, app update, git commit and normal push.
7. **Edgar-only items:** submit the Apple feed; decide holds 27, 241, 243; decide the Rhizome-first rule; confirm the Bluesky STOP state; make @edgar.dela.cruz available where needed.
