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
