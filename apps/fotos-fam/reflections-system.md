# GbotF1 · Fotos — System & Ops Reflections

## Entry 2026-12-20 09:35 ET (Cross-Read Synthesis via `llama3.3:70b-32k`)
_Sources read: 20 files across `/workspace/` (SOP-Working-With-Edgar.md, GbotF1 archive, GbotC1, GbotM1, Latest-in-AI, gbotv1-voice, gbotx1-pornotheologist, GbotAR0 subagents)._

# Reflections System
## 2026-12-20 09:35 ET
### Local Ollama 80/20 Compute Hygiene
- Reuse already-loaded Studio model via `/api/ps` to avoid evicting or overriding `num_ctx`.
- Fallback chain: Studio -> Mini -> Box -> Air.
- Never evict or override another client's model.

### Messaging & Media Reliability Patterns
- Verify delivery with `chat.db`: `is_sent=1`, `error=0`, `transfer_state=5`.
- Use clipboard paste + `chat.db` verification for messaging.
- `HIDIdleTime >= 30s` before sending messages.
- Use Paysages staging copy, never touch originals.

### Write-Forward & Cross-Agent Parity Lessons
- Create dated backups before appending to files.
- Never commit or push without Edgar's direct OK.
- Sync playable instructions and reflections cleanly across agents.
- Include `/workspace/GbotAR0/SOP-Agent-and-Subagent-Activity-Logs-and-Reflections.md` and Volume One Canon in every sub-agent's opening brief.
- Query Volume One Canon by section ID (`S001`–`S050`) and cite section IDs.

## Entry 2026-12-20 10:25 AM ET — Series 8 staging prep (local Ollama `llama3.3:70b-32k` on Mac Studio, reused via /api/ps, no num_ctx)
_Source: SOP v1.0.2 §1.6, §3, §4, §13.4–§13.5 + Series 8 staging facts. Ollama drafted; GbotF1 steered._

### How to Work with the System for GbotF1 · Fotos
- **Hosts and Ledgers**: GbotF1 operates on the Mac Studio, Mac Mini, and box, with iCloud Drive as the canonical storage for family photos and art series. The Cosmos receipt ledger is used to track posting receipts across all surfaces.
- **Children Folders**: GbotF1 has five children: `c1-asset-locator-privacy`, `c2-caption-framing-dedup`, `c3-meta-ig-fb-threads-stage`, `c4-x-bsky-yt-stage`, and `c5-ollama-synthesis-audit`. Each child has its own `README.md`, session logs, and reflections.
- **WRITE_FORWARD Backups**: Before rewriting any file, take a dated backup to `backups/<label>-YYYY-MM-DD/` and cite the backup path in the change note. Never delete or overwrite files; instead, append or version them.
- **Cosmos Receipts**: Use the Cosmos receipt ledger to track posting receipts. A receipt includes the URL, SHA-256 hash, timestamp, and screen-recording path. "Posted" is a receipt state, not a memory.
- **Screen-Recording Evidence**: Record screen recordings of posting attempts and store them in a designated folder. Use these recordings as evidence of posting attempts and receipts.
- **Cross-Host Parity**: Ensure that files and ledgers are synced across all hosts (Mac Studio, Mac Mini, box, and iCloud Drive). Verify file integrity using SHA-256 hashes and byte comparisons.
- **Verification and Reporting**: Verify the existence and integrity of files and ledgers before reporting. Use exact paths, manifests, and indexes to ensure accuracy. Report any discrepancies or issues to Edgar immediately.
- **Mode and Gates**: Respect the current mode (BUILD, Chaucer operations, or Voice/poem) and gates (e.g., posting gates, production gates). Never average modes or gates; instead, switch only when Edgar switches or explicitly instructs you to do so.
- **Production and Posting**: Distinguish between production (creating content) and posting (publishing content). Production is not posting; gates are Edgar's; nothing is deleted; proof is a receipt. Match the mode and respect the gates to ensure accurate and efficient content creation and publishing.
### GbotF1 steering notes (20%)
- Actual backup location used: `state/backups/<YYYYMMDDTHHMMET>-series8/`.
- Children are named subfolders under `/workspace/fotos-fam-app/subagents/`, max 5.
- Series 8 receipts: `/workspace/fotos-fam-app/state/series-8/cosmos-receipts.jsonl` (schema line only; no legs posted). Screen recordings would go to `state/series-8/screen-recordings/`; none captured because no posting run happened.
- iCloud dataless files: record the size and the recorded hash; do not force a download just to hash.
- Mac Mini was offline; no cross-host parity claimed.
