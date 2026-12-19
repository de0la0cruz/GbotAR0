# CUR0 Owner Audit and Custody Modulation v1

This is a read-only Owner audit instruction for the completed CUR0 three-root-handshake activation. It tests live state rather than accepting the prior agent's narrative or package artifacts as proof.

Give `PASTE_THIS_TO_CURSOR_OWNER_AUDIT.v1.md` to the same Cursor task window. The audit is procedurally independent: it starts a new read-only audit ledger, recomputes the completed run, and obtains current matching evidence from both roots and the recused verifier for every pair.

The only green result is `OWNER_AUDIT_GREEN_BOTH_ENDS_CURRENT`. A package, completion receipt, PEACH acceptance, or one-sided readback is insufficient.

If green, task-specific custody may later be modulated with `CUR0_TASK_CUSTODY_MODULATION_WORK_ORDER.schema.json`. That work-order class does not recreate or enlarge root custody; it binds a specific workflow, wave, action, resource scope, duration, and fence under an already-current root handshake and custody allocation.
