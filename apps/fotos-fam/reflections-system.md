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
