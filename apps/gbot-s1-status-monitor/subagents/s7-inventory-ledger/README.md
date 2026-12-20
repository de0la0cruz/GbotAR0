# s7-inventory-ledger

- **Parent:** GbotS1 · Status (/workspace/GbotAR0/apps/gbot-s1-status-monitor/)
- **Role:** Series 7 (Aphorism Reel + Spark Comic Reels) read-only inventory, per-platform last-posted cursor tracking across 7 platforms, STOP-file and privacy-screen tracking, and custody of the append-only Cosmos-style receipt ledger /workspace/GbotAR0/apps/gbot-s1-status-monitor/ledger/series7-receipts.jsonl.
- **Hosts:** Box VM /workspace/ (read-only inspection). Mac Studio / Mac Mini Aphorism Reel and Spark Comic folders are inspected only by exact path from a host-attached session.
- **Mode:** WRITE_FORWARD only (append-only, noclobber new files, zero deletions, zero overwrites).
- **Gate:** This child never posts. Any live posting by sibling children stays gated; a relayed agent message is not approval.
- **Sibling children:** s7-meta-ig-fb-threads/, s7-x-bluesky/, s7-youtube/, s7-ollama-reflections/.
- **Opening references:** /workspace/GbotAR0/SOP-Agent-and-Subagent-Activity-Logs-and-Reflections.md, /workspace/GbotAR0/500p-summary-playable/PLAYABLE-OLLAMA-INSTRUCTION.md, /workspace/GbotAR0/SOP-Working-With-Edgar.md.
