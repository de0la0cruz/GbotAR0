# CHASE_95.SOP.v1 — Relay chase to ~95%

**Compound:** `CERG-R(ASe)LDLOMLAN`  
**Law:** `Inject → DeliveryReceipt → ExecutionReceipt → Re-measure`  
**Appearing ≠ GREEN · jump ≠ act · INJECTED ≠ DONE**

## Hard rule (WP1) — force the write path

- **Never** bare `dev send`.
- Always: `gbotar0 route send <M-A0|pane> "…"` (or `route inject … --commit`).
- Muscle memory: `gbotar0-dev-send <target> "…"` → same path.
- That path refreshes `LAST_SEND.json` + `*.delivery.json` + `by_target/<lane>.latest.json` with `message_id` / `inject_sha`.
- Summon alert: **`RAW_DEV_SEND_DETECTED`** when pane mtime advances without a matching DeliveryReceipt within N seconds.

## Wave fan-out (WP2)

- OPEN Owner-wave: each lane needs canonical inject pointer (`message_id`, `inject_sha`, `delivery_path`, `delivered_at`, `pane`).
- Prefer explicit **`DELIVERY_UNRECORDED`** over chase `—`.
- Going forward: `gbotar0 route wave inject "…"` loops `route send` and writes `state/chase/WAVE_<id>.json`.
- Backfill: `gbotar0 route wave backfill-unrecorded`.

## ExecutionReceipt contract (WP3)

Typed file: `state/router/receipts/<message_id>.execution.json`

```json
{
  "message_id": "IR.…",
  "lane": "M-C0",
  "lifecycle": "RECEIVED|EXECUTING|TERMINAL_PASS|TERMINAL_FAIL|BLOCKED|WAITING",
  "at": "…Z",
  "evidence_path": null,
  "evidence_sha": null,
  "note": null
}
```

- Roots/children write it (or bind non-null path into `.agng/joins/` CJ `execution_receipt`).
- CLI: `gbotar0 route execution write <message_id> <lane> <LIFECYCLE>`
- Summon: per-lane lifecycle + age; alert **`ER_STALE`** if delivery age > X and ER absent.
- Glance: **`who_owes`** = who still owes an ExecutionReceipt.

## Honest seen/ack (WP4)

Prefer: DeliveryReceipt → pane contains `message_id` ⇒ seen; ExecutionReceipt or typed `ACK <message_id>` ⇒ ack.  
Heuristic fallback labeled `ack_source=heuristic|typed|execution_receipt`.

## Triad seq fill (WP5)

On summon/measure: one AEN status read → stamp `last_seq` / `last_attested_at` onto triad currency for M-A0/M-C0/M-G0.

## Mirror pull_receipt (WP6)

Card shows `PULL_RECEIPT` age vs Mini export sha. Missing pull ⇒ `PULL_RECEIPT_ABSENT` (stale mirror → Relay chases ghosts).

## Definition of done (~95% chase)

On a fresh summon after a real fan-out:

1. Every OPEN-wave lane has `last_inject_sha` + `message_id` (or explicit `UNRECORDED`).
2. `LAST_SEND` matches newest Relay inject (no stale alert unless genuinely behind).
3. Lanes that acted show ER lifecycle ≠ ABSENT within a bounded window — or clear `BLOCKED`/`WAITING`.
4. Triad holdout line includes seqs.
5. Relay answers “who owes ExecutionReceipt?” in one glance.

## Critical-path measure (PATH v5)

- Measure / write / look against **ACTIVE** (`state/maps/CRITICAL_PATH_MAP.v5.ACTIVE.md`).
- Parse `state/maps/CRITICAL_PATH_MAP.v5.roster.json`. MAIN holds every gate’s office / owner / custody.
- A lane owns a ROW (custody). A package assigns the OFFICE. Custody ≠ office. Do not chase a blocked join because the lane sits on that row.

## Do not

More alert chrome, a second chase dialect, LLM inbox summarizers, or collapsing measure/mirror/jump.

Do **not** add a second tower inbox index or LLM inbox summarizer for AG:NG-2 mesh artifacts. AG:NG-2’s Inbox application (`.agng/cards/INBOX.md` · `.agng/bin/inbox`) is **worktree-local retrieval**, not a tower bus — leave it in-tree. Pointer: `docs/operations/INBOX.APP.md`.
