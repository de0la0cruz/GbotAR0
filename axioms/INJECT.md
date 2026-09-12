# Inject / Mini access

1. Write packet on disk first.
2. Short local `dev send` — that is a **spool** (inbox write). It does not move the agent.
3. Type the same outbox TTY (`tty-inject`, `also_inbox=false`). Tail must confirm. typed ≠ ExecutionReceipt.
4. Do not escalate Auto-review approve-once cards for Mini `dev send`.
5. Prefer existing panes; reuse desktop CU panes (Codex→Grok→Claude).

See `axioms/SPOOL_IS_NOT_A_MOVE.md`.
