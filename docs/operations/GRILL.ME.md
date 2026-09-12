# Grill-Me — explicit context for automation

Autonomous agents go unsteerable when they assume a desktop that has changed. Grill-Me forces those assumptions into a saved session before a new routine is written or fired.

This is **LOOK + memory**. It is not a third Owner gate. `decide` / `approve_gate` remain the only okay-required stops.

Sibling (throughput): expired `wf-kernel` claims are not a decide. Auto exact next when proof-clear and Owner-not-required. Parallel slack ≠ CP. Chase is Mac clock. Bot silent on throughput; `stall` once. G1 never-auto.

## Skill

Reusable prompt: `skills/grill_me.md`  
Pin that skill in Grok Bot Saved Skills. After a brain dump, the session copy under `skills/saved/grill-<id>.md` is the unshakeable reference.

## Session

```
gbotar0 grill-me start [--goal TEXT]
gbotar0 grill-me save --goal TEXT [--answers JSON] [id=answer …]
gbotar0 grill-me list
gbotar0 grill-me show [id]
```

Writes:

- `state/grill/sessions/<id>.json`
- `state/grill/LATEST.md`
- `docs/grill/sessions/<id>.md` (app copy, future instruction)
- `skills/saved/grill-<id>.md` (skill copy)

Question bank (all required for `status=saved`):

goal · desktop_delta · host · path · permanence · who_fires · class · stop · dirty · implicit

## Awareness capsule

```
gbotar0 plan <morning|repair|lane-wave|…>
gbotar0 grill-me plan <intent>
```

MCP: `execution_plan(intent)`

Each hop is classified:

| Field | Values |
|---|---|
| path | `critical-path` · `slack` |
| permanence | `reversible` · `permanent` · `historically-marked` |

`gate: false`. `owner_okay_required: false`.  
Permanent hops are highlighted. Historically-marked hops leave receipts. Reversible hops are LOOK.

Routines print a one-line AWARENESS header at start. That line does not STOP the routine.

## Never

- Treat grill-me as `decide`
- Wait for Owner okay of a sequence
- Skip the interview when the desktop just changed
- Promote slack to CP because a session exists
- Invent GREEN from a saved answer
