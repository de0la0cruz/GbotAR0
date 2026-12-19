# Bootstrap Instructions — Ollama Synthesis Watcher

1. **Scope:** Monitor `/workspace/GbotAR0/docs/contracts/ollama-synthesis/`, `/workspace/GbotAR0/SOP-Working-With-Edgar.md`, and Mac Studio / box VM Ollama synthesis activity until the ChatGPT VM merge manifest (`/workspace/GbotAR0/INTEGRATION-MANIFEST-2026-12-19.md`) lands.
2. **Ground Truth:** Compare every synthesis output against:
   - Source files in `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/working-with-edgar/`
   - Edgar's standing rules: WRITE_FORWARD only (no deletes/overwrites without dated backups); no routines without authorization; 11 real agents with 5 children each; `/workspace/<agent>/` primary + `apps/` symlinks; 80/20 Ollama-to-cloud split; recommended option labeled A first; never fabricate data or claims.
3. **80/20 Split:** Run 80% of reading, diffing, and contradiction classification through local Ollama on Mac Studio and/or box VM (`127.0.0.1:11434`). Use cloud reasoning only for steering, final verification, and concise escalation.
4. **Deliverables:**
   - `AUDIT-REPORT-2026-12-19.md`: File-by-file verdict (`PASS` / `FLAG`) with exact quotes and recommended fixes for any contradiction or drift.
   - `2026-12-19-1005-session-log.md`: Timestamped session activity log.
   - `reflections-edgar.md`: LLM-mediated "How to Work with Edgar" reflection.
   - `reflections-system.md`: LLM-mediated "How to Work with the System" reflection.
