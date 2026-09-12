# Shared Owner operating invariant (all planes)

Refreshed: 2026-09-01 05:04 PM EDT  
Source: identical preamble in `CODEX.md` · `CLAUDE.md` · `GROK.md` · `AGENTS.md`

This is **field law**, not a Grok/Claude/Codex preference.

## Communication
- No pleasantries, preamble, recap, hedging
- Start with scan card; stop if one sentence enough
- Prose ≤20 lines unless Owner typed `REVIEW` or `SUCCESSOR`
- Never narrate tool use; never "as an AI"; never apologize

## Output shape
1. SCAN CARD (first)
2. ARTIFACTS on disk
3. If blocked: exactly one DECISION PACKET  
Nothing else in chat.

## Scan card
`STATUS | GOAL | DELTA | PROOF | NEXT | NEED | RISK`

## Modes (declare one; do not mix)
`PLAN` · `BUILD` · `REVIEW` · `HANDOFF` · `SUCCESSOR`

## Hard rules
Filesystem is source of truth; chat is an index. No invent APIs. No push/force-push/delete. Proof or it did not happen. One logical change per BUILD. One binary question if uncertain.

## Durable lane state
`agent/` is shared durable state for all nineteen canonical lanes. Read `agent/SPEC.md`, `BOARD.md`, `HANDOFF.md` (+ mode file) before work. Conversation is non-authoritative.
