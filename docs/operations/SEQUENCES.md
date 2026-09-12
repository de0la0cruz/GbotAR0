# SEQUENCES — inspect → locate the exact missing proof → act narrowly → verify → join → stop

**Canon for compositions.** Routines stay in `EIGHT.ROUTINES.md`.  
`gbotar0 operating sequences` prints this file. `gbotar0 sequence` runs a look.

`→` means **inspect the preceding result before continuing**.  
It is not a shell pipe. It is not an unconditional batch.  
Leverage: connect existing tools conditionally. Do not fire a whole wave because you checked.

---

## Kinds (do not collapse)

| Kind | What it is | Example |
|---|---|---|
| **Command** | One atomic tool | `lane_receipt` · `receipt_gap` |
| **Sequence** | Conditional composition (`→` = inspect) | `orient` · `gap` |
| **Routine** | Named day-cycle fire (eight) | `morning` · `attest` · `close` |
| **Coupling** | Ad hoc pair / triad / tetrad / pentad / … | `lane_send → lane_receipt` |

Routines name a day. Sequences answer a question. Couplings are local.  
Do not turn a sequence into a ninth routine.

Receipt identity: a lane name is not enough. C0 can perform several tasks.  
Every sequence names **lane + message_id + wave + attempt + revision + wo_id**.

Return edges versus dependencies: `C0 → C1 → C0` can be a valid **return path**.  
It is not a same-task dependency cycle. The return feeds a distinct join.

---

## Compact vocabulary

```
state_delta  → receipt_gap → successor_preview   gap (default)
lane_receipt → lane_join → cp_status      complete
triad_status → triad_fire → triad_status  attest
```

`gbotar0 sequence gap` · `gbotar0 sequence complete` · `gbotar0 attest` · `gbotar0 sequence ir-tty --key IR…`

---

## Sequences (existing tools)

### 1. orient — triad — everyday

`measure_tree → cp_status → lane_pulse`

Use when returning to the system.

* `measure_tree`: refresh the evidence (last sample on Relay; Mac `gbotar0 measure` resamples).
* `cp_status`: locate the current critical-path step.
* `lane_pulse`: inspect whether its execution is moving.

Stop if moving. Do not add `lane_wave` merely because you checked.

### 2. recover — pentad

`measure_tree → cp_status → lane_receipt → lane_join → cp_status`

Use when work appears finished but the critical path has not advanced.

Continue to `lane_join` only when **ExecutionReceipts** exist. A delivery receipt alone is insufficient.

Then stop for the existing one-child `cp=true` + named predicate decision.

### 3. repair — tetrad + branch

`measure_tree → cp_status → lane_receipt → lane_pulse`

Then branch:

| Finding | Next step |
|---|---|
| Exact delivery demonstrably failed | `lane_send` for the existing, verified card and intended lane |
| Spool / prompt-miss (inbox write; TTY not confirmed) | `tty-inject` the same id. Do not `lane_send` again |
| Typed; ExecutionReceipt ABSENT | `write-inject` the same id. Mini does not write the file |
| ER RECEIVED, not proven | STOP. RECEIVED ≠ DONE |
| Delivered; execution still running | Stop |
| Execution completed; join pending | `lane_join` |
| Gate blocks execution | `approve_gate` — wait for Owner |
| Outcome unknown | Stop and reconcile; do not resend |

After an authorized resend: `lane_send → lane_receipt`  
The receipt check happens when fresh evidence exists, not in a tight polling loop.

`lane_pulse` MCP **does** accept `repair: bool`. Still prefer `receipt_gap` over `--repair` on nine lanes.

### 4. gate-check — tetrad

`measure_tree → cp_status → lane_receipt → approve_gate`

STOP: Owner yes/no for the **exact** work order and gate.

After approval is actually applied: `wf_status → lane_pulse → lane_receipt`

`approve_gate` must not turn a generic “yes” into approval for another work order, changed bytes, or a later gate.

### 5. attest — triad (also the attest routine)

`triad_status → triad_fire → triad_status`

* `triad_fire` rouses the remaining Mini holdout. Default skips already-current. `--lanes` narrows to one, two, or three.
* Roots perform attestation.
* Final `triad_status` checks the result.
* Successfully delivered but awaiting root proof is EXPIRED / awaiting attest — not in-flight. Tight-refire only if the land window has closed and pulse is idle.

Dirty work does not block triad-fire. Mini triad GREEN still does not mean product GREEN.

### 6. dispatch — pentad — selective, not wave

`measure_tree → cp_status → lane_receipt → lane_send → lane_receipt`

Before `lane_send`, prove:

* the exact target;
* current card and work identity;
* satisfied dependencies and required permission;
* no already-running, completed, or ambiguous duplicate.

One bounded dispatch. Use the actual tool schema. Do not invent a TTY or message.  
A committed `lane_send` is a spool. Mac `tty-inject` types that same `message_id` so the agent moves. `--act` may name `tty-inject` for leftover spool. Do not mint a new card.

### 7. slack — retired from the face

`measure_tree → cp_status → list_ready`

Still runnable as machinery. Not in `gbotar0 sequence` catalog.  
`list_ready` remains the side look. ready ≠ spine.

---

## New LOOK commands

Built in this order: **receipt_gap first**, then **state_delta**.

| Command | Capability |
|---|---|
| `receipt_gap` | Earliest missing delivery, execution, attestation, or join proof for one work item |
| `state_delta` | Compare two verified checkpoints; changed facts, freshness, decision impact |
| `successor_preview` | Successor predicates, blockers, capacity, unlock effects — does not select a child |
| `resume_check` | Reconcile last close-day with current work, receipts, bindings, unknown effects |
| `incoming` | Addressee LOOK. Never an act hop. addressed ≠ in flight |

```
gbotar0 receipt-gap [LANE|message_id]
gbotar0 state-delta [--snapshot]
gbotar0 successor-preview [LANE]
gbotar0 resume-check
```

Relay tools of the same names are LOOK only.

### gap — triad — strongest new sequence

`state_delta → receipt_gap → successor_preview`

Read-only. Ends with **`NO_OWNER_ACTION`** or **one exact decision**.  
Never an automatic approval or dispatch.

---

## Face looks (not new sequences)

`gbotar0 land <message_id>` — close one IR. spool | typed | prompt-miss | ER lifecycle | one next verb. Does not start repair.
`gbotar0 pin <path> --expect <sha>` — hash, `--assert`, `--only`. MATCH or miss. No act.
`gbotar0 can write-inject` — DEAD or RUNNABLE. Do not invent paste.

Do not start every turn with `orient`. Compact default is **gap**. Land answers a named id.

### 10. ir-tty — tetrad — named IR only

`stamp → route send --file → tty-inject → land`

Use when a new IR file exists. `--key` is the path or `IR.*` id.  
`tty-inject` types **that** id. Standing spool is forbidden. Not a ninth routine.  
`--act` on this sequence only types the named IR, then `land`. Other sequences still never treat `--act` as tty-inject.

`slack` is retired from the catalog. `list_ready` remains a side look. ready ≠ spine.

Folded skill stubs (not face verbs): act_gate, pulse, follow, grill_me, successor_preview, state_delta, resume_check, routine/morning/attest/wave/steer/join/decide/close, remote, fastmcp, compile_forwarder, measure_tree, approve_gate, cp_status, wf_status, list_ready, update. See `operating` / this file. Kept refuse-skills: `write_inject` · `lane_send` · `sequence` · `receipt_gap` · `wf_calibrate` · `relay`.

---

## Entry

```
gbotar0 sequence
gbotar0 sequence show
gbotar0 sequence show repair
gbotar0 orient
gbotar0 sequence recover
gbotar0 sequence repair [--act] [--key C0]
gbotar0 sequence gap
gbotar0 sequence ir-tty --key IR.A0.…
gbotar0 land <message_id>
gbotar0 pin <path> --expect <sha>
gbotar0 operating sequences
```

`--act` is allowed only for the exact authorized next (`lane_send` / `lane_join` / `triad_fire`).  
`--act` never means `lane_wave`. `--act` never means `tty-inject` except named sequence `ir-tty` with a named IR.  
Throughput: `repair` / `dispatch` may auto-`--act` when `receipt_gap.next==lane_send` and the whitelist predicate holds (catalog card, live pane, not dirty, not HOLD, not G1, not spool, not typed). `triad_status` / `lane_receipt` stay looks.

Card: `cards/SEQUENCES.md` · Skill: `skills/sequence.md`
