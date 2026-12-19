# GbotB-Mini-Mirror-Disk — activity log, Fri Dec 18, 2026 (America/Detroit, ET)

Task: Task B — restart the Mac Mini mirror export cleanly (skipping .venv) and do a read-only box disk cleanup review.
Authorized by Edgar at [t4574u] ("A and B, start two agents for that task...").

## Timeline
- **08:49 ET** Started. Box: /workspace and /home/box are the same filesystem (/dev/vdb), 4.6G free of 125G (97% used), above the 1.5 GB floor.
- **08:49 ET** Mac Mini (machineId ec55850d-8914-40e2-afb3-bdf0e8476172) reached through its device shell. Data volume has **39 GiB free** of 460 GiB (91% used), above the 5 GB floor.
- **08:50 ET** Found how the export works: \`bin/gbotar0 mirror-export --full\` runs \`tar czf <Desktop>/GbotAR0-mirror.tgz GbotAR0\` from the parent folder. It excludes only \`GbotAR0/var/*.tgz\` and \`._*\` files, so it includes \`.venv\`. Before the tar it writes \`GbotAR0/state/mirror/EXPORT_RECEIPT.json\` with \`export_sha: null\`, and it pins the sha only after tar finishes.
- **08:50 ET** The Dec 16 run: receipt \`exported_at\` is 2026-12-16T14:45:12-05:00 and \`export_sha\` is still null. The partial \`…/Desktop - Edgar's Mac mini/GbotAR0-mirror.tgz\` (iCloud Drive) is 457,383,310 B, last modified **2026-12-17 17:35:38 ET**. Mini process snapshots show pid 62022 (\`bash bin/gbotar0 mirror-export --full\`) still alive on Dec 17 at 16:18 and 17:12 ET. So the run started Dec 16 at 2:45 PM and stopped around **Dec 17** 5:35 PM ET, after roughly 27 hours.
- **08:51 ET** Checked the partial without changing it: \`gzip -t\` passes, and \`tar tzf\` exits 0 with 8,169 entries. The last entry is \`GbotAR0/lib/wf/.venv/lib/python3.12/site-packages/attr/__pycache__/\`. The archive stops partway through \`lib\` and has none of the later folders (memory, receipts, state, transcripts, var, ...). 1,970 of its entries are inside \`lib/wf/.venv\`. The source tree lives on iCloud Drive.
- **08:51:43 ET** Started a clean dated export that writes to a new local (non-iCloud) file and leaves the old partial alone:
  - Script: \`~/.gar0-mirror-work/export-20261218/export-clean-20261218.sh\` (new file; no existing script edited)
  - Command: \`COPYFILE_DISABLE=1 tar czf ~/.gar0-mirror-work/export-20261218/GbotAR0-mirror-clean-novenv-20261218.tgz --exclude='GbotAR0/var/*.tgz' --exclude='GbotAR0/._*' --exclude='GbotAR0/**/._*' --exclude='.venv' --exclude='*/.venv' --exclude='*/.venv/*' --exclude='venv' --exclude='*/venv/*' --exclude='__pycache__' --exclude='*/__pycache__/*' --exclude='.pytest_cache' ... --exclude='node_modules' ... --exclude='.mypy_cache' --exclude='.ruff_cache' GbotAR0\`, run with nohup from the iCloud Desktop parent folder.
  - PIDs: wrapper bash **11652**, bsdtar **11667**.
- **08:53 ET** The output was only 860,160 B and tar was at 0% CPU. \`lsof\` showed bsdtar holding open the iCloud file \`GbotAR0/.MIRROR.json.from-box-home\`. **This was my mistake:** the source was the iCloud Drive tree, which breaks the standing rule against recursive scans or tars over iCloud Drive / Desktop.
- **~08:54 ET** On the parent's steering message, sent SIGTERM to **only** PIDs 11667 and 11652. Both exited, and no tar or export process is left on the Mini. The incomplete output \`~/.gar0-mirror-work/export-20261218/GbotAR0-mirror-clean-novenv-20261218.tgz\` (1,658,880 B) was **kept, not deleted**. The Dec 16 partial is unchanged (457,383,310 B, 2026-12-17 17:35:38 ET), and its receipt is unchanged.
- **08:54 ET** Looked for a local, non-iCloud GbotAR0 on the Mini. \`~/GbotAR0\` and \`~/Desktop/GbotAR0\` do not exist (\`~/Desktop\` is a real local folder with no GbotAR0). The other folders named GbotAR0 are not usable copies:
  - \`~/Backups/GbotAR0\`: empty
  - \`~/consol-staging-2026-12-03/relay-stage/GbotAR0\`: 2 entries, no app.json
  - \`~/Library/Application Support/GbotAR0 Scheduler/discerner-runtime/GbotAR0\`: 1 entry, no app.json
  - **Conclusion:** the Mini's canonical GbotAR0 is on iCloud Desktop (\`~/Library/Mobile Documents/com~apple~CloudDocs/Desktop - Edgar's Mac mini/GbotAR0\`). That is the likely reason the Dec 16 export crawled and stalled. It should not be tarred recursively again until there is a local copy, or Edgar decides to download the iCloud folder.
- **08:55 ET** Mini protected processes checked and untouched: \`ollama serve\`, \`ollama run gemma4:12b\`, Codex processes, and launchd jobs. No SSH settings, known_hosts, or authorized_keys were touched.
- **08:52–08:56 ET** Did the read-only box disk inventory and wrote the cleanup proposal. **0 bytes deleted.**

## Mini mirror export result
**Not completed.** The clean export was stopped on purpose because its source is on iCloud Drive. There is no sha256 for a finished export. Next step needs Edgar's decision: make a local non-iCloud copy of Mini GbotAR0, or approve reading the iCloud tree (which may download cloud-only files).

## Box disk summary
- Free on /workspace: 4.6G (4,868,329,472 B), above the 1.5 GB floor.
- A. Superseded v1–v3 consolidated builds plus their manifests: **4,419,581,300 B (4.12 GiB)**. Keep v4 \`/workspace/GbotAR0-consolidated-20261217.tar.gz\` (sha256 verified against its .sha256 file).
- B. Zero-filled Ollama \`-partial\` blobs in \`/home/box/.ollama/models/blobs/\`: **8,394,644,392 B (7.82 GiB)** including sidecars. Each finished blob is present.
- A + B: **12,814,225,692 B (11.93 GiB)**.
- C. Mirror staging, pull-safety, .prev, and stale/stashed items under /workspace/mirrors: **4,707,535,820 B (4.38 GiB)**, needs review.
- A + B + C: **17,521,761,512 B (16.32 GiB)**.
- Other items for review: Chaucer.tgz.part (257,613,125 B), four near-identical venvs (~1.79 GB), an identical 937.6 MB CANON duplicate, caches, and media duplicates.
- **Deletes: 0. Bytes deleted: 0.**

## Files written
- /workspace/GbotAR0/apps/gbotb-mini-mirror-disk/disk-cleanup-review-2026-12-18.md
- /workspace/GbotAR0/daycycle/daily-logs/2026-12-18/GbotB-disk-cleanup-review-2026-12-18.md
- /workspace/GbotAR0/apps/gbotb-mini-mirror-disk/daily-logs/2026-12-18-activity-log.md (this file)
- /workspace/GbotAR0/daycycle/daily-logs/2026-12-18/GbotB-Mini-Mirror-Disk-activity-log-2026-12-18.md (copy)
- On the Mini (new): ~/.gar0-mirror-work/export-20261218/ (script, status, and the stopped 1.66 MB partial)

The sha256 of this log is in the sidecar \`.sha256\` files next to each copy.
Status: finished and stopped cleanly. No subagents were spawned.
