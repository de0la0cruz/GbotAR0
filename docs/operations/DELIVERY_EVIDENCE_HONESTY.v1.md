# Delivery evidence and ER debt

This source repair does not authorize dispatch, receipt fabrication, activation,
or a scheduler. The spool is router backlog, not proof that a lane was notified.

## Evidence rule

`tty_typed is True`, `cli_confirmed is True`, and integer `rc == 0` are all
required for a confirmed delivery projection. Failure/unknown lifecycle labels
cannot be upgraded by those flags. `ok`, a command exit code alone, a claimed
INJECTED lifecycle, inbox writes, and `already_typed` alone are insufficient.
These are local transport records, not cryptographic identity or execution proof.

The native sender records a same-pane tail observation with message ID, time,
typed-body digest, tail digest, and its actual match method. Legacy matching and
exact capsule matching remain explicitly distinguished. Raw tail text is not
persisted by this observation. A legacy `observed` boolean is not retroactively
upgraded: effective observation remains UNKNOWN unless this evidence exists.
TTY-tail observation does not establish that a human read the card or that the
receiving agent executed it.

If a send was attempted but tail confirmation is missing (including RPC errors),
the result is EFFECT_UNKNOWN. Subsequent invocation may inspect the tail; it
must not send again if that readback cannot reconcile the prior effect. No
automatic retry, changed ID, or scheduler is introduced by this repair.

## Debt and history

Only a confirmed delivery with an absent ER owes an acknowledgement write.
RECEIVED, EXECUTING, and WAITING are separately visible as execution pending.
They are not another missing ER and do not establish completion. Unconfirmed,
spooled, failed, and unrecorded deliveries do not enter WHO_OWES_ER or ER_STALE.
LOOK/land stop for reconciliation on those records; they do not request a fake
ER or an automatic resend. Unconfirmed deliveries do not enroll new ER watches.

Historical files stay unchanged. Shared readers apply a conservative effective
projection, retaining reported lifecycle/observation metadata. Full receipt
evidence takes precedence over stale latest pointers. Append-only correction
receipts identify exact original path+SHA; they are router corrections, not lane
acknowledgements, new delivery evidence, or permission to replay old cards.

The chosen spool remedy is exclusion from lane debt plus separate backlog
reporting. Automatic draining is not installed: old spool cards can contain
expired authority and unknown prior effects. Future dispatch requires its own
current scope, exact-card reconciliation, and admission.

INJECTED != DONE. RECEIVED != DONE. No B6 PASS, GREEN, LIVE, or Path-1 change.
