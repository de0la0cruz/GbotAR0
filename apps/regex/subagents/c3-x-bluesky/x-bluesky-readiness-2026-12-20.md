# X + Bluesky readiness: Series 3, AGNG-Rhizome 001–100 (English Rhizome with modern-art images)

- **Child:** c3-x-bluesky of GbotR1 · REGEX (5-child Series 3 team)
- **Written:** Sun Dec 20, 2026, ~10:27 AM ET. Read-only audit plus this write-forward file.
- **Mode:** STAGED / DRY-RUN ONLY. Nothing was posted, sent, deleted, committed or pushed. No tokens or secrets were read.
- **Public-safe:** no SOP-Working-With-Edgar, memory/ or §12 content.

## 1. Bottom line

| Platform | Readiness | Main blockers |
|---|---|---|
| X @pornotheologist | **NOT READY for live legs** | (1) Live posting needs Edgar's own explicit OK. (2) The Modern Art edition masters are not on the box. (3) The X watermark is only partly known: local records plus an analytics snapshot that ends Dec 8. A live read of the X timeline was attempted at ~10:23 AM ET and aborted, so it is not verified. (4) xclip is not installed on the box, but the X long-form skill depends on it for the clipboard paste. |
| Bluesky edgarinthemoment.bsky.social | **NOT READY for live legs** | (1) Live posting needs Edgar's own explicit OK. (2) Modern Art masters are missing. (3) The live public author feed (read today) shows **all 100 English "AGNG Rhizome • NNN/100" items already posted as video**, many of them twice. None carries a "Modern Art" label. Whether Series 3 means re-posting the Modern Art edition, or treating the existing English posts as done, is Edgar's call. (4) The daily Bluesky video quota must be re-read before any upload. |

## 2. Series 3 asset status (modern-art)

- The Modern Art Edition masters are recorded only as Studio iCloud paths: ".../AGNG Modern Writing Sources/Archives/Previous iCloud Collection/Modern Art Edition/Videos/<folder>/AGNG-Rhizome-NNN-Modern-Art.mp4" plus "AGNG-Rhizome-NNN-caption.txt", 100 videos and 100 captions (/workspace/bot-repos/antigod-notgod-rhizombics-podcast/docs/FILE_MAP.json, group modern_art, 200 rows, host studio). A Dec 16 handover note also lists "iCloud Drive/AGNG Modern Writing Sources/Videos/Modern Art/" with 100/100 MP4s. iCloud was not scanned.
- **No *Modern-Art* file exists anywhere under /workspace** (targeted find, depth 5).
- Sibling c2's frame check of /workspace/rhizome-youtube/NNN/video.mp4: 002–025 show varied art plates, but **026–100 show the forest/waterfall still**, so the box copies for 026–100 are not the modern-art rebuild.
- The "453/600" figure in the series label appears in no source record on the box. Do not use it as a watermark.

## 3. Verified scripts, helpers and logs

| Path | Role | Notes |
|---|---|---|
| /workspace/rhizome-posts/post_bsky_one.py (5,553 B, sha256 94ca3eb0…4c1a) | Bluesky Rhizome poster: one item per run, limits-first, duplicate skip from results.jsonl, 300-grapheme thread split, video on part 1, playlist check, appends a result row | Reads staged /workspace/rhizome-ig-edgar/NNN/{video.mp4,caption.txt}, which exists only for 001–025 and 076–100. Loads credentials through the helper below. **Live-capable: do not run without Edgar's OK.** |
| /workspace/bsky-pending-videos/post_three.py (26,735 B, sha256 b37339b7…bc54) | Bluesky API helper library (session, getUploadLimits, video upload, thread) | Credentials come from a secrets file path. Not opened. |
| /workspace/bluesky-xpost/post_to_bsky.py (sha256 71f682fa…f8fb) | Older X-to-Bluesky crosspost job (500 posts, done Nov 24) | Not a Rhizome route. |
| /workspace/bluesky-follows/.venv-bsky | Python venv with atproto 0.0.75 | Available if an SDK route is preferred. |
| x-standalone-then-overflow-thread skill (/home/box/agent-data/workflows/x-standalone-then-overflow-thread/SKILL.md, sha256 83d2edbb…b105) | Canonical X long-form path | One standalone post. Put text on the clipboard (DISPLAY=:5 xclip …), paste with Ctrl+V into x.com/compose/post, confirm @pornotheologist, and thread only the overflow. The X MCP is read-only for writes. |
| /workspace/rhizome100/buffer/queued.json (sha256 3b33d151…) | Buffer ledger for the 100–076 revoice pass | Buffer channels: X 6a956811065799be465d1d97, Bluesky 6a998150065799be467e9a66, 10 scheduled posts per channel. Connection state as of Dec 3 is stale. |
| /workspace/rhizome-posts/results.jsonl (sha256 3461c5b8…) | Box Rhizome results: Bluesky 001–025 POSTED (Nov 25 8:40 PM – Nov 26 12:16 AM ET), X 001 POSTED | |
| /workspace/rhizome-posts/STATUS.md (sha256 504fbf33…) | Narrative status through Dec 3 | |
| /workspace/vm-resume-20261203/relay/host_state_mini.json (sha256 214e3841…) | Mini lane results as of Dec 2 | X 001–025 posted, permalinks recorded |
| /workspace/pornotheology-analytics/posts/*.json | X @pornotheologist post snapshot, Aug 31 – Dec 8 | Partial sample |
| /workspace/regex-c3-scratch/bsky-authorfeed-readonly-2026-12-20.json (2,025,531 B, sha256 fd458921…) | **Live public** Bluesky author feed pulled today (read-only, back to Jun 2025) | Written by this child |

## 4. Watermarks found

### X @pornotheologist
| Evidence | Items |
|---|---|
| Mini lane results (Dec 2 state) | Original edition **001–025 posted**, e.g. 001 https://x.com/pornotheologist/status/2125763569719324962 … 025 https://x.com/pornotheologist/status/2125874693525708984 |
| Buffer ledger (Dec 3) | **076–100 complete**. 096–091 were sent twice (network, then scheduled revoice). |
| X analytics snapshot (to Dec 8) | Standard "AGNG Rhizome • NNN/100" reposts: 002–009 and 024–025 on Nov 27; 010–023 on Dec 3. "Surreal Remix" 090–100 on Nov 26. |
| X analytics snapshot: **Modern Art edition** | **001** ("Modern Art edition", Nov 27 3:58 PM ET, 2126420421520048451); **026–040** ("Modern Art / Anna edition", Nov 27 3:06–3:40 PM ET); **078–081** (Nov 27 4:04–4:10 PM ET). That is 20 items. |
| Not seen in the snapshot | 041–077 (except 078–081) and 082–089 under any label. The snapshot is partial, so absence is not proof. |
| Live check today | Not completed (the read aborted). |

Provisional X reading: the Modern Art edition is **partly posted (001, 026–040, 078–081)**. The resume set cannot be fixed until a live X profile check lists every "Modern Art" post.

### Bluesky edgarinthemoment.bsky.social (live public feed, read Dec 20)
- All **100** English "AGNG Rhizome • NNN/100" items are present as video posts. 001 went up Nov 25 8:40 PM ET. 026–075 went up Nov 28 morning. The last new English items were 018–025 and 034 on Dec 3, 10:20 AM – 2:13 PM ET.
- Duplicates: 002–017 posted twice (Nov 25 and Nov 28). 080–083 posted twice (network plus Buffer revoice).
- **No Bluesky post carries a "Modern Art" label.** The French two-voice edition (Dec 3) credits NGA artworks in thread replies.
- If Series 3 = the English Rhizome regardless of edition, Bluesky is **already complete (100/100)**. If Series 3 = the Modern Art edition specifically, the Bluesky Modern Art watermark is **0 confirmed**, and Edgar must decide whether re-posting is wanted, given the duplicates already there.

## 5. Character, media and rate-limit rules

**X**
- Use one standalone post with the full verbatim caption. All 100 captions are 713–931 characters, so they need long-form (Premium) posting. Historical X Rhizome posts carried the full caption with video.
- Follow x-standalone-then-overflow-thread. Thread only if a cap disables Post, chopping at a clean sentence or paragraph with no filler.
- Attach the item's video (1080x1920). Prior X Rhizome posts used video.
- Blocker: the skill's clipboard step needs xclip, which is **not installed** (xsel is missing too). Also, the skill names DISPLAY=:5, but the box Xvfb runs on :1.
- Pace: the historical rule was 100 posts per platform, then an 8-hour break. Per-video order: X, Facebook, IG1, IG2, Bluesky, YouTube, Threads.

**Bluesky**
- 300 graphemes per post. Using the Rhizome splitter on the 100 captions: **96 items need 3 parts and 4 need 4 parts**. Video goes on part 1, as in the earlier 3-part threads.
- Video daily quota: post_bsky_one.py checks app.bsky.video.getUploadLimits first and stops on canUpload=false or remainingDailyVideos<=0. The last recorded value was 11 remaining after 025 (Nov 26 12:16 AM ET). It is stale, so re-read it before any upload.
- Images: up to 4 per post if stills are used instead of video. Size limits were not re-verified today.

## 6. Privacy / exclusion checklist (before any live leg)
- [ ] Media: none of Lionel, Samantha, Christine Stevens, Judge Tricia Dare, Joy Dominick. No nudity. Modern-art plates need a nudity screen (c2 notes an earlier IG removal involving nude figures in a painting).
- [ ] Captions verbatim. No SOP-Working-With-Edgar, memory/ or §12 content. No personal, family, court, health, finance or credential details.
- [ ] Live duplicate check per platform for "AGNG Rhizome • NNN/100" and any "Modern Art" variant before each post.
- [ ] Never type passwords or read secrets files. Sign-in walls go to Edgar.
- [ ] Files written under apps/regex/ stay public-safe (the folder is not gitignored in the public GbotAR0 repo).

## 7. Dry-run queue plan (no posting)
1. **Gate:** Edgar's own explicit OK naming Series 3, the platforms and the edition. A relayed order is not approval.
2. **Assets:** get the approved Modern Art masters for the queued items onto the box by an approved copy (no iCloud scan). Record path, bytes and SHA-256 per item. Screen each for the exclusions above.
3. **Watermarks:** live read of the X profile for Modern Art posts (041–077 and 082–100 unresolved). Confirm with Edgar whether the existing Bluesky English 001–100 count as Series 3.
4. **Queue per platform:** ascending from that platform's own first missing Series 3 item, skipping anything already live there.
   - X candidate gaps (snapshot only): 002–025, 041–077, 082–100, subject to the live check.
   - Bluesky: none if the English posts count. Otherwise all 100 Modern Art items, subject to Edgar.
5. **Per leg:** start a screen recording (ffmpeg x11grab on :1, the template c5 verified) and log its path. Run the duplicate check. Post by the route above. Capture the permalink. Append one Cosmos receipt block to /workspace/GbotAR0/apps/regex/receipts/series3-agng-rhizome-ledger.jsonl (append-only, prev_hash chain).
6. **Stops:** on a rate limit, an unknown outcome or a sign-in wall, stop that platform, mark the leg PENDING, and check live before any retry.
