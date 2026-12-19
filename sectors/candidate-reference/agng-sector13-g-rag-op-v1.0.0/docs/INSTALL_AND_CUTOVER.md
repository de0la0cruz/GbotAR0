# Installation and cutover

## Phase 0 — preserve the green baseline

1. Resolve the canonical Mini repository, instruction chain, current commit,
   worktrees, dirty paths, and live role map.
2. Verify Sector 12, Sector 12 A, Sector 11, Sector 12.5, AEN epoch/fence, and
   WRITE_FORWARD status from their live records.
3. Discover every completed green RASe wave dynamically. Record manifest
   digests and artifact counts; do not assume there are exactly two waves or a
   fixed count.
4. Freeze current source, Tier 1A, Tier 1B, ASTsp, SSE model/profile, Spark, and
   output-root identities.
5. Run current baseline tests and take a supported consistent SQLite backup.
6. Prove the candidate root is disjoint from source, registries, and database.

Stop on ambiguity or pre-existing red status. Sector 13 does not repair another
sector under this installation authority.

## Phase 1 — verify and stage

1. Verify the delivery SHA-256 and ZIP integrity.
2. Extract into a versioned staging directory outside the live runtime.
3. Run `npm test` and `npm run verify` with no network access.
4. Compare the package migration with the live schema and repository migration
   conventions.
5. Select additive integration paths beneath the existing workflow boundary.

No daemon, model, database engine, or external framework is installed.

## Phase 2 — additive database integration

1. Acquire the current G0 single-writer lock and epoch/fence-bound lease.
2. Reverify backup, free space, WAL state, and active writers.
3. Apply `migrations/001_sector13_graph_rag.sql` through the current migration
   mechanism in one transaction.
4. Run SQLite integrity and foreign-key checks.
5. Release the writer lock and confirm ordinary Sector 12 queries remain green.

Rollback before activation is removal of the staged code and, only through a
separately reviewed migration, empty `sector13_*` tables. Never drop populated
tables merely to “retry.” The baseline database backup remains the recovery
boundary.

## Phase 3 — live adapter and graph shadow

1. Implement the smallest adapter from live Sector 12/12 A receipts/tables into
   `SECTOR13_RASE_GRAPH_INPUT_BUNDLE`.
2. Do not use an LLM to discover factual graph edges.
3. Build a snapshot from all selected completed waves and validate every feed,
   locator, digest, edge class, and observed count.
4. Register the snapshot through G0.
5. Rebuild it from the same inputs and prove byte-identical graph identity.
6. Delete the shadow JSON projection, rebuild it from SQLite/live receipts, and
   prove recovery without touching source.

Exit only as `SECTOR13_GRAPH_PROJECTION_GREEN`.

## Phase 4 — orchestration shadow

1. Resolve exact healthy agent identities and capabilities. Do not invent child
   IDs.
2. Create one bounded query from already-receipted RASe evidence.
3. Retrieve and validate all five input classes plus remainder.
4. Run the task state machine with fixture or non-prose shadow outputs.
5. Interrupt one Air/child task, resume from its last accepted capsule, and
   prove no duplicate durable write.
6. Attempt prohibited role substitutions and stale result replay; both must
   fail.

Exit only as `SECTOR13_SHADOW_ORCHESTRATION_GREEN`.

## Phase 5 — one real canary

Run one small, substantive synthesis over an Owner-admitted wave/topic scope.
Require primary citations, five-part material use, remainder, one critique, one
revision, A0 audit, and G0 registration. Verify before/after source and registry
hashes are unchanged.

Do not add the canary to canon. Do not place its prose on AEN. Exit only as:

```text
SECTOR13_CANARY_CANDIDATE_GREEN
```

## Phase 6 — live adoption

Install the concise adoption instruction at safe session boundaries for the
active Agentastic agents. Record the package, schema, graph, retrieval profile,
role-map, and canary digests in the current WRITE_FORWARD adoption record.

Declare live only when all prior terminals are green:

```text
LIVE_SECTOR13_G_RAG_OP
```

Activation means Sector 13 is available. It does not authorize continuous
generation, source promotion, public publication, or unbounded agent loops.
