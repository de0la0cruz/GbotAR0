# Box disk cleanup review — 2026-12-18 (GbotB-Mini-Mirror-Disk)

Written Fri Dec 18, 2026, ~8:56 AM ET. **READ-ONLY review. 0 bytes deleted. Nothing moved or modified.**
Every deletion below needs Edgar's explicit approval, item by item.

## Current free space
| Mount | Size | Used | Avail | Use% | Floor |
|---|---|---|---|---|---|
| /workspace (= /home/box, /dev/vdb) | 125G | 114G | **4.6G** (4,868,329,472 B) | 97% | 1.5 GB — currently above |
| / (/dev/vdc, holds /tmp) | 128G | 13G | 115G | 11% | — |

## A. Older GbotAR0 consolidated package builds (superseded by verified v4)
**KEEP:** /workspace/GbotAR0-consolidated-20261217.tar.gz — 1,568,360,011 B, 2026-12-17 11:32 ET. sha256 matches its .sha256 file (19f37a1e4909f4ea…d4d). Also keep its MANIFEST.tsv (175,421,717 B) and INDEX.md.

| Path | Bytes | Modified (ET) | Note |
|---|---|---|---|
| /workspace/GbotAR0-consolidated-20261217.v1-dedup-trees.tar.gz | 1,208,436,252 | 2026-12-17 10:57 | superseded v1 |
| /workspace/GbotAR0-consolidated-20261217.v1-dedup-trees.MANIFEST.tsv | 175,520,922 | 2026-12-17 10:59 | v1 manifest |
| /workspace/GbotAR0-consolidated-20261217.v1-dedup-trees.tar.gz.sha256 | 103 | 2026-12-17 10:59 | |
| /workspace/GbotAR0-consolidated-20261217.v2-pre-secretsfix.tar.gz | 1,342,408,723 | 2026-12-17 11:03 | superseded v2 |
| /workspace/GbotAR0-consolidated-20261217.v2-pre-secretsfix.MANIFEST.tsv | 175,396,194 | 2026-12-17 11:17 | |
| /workspace/GbotAR0-consolidated-20261217.v2-pre-secretsfix.tar.gz.sha256 | 103 | 2026-12-17 11:04 | |
| /workspace/GbotAR0-consolidated-20261217.v3-pre-fp-readd.tar.gz | 1,342,407,615 | 2026-12-17 11:20 | superseded v3 |
| /workspace/GbotAR0-consolidated-20261217.v3-pre-fp-readd.MANIFEST.tsv | 175,396,116 | 2026-12-17 11:22 | |
| /workspace/GbotAR0-consolidated-20261217.v3-pre-fp-readd.INDEX.md | 15,169 | 2026-12-17 11:22 | |
| /workspace/GbotAR0-consolidated-20261217.v3-pre-fp-readd.tar.gz.sha256 | 103 | 2026-12-17 11:22 | |
| **Subtotal A** | **4,419,581,300** (4.12 GiB) | | |

Safety: low risk if v4 is confirmed as the keeper. The v2 name says "pre-secretsfix", so v1/v2 may hold content that v4 deliberately scrubbed. Archive them off-box instead of deleting if unsure.

## B. Zero-filled Ollama partial downloads ("7.9 GiB Qwen partials", GAR-184)
Directory: /home/box/.ollama/models/blobs/ (same filesystem as /workspace)

| Path | Bytes | Modified (ET) | Check |
|---|---|---|---|
| sha256-60e05f2100071479f596b964f89f510f057ce397ea22f2833a0cfe029bfc2463-partial | 4,683,074,048 | 2026-12-16 07:10 | all zero; completed blob of same name exists, differs |
| sha256-5ee4f07cdb9beadbbb293e85803c569b01bd37ed059d2715faa7bb405f31caa6-partial | 1,929,903,008 | 2026-12-16 07:10 | all zero; completed blob exists, differs |
| sha256-183715c435899236895da3869489cc30ac241476b4971a20285b1a462818a5b4-partial | 986,048,512 | 2026-12-16 07:09 | all zero; completed blob exists, differs |
| sha256-20693aeb02c63304e263a72453b6ab89e1c700a87c6948cac523ac1e6f7cade0-partial | 397,808,000 | 2026-12-16 07:53 | all zero; completed blob exists, differs |
| sha256-c5396e06af294bd101b30dce59131a76d2b773e76950acc870eda801d3ab0515-partial | 397,807,936 | 2026-12-16 07:09 | all zero; completed blob exists, differs |
| 50 tiny \`-partial-N\` sidecar files | 2,888 | 2026-12-16 07:11–07:14 | download chunk markers |
| **Subtotal B** | **8,394,644,392** (7.82 GiB) | | |

Safety: each partial is entirely zero-filled and its finished blob is present, so the partials hold no unique data. Box \`ollama serve\` is running (left untouched). No manifest references these partials. Removing them with \`ollama\` tooling or by hand is Edgar's call.

## C. Mirror staging and safety snapshots under /workspace/mirrors (review)
| Path | Bytes | Note |
|---|---|---|
| /workspace/mirrors/staging-full-20261203T2210 | 225,828,140 | old full-mirror staging tree |
| /workspace/mirrors/staging-full-20261204T0811 | 226,214,083 | old full-mirror staging tree |
| /workspace/mirrors/staging-full-20261208T0912 | 304,881,730 | old full-mirror staging tree |
| /workspace/mirrors/staging-full-20261208T1026 | 304,819,811 | old full-mirror staging tree |
| **staging-full subtotal** | **1,061,743,764** | |
| /workspace/mirrors/.pull-safety-* (35 dirs) | 1,133,376,770 | pre-pull safety copies from Sep 2026 |
| /workspace/mirrors/*.prev* (29 files: gbotar0-full-mirror.tgz.prev.*, gbotar0-mirror.tgz.prev*, shard prev) | 2,398,823,003 | superseded mirror tarballs; gbotar0-full-mirror.tgz.prev.20260930T2243 is byte-identical to gbotar0-full-mirror.tgz |
| /workspace/mirrors/*.stale*, *.stashed*, stash-* (incl. GbotAR0-mirror.tgz.stale-incomplete-20260917T160545Z 58,343,910; stash-lib-wf-venv-before-1.20.18 50,550,570) | 113,592,283 | stale/stashed mirror artifacts |
| /workspace/mirrors/incoming-parts, gbotar0-mirror.parts, shards | 260,487,085 / 196,663,049 / 134,997,227 | part sets; check before considering |
| **Subtotal C (staging + pull-safety + prev + stale/stashed)** | **4,707,535,820** (4.38 GiB) | |

Safety: medium. These are rollback copies for the mirror pipeline. Keep the newest of each until Edgar decides.

## D. Other candidates (review, lower confidence)
| Path | Bytes | Modified (ET) | Note |
|---|---|---|---|
| /workspace/host-mirrors/studio/Chaucer.tgz.part | 257,613,125 | 2026-12-16 07:10 | incomplete Studio Chaucer transfer |
| /workspace/.fwenv, /workspace/.whv, /workspace/.venv-asr, /workspace/whv | 447,571,888 / 447,486,333 / 447,486,483 / 446,986,680 | 2026-12-16 | four near-identical Python 3.13 venvs (~1.79 GB total); rebuildable, but check which are in use |
| /workspace/milestones/v4single/CANON_CONSOLIDATED.20261125T0615ET.v4.txt vs /workspace/regex/CANON_CONSOLIDATED.20261125T0615ET.v4.txt | 937,607,561 each | 2026-12-16 | identical (same sha256); one copy could go |
| Duplicate media across voice-memo/rhizome/site folders (61 duplicate groups of files >20 MB) | up to 5,561,846,968 if one copy of each is kept | | NOT recommended blindly: per-platform posting copies may be intentional |
| /home/box/.cache (uv 475.6 MB, aikido-mcp 204.9 MB) | 709,152,768 (du) | | caches, rebuildable |
| /home/box/.npm | 479,669,588 (du) | | npm cache, rebuildable |
| /tmp/gbotar0-parts (on / , NOT /workspace) | ~2.26 GB (du) | 2026-12-17 13:06 | split parts of the consolidated package; does not affect /workspace free space |

## Totals
| Tier | Bytes | GiB |
|---|---|---|
| A — superseded v1–v3 package builds | 4,419,581,300 | 4.12 |
| B — zero-filled Ollama partials | 8,394,644,392 | 7.82 |
| **A + B (the items Edgar already flagged)** | **12,814,225,692** | **11.93** |
| C — mirror staging/safety/prev (review) | 4,707,535,820 | 4.38 |
| **A + B + C** | **17,521,761,512** | **16.32** |

If A + B were approved, /workspace free space would rise from ~4.6 GiB to ~16.5 GiB.

**Deletes performed: 0. Bytes deleted: 0.**
