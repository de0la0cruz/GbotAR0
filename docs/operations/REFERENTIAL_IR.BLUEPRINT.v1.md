# Referential intermediate representations — blueprint and build contract

Scope: GbotAR0's own `main` development head. AGNG2 remains a read-only bound
source of named references. No dispatch, cloud deployment, workflow advancement,
new service, model invocation, authority change, or GREEN stamp is part of this build.

## Audit: what already exists

The measured baseline is `1.20.21-supervised-agency`. It has substantial scripted
delivery infrastructure, not an absence of IR tooling:

- `router/envelope.py`: typed instruction identity, predicates, references,
  authorized/prohibited action descriptions and a TTY renderer.
- `router/instructions.py`: named reusable cards and wave dependency descriptions.
- `router/send.py`, `delivery.py`, `tty_inject.py`: live routing checks, spool,
  same-message TTY delivery and separate execution receipts.
- `lean/front_run.py`: fan-time exact-receipt obligations; no new poller is needed.
- `wf` remains work-order truth; supervisor and spine are existing consumers.

`IR.*` currently identifies routed instructions; that identifier alone does not
provide a normalized intermediate-representation graph. Missing: a strict reusable
task/dependency/reference model, deterministic per-task projection, content-addressed
storage, a bounded recipient read command, and digest-checked attachment to routing.
The baseline offline hardening command passed 291 tests with zero effect violations.
The checkout is already dirty; existing changes must be preserved.

## Design

```text
explicit plan/spec + exact reference pins (no inferred authority)
            |
     deterministic compiler -- no models, no recursive corpus search
            |
    shared content-addressed IR graph in tower state
            |
     selected task + complete prerequisite closure + referenced artifacts
            |
    bounded lane lens -> content-addressed capsule -> short reference card
            |
    existing route send -> existing same-ID tty-inject -> existing land/lean
```

This graph is an operational dependency graph, not a replacement for Graphify's
knowledge graph. Pre-existing graph/query outputs can be pinned as references;
the compiler does not rebuild or ingest Graphify's raw graph, read the archive,
infer semantic relations, or schedule tasks. Completion labels in a plan remain
claims, not dynamically proved receipt joins.

### Typed input

Versioned JSON spec: run ID, snapshot SHA, objective, exact authority references,
reference table, task table. Each task names its stable message ID, lane, host,
mode, next action, dependencies, reference IDs, stop conditions and return contract.
All fields are explicit. Unknown fields, duplicate IDs/keys, dangling edges,
cycles, invalid lanes/modes/digests, omitted authority for execution-mode requests,
and over-budget input fail closed. Text is descriptive data, never code to execute.

References name `tower` or the configured `worktree`, a relative regular-file
path and full expected SHA-256. No guessed paths, URL fetches, secrets, symlinks,
path traversal, or alternate roots. Hash file bytes without reproducing bodies.
Output binds the measured compiler host, tower/worktree paths and bind-file SHA.
Same path strings on Mini/Air/box do not establish shared-host identity.

### Content addressing and lens

Canonical sorted JSON (UTF-8, finite JSON values, compact separators) produces the
graph and capsule hashes. Generated objects have no clock/random field. Same input
bytes and bindings yield the same objects and reuse existing bytes; changed inputs
yield successors. Existing content-addressed objects may not be overwritten.

The selected lens includes one executable task description, prerequisite summaries,
and only the references needed by that task and its entire prerequisite closure,
plus authority references. Dependencies are marked context, not dispatch instructions.
If the closure exceeds the configured hard limits, fail rather than truncate it.
Store full IR on disk once; send only message ID, capsule location, full digest,
recipient, retrieval command and proof boundaries. Existing explicit message context
can accompany that card unchanged, subject to a byte cap and an outgoing-body hash.

### Commands and integration

- `gbotar0 ir build --spec FILE --task ID`: no-write preview; `--act` writes only
  content-addressed tower-local graph/capsule files.
- `gbotar0 ir verify --capsule FILE --expect SHA`: verify exact envelope, graph,
  deterministic lens, current host/bind and referenced bytes; report metadata only.
- `gbotar0 ir view --capsule FILE --expect SHA --section task|dependencies|references|all`:
  bounded verified view, not full referenced file bodies.
- `gbotar0 route send LANE --capsule FILE --expect SHA [--file CONTEXT]`:
  **new capsule mode previews by default**. `--act` uses existing spool + same-ID
  TTY delivery. Legacy `route send` and `ir <legacy-router-verb>` semantics remain.

Capsule-aware sends revalidate before transport and again before deferred TTY use.
The target lane must match the capsule; recipient execution still checks its own
identity, live authority, holds and current admission. A local one-shot send claim
precedes the effect. Concurrent/repeated sends and uncertain results stop with the
same message ID; no ID churn to evade ambiguity. Existing delivery/execution/lean
mechanisms retain ownership of those states. No new truth ledger or scheduler.

### Bounds and honest efficiency

Hard caps: 256 KiB spec, 128 tasks, 256 references, 32 prerequisites in a lens,
64 lens references, 32 MiB per referenced file / 64 MiB aggregate per validation,
32 KiB lens, 8 KiB additional outgoing context, 12 KiB outgoing message. Paths and
text are length-limited. Report exact graph/lens/card bytes and cache reuse; model
calls for compilation are zero. Token counts and real token savings remain unknown
until matched measured runs establish them. Never call byte reduction token savings.

### Safety and failure semantics

INJECTED != DONE; RECEIVED != DONE; PASTE_LANDED != SIGNED; LIVE != GREEN;
MATCH != PRODUCT_PASS; capsule != admission; custody bind != consumable lease.
No authority is created by a hash. No provider/model call, shell evaluation,
root rebinding, permission expansion, AGNG2 write, generated completion receipt,
automatic retry or cloud-to-Mini recovery writer follows from compilation.
Expired authority is not extended: reference matching cannot adjudicate its validity.
Missing remote references/host mismatch block; no automatic mirror-path substitution.

## Ordered implementation and acceptance

1. Freeze this blueprint and baseline evidence; preserve unrelated dirty files.
2. Implement strict compiler, bounded DAG lens, safe file access and immutable store.
3. Add CLI and capsule-specific route adapter without changing old sends.
4. Bind capsule metadata through delivery and validate it before deferred TTY effects.
5. Add offline negative tests: corruption, stale pins/binds, wrong host/lane,
   secret paths, symlinks/traversal, cycles/closure overflow, missing authority,
   deterministic reuse, context preservation, unknown-effect replay and concurrency.
6. Run isolated hardening and mirror-apply regressions plus a disposable CLI example;
   report byte measurements and actual test outputs. No real lane send in tests.
7. Update short operating surfaces/version and a cumulative code-only release manifest;
   write a scoped receipt and handoff. Prior Owner GREEN does not cover new bytes.

Rollback: leave prior release and proof receipts intact; a later approved rollback
may restore only this release's code. Content-addressed generated IRs are historical
references; this build deletes neither them nor source material.
