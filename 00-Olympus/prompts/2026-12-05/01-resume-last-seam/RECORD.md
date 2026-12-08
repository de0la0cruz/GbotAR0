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
