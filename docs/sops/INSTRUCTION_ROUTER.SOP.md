# SOP — Instruction Router (Mini-first)

**Governing principle:** A successor is not a description of what happens next. It is an executable routing object.

## Invariant join

```
Predicate / Gate / Successor / Task / WorkOrder
  → Lane → Host(MINI|AIR) → Agent → Agentastic pane
  → Terminal session → Injection route → Typed Envelope
  → Inject → DeliveryReceipt → ExecutionReceipt → Re-measure
```

If the UI can name a successor, it can name the inject path. Else: `UNROUTED` / `OWNER_REQUIRED` / `ROUTE_STALE`.

## Layers

| Layer | Contents | Owner |
|---|---|---|
| A Routing | lane → pane → session → route | `lanes/MINI_REGISTRY.json` + `route verify` |
| B Work | predicate, successor, effect, custody | measure + `config/capability.map.json` |
| C Body | what happened / do / done-when | templates preferred; LLM optional |

Compose `A + B + C → inject`. Never ask the model for A.

## Commands

```bash
gbotar0 route registry --lanes
gbotar0 route verify C0 --update
gbotar0 route resolve S13_GATE_4
gbotar0 route envelope S13_GATE_4 --tty
gbotar0 route inject S13_GATE_4          # dry-run package
gbotar0 route inject S13_GATE_4 --commit # Agentastic inject → INJECTED only
```

## Lifecycle

`IDENTIFIED → ROUTED → READY_TO_INJECT → INJECTED → RECEIVED → ACCEPTED → EXECUTING → TERMINAL_PASS|TERMINAL_FAIL|BLOCKED`

**INJECTED ≠ DONE.** Terminal pass requires receipt + re-measure.

## Capp0

Read-only: `capp0 route resolve S13_GATE_4`. Capp0 does not inject, attest, or stamp LIVE.
SOP: Capp0 `sops/INSTRUCTION_ROUTER.md`.

## CPA

Co-Parenting Aide is not a control tower. Agentastic inject does not apply. CPA may emit typed `NEXT_ACTION` cards only (`schemas/next-action.schema.json`, `cpa next-action`).

## AG:NG-2 (canonical worktree)

Mirror + agent card:

- `.agng/routing/MINI_REGISTRY.json`
- `.agng/routing/capability.map.json`
- `.agng/schemas/instruction-router/`
- `.agng/work-orders/`
- `docs/operations/INSTRUCTION_ROUTER.SOP.md`
- `agent/INSTRUCTION_ROUTER.md`
- `.agentastic/routing/route-resolve.sh`