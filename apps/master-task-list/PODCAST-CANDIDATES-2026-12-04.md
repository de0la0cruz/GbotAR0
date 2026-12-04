# Podcast candidates (task 70) — merged 2026-12-04, CANDIDATES ONLY, nothing here is live

Merged from GbotQ1's read-only scan (122 public apps, privacy-filtered) and GbotAR0's own grep of this repo. Every row is a candidate to verify; none means a show exists or is live. Rule: [SOP-PODCAST-APPLE-DIRECT-VIDEO.md](../../SOP-PODCAST-APPLE-DIRECT-VIDEO.md).

## GbotQ1 scan
Rule (Edgar, Dec 4): every show is a video podcast where possible, uploaded straight to Apple (no RSS), same name and episodes on YouTube and Spotify.

**Sources:** `edgars-ai-applications/edgardaiappswebsite/src/registry.json` (167 apps), `edgars-ai-applications/MANIFEST.json` (44 entries on the box, not 53), and each app's README, SOP, playcard and JSON under `apps/` and `chaucer/Apps/`.
**Excluded:** 30 private apps, 15 quarantined apps, the co-parenting app and AGNG pointer-only apps. That leaves 122 public apps to scan.
**Method:** I searched each app's files for these keywords: youtube, reel, .mp4, ffmpeg, video and podcast, then read the hits by hand. "Video" means the app makes or posts video content, not just a mention in a boilerplate SOP.

## A. Apps with video but no podcast of their own (candidates)

| # | slug | evidence path | suggested show name | confidence |
|---|---|---|---|---|
| 1 | chaucer-daily-series-stage | /workspace/edgars-ai-applications/apps/01-core-hubs/chaucer/Apps/daily-series-stage (Entropy Ep 2 video, Comedy Ep 2, Daily Briefing video) | **Entropy** and **Comedy**, using the existing video-series names. The Daily Briefing is already on the "all podcasts" leg with Teddy Bear, so check it before splitting it out. | high |
| 2 | chaucer-video-atelier | /workspace/edgars-ai-applications/apps/01-core-hubs/chaucer/Apps/video-atelier (Daily 5 "five videos a day", portrait video "Edgar — As a Person", Pornotheology Read) | **Daily 5**. The one-off reads could become episodes of an existing show rather than a new show. | high |
| 3 | chaucer-completed-hall | /workspace/edgars-ai-applications/apps/01-core-hubs/chaucer/Apps/completed-hall (Astronomy video 6/6, celebration video, YouTube backfill) | One-off videos, so fold them into an existing show. No new show. | low |
| 4 | codex | apps/03-extraneous-desktop-and-icloud-apps/codex (video files in the 2026-07-13 snapshot) | none; check the content first | low |
| 5 | bot-email-calendar-ops | apps/02-independent-bot-apps/bot-email-calendar-ops/README.md (video keywords, no podcast) | probably an ops lane, not content; probably not a candidate | low |

These posting and plumbing apps mention video but make no content, so they aren't show candidates: chaucer-six-surfaces, chaucer-posting-command, chaucer-operations-deck, chaucer-the-application-calendar, chaucer-aikido-security. chaucer-podcast-video-posting is the upload pipeline. It should carry the new rule (Apple direct upload, no RSS) because it still says "Spotify + Apple ride the same channel".

## B. Apps that already have a podcast but look audio-only (need a video version)

| show | app / evidence | audio-only signal |
|---|---|---|
| Les Bonheurs (Neopostmodernism) | /workspace/edgars-ai-applications/apps/01-core-hubs/chaucer/Apps/les-bonheurs-podcast, /workspace/edgars-ai-applications/apps/01-core-hubs/chaucer/Apps/les-bonheurs | muse.ai RSS feed, episodes as mp3 |
| Mushroom (psychedelic scholarship) channel | /workspace/edgars-ai-applications/apps/01-core-hubs/chaucer/Apps/mushroom-channel | muse.ai RSS feed live, Apple via Podcasts Connect |
| French Woman Podcast / La Femme Française | apps/03-extraneous-desktop-and-icloud-apps/french-woman-podcast | only french-woman-podcast-ep1.mp3 and cover art |
| Narration series (five draft shows) | /workspace/edgars-ai-applications/apps/01-core-hubs/chaucer/Apps/narration-studio | feed-based Podcasts Connect drafts |
| EDGAREDUARDO, The Vaginal Folds of Relativity, Curb My New Celsius, Learning How to Live Finally, The Teddy Bear Briefing | /workspace/edgars-ai-applications/apps/01-core-hubs/chaucer/Apps/sibling-channels | feed and draft state tracked; whether video exists is unconfirmed. Teddy Bear and Learning How to Live are planned as "video + podcast", so they may only need a video re-upload. |
| Weekly AI podcast | rhizome-manifests-staging/01-core-hubs/gbotar0-apps/gbotar0-podcast-weekly-ai | manifest only; format unknown |

Known shows, for context: AntiGod NotGod Rhizombics (bot-antigod-notgod-rhizombics-podcast), Edgar's Life (voice-memo-bot), and What Is Atheology: 333 Rhizomes (French). The REGEX lane says the 333-rhizome series is "333-video/podcast", so it probably already has video.

Every row says what to check next. None of them means a show is live.

## GbotAR0 repo grep (additional candidates)
| # | source | suggested show | owner | status |
|---|---|---|---|---|
| G1 | AGNG/Spark text-to-video posts (AGNG-Posting) | AGNG video podcast | GbotM1 / GbotV1 | candidate |
| G2 | Edgar's own voice-memo videos, memo 109 on | Edgar's Life (video edition); Apple show open, Edgar's call | GbotV1 | candidate |
| G3 | pornotheologist X video posts beyond Les Plis Vaginaux de la Relativité | fold into Les Plis or new show | GbotX1 | candidate |
| G4 | REGEX narrated series (333 Rhizomes is "333-video/podcast") | What Is Atheology: 333 Rhizomes (task 71) | GbotR1 | candidate |
| G5 | podcast-weekly-ai / Latest-in-AI weekly briefs | Weekly AI podcast as video | GbotL1 | candidate |

Note: "The Vaginal Folds of Relativity" (sibling-channels) appears to be the English twin of Les Plis Vaginaux de la Relativité (task 72); check before creating a separate show.
