# INTEGRATION MANIFEST — ChatGPT VM into `/workspace/GbotAR0/` (2026-12-19)

- **Date:** Saturday, Dec 19, 2026 (10:24 AM EST)
- **Mode:** `WRITE_FORWARD` (zero deletions; raw provenance preserved untouched at `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/`)
- **Source Scope:** Parts 01–07 of `CHATGPT VM as of 12-18-26 2.zip` (`curated/` tree; Part 08 of 09 was a 249-byte Azure `InvalidRange` error page in the original export, so Part 09 remains unrecoverable until a clean Part 08 is supplied).
- **Coordination Note Honored:** Per Dec 19, 2026 coordination note to avoid a write race with the separate master playable builder of `/workspace/GbotAR0/SOP-Working-With-Edgar.md`, our ChatGPT-VM Working-with-Edgar distillation was staged at `/workspace/GbotAR0/docs/contracts/ollama-synthesis/SOP-Working-With-Edgar.chatgpt-vm-draft.md`.

---

## 1. Pre-Merge Backups (`backups/pre-chatgpt-vm-merge-2026-12-19/`)

| Original File | Backup Path | SHA-256 (Pre-Merge Backup) |
|---|---|---|
| `INDEX.md` | `backups/pre-chatgpt-vm-merge-2026-12-19/INDEX.md` | `2575d7b8eb6c94547052c52f70dbcc8b8bbf57f26907a05c56921d9b1328b6f8` |
| `README.md` | `backups/pre-chatgpt-vm-merge-2026-12-19/README.md` | `a921b7e82bad190f0d0ef35be8164f07e85719cf418d210683d7529f59bea0dc` |
| `SOP-Agent-and-Subagent-Activity-Logs-and-Reflections.md` | `backups/pre-chatgpt-vm-merge-2026-12-19/SOP-Agent-and-Subagent-Activity-Logs-and-Reflections.md` | `6cf86fa1907eedf938526c0422b5fd98e1347b2095dd80478359fc8be8645828` |

---

## 2. Verified Destination Map (Post-Merge Counts & Sizes)

| Destination Path | Files | Size (MB) | Contents & Operational Boundary |
|---|---:|---:|---|
| `topology/chatgpt-vm-2026-12-18/` | 927 | 11.22 | Tree3, AEN triad, PEACH root coreader v1.3, Rhizomic sync relay v1.0–v1.2, Inbox Symphony |
| `sectors/candidate-reference/` | 847 | 6.29 | 14 Sector 9–16 packages + `README.md` (**CANDIDATE-REFERENCE ONLY — not active daemons**) |
| `docs/contracts/` | 708 | 10.33 | `INDEX.md`, WRITE_FORWARD contract, L0–L5 planning, Six-Agent Synchrony Decision Note, owner work orders, `ollama-synthesis/` |
| `runbooks/chatgpt-vm-2026-12-18/` | 543 | 3.48 | `README.md`, PEACH watchers v1–v1.2, CUR0 Three-Root, FORK_A custody sequence, 24 Codex steering prompts |
| `memory/working-with-edgar/` | 58 | 8.82 | Owner Corrections Matrix, `ANIMA_MASTER_TASKS.md`, Dec 13 Hölderlin call notes, `anima_delivery/` |
| `rhizome/chatgpt-vm-2026-12-18/` | 92 | 11.94 | Rhizomic Atlas, `AGNG2_TET_HOLO`, chapters, dialogue addenda, `anima_recovered_sources` |
| `catalogs/chatgpt-vm-2026-12-18/` | 599 | 203.62 | Single-copy `corpus17_analysis`, `98f24126f055`, `agng_work`, `seed_analysis`, `seed_extracted` (zero duplication) |
| `scripts/chatgpt-vm-tools/` | 591 | 19.32 | Curated ChatGPT VM scripts + `ollama_merge_synthesizer.py` |
| `apps/claude-backend-bridge/reference/` | 240 | 1.06 | Claude-Architect/Codex-Executor bridge + C0 Owner Mobile Auth/Executive bridge references |
| **TOTAL INTEGRATED** | **4,605** | **276.08** | Verified on disk |

---

## 3. Rewritten Root & SOP Files (Post-Merge SHA-256)

| File | Status | SHA-256 |
|---|---|---|
| `/workspace/GbotAR0/INDEX.md` | `COMPLETE` (existing sections preserved + ChatGPT VM integration map appended) | `2660f11e6d2aaf48a0a1bf91981e6c7be976e8674dddfbb1e573dc3835d59e26` |
| `/workspace/GbotAR0/README.md` | `COMPLETE` (existing sections preserved + integrated architecture table appended) | `43d1d8f5f1876930b86247204e732f7474883da06ae8171432b3d5e8fe3b248b` |
| `/workspace/GbotAR0/SOP-Agent-and-Subagent-Activity-Logs-and-Reflections.md` | `COMPLETE` (upgraded with inherited `SOP-Working-With-Edgar.md` 5-truth & WRITE_FORWARD rules) | `eb425badd3ac7e14c0211ab9084fb0fe87b748f3686986c784ee764340cf0394` |
| `/workspace/GbotAR0/docs/contracts/ollama-synthesis/SOP-Working-With-Edgar.chatgpt-vm-draft.md` | `COMPLETE` (staged draft for master playable `SOP-Working-With-Edgar.md`) | `81e051f433a0c1843c50406164381bb5462550f2c98c922744df459f9bc6288d` |

---

## 4. 80/20 Ollama Synthesis Telemetry

- **Runner Script:** `/workspace/GbotAR0/scripts/chatgpt-vm-tools/ollama_merge_synthesizer.py`
- **Full Telemetry JSON:** `/workspace/GbotAR0/docs/contracts/ollama-synthesis/telemetry.json`
- **Active Ollama Hosts Used:**
  - **MacBook Air (`http://100.85.12.105:11434`, Apple Silicon, `qwen2.5:3b`):** 5 completed synthesis calls (`01`, `02`, `03`, `05`, `07`), 15,625 prompt tokens → 4,820 completion tokens (278.90 s total).
  - **Box VM (`http://127.0.0.1:11434`, local Ollama v0.40.19 CPU, `qwen2.5:0.5b-registry`):** 1 completed synthesis call (`09-box-working-with-edgar-checklist`), 569 prompt tokens → 320 completion tokens (53.18 s).
- **Offline Hosts at Execution Time:** Mac Studio (`100.82.160.85`, `user-bridge` MCP unreachable) and Mac Mini (`100.127.206.115`) were offline on Tailscale.
- **Fallback Note:** Box VM CPU timed out on `qwen2.5:3b` at 16k context (consistent with `SOP-OllamaDefault.md` §4), so heavy 12k–16k context synthesis ran on MacBook Air GPU while CPU-tuned Box tasks used `qwen2.5:0.5b-registry` at 2k context; Sector 13–16 and Runbook READMEs were verified directly from disk headers.
- **Totals:** **6 completed Ollama synthesis calls · 21,334 tokens processed (16,194 prompt + 5,140 completion) · 332.08 s local Ollama compute.**

---

## 5. Security & Secret-Scan Verification

- **6 Flagged Test-Key/Signing Files Present:** **0** (`lifecycle.test.mjs`, `policy.test.mjs` in both C0 mobile bridges; `signing.mjs` and `ceremony.test.mjs` in Sector 10 remain excluded).
- **Private Keys / API Secrets Found:** **0** (3 regex matches on `sk-` in `CUR0_*_WORK_ORDER.schema.json` were verified to be harmless JSON Schema string identifiers containing `task-...`, not credentials).

---

## 6. 500-Page Canon & Cosmos Verification

- **Rolling Sync (`bin/sync-activity-logs.py`):** Scanned 22 directories / 52 matching log & reflection files; appended 2 new/changed files → Cosmos `gbotar0-500p-canon-1` block 4 (`action 622333f481e83584…`, `doc baf0d9911200ca3d…`).
- **Two-Way Bridge (`bin/canon-bridge.py write`):** Appended `[2026-12-19 10:23 ET] GbotAR0 - ChatGPT-VM-Integration-2026-12-19` (`sha256=a6da0552fb20d129dbd01c971fcaf1113d88300af77e6d5af965b73dcc67051e`) into `UPDATES-ROLLING.md` (`COMBINED-500P-SUMMARY-2026-12-18.md` unchanged, `00-Olympus/cosmos/cosmos-ledger.jsonl` untouched).
- **Cosmos Verification (`bin/verify-cosmos.py`):** **`VALID`** (`chain_id: gbotar0-500p-canon-1`, 9 entries, height 4, parent anchor `gbotar0-cosmos-1` seq 95 `VALID`).
- **Git Commit (`500p-summary-playable/`):** `8747054` (`chore(canon): anchor ChatGPT VM 2026-12-19 WRITE_FORWARD integration and rolling activity sync`).

---

## 7. Disk Space on `/workspace`

- `/dev/vdb`: **188G total · 118G used · 61G available (66% used)**.
