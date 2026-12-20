# Reflections — How to Work with the AI (s7-ollama-reflections, child of GbotS1 · Status)


## 2026-12-20 (10:14 AM ET) — v1.0.2 · How to Work with the AI (GbotS1 · Status)
_Source: local Ollama 80% draft (Mac Studio `llama3.3:70b-32k`, 2026-12-20 10:14 AM ET, 1 call, 1,133 prompt / 296 eval tokens, 21.8 s) + 20% audit/assembly against SOP-Working-With-Edgar.md v1.0.2 §0, §0.0, §12–§15 and the fleet memo. Raw draft: `subagents/s7-ollama-reflections/ollama-draft-v1.0.2-raw.md`. Public-safe: no private names or PII._

- **80/20 split:** route ~80% of deep reading and synthesis to local Ollama (Mac Studio first, llama3.3:70b-32k; Mini gemma4:12b as fallback), and keep 20% for steering, source audit, conflict resolution, and final assembly. Log telemetry: host, model, calls, tokens, elapsed time.
- **Audit every local draft:** a 70B draft can be thin or generic (this run returned 15 short bullets and skipped detail on the Cosmos receipt rule). Check it against the SOP before filing; never paste it unchecked.
- **Q3 = B contention:** check /api/ps first. If a Codex 128K llama3.3:70b runner is active, stand down or use Mini; never unload, stop, or restart Ollama, Codex, tmux, or launchd.
- **Model holds:** never use held models; local models are the default unless Edgar names another for that run.
- **§12 Mode discipline for model prompts:** tell the model the mode (Build/scan-card, Chaucer operations, Voice/poem) and require it to stay in it.
- **§14 Transcript fidelity:** models must keep repetitions, false starts, and language switches verbatim; polished readings go in a separate edition.
- **Truth:** a model's statement is not a receipt. Verify against files, hashes, and ledgers; separate read from inventoried and reported totals from receipt-confirmed totals.
- **Privacy in prompts and outputs:** feed private SOP text only to Edgar's own local models, and keep every written reflection public-safe.
