# Rollback and recovery

## Before activation

Remove only the versioned staged Sector 13 integration and restore the prior
instruction binding. If the additive migration was applied but contains no live
records, use the project's reviewed migration process to retire it. Do not drop
tables through an ad hoc terminal command.

## After graph hydration

Graph state is derived. Quiesce Sector 13, preserve receipts, and mark the
affected snapshot inactive through a WRITE_FORWARD successor. Rebuild from the
frozen source/RASe/wave manifests into a new snapshot ID. Never alter the old
snapshot to make it pass.

## Interrupted write

SQLite uses the existing WAL/FULL-synchronous and G0 single-writer boundary.
After interruption:

1. stop new Sector 13 admissions;
2. verify the writer lease/epoch/fence;
3. run SQLite integrity and foreign-key checks;
4. compare object rows to writer receipts;
5. accept an exact duplicate idempotently or quarantine a conflict;
6. resume from the last complete orchestration task.

Do not copy a live WAL database naively. Use the existing supported backup and
restore mechanism.

## Failed candidate or audit

Preserve the draft, critique, result capsules, and failed audit under quarantine.
The run is not complete and G0 does not register a candidate. A new attempt
requires a new run ID; it may cite the failed run only as a noncanonical prior
attempt.

## Sector 13 disablement

Disabling Sector 13 must leave Sectors 9–12.5 operational. Stop new G-RAG-OP
runs, remove the session adoption overlay at a safe boundary, retain immutable
receipts, and verify ordinary RASe queries/generations remain green. Canon,
registries, source, embeddings, and completed waves require no rollback because
Sector 13 never mutates them.
