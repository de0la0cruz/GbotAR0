# Item 01 - resume last seam (2026-12-05, America/Detroit)

**Ask:** Update. Resume at last seam; each item below is its own git tree, pushed to the owner's GitHub account.

## Done

- Resumed the Desktop de-duplication from its last checkpoint: the scan, the quarantine and the integrity checks are complete. An independent re-hash of a 4,000-file sample matches the manifest (0 failures).
- Google Drive upload: 25 of 45 zip parts verified (Drive MD5 + size + per-entry CRC). The remaining parts are blocked by Google throttling rclone's shared OAuth client (403 rateLimitExceeded). A 30-minute probe resumes the upload by itself once the owner's own OAuth client is configured (runbook: `00-Olympus/lanes/2026-12-05-claude-parallel/L5-research-runbooks/REPORT.md`).
- Semantic two-model judging (qwen3:30b-a3b, then llama3.3:70b) is paused at 201/1,876 pairs while another workflow holds the single-model Ollama server. It resumes by itself.
- This branch is item 1's own git tree; items 2-6 each have their own branch.

**Cosmos:** desktop-dedup-2026-12-05 (Cosmos task), lane/T1-dedup-integrity: done

Recorded by the coordinator (Claude Code, Mac Studio) under SOP-Parallelism and the Standing Git-Tree Update Rule. Every step is also on Cosmos (`claude-bridge-ledger-1`, task registry `state/claude-tasks.studio.json`, untracked). Write-forward only, zero deletions, no force-push.

## Update 2 (2026-12-05 22:02 America/Detroit)

- Resumed at the last seam again: the bridge review is closed after two fix rounds, the overnight duplicate-cleanup chain is hardened (T2), and uploads are serialized.
- This round adds item 7 (a companion piece to item 6, written by Claude and also run on the local 70B model) and lanes L6 (source topology) and L7 (environment sweep).

## Update 3 (2026-12-07 13:00 America/Detroit)

- **Uploads:** 39 of 45 parts verified on Drive. The other 6 parts (60.0 GB before zipping) are uploading over several parallel rclone streams on the owner's own OAuth client. Live counts are in `UPLOAD-PROGRESS.md`.
- **Correction to "Done" above:** semantic judging did not resume by itself. It stopped on 2026-12-05 with 213 of 1,876 pairs judged (the log's last progress line reads 201), and no resume process was running afterwards.
  - It is now a login agent. The agent waits until the shared single-model Ollama server is free (another workflow holds it today), then judges the remaining 1,663 pairs and runs the finalize step.
- **Parallel engine:**
  - A second uploader, Google Drive for desktop, works from the largest part down while rclone works from the smallest up.
  - A one-owner claim per part prevents double uploads. An organize step checks that every zip sits in the one Drive folder and deletes nothing.
  - The Drive app cancelled both parts it was given, so that engine is paused and rclone took those parts back.
- **Reliability:** a reboot on 2026-12-07 stopped every job. The watcher, the dashboard and the semantic step now run as login agents and resume where they stopped.
- **Docs:**
  - a local runbook (agents, stop/resume, audit, restore, Drive token);
  - a status section in the quarantine README;
  - an "Upload status" section in each of the 38 mirror pointer notes, regenerated at every milestone.

**Critical path:**

1. The 6 remaining parts verify.
2. Final Drive audit: every zip's MD5 and size, one folder, no duplicates.
3. Semantic judging, once Ollama is free.
4. Finalize: quarantine and upload the semantic part, then the final report.

**Owner decisions open:**

- Keep the Drive-app engine paused?
- Delete about 19 GB of zips the Drive app kept after cancelling?
- Renew the Drive token, which expires around 2026-12-13.

## Update 4 (2026-12-07 20:45 America/Detroit)

**Safety audit before any removal.**
- Every quarantined copy and every kept original was re-hashed with SHA-256: 258,467 files, 439,477 distinct paths.
- The originals of 12,034 files had been moved to iCloud Drive earlier on 2026-12-07 by a storage offload, which left pointer files behind. The audit follows those pointers.
- Result:
  - 257,436 files (73.26 GB) have an identical surviving copy outside the quarantine.
  - 1,031 small files (0.5 MB) could not be confirmed, because their iCloud originals are cloud-only and the disk is too full to download them for hashing. They are locked in the quarantine (immutable flag) and are never removed.

**Removal gate.**
- A local quarantined copy is removed only when all three hold:
  1. its part is verified on Drive;
  2. the audit cleared the file;
  3. its surviving copy, re-hashed at the moment of removal, still matches.
- First run: 27,925 files of the 39 verified parts removed, 0 held back.

**Upload fixes.**
- **Network drop:** a two-minute DNS outage at 13:35 killed every stream, because rclone treats "no such host" as fatal.
- **One part never finished:** 285 of its files carry 1969 timestamps, which the zip writer rejected, so the part failed on every pass. Zip dates are now clamped to 1980 (contents unchanged), and a failing part no longer aborts the whole pass.
- **Slow uploads:** the uploader ran at macOS background priority, which throttled its network use to about 0.5 MB/s of about 2.3 MB/s available. The agents use standard priority from their next start.
- **Two parts sent as ready-made zips:** the Drive app had built and CRC-checked these zips before cancelling. They are now uploading at normal priority, which saves re-zipping 19 GB.

**Text near-duplicates.** The owner chose to share the Ollama server with the other workflow now. Judging resumed at 213 of 1,876 pairs.

**Held mirror group: 43,000 files (79.3 GB) inside git working trees.**
- 25,831 files (76.9 GB) are ignored or untracked in their repos, so they could move without any repo showing a deletion.
- 665 lost their kept copy in the same iCloud move.
- The owner's decision is pending.

**Critical path:**
1. Three streaming parts, two zip uploads and one re-run part verify.
2. Final Drive audit.
3. Text judging and finalize.

## Update 5 (2026-12-08 12:58 America/Detroit)

**Text judging: why it stalled, and the fix.**
- On one pair the first model's JSON reply ran away past 52,000 tokens and held the shared single-model server for hours, so no pair advanced.
- Replies are now capped at 1,024 tokens. A capped reply counts as a failed attempt for that pair, never as a verdict.

**Sharing the model server.**
- The owner ended the other workflow's pause, so that workflow keeps priority.
- The owner then chose that judging joins that workflow's own turn queue. It waits on the same lock that workflow's batches use, and is never stopped or paused by us.
- Judging is waiting for its turn: 213 of 1,876 pairs judged.

**Held mirror group: moved (owner-approved).**
- 25,828 files (76.86 GB), all ignored or untracked in their repos, so no repo shows a deletion.
- Both sides were re-hashed right before each move.
- They ship as their own batch of 20 parts of at most 10 GB. A folder too big to split by sub-folder is cut by file.
- 16 of 20 parts are verified. 4 (39.9 GB before zipping) are streaming.

**Drive: three-way check.**
- Three independent sources agree:
  - the Drive web view, in the signed-in browser;
  - the Drive API listing;
  - the upload ledger.
- All three show 63 files and 63 verified parts. There is no missing or extra name, one copy of each, and every MD5 and size matches (95.63 GB).
- Earlier, the final audit of the first 47 parts matched 47 of 47.

**Host cleanup.**
- **Cancelled zips:** the two zips the Drive app built and then cancelled (19 GB) were deleted from the host after their parts verified. A note where they were says where they are on Drive.
- **New batch:** the 16 verified parts' copies went through the removal gate: 12,794 removed, 1 held, because its surviving copy changed since the audit.
- **Disk space:** those copies total 36.91 GB, but free space rose by only about 2.5 GB, and the data volume has no snapshots. They most likely shared storage blocks with their originals, so they took little real space.
- **Total so far:** 270,230 quarantined copies removed. 1,031 small unconfirmed files stay locked.

**Critical path:**
1. The last 4 parts verify, the gate removes their copies, and Drive is re-checked.
2. Judging takes its turn, then finalize.

## Update 6 (2026-12-09 17:42 America/Detroit): uploads complete

**Drive.**
- All 68 parts are verified.
  - The last 4 parts of the new batch verified on 2026-12-08 between 15:13 and 20:00.
  - One extra part holds a single file: the gate kept it, so it was zipped again on its own.
- The final checks agree:
  - the organize check found 68 of 68 parts in the folder, 0 duplicates and 0 stray copies;
  - the Drive API listing matches the ledger for 68 of 68 parts by MD5 and size;
  - the folder also holds the 4 restore-kit files (README, manifest, restore script, restored list), each byte-identical to its local copy.
- The folder holds 130.72 GB.

**Host.**
- The last parts' copies went through the gate: 13,033 removed. In all, 283,263 quarantined copies have been removed.
- 1,032 files (4 MB) stay in the quarantine: 1,031 locked unconfirmed files and 1 whose original changed.
- **Correction to Update 5:** the small rise in free space was APFS freeing deleted files' space late, not clones. Free space is now 62 GB, up from 11 GB, after the removals and a reboot.

**Text near-duplicates: done.**
- qwen judged all 1,876 pairs. llama gave 1,104 second opinions.
- Finalize moved 0 files: no pair met every rule (both models agree, confidence at least 0.8, nothing sensitive, at least 98% of the text in the kept file).
- 2,128 items are listed for a human look; 1,306 of them are image near-duplicates, which are never moved automatically.

**Model-server wedge (found by a peer session, fixed in this lane).**
- What happened:
  - The judge ran the 70B at a 12,288-token context.
  - Right after its turn, the other workflow asked for the same weights at 32,768.
  - Ollama's runner swap timed out six times and held both of that workflow's batches for about 22 hours, until a restart.
- The fix:
  - The judge now uses the other workflow's own 70B tag with no context override, so the host has one context size for the 70B.
  - The judge also unloads any other model before handing the turn back.

**Remaining (owner):**
- The Drive upload token expires around 2026-12-13. Renew it only if Drive work continues.
- Review list and locked files: owner's call.
