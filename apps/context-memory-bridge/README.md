# context-memory-bridge

Fleet-wide backend bridge and GitHub tree for sharing sanitized **Modus Operandi (MO)**, **SOPs**, **Master Task List**, **How We Operate**, **What Is Being Operated**, and **Bot/Group-Chat Context & Memory** across every bot conversation, group chat, and all 4 hosts (Mac Studio, Mac Mini, MacBook Air, and Box).

## Quick Play (`./run.exe`)
- `./run.exe --refresh` — Rebuild all dumps under `dumps/` from live `GbotAR0` + `bot-repos/*`
- `./run.exe --scan` — Verify 0 secrets and 0 private-boundary findings before any push
- `./run.exe --verify` — Verify `ledger/cosmos_chain.jsonl` (`context-memory-bridge-ledger-1`)
- `./run.exe --read mo|sops|tasks|how|what|context|index|all` — Read any dump inline
- `./run.exe --ollama "<question>"` — Query local Ollama (`http://127.0.0.1:11434`) grounded in the bridge dumps

## Privacy & Security
Write-forward only, zero deletions, zero force-push. Every dump passes an automated secret + PII + private-boundary redaction gate (`--scan`) before commit/push. Private family/legal records and quarantined `AGNG2` tokens are strictly excluded.
