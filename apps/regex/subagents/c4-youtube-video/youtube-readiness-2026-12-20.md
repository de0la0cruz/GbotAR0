# YouTube Readiness — Child 4 `c4-youtube-video` (`GbotR1 · REGEX`) — 2026-12-20

> Series 3 staging: **AGNG-Rhizome 001–100** (English Rhizome with modern-art images, 453/600), 7-platform run. Channel: YouTube **@Daidalos_Zeus** (channel id `UCu8m4hZOpTtpmazTa3WffRg`).
> Status: **NOT READY for Series 3 as specified.** The YouTube packs on the box are complete as videos, but only 002–025 carry modern-art plates. Live posting also waits for Edgar's explicit approval in his own words.
> Read-only audit. Zero uploads, zero posts, zero sends, zero deletions, zero commits/pushes, no tokens or secrets touched. Times are America/Detroit (ET).

## 1. Uploader / script paths (verified on the box)

| Path | What it is | Use for Series 3 |
|---|---|---|
| `/workspace/AGNG-Posting/docs/sop/6-YouTube.md` | YouTube SOP: YouTube Studio → Create → Upload video; runs on Mac Studio Chrome (earlier on the box browser); title ≤100 chars; description = verbatim caption ≤5,000; "No, it's not made for kids"; Public; **NEVER click Verify**; on verification prompt or daily limit → RATE_LIMITED, stop until next day; record youtu.be/shorts URL | Governing procedure |
| `/workspace/AGNG-Posting/agng_dispatch.py` | Local AGNG Posting dispatcher; builds `yt_title`/`yt_desc` and a YouTube instruction string (lines ~43–44, ~104). README says `rhizome_owner = "rhizome-lane"`: AGNG Posting tracks Rhizome posts and never double-posts them | Reference only; not a Rhizome uploader |
| `/workspace/AGNG-Posting/hooks/prepost_id_scan.py`, `prepost_id_scan_fast.py` | Pre-post identity scan hooks | Optional pre-check |
| `/workspace/rhizome-youtube/NNN/` | Staged YouTube packs for all 100 items (`video.mp4`, `title.txt`, `description.txt`, `caption.txt`, `audio.mp3`) | Source packs (see §3 for the modern-art gap) |
| `/workspace/rhizome-youtube-manifest-update.py` | Writes the **YouTube Podcast** status for the French/podcast Rhizombics manifest | Not a Series 3 uploader |

No YouTube Data API uploader script for the Rhizome lane was found on the box. The recorded route is manual upload in YouTube Studio through a signed-in Chrome.

## 2. Asset check — `/workspace/rhizome-youtube/001`–`100`

- 100/100 folders present; each has `video.mp4`, `title.txt`, `description.txt`, `caption.txt`, `audio.mp3`. Total ~2.3 GB.
- All 100 videos: H.264 **1080x1920 (9:16)**, 30 fps, AAC audio. Durations **28.5–45.8 s**.
- 001–075: ~20–37 MB each (original ChatGPT-narrated renders). 076–100: ~3.2–3.8 MB each; these are the **revoiced** masters (edge-tts `en-US-AvaMultilingualNeural`, from `/workspace/rhizome100/revoiced/`). Their burned-in footer still reads "ChatGPT narration · Original essay".
- Titles: all follow `AGNG Rhizome • NNN/100 — <title>`, all ≤100 chars. `description.txt` == `caption.txt` for all 100; all descriptions well under 5,000 chars.
- Rendered video files exist for all 001–100, so **no image-to-video rendering is needed for format**. What is missing is the **modern-art visual** on most items.

### Modern-art check (frame at 5 s of each of the 100 videos; pixel comparison of the plate band against the 050 forest frame, spot-checked by eye)

| Items | Plate | Series 3 fit |
|---|---|---|
| **002–025** (24) | Varied modern-art plates (e.g. 002 = Joan Miró; 013 = Delaunay-style circles; 020 = Klimt-style gold) | **Matches** "modern-art images" |
| **001** | Forest/waterfall still | Does not match |
| **026–100** (75) | Forest/waterfall still (076–100 revoiced, same forest plate) | Does not match |

Modern Art Edition masters: `/workspace/bot-repos/antigod-notgod-rhizombics-podcast/docs/FILE_MAP.json` lists `AGNG-Rhizome-NNN-Modern-Art.mp4` for **all 100** items (plus `AGNG-Rhizome-NNN-caption.txt`) on the Studio iCloud path `…/AGNG Modern Writing Sources/Archives/Previous iCloud Collection/Modern Art Edition/Videos/<folder>/` (17 folder groups, 100→001). `/workspace/rhizome-stage-notes/studio-rhizome-media.tsv` lists the same 100 files. **No `*Modern-Art*` file exists anywhere on the box** (filename search). iCloud/Desktop were not scanned, per rules. Frame samples: `/workspace/regex-c4-scratch/grid_sample.jpg`, `/workspace/regex-c4-scratch/grid_yt.jpg`. Modern-art rebuild previews (stills only): `/workspace/rhizome-rebuild-previews/`.

## 3. YouTube posted logs / watermarks found

| Source | Finding |
|---|---|
| `/workspace/rhizome-posts/results.jsonl` | **One** YouTube row: item **100**, channel `UCu8m4hZOpTtpmazTa3WffRg`, status `POSTED`, `permalink: null`, `url_unknown: true`, recorded 2026-11-25 10:55 PM ET. Note: "Reported live as 100/100 on YouTube. Watch URL not recovered from box Chrome histories." |
| `/workspace/rhizome-posts/LEDGER-edgar-098-100.json` | Same note: "YouTube 100/100 was also reported live; watch URL was not in box Chrome history." |
| `/workspace/rhizome-posts/STATUS.md` | YouTube 001 "STAGED … parent to upload in the box browser; never click Verify". No YouTube posted URL listed. |
| `/workspace/bot-repos/antigod-notgod-rhizombics-podcast/EPISODES_100_001.md` | **YouTube Podcast** (playlist `PLPowP6Rd0NRY`): **100–076 public (25/100)** as of Fri Dec 4, 2026, 4:57 PM ET, with 25 shorts URLs. This is the podcast lane on the same channel, likely the same Rhizome videos. |

**Watermark reading:** YouTube appears to hold **100–076** (top-down), consistent across the 100 row and the podcast manifest. Whether those uploads are the Modern Art Edition or the forest-plate renders is **not recorded**. The channel itself was not checked live in this audit.

**Resume point (proposed):** after a live check of the channel's Shorts list for duplicates, continue **top-down from 075 → 001** (matching the podcast manifest's 100 → 001 order), or confirm with Edgar which direction he wants. Do not re-upload 076–100.

## 4. Shorts vs. Long plan

- Every item is 9:16 vertical and under 60 s (28.5–45.8 s), so YouTube classifies each as a **Short** automatically. No Long-form render is needed.
- Upload each file as-is (no trim or transcode), title from `title.txt`, description from `description.txt` verbatim, audience "not made for kids", Public.
- Prior YouTube Rhizome URLs are recorded as `youtube.com/shorts/…`, which matches.
- Pacing: respect the daily upload limit; stop at any verification prompt or limit notice and resume the next day. Keep the per-video platform order X, Facebook, IG1, IG2, Bluesky, YouTube, Threads where the run is coordinated.

## 5. Privacy / exclusion checklist

- [x] `SOP-Working-With-Edgar.md`, `memory/`, Brief §12 not quoted or summarized here.
- [x] No personal, family, court, health, finance or credential details included.
- [ ] Media screen before any upload: no Lionel, Samantha, Christine Stevens, Judge Tricia Dare, Joy Dominick; **no nudity**. Modern-art plates need a nudity screen (sibling c2 notes a Dec 5 removal of a Picasso-style painting with nude figures on an IG account).
- [x] No recursive scans of iCloud Drive or Desktop.
- [x] WRITE_FORWARD: this file and the activity log created new; nothing overwritten.
- [ ] Live channel duplicate check for 100–076 before any upload.
- [ ] Edgar's explicit approval in his own words before any live upload.

## 6. Blockers

1. **Modern-art gap:** 76 of 100 box YouTube packs (001, 026–100) show the forest plate, not modern art. The Modern Art Edition masters are recorded only on Studio iCloud. Either copy the approved Modern Art masters to the box (a transfer decision for Edgar/parent) or get Edgar's OK to post the forest-plate renders.
2. **Watermark unverified live:** 100–076 are recorded as on YouTube, but no URL exists for 100 in the box ledger, and the edition uploaded is unknown.
3. **Approval gate:** live posting stays held until Edgar approves in his own words.
4. **Nudity screen** of modern-art plates not yet done.
