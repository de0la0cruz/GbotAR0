# Slice 03 — Mac Mini read-only audit (3-week sweep, Nov 27 – Dec 18, 2026)

- Host: Edgars-Mac-mini.local (user edgardelacruz), audited Fri Dec 18 2026, ~9:42–9:45 AM ET
- Scope: read-only. Nothing deleted, changed, or signaled. No recursive scans of iCloud Drive, ~/Library/Mobile Documents, ~/Desktop, or "Desktop - Edgar's ...". Running processes were only observed with `ps`/`launchctl list`.
- Uptime at audit: 3 days 13 h; load averages 11.30 / 5.85 / 4.42

## 1. Git repos (non-iCloud, under ~)

**At the requested depth (maxdepth 2, excluding Desktop and Library): no git repos found.** ~ itself is not a repo.

Just one level deeper (depth 3), four repos exist. Listed for completeness:

| Repo | Remote | Commits since Nov 27 | Detail |
|---|---|---|---|
| ~/GbotAR0-incoming/gbotar0-gar52 | github.com/de0la0cruz/GbotAR0.git (main, in sync with origin/main) | 2 | Dec 2 9:40 AM ET: docs adding the GbotQ1 Queue Manager sub-app (queue state, SOP register, context dump, SOP-GitTreeArchitecture). Dec 2 9:47 AM ET: docs adding the GbotS1 Status Monitor sub-app (chat transcript, profile/settings, Library Pages). |
| ~/tmp/host-split-20261209 | none | 1 | Dec 9 10:34 AM ET: "Record Mac Mini Ollama probe and assigned lanes" |
| ~/.codex/memories | none | 1 | Dec 18 8:47 AM ET: "Initialize Codex git baseline" (Codex-internal) |
| ~/.codex/memories_v2 | none | 0 | Codex-internal, no commits in window |

Takeaway: the Mini holds very little git history of its own. It mostly received transfers and staging bundles rather than committing work, so most Mini activity has to be inferred from folder contents (below).

### Supporting evidence: home-folder items touched in the window (top level only, mtime; Desktop/Library excluded)
Grouped by the requested priority tiers:
- **P1 Productions (videos/series):** `Lessons-101-video/` (Dec 7), `Pornotheology-Threads-Resume/` (Dec 6), `fotosfam-20261217/` (Dec 17), `ff28-screens/` (Dec 16), `ff-mini-*.png` / `ff-mom-run-id.txt` (Dec 9, Fotos-Fam runs on the Mini), `ff-relocation/` (Dec 3), `fotos-fam-v222-delta.tar.gz` (Dec 3), `Movies/` (Dec 11).
- **P2 Applications:** `GbotAR0-incoming/` (Dec 2, GbotS1/GbotQ1 sub-app docs), `AGNG-Posting-App/`, `EdgarApplications/` (Dec 1), `agng-review/`, `vmx/`, `vmx-work/`, `linkml-projects/` (Dec 2), `ecops-upgrade-t22u/`, `ema2-staging/`, `gbotar0-merge-scratch/`, `gbotar0-snapshot-xfer/` (Dec 3), `wf/`, `wf-macpkg*.tar`, `sync-work/`, `capp0-cursor-watch-tmp/` (Dec 4), `agng2-mirror-bundle-2026-12-09*.tgz` + `studio-manifest-2026-12-09*.json` (Dec 9, ag-ng-2 mirror sync), `pps-9946e3e.bundle` (Dec 10), `agng2-sync-20261211/` (Dec 11), `relay-work/` (Dec 16–18).
- **P3 Miscellaneous (infra/Ollama/staging):** `gbotq1-ollama-test/` (Dec 2), `ollama-fleet-workers/`, `ollama-workers-bundle.tgz`, `gar82-discerner-pkg.tgz` / `gar82-install-discerner.sh` (Dec 3), `ollama-fix-2026-12-04/`, `consol-staging-2026-12-03/`, `gar87-staging/`, `GrokBot-Staging/`, `Backups/` (Dec 13), `ollama-pull-20261214.log` (7.9 MB) and `ollama-pull-qwen3-resume-20261214.log` (5.2 MB) (Dec 14), `mini-session-links/` (Dec 14), `terminals/` (1,939 entries, Dec 18), `agent-tools/` (Dec 17).
- **P4 Jobs & meetings:** `edgar-delacruz-resume-updated.pdf`, `edgar-delacruz-cover-letter.pdf`, `starone-attach/` (Dec 1). Listed only for completeness.

## 2. ~/relay-work/

| Entry | Modified (ET) | Contents |
|---|---|---|
| boot/ | Dec 16 8:29 AM | bin/: mesh-boot-check (+ .bak-20261216), ollama-logterm, ollama-warm. launchd/: com.gbotar0.ollama-logterm.plist, com.gbotar0.ollama-warm.plist. logs/: ollama-warm.log (29.9 KB, last write 9:39 AM today), ollama-logterm.log |
| relay-chat/ | Dec 16 11:21 AM | relay-chat.py, INSTRUCTIONS.md, logs/chat-20261216.jsonl (842 B, single short session) |
| final-500p-mini-out/ | Dec 18 9:08–9:42 AM | Backward half of the 500-page summary run (see below) |

ollama-warm.log checks every 10 min and reports "ok gemma4:12b already resident (keep_alive -1) server 0.33.0". ollama-logterm.log says it skipped on Dec 16 because a tail of the Ollama log was already running; that `tail -F` is still running.

### final-500p-mini-out/ progress
- manifest.json (created Dec 18 9:09 AM ET): source is the box file `/workspace/GbotAR0/Chaucer/70b-reading-2026-12-16.md` (425,801 words, 786 chunks, 57 files), split into 50 sections of about 3,500 words each. Target is 500 pages / 150k–200k words. Split: forward S001–S025 on the box Grok TUI; **backward S050–S026 on Mini gemma4:12b**. The halves meet at a fixed S025/S026 boundary. The Mini's range is 25 sections, about 212,762 source words.
- sections/: all 25 source sections S026–S050 are present (about 52–59 KB each).
- transfer/: mini500p.tgz (330 KB) and mini500p.b64 (441 KB), the package delivered at 9:10 AM.
- run_mini_backward.py: model gemma4:12b on 127.0.0.1:11434, range 50→26, about 1,250-word windows, 3 tries with backoff, lock file, redaction of secrets and child name.
- **Completed sections: 3 of 25**
  - S050 done 9:20 AM: 3,569 words, 8 windows
  - S049 done 9:30 AM: 3,601 words, 10 windows
  - S048 done 9:39 AM: 3,631 words, 9 windows
  - S047 in progress: 3 of 9 windows done at 9:42 AM
- Pace: about 580–604 s per section (roughly 9.7 min). **ETA for the remaining ~22 sections: about 3.5 h, so roughly 1:15 PM ET**, if the pace holds.
- Quality note: many windows ended with done_reason "length", meaning the model hit its output-token cap. Those windows may be cut off mid-thought, so they are worth checking when the outputs are reviewed. No errors or retries appear in backward.log.

## 3. Running services (observed only)

| Service | PID | Up for | Notes |
|---|---|---|---|
| ollama serve (Homebrew 0.33.0, launchd sh.brew.ollama) | 16703 | 3 d 3 h | llama-server child 76885 (2 d 1 h) |
| ollama run gemma4:12b (interactive session) | 8975 | 2 d 18 h | |
| ollama-tandem (tandem_server.py, launchd local.edgar.ollama-tandem) | 10302 | 2 d 18 h | |
| run_mini_backward.py | 19312 | ~32 min | started 9:10 AM, backward.lock present |
| muse-agent-mcp-bridge server.py (iCloud "Edgar's AI Apps") | 5634, 92298, 95572 | ~2 d 18 h | 3 instances running |
| wf MCP HTTP server (launchd com.gbotar0.wf-mcp) | 77322 | 2 d 1 h | lives under Desktop - Edgar's Mac mini; not scanned |
| Codex desktop app + app-server / exec-server / code-mode-host | many | up to 3 d 1 h | helpers: computer-use MCP, node mcp/server.mjs, graphify-mcp |
| discerner (launchd com.edgar.gbotar0.discerner) | 8411 | — | |
| ollama log tail (-F /opt/homebrew/var/log/ollama.log) | 70021 | 2 d 1 h | |

launchd notes: com.gbotar0.ollama-warm and com.gbotar0.ollama-logterm show no PID between runs (warm exits 0; it runs on an interval). **com.gbotar0.aen-attest shows last exit status 127** (command not found), so that job is failing to start.

Ollama models on the Mini: `gemma4:12b` (8.0 GB) and `qwen2.5-coder:7b` (4.7 GB). Loaded now: gemma4:12b, 1.8 GB, 100% GPU, context 4096, keep_alive Forever. This matches the standing rule that the Mini keeps only gemma4:12b plus its existing qwen2.5-coder; no 7B Llama is present.

Anomaly: two `shasum -a 256` processes over `state/LAST_CHASE_DIGEST.*` files have been running for about 2 d 48 min. They look stuck or very slow, which may be adding to the load. They were left untouched.

### Disk
```
/dev/disk3s5   460Gi   381Gi   39Gi   91%   /System/Volumes/Data
```
The Mini has 39 GiB free (91% used). That is comfortable but worth watching.

## Summary for master list
- P1: the Mini is currently the backward worker for the 500-page Chaucer/70B reading summary (3 of 25 sections done, ETA about 1:15 PM ET). Earlier in the window it hosted Fotos-Fam runs and staging (Dec 3–17), Lessons-101-video (Dec 7), and Pornotheology Threads resume (Dec 6).
- P2: GbotS1/GbotQ1 sub-app docs (Dec 2), ag-ng-2 mirror/sync (Dec 9–11), mesh boot/relay-chat tooling (Dec 16).
- P3: Ollama fleet workers, fix and pulls (Dec 2–14), tandem/bridge/MCP services kept running.
- Issues: aen-attest launchd exit 127; long-running shasum processes; some summary windows were cut off by the token cap.
