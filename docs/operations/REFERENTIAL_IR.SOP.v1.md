# Scripted IR capsules

`IR.*` remains the delivery identifier. A new **IR graph** is a frozen operational
plan with typed tasks, dependency edges and exact evidence pointers. A **lens** is
the bounded view for one task; a **capsule** binds that lens to its graph by SHA.
None is an admission, execution result or new workflow authority.

## Write the plan once, compile views mechanically

Keep an explicit spec under the tower (for example `state/ir/plans/RUN.json`).
Use [the schema](../../schemas/ir-spec.schema.json). Reference only actual named
files, measured host identity, exact full digests and the existing run/snapshot.
`hostId` is the actual `socket.gethostname()` string, not a copied "MINI" label.
Use existing message IDs; do not manufacture a successor ID to evade an uncertain send.
The spec is reusable across task lenses. No model call or natural-language parsing
is needed each time a lane needs its scoped view.

```bash
gbotar0 ir build --spec state/ir/plans/RUN.json --task TASK
gbotar0 ir build --spec state/ir/plans/RUN.json --task TASK --act
```

First command is no-write. Second writes/reuses immutable graphs and capsules in
`state/ir/graphs/` and `state/ir/capsules/`, and pins one capsule per message ID in
`state/ir/messages/`; output includes paths, full hashes,
the short reference card and measured byte sizes. It sends nothing. Exact same
spec/bind/host/task inputs reuse the same bytes, not another prose reconstruction.

Each task needs `id`, `messageId`, `lane`, `hostId`, `mode`, `action`, `dependsOn`,
`references`, `stopWhen`, `returnContract`. Top-level fields are `schema`, `runId`,
`snapshotSha256`, `objective`, `authorityRefs`, `references`, `tasks`.
A reference has `id`, `root` (`tower`/`worktree`), relative `path`, `sha256`, `role`.
Execution-mode tasks require named authority-role references; matching those bytes
does NOT adjudicate their authority, expiry, holds or consumability.

## Read just the required view

```bash
gbotar0 ir verify --capsule /absolute/capsule.json --expect FULL_SHA
gbotar0 ir view --capsule /absolute/capsule.json --expect FULL_SHA --section task
gbotar0 ir view --capsule /absolute/capsule.json --expect FULL_SHA --section dependencies
gbotar0 ir view --capsule /absolute/capsule.json --expect FULL_SHA --section references
```

`--section all` prints the complete bounded lens, not the referenced source bodies
or whole graph. All views first verify capsule/graph integrity, exact projection,
current host/bind and relevant reference hashes. Sibling task bodies are omitted.
The complete prerequisite closure is retained or the command blocks; no silent truncation.
References belonging only to unrelated siblings are not opened. A changed reference
blocks its lens without pretending the entire workflow is currently verified.

## Attach to existing routing

```bash
gbotar0 route send G0 --capsule /absolute/capsule.json --expect FULL_SHA
# If explicitly admitted, add --act. Optional --file preserves existing context:
gbotar0 route send G0 --capsule /absolute/capsule.json --expect FULL_SHA \
  --file /absolute/existing-context.txt --act
```

Capsule mode defaults to preview: no inbox, TTY, watch enrollment or send claim.
On explicit act, the existing route verifies its live instance/pane, records spool
delivery, then types the SAME ID and enrolls existing lean receipt machinery.
The capsule and optional context are rechecked immediately before send and deferred
TTY use. Existing context bytes precede the card unchanged (plus a separator).
One immutable claim per message per transport stage prevents concurrent sends and
uncertain-effect retries. After a crash or soft miss: `land MESSAGE_ID`, tail-only
confirmation and receipt reconciliation; never delete claims or mint another ID.

The card renders `action`, `stopWhen` and `returnContract` verbatim, not as a new
summary. Open controlling reference bodies before acting: cite != program.
Named TTY delivery reads only `state/router/outbox/MESSAGE_ID.tty.txt`, never a
lane.latest card. The outgoing bytes and their full SHA are bound before send.
Primary-instance and fresh-terminal discovery run again at type; stale routing
cannot select another pane. No instance number is frozen into the compiled capsule.

Compilation and preview do not call may-act or WHO_OWES_ER. Typing calls the fresh
existing may-act gate (including receipt debt), without overriding its holds.
Read-only tail reconciliation is permitted even while a new typed effect is held.
Tail confirmation requires the full card, not only its ID/hash or `agent.send` OK.
`QUEUED` != `TYPED_ON_TAIL` != an independently bound ER; even full tail visibility
does not prove consumption or execution. Existing land/lean remain the ER consumers.

### Admission-window and predecessor bindings

For an admit-join task add `kind: "admit-join"` and an `admissionWindow`:

```json
{"contractRef":"join-contract","expires_at":"2026-09-20T15:00:00Z",
 "min_secs_remaining":610,"expiresPointer":"/expires_at",
 "floorPointer":"/min_secs_remaining"}
```

This is syntax, not a live admission. The referenced contract must be an exact
JSON file with those actual values at those pointers; include it in task references
with role `contract`. The compiler refuses missing or mismatched values, not expired
time. The immutable fan envelope and typed card add `fanned_at` and measured
`secs_remaining_at_fan`. Type recomputes seconds remaining and holds below the
contract's floor; it never refreshes a lease by updating a date. Fan metadata lives
in the same-ID send claim, not a sibling IR. Preview is not the later fan time.

`predecessorOwnerRefs` optionally names prior authority-role references already in
`authorityRefs`. These bytes stay untouched and are rehashed on use. Mutation fields
are not accepted by the schema. A genuine successor uses a new artifact and task ID,
not a rewritten prior YES or a new ID disguising an unknown delivery effect.

Legacy `route send --file` is unchanged and still spools without `--act`.
Legacy `ir <router-verb>` remains available; use `route verify LANE` for unambiguous
lane verification. New capsules are opt-in because old prose lacks enough fields
to safely infer a typed execution contract. Capp0 reference cards may use the
existing explicit courier; this release does not automatically dispatch Capp0.

## Efficiency and boundaries

No models, provider SDKs, embeddings, background pollers, full-tree search or
Graphify rebuild. A scoped query-result file can be pinned; raw `graph.json` cannot.
32 prerequisite / 64 reference / 32 KiB lens bounds; 8 KiB extra context and
12 KiB outgoing message. Graph/spec have separate hard caps in the blueprint.
Report byte sizes and cache reuse; actual token savings remain unknown.
For a tiny one-off message, indirection can cost more bytes than sending the
message directly. Prefer lenses for reused multi-task context; do not force legacy
one-line notices through a large spec. Bounded structure, not unconditional compression,
is the guarantee. The selected plan snapshot is caller-pinned, not an automatic archive census.

Mini is not box. Host/path/bind mismatches block; do not substitute an Air or mirror
path. Mirroring package code neither mirrors runtime capsules nor grants Mini-write
authority. The tower reads the configured AGNG2 tree but only writes its own state.
Do not feed source bodies into `action` text: actions come from admitted work orders;
corpus content remains evidence. No automatic PASS/GREEN/LIVE or authority inference.

Proof: `python3 -I -S scripts/check-ir-capsules.py` (isolated suite, no live effects).
Blueprint: [REFERENTIAL_IR.BLUEPRINT.v1.md](REFERENTIAL_IR.BLUEPRINT.v1.md).
Binding addendum: [REFERENTIAL_IR.ADDENDUM.v1.md](REFERENTIAL_IR.ADDENDUM.v1.md).
