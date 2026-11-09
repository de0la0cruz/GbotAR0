# Exact B6 continuation delivery scope

This repair is not a general debt waiver or activation grant. It is a read-only
gate for Owner decision `b928552ab04fd8df679aee52666e8ac598ebd63efb4a2630c0815b4eaf7d393c`,
G0 admission `2c21567d373a76d0a005ad7714ed32a53b8c393465ad8135fc9cac285d0f6379`,
and only `IR.B6.s13-playable-c0-20260913T181547Z.b6.registry.attempt2` to A1.

## Root cause and correction

`surface.py` reports aggregate `WHO_OWES_ER` and `ER_STALE` debt. The former
inject gate treated that aggregate as a barrier to every lane and new card.
An unrelated debt is not the new assignment's idempotency state. The exact
join now rehashes Owner, resource children, selected package and journal;
same-card receipts, claims, pending journal files or a delivery intent deny
another send. Debt remains visible and unpaid. Unscoped operations retain
their former HOLD behavior.

The exact generated `GATE4_BLOCKED: tool ≠ GREEN` advisory is likewise not
proof of a B6 barrier: this pinned Owner act is source-local, zero model/store
and no-chain. That advisory is reported as unsatisfied, never GREEN. Other
Gate4 details, explicit ANDON, host/route failures and stale measurements hold.
This is local same-user policy verification, not a cryptographic signature.

## Caller contract

`may-act tty-inject --lane A1 --target <exact-ID> --continuation-join <path>
--join-sha <full-SHA>` accepts only the exact join reference. Both flags are
required. It does not dispatch or pay an ER. The versioned B6 caller must pass
the join matching its selected bytes at check, prepare and dispatch. The native
executor retains point-of-send identity, child/parent, resource and no-resend
checks. A durable JSON boolean never supplies live identity or return proof.

With five original journal frames, at least 610 seconds must remain before
preparing a task. With the sixth continuation-bound frame, the existing 600s
task clock must still be live; it cannot be renewed by re-preparation. A pending
or advanced journal requires reconciliation, not reset.

This admission expires 2026-09-15T14:11:41Z. Its last possible 610s start is
14:01:31Z. The repair completed after that cutoff: no successful live send is
claimed. A1's standby ER at 13:56:11Z is RECEIVED, not an attempt2 result. A
fresh G0 resource window and exact authorized join are required before dispatch;
this repair does not automatically retarget its pinned admission.

Tests use isolated fixtures, including expiry, the 610/609s boundary, wrong
lane/target/hash, package drift, journal drift/partial state, same-card unknown
effect, preserved ANDON and explicit holds, and unchanged unscoped behavior.
Predecessor B6 packages and attempt1 evidence remain unchanged.
