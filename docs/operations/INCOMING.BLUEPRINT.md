# Incoming leverage — complete blueprint

**Status:** IMPLEMENTED (slices 0–5). Incoming is LOOK + append-only pointer. incoming ≠ actuator.  
**Print:** this file.  
**SoT:** Mini (`GbotAR0`). Bound worktree is the incoming *sink*, not a second writer of this contract.  
**Companion:** `docs/operations/INBOX.APP.md` · worktree `WORKFLOWS/agng-sector25-incoming-v1.0.0/` · predecessor `WORKFLOWS/S25 Inbox/` (historical overlay, not SoT)

This is the exhaustive impact contract for making **incoming** the primary traffic instrument without turning it into an actuator, a clock, or a second injector.

---

## 0. Law that must not collapse

WRITE_FORWARD moves when **one CP child** has:

1. a packet (`.wf/WORK_ORDER.md` or an IR card TTY),
2. a live session,
3. an ExecutionReceipt **with evidence**.

Incoming helps you **find the addressee and stop waiting on ghosts**. It does not replace:

- a C0 **BUILD** TTY the CLI actually sees, or
- a WF packet + Owner-gated unpark, or
- A1 WAITING until that BUILD receipt exists.

**Leverage order (fixed):**

```
incoming     →  who / what was addressed
IR TTY | WF  →  the act
ExecutionReceipt →  movement
pane spool   →  land-ack, never a clock
```

Hard refuses:

| Never | Why |
|---|---|
| Incoming as actuator | A JSON in `c0/incoming/` does not make Codex type. Spool lie with a better address book. SURFACES L61. |
| Incoming mtime → `in_flight` / `moving` | Same delay we just killed. |
| `incoming_total` as DO NOW | 1,431-file pile. Historical. |
| Port `inbox_index.py` onto Mini or Capp0 | `.agng/cards/INBOX.md` law 4. Retrieval stays `.agng/bin/inbox`. |
| Copy TTY / WO bodies into incoming | Flood. Fan a pointer. |
| Wake a TTY from an incoming write | Fourth injector. |
| Retarget unpark at incoming | Unpark stays `dev agent task` + `Execute .wf/WORK_ORDER.md`. |
| Auto `wf approve` / lane-wave / load `wf-drain` from incoming | Owner / Mac clocks stay as they are. |
| Drain or rewrite historical incoming | SURFACES §4. Glance + append-new only. |
| G1 auto | Packet law. |
| Two CP children | `cp_fork`. |

Speak set after this work: `stall | gate | green-claim | auth | holdout | land-fail | spooled | the STOP line`.  
`addressed` is a **LOOK facet**, not a sixth escalate that hijacks `after()` into a send.

---

## 1. Four planes (do not merge)

```
                    LOOK                         ACT                         PROOF
                 ─────────                    ─────────                   ─────────
ADDRESSEE   .agng/inbox/{sink}/incoming/      (none)                      to[] + issuedBy
            + <lane>/  (fresh-24h only)       writing here ≠ work         + digest

LAND        .agentastic/inbox/{pane}.md       lane-send (spool)           DeliveryReceipt
            LAST_SEND                         then tty-inject             lifecycle INJECTED
                                              / write-inject              spool ≠ typed ≠ ER

PACKET      .wf/WORK_ORDER.md                 wf inject                   RECEIPT
            + incoming WF_PACKET_CITE         [--unpark] Owner            stored|queued|delivered

MOVEMENT    ExecutionReceipt                  the lane                    evidence_path
            WAITING / EXECUTING /             CLI turn                    / evidence_sha
            TERMINAL_*
```

`gbotar0 inboxes` already glances incoming ∪ lane-root. The *wrong* instrument was the pane spool, not the glance command.

SURFACES L61 (`/.agng/inbox/<lane>/` is historical, not a live bus) stays. New pointers are the **same class of correspondence A0 already writes**. They are not a bus, not consume, not drain. Compatible if incoming remains LOOK + append-only pointer.

---

## 2. Vocabulary

| Word | Means | Does not mean |
|---|---|---|
| **addressed** | Fresh-24h artifact whose `to[]` contains this lane | The lane is working |
| **spooled** | `lane-send` wrote pane markdown (`route send` is buried machinery) | A prompt happened |
| **moving** | ExecutionReceipt `EXECUTING`, or `RECEIVED` **with evidence** | Default RECEIVED note |
| **waiting** | Lane filed WAITING (it saw the card) | Mac hopes it did |
| **stored** | WF packet on disk, unpark skipped | Injected / running |
| **cited** | Incoming pointer points at a digest | The target ran |

Normalize addressees to a vocal lane or a tower role:

| Raw in `to[]` | Canon |
|---|---|
| `C0` `c0` `M-C0` `MC0` `MINI/M-C0` | `C0` |
| `A1` `M-A1` `MINI/M-A1` | `A1` |
| same pattern for A0 A3 C1 C2 G0 G1 G4 | vocal |
| `GbotAR0` `Owner` `relay` `Capp0` | tower roles — not a lane row |
| `M-AX` `ax` | slack glance only — never CP |

A letter *from* A0 *to* C0 is C0-addressed, A0-issued. Do not credit C0 with work.

---

## 3. Genius shape: facet, not a fifth gap

Do **not** add `earliest_gap: "address"` → `next: lane_send`. That recreates the ghost clock.

`receipt_gap` keeps four proofs. Incoming is a **sibling identity facet**:

```
receipt_gap
  identity
    lane, message_id, card, standing_card, wo_id, …
    addressed: { present, n_fresh, newest, issued_by[], kinds[], card, message_id, wo_id, path, digest }
  proofs
    delivery   (spool | failed | ok)
    execution  (in_flight only if proven)
    attestation
    join
  earliest_gap / next     ← never "address" / never fire from addressed alone
```

`classify_lane` grows an `addressed` object on every row. Pulse `classes.addressed` lists lanes with `n_fresh > 0`.  
`_pulse_class` order stays:

`gate → stall → spooled → green-claim → auth → moving`

`addressed` does not win that race. It **annotates** the speak line for the CP child:

```
spooled ≠ CLI C0
  addressed C0: 4 fresh · issuedBy A0 · none BUILD
  newest: M_A0_…ATTESTED_ONE_OF_THREE… (lane-mail)
```

`after(lane_pulse)` on spool remains **STOP** (do not resend). The addressed sentence is why you stop *intelligently*.

---

## 4. Schemas (write these, nothing else)

### 4.1 `gbotar0.incoming.pointer/1.0` — IR land (slice 2)

One thin file per land. Body stays in Mini outbox.

```json
{
  "schema": "gbotar0.incoming.pointer/1.0",
  "documentClass": "IR_LAND_POINTER",
  "issuedBy": "GbotAR0",
  "to": ["M-C0"],
  "issuedAtUtc": "2026-09-05T22:14:30Z",
  "pointer": true,
  "fansCopyOfBody": false,
  "cli_confirmed": false,
  "spool": true,
  "lane": "C0",
  "card": "C0",
  "standing_card": "BUILD",
  "message_id": "IR.C0.20260905T221430Z.card",
  "wave_id": "STANDING",
  "tty_path": "state/router/outbox/IR.C0.20260905T221430Z.card.tty.txt",
  "delivery_path": "state/router/receipts/IR.C0.20260905T221430Z.card.delivery.json",
  "spool_path": ".agentastic/inbox/6C4A3432-B257-4EF3-AFBC-7F3731AC5AFD.md",
  "pointsTo": {
    "path": "state/router/outbox/IR.C0.20260905T221430Z.card.tty.txt",
    "digest": "sha256:…",
    "plane": "mini-outbox"
  },
  "law": "pointer not body · spool ≠ CLI · incoming ≠ actuator",
  "query": ".agng/bin/inbox query --to M-C0"
}
```

**Sink:** bound worktree `.agng/inbox/{sink}/incoming/`  
**Name:** `GBOTAR0_IR_{LANE}_{STAMP}_POINTER.v1.json`  
**Sidecar:** `{name}.sha256` (`sha256  basename`) — same as `_fan_pointer`.  
**Sink map:** A0→a0, A1→a1, A3→a3, C0→c0, C1→c1, C2→c2, G0→g0, G1→g1, G4→g4.  
**Do not fan to every lane.** One addressee: the vocal destination of the card.

### 4.2 `gbotar0.incoming.pointer/1.0` — WF cite (slice 4)

```json
{
  "schema": "gbotar0.incoming.pointer/1.0",
  "documentClass": "WF_PACKET_CITE",
  "issuedBy": "GbotAR0",
  "to": ["M-C0"],
  "issuedAtUtc": "…",
  "pointer": true,
  "fansCopyOfBody": false,
  "cli_confirmed": false,
  "unpark": false,
  "lane": "C0",
  "wo_id": "WO-PICKUP",
  "receipt": "stored",
  "pointsTo": {
    "path": ".wf/WORK_ORDER.md",
    "digest": "sha256:…",
    "plane": "wf-disk"
  },
  "law": "cite ≠ running · stored ≠ injected · incoming ≠ actuator · do not retarget unpark",
  "query": ".agng/bin/inbox query --to M-C0"
}
```

**Name:** `GBOTAR0_WF_{WO_ID}_{STAMP}_CITE.v1.json`  
**When:** after `wf inject` writes the packet (action `stored` or `injected`).  
**Not when:** unpark, drain heartbeat, approve, resume-skip.  
**Addressee:** CP lane of that WO if known; else do not write (no nine-lane fan).

### 4.3 Glance row (slice 1 — no writer)

Per-lane addition to `gbotar0.inbox/1.2` → bump **`gbotar0.inbox/1.3`**:

```
addressed_fresh_24h_count
addressed_issued_by          ["A0"]
addressed_kinds              ["lane-mail" | "ir-pointer" | "wf-cite" | "index-pointer"]
addressed_cards              ["ATTEST"]          # none BUILD → Owner sentence
addressed_newest
  name, depth, issuedBy, issuedAt, documentClass, kind, card, message_id, wo_id, to
```

Kind classifier (first match):

| Signal | Kind |
|---|---|
| `documentClass` starts `IR_LAND` or `schema` is `gbotar0.incoming.pointer` + IR | `ir-pointer` |
| `documentClass` is `WF_PACKET_CITE` | `wf-cite` |
| `documentClass` contains `INBOX_INDEX` | `index-pointer` |
| else JSON with `to[]` | `lane-mail` |

Count **addressed** only when `to[]` (or `to`) contains the lane after normalize. A file sitting in `c0/incoming/` with `to: ["M-A0"]` is **not** C0-addressed (misfiled). Still visible in `incoming_count`; excluded from the Owner sentence.

### 4.4 Owner sentence (the whole point)

```
C0: 4 fresh addressed · issuedBy A0 · kinds lane-mail · cards ATTEST · none BUILD
    newest M_A0_IR_A0_…ATTESTED_ONE_OF_THREE… @ 20:37Z
    spool IR.C0.20260905T221430Z.card (land-ack, not a turn)
```

If an `IR_LAND_POINTER` for BUILD exists: `cards BUILD` appears. That is still **not** in flight.

---

## 5. Module design

New Mini module only: `lib/router/incoming.py`

| Function | Slice | Does |
|---|---|---|
| `normalize_addressee(raw) -> str \| None` | 1 | `to[]` → vocal / role |
| `addressed_to(obj, lane) -> bool` | 1 | |
| `classify_kind(obj) -> str` | 1 | |
| `scan_lane(worktree, lane, *, hours=24) -> dict` | 1 | Read incoming/ ∪ lane-root. No write. |
| `scan_all(...)` | 1 | Nine vocal + slack glance |
| `load_newest_addressed(lane) -> dict \| None` | 1 | receipt_gap bind |
| `fan_ir_pointer(...)` | 2 | Write 4.1 + sha256. Never send. |
| `fan_wf_cite(...)` | 4 | Write 4.2 + sha256. Never unpark. |

Do **not** import `inbox_index.py`.  
Do **not** rebuild `.agng/index/INBOX.*` from Mini (Owner/worktree may `inbox rebuild` later; not this app).

Worktree bind: `config/worktree.bind.json` → `worktree` (already used by `inboxes.py`).

---

## 6. Exhaustive impact matrix

### 6.1 LOOK — slice 1 (no writer). Highest leverage. Do first.

| Site | Change |
|---|---|
| `lib/router/incoming.py` | **New.** Scan + normalize. |
| `lib/measure/inboxes.py` | Call `scan_lane` (or inline the same rules once, then delete dup). Emit 1.3 fields. Owner sentence in `INBOXES.md`. |
| `lib/measure/test_friction.py` | Fresh fixture with `to[]`; misfiled `to` excluded; pile still not DO NOW. |
| `lib/leverage/instruct.py` | `donow_pin` order: **inject_ready → addressed sentence → LAST_SEND as spool-ack**. Rewrite `last_send_do`: “spool land-ack, not a turn.” Rewrite `fresh_incoming_do` to the Owner sentence, not a bare count. |
| `lib/measure/surface.py` | Surface `addressed_*` + `do_now_pin_law` = `inject_ready ∪ addressed ∪ spool-ack — not incoming_total`. |
| `lib/measure/cli.py` `cmd_inboxes` | Print 1.3 table columns: Fresh24h \| Addressed \| IssuedBy \| Newest kind/card. |
| `lib/measure/render.py` / `NOW.md` / `CRITICAL_PATH.md` | Lead with addressed sentence. |
| `lib/router/look.py` `_identity` | Attach `identity.addressed` from `load_newest_addressed`. Do not override `card` unless incoming `message_id` **equals** delivery `message_id`. Prefer TTY instruction when they differ (ATTEST land ≠ standing BUILD). |
| `lib/router/look.py` `receipt_gap` | No new `next`. Reason may append `addressed N from {issuedBy}; cards {…}`. |
| `lib/router/test_look.py` | Fixture: 4 A0 ATTEST letters + spool BUILD card → identity.addressed.cards has ATTEST, not BUILD; `in_flight` false; `next=stop`. |
| `bin/gbotar0` | `incoming [LANE]` alias → LOOK scan (same as inboxes subset). Help line. |
| `gbotar0 summon` / `play` | Inherit pin via `instruct.donow_pin`. No new act. |
| `docs/operations/INBOX.APP.md` | Point at this blueprint. Reaffirm: retrieval = worktree `.agng/bin/inbox query --to`. |

**Optional LOOK wrapper (do not port the index):**  
`gbotar0 incoming C0` may *shell* `.agng/bin/inbox query --to M-C0` if that binary exists, and print it *under* the Mini scan. Failure of the worktree tool is not a Mini fail.

### 6.2 IR writer — slice 2 (after LOOK is honest)

| Site | Change |
|---|---|
| `lib/router/incoming.py` `fan_ir_pointer` | Write 4.1. |
| `lib/router/lane_send.py` `_fire_card` | After `send_raw` (commit only, even on spool INJECTED), call `fan_ir_pointer`. Dry-run: no file. Send fail: no file. |
| `lib/router/send.py` | Do **not** fan from raw `route send` unless `message_id` + `to_lane` are set (lane_send / inject pass them). Prevents IR.X ghosts from writing junk mail. |
| `lib/router/inject.py` | After commit land, fan if `TO_LANE` + `MESSAGE_ID` known. |
| `lib/router/triad_fire.py` / `lane_wave.py` | No direct write — they call `lane_send`. |
| `lib/router/test_lane_send.py` | Commit fake_send → one pointer in tmp incoming/, `pointer=true`, no TTY body, `cli_confirmed=false`. |
| `lib/router/test_incoming.py` | **New.** Normalize, misfile, fan path, sha sidecar, refuse nine-lane fan. |

`lane-wave` / `triad-fire` will then address nine / three incoming sinks. That is visibility, not a new wave. Still do not fire those unless Owner asks.

### 6.3 Dual-watch — slice 3 (required once 2 exists)

| Site | Change |
|---|---|
| `lib/router/lane_wave.py` `classify_lane` | Add `addressed` facet from `scan_lane`. Never set `state=moving` from it. Never set `in_flight` from it. A lane may be `spooled` + `addressed`. |
| `pulse_wave` `classes` | Add `addressed: [lanes with n_fresh>0]`. |
| `lib/loop/classify.py` | Do not let `classes.addressed` beat gate/stall/spooled. Optional: append addressed detail onto spool/green-claim speak. |
| `lib/loop/speak.py` | No new escalate word. Helper `addressed_tail(detail)` for the CP annotation. |
| `lib/loop/after.py` | No `addressed → lane_send`. If a future class `addressed` appears, **STOP**. |
| `lib/router/look.py` `successor_preview` | Capacity stays `in_flight` only for moving/waiting. Addressed ≠ capacity. |
| `lib/router/look.py` `resume_check` | Do not treat addressed as `already_running`. Optional flag `addressed_unconfirmed`. |
| `lib/throughput/predicate.py` | `may_auto_fire` false when the only news is addressed / spool. Keep: fire only `next=lane_send` + failed delivery + whitelist. |
| `lib/throughput/chase.py` | LOOK incoming in `looks[]`. Never fire because `n_fresh>0`. |
| `lib/throughput/parallel.py` | Already blocked on C0 spool/stale. Keep. Addressed C0 ≠ TERMINAL_PASS. |
| `lib/sequences/cli.py` | repair/dispatch stay behind `may_auto_fire`. |
| `lib/measure/chase.py` (if pane ACK) | Incoming mtime is not pane ACK. |

Watchers (`a0`/`g0` incoming watchers in the worktree) stay **report-only**. This blueprint does not change them.

### 6.4 WF cite — slice 4 (do not retarget unpark)

| Site | Change |
|---|---|
| `lib/wf/kernel.py` `inject` | After packet write, `fan_wf_cite` to the CP lane. Action remains `stored` / `injected` as now. Note already says stored ≠ CLI. |
| `lib/wf/unpark.py` | **No change.** Pointer text stays `Execute .wf/WORK_ORDER.md`. |
| `lib/wf/cli.py` | No new flag. |
| `lib/wf/test_kernel.py` | `do_unpark_live=False` → action `stored` + cite file exists in tmp worktree incoming (seed a sink dir). |
| `lib/wf/mcp_http.py` / `mcp_server.py` | No write. Optional LOOK: `incoming` tool = scan. `approve_gate` stays refused on MCP. |
| `docs/operations/WRITE_FORWARD.KERNEL.md` | One paragraph: cite is glance; unpark unchanged. |

### 6.5 Refuse incoming-as-actuator — slice 0 (encode first, keep forever)

| Site | Change |
|---|---|
| `lib/router/incoming.py` | No function that calls `send_raw`, `lane_send`, `unpark`, or `wf inject`. |
| `lib/loop/after.py` | `incoming` command: `never: [lane_send, lane_wave, wf_inject, --unpark]`, default STOP. |
| `lib/wf/mcp_server.py` ALLOWED | If `incoming` added: LOOK only. |
| Tests | `incoming.fan_*` monkeypatch: send/unpark must not be called. |

### 6.6 Docs / face (slice 5 — after code)

| File | Touch |
|---|---|
| `docs/operations/OWNER.MANUAL.md` | Law line: incoming = addressee; spool ≠ CLI; speak `spooled`. Pin order. |
| `docs/operations/EIGHT.ROUTINES.md` + `routines/PULSE.md` `STEER.md` | Pulse may speak spool; addressed annotates; not a wave. |
| `docs/operations/LOOP.md` | `addressed` facet. |
| `docs/operations/THROUGHPUT.md` | Chase looks incoming; does not fire on it. |
| `docs/operations/WRITE_FORWARD.BOT.PACKET.md` | Bot may `incoming` / `inboxes` LOOK. Must not treat addressed as in-flight. |
| `docs/operations/WRITE_FORWARD.FACE.md` / `LANE.md` | Cite ≠ running. |
| `docs/operations/OPERATING.TREE.COMMANDS.md` | Catalog `incoming [LANE]`. |
| `docs/operations/INBOX.APP.md` | Pointer to this file. |
| `docs/operations/SEQUENCES.md` | `orient` / `gap` may name `incoming` as a look hop. Never as act. |
| Worktree `.agng/cards/INBOX.md` | One line: Mini may *append pointers*; must not port the index; query stays here. **Owner edits that card when implementing** — Mini must not rewrite worktree cards silently. |

Do **not** bump `app.json` unless Owner asks.

---

## 7. Follow-through tables (exact)

```
incoming / inboxes     never: lane_send, lane_wave, wf_inject, --unpark
                       default: STOP  (look complete)
                       mandated: none

lane_send              spooled → lane_receipt (look, mandated)
                       (fan already happened; receipt confirms identity)

lane_receipt           spooled → STOP
                       (do not send because incoming now exists)

lane_pulse             spooled → STOP
                       addressed (if ever classified) → STOP
                       green-claim → join (owner)   # A3/G1 unchanged

receipt_gap            addressed-only, next=stop → STOP
                       delivery failed → lane_send (act)   # unchanged
                       execution in_flight (proven) → STOP

wf_inject / wf_drain   stored / spooled → STOP
                       cite write is not a next hop

chase                  looks include incoming
                       fire only failed delivery + whitelist
```

`mandated_follow` remains LOOK-only. Fan happens **inside** the act (`lane_send` / `wf inject`), then the mandated look (`lane_receipt`) must *see* the pointer.

---

## 8. Commands

| Command | Kind | Now | After |
|---|---|---|---|
| `gbotar0 inboxes` | LOOK | counts + newest name | + addressed sentence + issuedBy/kind/card |
| `gbotar0 incoming [LANE]` | LOOK | — | scan + optional worktree `inbox query --to` |
| `gbotar0 summon` / `play` | LOOK | pin = inject ∪ LAST_SEND ∪ fresh count | pin = inject ∪ **addressed sentence** ∪ spool-ack |
| `gbotar0 receipt-gap LANE` | LOOK | identity from delivery | + `identity.addressed` |
| `gbotar0 lane-pulse` | LOOK | `spooled` class | + `classes.addressed`; speak still spool-first |
| `gbotar0 lane-send` | ACT | spool + DeliveryReceipt | + one IR pointer |
| `gbotar0 tty-inject` | ACT | — | type the same outbox TTY (`also_inbox=false`). incoming ≠ this hop |
| `gbotar0 wf inject` | ACT | packet ± unpark | + one WF cite; unpark unchanged |
| `.agng/bin/inbox query --to M-C0` | LOOK | worktree retrieval | picks up Mini pointers once present (index rebuild is worktree-side) |

---

## 9. Implementation slices (Owner order)

Do not skip 0–1. Do not start 2 until 1’s tests pass on **live C0** (the ghost that started this).

| Slice | What | Done when |
|---|---|---|
| **0** | Refuse encoder + after-table + tests that fan never sends | `incoming.py` cannot import send/unpark |
| **1** | LOOK pin (scan, inboxes 1.3, instruct sentence, receipt_gap facet) | Live: `gbotar0 incoming C0` says *4 from A0, none BUILD*; `receipt-gap C0` `in_flight=false` `next=stop`; pulse still `spooled C0` |
| **2** | `fan_ir_pointer` after `lane_send` | Next (Owner-asked) C0 BUILD land appears in `c0/incoming/` as pointer; TTY body absent from that file |
| **3** | Dual-watch facet on `classify_lane` / pulse / chase / predicate | `classes.addressed` includes C0; chase does not fire; parallel does not fire |
| **4** | `fan_wf_cite` after packet write | `wf inject --no-unpark` (or `do_unpark_live=False`) leaves `stored` + cite; unpark text unchanged |
| **5** | Docs + Bot packet + operating tree | Printable; no app.json bump unless asked |

No slice sends, approves, waves, or loads `wf-drain`.

---

## 10. Acceptance — the C0 ghost (must remain true)

Live facts this blueprint is built to name, not paper over:

- C0 incoming newest is **M-A0 lane-mail** (attest / window), `to` includes `MINI/M-C0`.
- Mac `IR.C0.20260905T221430Z.card` is **pane-spool only** until slice 2.
- Execution RECEIVED default ≠ in flight.
- A1 WAITING is honest (lane saw the card).
- A3 / G1 green-claim stay their own TERMINAL_PASS. A3 does not unlock A0. Do not adopt G1.

After slice 1, Owner must be able to say:

> C0 was addressed by A0 four times today. None of those letters is BUILD. The Mac also spooled a C0 card the CLI has not proven. I will not wait as if C0 is building. I will not resend A1. I will not `wf approve`.

After slice 2, the next Owner-asked BUILD land is **visible in the same addressee index** as A0’s mail, marked `cli_confirmed: false`.

WRITE_FORWARD still waits on: BUILD TTY the CLI sees, or a WF packet + Owner unpark, **and** an ExecutionReceipt with evidence.

---

## 11. Test contract (minimum)

| Test | Asserts |
|---|---|
| `test_incoming.Normalize` | `MINI/M-C0` → `C0`; `Owner` → None (not a lane) |
| `test_incoming.Misfile` | file in `c0/incoming/` with `to:["M-A0"]` is not C0-addressed |
| `test_incoming.FanIr` | one file, pointer, no TTY body, sha sidecar, `cli_confirmed=false` |
| `test_incoming.FanNeverSends` | patched `send_raw` / `unpark` call count = 0 |
| `test_look.AddressedDoesNotResend` | 4 ATTEST letters + spool → `next=stop`, `in_flight=false` |
| `test_look.SameMidBindsCard` | incoming mid matches delivery mid → identity.addressed.message_id equals |
| `test_inboxes.Sentence` | “none BUILD” when cards={ATTEST} |
| `test_instruct.PinOrder` | addressed sentence before LAST_SEND; LAST_SEND text says spool-ack |
| `test_predicate.AddressedNoFire` | `n_fresh>0` + `next=stop` → no fire |
| `test_lane_send.CommitFans` | fake send → pointer in tmp sink |
| `test_kernel.StoredCites` | `stored` + cite; pointer text of unpark unchanged |
| `test_loop.AddressedStops` | `after("incoming")` STOP; never in never-list violated |
| `test_classify.AddressedDoesNotBeatSpooled` | pulse with both → state `spooled` |

---

## 12. What this is not

- Not a ninth routine.
- Not a replacement for `dev send` or `wf inject`.
- Not permission to process “the inbox” and call C0 done.
- Not permission to treat A0’s letters as C0 BUILD.
- Not a Mini copy of `inbox_index.py`.
- Not a fourth bus.

Incoming is the **address book of the present**. The act is still a TTY or a packet. Movement is still evidence. That is the design.
