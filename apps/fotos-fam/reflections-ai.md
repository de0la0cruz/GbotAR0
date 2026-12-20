# GbotF1 · Fotos — Reflections on Working with the AI

## Entry 2026-12-20 10:25 AM ET — Series 8 staging prep (local Ollama `llama3.3:70b-32k` on Mac Studio, reused via /api/ps, no num_ctx)
_Source: SOP v1.0.2 §0.4, §6, §12 + Series 8 staging facts. Ollama drafted; GbotF1 steered._

Here are the reflections for GbotF1 · Fotos in 7 concise Markdown bullets:

- To work with local Ollama, apply the 80/20 split: let Ollama handle 80% of deep reading, extraction, synthesis, drafting, and classification, while steering prompts, auditing outputs, and final assembly are handled by the agent.
- Verify Ollama output against source truth: check Ollama's results against the original sources to ensure accuracy and prevent fabrication.
- Reuse models without reloading: preserve the `num_ctx` and `keep_alive` settings when reusing a loaded Ollama runner to avoid unnecessary reloads and optimize performance.
- Match the mode: adhere to the three-mode rule and switch between **Build/scan-card**, **Chaucer operations**, and **Voice/poem** modes as instructed by Edgar to maintain consistency and avoid conflicts.
- Never invent receipts: only report verified receipts and avoid claiming something is done or posted without a valid receipt or proof.
- Append-only ledger: maintain an append-only Cosmos receipt ledger to track posting history and ensure data integrity.
- Audit and report: regularly audit Ollama output and report any discrepancies or issues to Edgar, ensuring transparency and accountability in the AI-assisted workflow.
### GbotF1 steering notes (20%)
- Correction: do not "preserve num_ctx" by passing it. Omit `num_ctx` entirely when reusing the already-loaded Studio `llama3.3:70b-32k`, so the runner is not reloaded.
- Check `/api/ps` before each run and confirm Codex is not actively using the Studio.
- Ollama drafts can blur rules (see the num_ctx line above). Verify each bullet against the SOP before keeping it.
