# Mac Studio disk audit — Friday 2026-12-18 (read-only)

Auditor: GbotAR0 · Relay (executor). All times America/Detroit (ET).
Mode: **READ-ONLY. 0 bytes deleted, 0 files modified on Mac Studio.** Ollama, Codex, tmux, launchd untouched. No SSH config or authorized_keys changes. Reached Studio via machine shell (71b64950…).

## Headline
- **Current free space (09:32 ET): 91 GiB** on /System/Volumes/Data (df -h; 95,113,820 KiB ≈ 90.7 GiB). APFS container free 97.6 GB.
- The **19 GiB** seen at ~08:50 ET was a **low point in a repeating swing**, not a permanent loss. The duplicate-quarantine job's own progress log records free space (free= bytes) all night, and it shows free space falling steadily for about 2 hours at a time and then jumping back up by ~60–77 GiB within seconds:

| Time (ET) | Free before jump | Free after jump |
|---|---:|---:|
| Dec 17 23:16–23:17 | 23.8 GiB | 90.9 GiB |
| Dec 18 01:26 | 23.1 GiB | 92.2 GiB |
| Dec 18 03:46–03:47 | 19.7 GiB | 83.7 GiB |
| Dec 18 06:35–06:36 | 18.5 GiB | 80.5 GiB |
| Dec 18 08:55–08:56 | 16.5 GiB | 94.0 GiB |
| Dec 18 ~09:28–09:30 | ~73.6 GiB | ~92.1 GiB |

- Between jumps, free space drains at roughly 30–40 GiB per hour (e.g. 99 GiB at 23:20 → 23 GiB at 01:26; 91 GiB at 04:00 → 18.5 GiB at 06:35; 99 GiB at 07:20 → 16.5 GiB at 08:55). Lows reached ~4–8 GiB at times (16:55 and 22:20 on Dec 17).
- So compared with the ~43 GiB in last night's handover, the 19 GiB reading was a snapshot taken near the bottom of this cycle. By 08:56 free space was back to ~94 GiB, and at 09:08 it was 92 GiB.

## Checks performed
- `df -h`: 09:08 → 92 GiB avail; 09:23 → 74 GiB; 09:30 → 92 GiB; 09:32 → 91 GiB.
- `diskutil apfs list`: container 2.0 TB, ~95% used. Volumes: System 13.8 GB, Preboot 10.3 GB, Recovery 2.0 GB, Data ~1.9 TB, **VM 14.0 GB** (the Dec 17 11:33 storage audit recorded VM at 4.3 GB).
- Local snapshots: `tmutil listlocalsnapshots /` and `diskutil apfs listSnapshots /System/Volumes/Data` → **none**. Snapshots are not the cause.
- Swap: `sysctl vm.swapusage` total 13,312 MB, used ~12.1 GB. `/System/Volumes/VM` holds 12 swapfiles × 1 GiB. Swapfiles created since yesterday evening: swapfile15 (Dec 17 19:26), swapfile20 (21:05), swapfile24 (01:50), swapfile36 (04:16), swapfile5 (07:20), swapfile64 (08:55). Swap grew by several GiB, but that is a minor share and macOS manages it.
- `/private/tmp`: 33 MB total. `/tmp/gbota70b.b64` is 833 KB. Not a factor.
- `/private/var/folders`: no files >500 MB modified in the last day. No deleted-but-open files >100 MB.
- Depth-1 sizes, non-iCloud paths (GiB): ~/Downloads 168.09 (includes ~/Downloads/Studio Recovery 2026-12-17 = 158 GB of quarantine zips), ~/vmx 140.67, ~/tmp 43.88, ~/Backups 43.88, ~/.cache 34.35 (uv 23.88, huggingface 9.22), ~/Pictures 30.70, ~/Music 30.40, ~/Movies 18.60, ~/.local 15.92, ~/.codex 11.13, ~/.apps-fill 8.04, ~/.ollama 4.42, ~/relay-work 3.61 (gbotar0-pkg 3.44, memsum 0.16), ~/.Trash 0.79. Library: Application Support (includes iCloud CloudDocs data), Group Containers 34.21, Caches 16.48 (vision_stdin 3.71, CloudKit 2.83, Google 2.21, com.openai.codex 1.47…), Messages 14.83.
- Large files written or changed since Dec 17 17:30 (non-Desktop, non-iCloud-Drive paths):
  - `~/Library/Application Support/quarantine-staging-2026-12-17/quarantined-2026-12-17-part-015.zip.inprogress`: 3.84 GiB and growing (09:32).
  - `~/Downloads/Studio Recovery 2026-12-17/quarantined-2026-12-17-part-012/013/014.zip`: 3.92 + 4.00 + 3.91 GiB, published Dec 17 19:17.
  - `~/.local/share/codex-ollama-terminals/gpt-oss-models/blobs/sha256-8ecb5d4a…`: 12.85 GiB, Dec 18 09:09 (new gpt-oss model pulled by the codex-ollama-terminals setup this morning).
  - `~/.codex/sessions/2026/12/15/rollout-…jsonl`: 2.67 GiB and growing; another rollout 1.42 GiB.
  - `~/Library/Application Support/CloudDocs/session/db/client.db`: 31.7 GiB, actively written (iCloud Drive database). `server.db` 2.43 GiB. `~/Library/Caches/CloudKit/.../ChunkStoreDatabase` 2.54 GiB.
  - Photos library: Photos.sqlite 4.34 GiB (08:27), thumbs 1.49 GiB.

## Root cause assessment
1. **Main pattern: a repeating fill-and-release cycle of ~60–77 GiB**, about every 2 hours overnight and this morning. The 19 GiB reading at 08:50 fell just before the 08:56 release. The drain and the sudden releases line up with **iCloud Drive sync activity**: bird, cloudd and fileproviderd were using high CPU (bird ~78%, cloudd ~105%, fileproviderd ~86% at 09:25), the iCloud client.db is 32 GiB and being written constantly, and the Dec 17 recovery notes recorded ~3.61 million iCloud items in a 1.14 TB upload queue with Optimize Mac Storage on. The most likely explanation is iCloud downloading or staging local copies and then evicting them, but **the logs did not prove which process releases the space**. The macOS cache-delete daemon (`deleted`) was active around some jumps, but it logged "no purges queued". Treat the iCloud attribution as probable, not confirmed.
2. **Duplicate-quarantine job still running:** `quarantine_duplicates.py` (PID 92871, with caffeinate), started Dec 17 19:17:27, ~100% CPU for 14+ hours. It published parts 012–014 at 19:17 (free went to ~8.0 GiB right after), then opened part-015 at 19:17:52, which is still in progress at 3.84 GiB. Its ledger says it packs duplicates into new zips and keeps originals until removal, so each new part uses more space. This adds steady pressure (parts of ~4 GiB each) but does not explain the 60–77 GiB swings. Source: `~/Desktop/quarantined-2026-12-17-LEDGER/progress.txt` (a single known file read directly; no recursive Desktop scan).
3. **This morning's additions:** the 12.85 GiB gpt-oss model blob (09:09) and Codex session logs that keep growing.
4. **Swap:** VM volume grew from 4.3 GB (Dec 17 11:33) to 14.0 GB. Minor.
5. **Ruled out:** local APFS/Time Machine snapshots (none), /tmp (33 MB), /var/folders (nothing large), deleted-but-open files (none large).

## Safe-reclaim proposal (NOT executed; needs Edgar's approval for each item)
| Candidate | Size | Safety | Notes |
|---|---:|---|---|
| Let macOS/iCloud finish its cycle | n/a | no action | The ~19 GiB was a trough; space came back to ~91–94 GiB by itself. Watch, don't delete. |
| Ask Edgar whether `quarantine_duplicates.py` (PID 92871) should keep running | part-015 3.84 GiB so far; each finished part ~4 GiB | decision needed | Still packing. Stopping it is Edgar's call; not touched. Do not delete part-015 while it is open. |
| `~/Downloads/Studio Recovery 2026-12-17/` quarantine zips parts 001–014 | ~158 GB | **keep** | Recovery copies of duplicates. The Dec 17 notes say to keep them until independent Google Drive copies are verified by SHA-256. Not a reclaim candidate yet. |
| `~/.local/share/codex-ollama-terminals/gpt-oss-models` | 12.85 GiB | review | Pulled this morning, probably in use by the codex-ollama-terminals setup. Only remove if Edgar says it is not needed. |
| `~/.cache/uv` | 23.88 GiB | review / cache tool | `uv cache prune` is the safe route. uv was in use on Dec 17. Expect less back than the full size. |
| `~/.cache/huggingface` | 9.22 GiB | review | Model cache; only if those models aren't needed. |
| `~/Library/Caches/vision_stdin`, Google, codex caches | 3.71 + 2.21 + 1.47 GiB | review | App caches; regenerate. |
| `~/.Trash` | 0.79 GiB | review | Check contents first. |
| `~/relay-work/gbotar0-pkg-20261217` | 3.44 GiB | review | Dec 17 package staging; the verified v4 package may make it redundant. Confirm first. |
| Swap, CloudDocs client.db, Photos DB | 12–32 GiB | **do not touch** | System/iCloud/Photos internals. |

## Guardrails and caveats
- 0 bytes deleted; nothing modified on the Studio. No process stopped.
- No recursive find/du/stat over ~/Desktop, iCloud Drive, or ~/Library/Mobile Documents. One caveat: an early depth-1 `du` of `~/Library/Application Support/*` included `Application Support/CloudDocs` (the iCloud Drive data store, 940 GiB). It was a read-only size check and changed nothing, but it went beyond the intended scope. Desktop ledger files were read individually by exact path only.
- Free space is moving by tens of GiB within minutes, so any single reading should be read together with the swing cycle above.

## Status
Audit complete. Exiting cleanly.
