# GbotV1 · Voice handoff — 2026-12-11 ~10:00 AM ET

## Last 8–12 hours
- Spotify "Edgar's Life": 28 more video episodes overnight (through memo 239 at 1:17 AM ET); 62 added since Dec 10. Links in voice-memo-bot data/podcast-upload-status.json.
- Uploaders moved into the voice-memo-bot app: scripts/podcast_slots/run.py (gate-checked, Chrome flock), commit 1052bcc; gap tools f23dc7a; route checks a068e39.
- Apple-only video feed built and live: https://de0la0cruz.github.io/edgars-life-feed/feed-apple-video.xml (edgars-life-feed commit 63d385f, 154 episodes, memo 1 left out, valid). Not submitted to Apple.
- Gate addendum quoting Edgar's 9:55 "proceed" pushed to docs/protocol/posting_protocol.json (d55c85f); it's inert because protocol_gate.py doesn't read addenda.
- Local, unpushed: voice-memo-bot 51c019c (docs/podcast/APPLE-VIDEO-FEED-20261211.md).
- iPhone-EXIF photo export: 250 OK / 4 failed in ~/tmp/vm-posts/photo-pool/exifcam5/ (not screened). gemma4:12b screened 18 earlier candidates: clean; photo 8 shows readable names.
- Note: Dec 10 evening FB 259/260 and YT 234–239, 241, 243, 246 plus the 62 Spotify episodes and 12 Shorts went out before the app gate was enforced.

## Now
- All GbotV1 posting and uploads HELD. EDGAR-DECISIONS.md (5762cde, 7:48 AM) records "Stop gbot (Recommended)"; the 9:55 "proceed" didn't clearly lift it.
- Gate check: Spotify 245, 249, 250, 251, 253, 256, 260 BLOCK (no working route for Apple, Mini IG @edgar.dela.cruz, Threads). Memos 2–26 blocked only by Apple.

## Blocked / looping
- Stop-gbot vs proceed conflict (no posting until resolved).
- Apple: needs Edgar's own Podcasts Connect sign-in; Apple now wants video AND audio (9:58 relay), audio feed not yet built.
- Mini Instagram signed in as @pure_atheologist, not @edgar.dela.cruz.
- Bluesky STOP file kept. Studio disk ~15 GiB free (floor 10 GB).

## Only Edgar can decide
1. Does 9:55 "proceed" lift the 7:48 "Stop gbot" for GbotV1, or should the posting lane run the queue?
2. FB 255 and YT/IG 228: take down, yes or no (7:29 "Take both down" vs "Leave them up")?
3. Sign in to Podcasts Connect and submit the Apple feed(s).
4. Make IG @edgar.dela.cruz available on the Mini.
5. Memo 11 Short (posted as a 3:01 regular video), memo 189 visual, hold releases.

## Update — 3:20 PM ET (appended, write-forward)
- 10:00 AM: Apple-only AUDIO feed live, edgars-life-feed 7359827: https://de0la0cruz.github.io/edgars-life-feed/feed-apple-audio.xml (154 episodes, memo 1 left out).
- 10:02 AM: posting queue staged in the app: voice-memo-bot 66b1793 (data/staged-queue-gbot-20261211-v2.json, STAGED_NOT_POSTING).
- 10:16 AM: both Apple feeds verified live: parse OK, 154 episodes each, memo 1 out, memos 6, 7, 9, 13, 14, 20, 24, 27 kept in per Edgar's ruling, 10/10 sampled enclosures HTTP 200.
- 3:17 PM: Edgar said "RESUME POSTING"; the 7:48 stop is lifted. Gap-only posting (socials + Spotify 245, 249, 250, 251, 253, 256, 260) resumes through the app, commit + push per action, holds kept, pages opened from Chrome History only.
- 3:18 PM: Studio dropped offline, then came back under a new machine registration (same host, same repos).
- Attribution (read from GitHub): the 9 posts after the 7:48 stop (Shorts 28, 32, 35, 37, 38; Spotify 259, 260, 262, 263) ran on the chrome_applescript_gbot driver from a Studio session citing "Edgar in this chat"; GbotV1's own workers were stopped 9:57 AM–3:17 PM.
- Still open for Edgar: Apple Podcasts Connect passkey sign-in and submission; FB 255 and YT/IG 228 takedown (left up); IG @edgar.dela.cruz on the Mini; memo 11 Short; memo 189 visual.
