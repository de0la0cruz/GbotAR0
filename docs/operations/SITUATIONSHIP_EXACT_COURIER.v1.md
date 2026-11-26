# Situationship two-message courier scope

Owner's direct reply “yes until finished” accepts the preceding question's
transport-only exception for the two already-pinned coordination requests.
`state/owner/SITUATIONSHIP_COURIER_CONSENT.20261011.v1.json` records that reply;
it is not a signed Owner stamp or runtime admission. Its SHA is pinned in
`lib/measure/situationship_courier_scope.py`. The conservative local delivery
cutoff is 2026-10-11T19:45:00Z, not a lease renewal.

Only the exact G0 admission-evaluation and A0 audit-designation capsules,
message IDs, full rendered card hashes, host and worktree bind qualify.
Preparation stays read-only with respect to transport. At dispatch the policy
is checked before the initial send. Existing atomic send claims prevent replay;
full tail evidence is still required for the typed classification.

Live reconciliation found that `dev send` delivered to both editor-backed
agents despite its inbox-only acknowledgement. The later `terminal.focus`
failed before `agent.send`; recipients were already reading the exact requests.
Do not retry these cards. The scoped route now follows its single send with
tail-only confirmation, never a second type hop. Historical failed-focus and
TTY-claim records remain intact. A missing full-tail echo stays unknown even
when recipient activity proves receipt; substantive returns are separate proof.

The exception skips only the generated aggregate `GATE4_BLOCKED: tool ≠ GREEN`
warning for these coordination messages. Gate4 remains unsatisfied. Explicit
holds/ANDON, stale measurements, offline hosts, live pane identity, receipt
debt and unknown prior effects still stop delivery. All unscoped messages keep
their prior behavior. No continuation exception may be combined with this one.

Previous consent, capsules, cards and blocked receipts remain unchanged. Their
historical statements about no transport exception describe the prior state;
this successor permits delivery only, not recipient execution through a hold.
Admission and two sequential independent audits remain separate future proofs.
