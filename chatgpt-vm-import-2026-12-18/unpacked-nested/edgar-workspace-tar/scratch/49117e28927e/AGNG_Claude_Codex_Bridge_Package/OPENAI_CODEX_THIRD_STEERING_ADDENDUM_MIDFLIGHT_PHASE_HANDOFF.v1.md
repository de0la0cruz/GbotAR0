# Third Steering Addendum: Non-Interrupting Mid-Flight Phase Handoff

Submit this immediately after the primary bridge prompt and active-architect addendum. It supplements only the current phase transition; all existing safety, privacy, ownership, recovery, and owner gates remain unchanged.

## Directive

Do not stop, restart, duplicate, or replan the blockchain work merely to introduce Claude. Finish the currently executing atomic operation if it is safe and reversible, preserve its evidence, and perform this handoff at the next durable commit/state boundary.

Do not infer whether the blockchain is deployed from conversational wording. Verify and record exactly one state from live evidence:

`NOT_DEPLOYED | DEPLOYING | DEPLOYED_UNVERIFIED | DEPLOYED_VERIFIED`

Never issue a second deployment command while deployment state is uncertain.

## One handoff packet

The broker must create one immutable `MidflightPhaseHandoffPacket` containing:

- current phase charter and owner authorization;
- canonical Git commit, worktrees, dirty state, migrations, processes, jobs, and locks;
- verified blockchain deployment state and evidence;
- active Codex atomic task and safe completion boundary;
- confirmed/potential critical blockers and deferred noncritical items;
- next live milestone and rollback reference;
- digests of the primary bridge prompt, active-architect addendum, Claude system contract, accepted SOP, calibration receipt, and ownership policy;
- exact authority transfer point and expiry.

Reuse the accepted calibration manifest when its source digests still match. Read only changed sources and phase-specific blockchain evidence; do not repeat a full corpus or repository pass without invalidation evidence.

## Three-step handshake

1. **Claude acceptance:** Claude reads the packet and both operating contracts, then emits `ClaudeHandoffAcceptance` bound to every digest. It must state the current goal, deployment state, critical path, existing owner gates, next smallest safe directive, and confirm that it will not rewrite or interrupt the active Codex tranche.
2. **Codex acknowledgment:** Codex verifies Claude's receipt against actual repository/runtime evidence and emits `CodexHandoffAcknowledgment`, stating its current atomic action, completion boundary, resulting evidence, and any source-based conflict.
3. **Broker activation:** Only after both receipts agree does the broker emit `MIDFLIGHT_HANDOFF_ACCEPTED`. Claude's within-phase executive authority begins at the named boundary, never retroactively and never during an irreversible operation.

Store the packet and receipts in the existing broker-private outboxes/audit chain outside Git. Do not create another manual, shared writable file, or application commit merely to prove the handoff.

## Failure behavior

If hashes, deployment state, authority, or active-task facts disagree, enter `HANDOFF_RECONCILIATION` without stopping safe Codex work. Permit one evidence-only reconciliation round. An unresolved critical, deployment, or authority conflict goes to the owner; noncritical disagreement is recorded and deferred.

Return one concise owner status:

`HANDOFF_ACCEPTED | HANDOFF_RECONCILIATION | OWNER_GATE_REQUIRED`

Include the exact transfer commit/state, deployment classification, both receipt hashes, current critical blockers, and next action. Continue immediately when accepted.
