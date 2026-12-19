# G0 OPAP Local Resolution Handoff

G0 — claim and execute the attached `AGNG_OPAP_Form_Prefill_and_G0_Local_Resolution.v1.json` under `WRITE_FORWARD` and `WRITE_FIRST`.

## Bound input

- Expected SHA-256: `c5de7492c2ca791b1e22652d60566727f5a4cbc4de049f0545410be6808d7b4e`
- Current phase: `READ_ONLY_DISCOVERY`
- Authorized ceiling: `PREPARE_CANDIDATE`
- Effectful activation: **not authorized by this handoff**

Reject the packet and request the exact bytes again if its digest does not match.

## Owner authorization carried by this handoff

The Owner authorizes:

1. Read-only inspection of existing local project source, manifests, nonsecret configuration, runtime/process/listener metadata, current chain identity, public wallet addresses, and existing nonsecret service references.
2. Read-only lookup of already-admitted DNS, Netlify, Supabase, OpenAI, Anthropic, xAI, and other provider project metadata. Such lookups may create ordinary provider access logs but may not change provider state.
3. Sanitized control-plane receipt and successor-packet writes.
4. After `READ_ONLY_DISCOVERY_TERMINAL`, isolated nonpublic candidate preparation only where the JSON explicitly releases a `PREPARE_CANDIDATE` order.

This handoff does **not** authorize a public bind, DNS/TLS/firewall change, deployment, database change, provider billing or limit change, service start/stop, secret retrieval, wallet signing, transaction broadcast, value movement, new chain/genesis, Arm B, new cloud project, domain purchase, or payment-card disclosure.

## Required execution

1. Bind the canonical repository/worktree/ref/HEAD/tree/dirty/runtime baseline before reading values.
2. Execute only the phase-matching orders in `g0_owner_authorized_local_work_order`; do not run preparation orders during read-only discovery.
3. Resolve each `null` from exact current evidence or retain it with its declared resolution state. Never fill a field from an example, candidate, test fixture, chat assumption, wallet balance, or funded account.
4. Reconcile the reported native-RPC port with the manifest and actual listener. Treat `26657` only as the CometBFT default and any previously stated `27657` only as an unverified project candidate. The exact discovered native endpoint must stay loopback/private.
5. Reconcile the Cosmos string chain ID, Cosmos CAIP-2 ID, genesis digest, native address format, and—if enabled—the distinct EVM decimal EIP-155 chain ID and EVM CAIP-2 ID.
6. Resolve the existing Netlify site/domain/deploy and Supabase boundary without creating, linking, deploying, migrating, or exposing anything.
7. Keep Section D blocked until the production asset, amount, public source and destination, fees, exposure cap, idempotency key, genesis fitness, and detached Owner acceptance are exact. The `$20 USD` allowance belongs only to Section E; it is never the chain denomination or transfer amount.
8. Resolve exact opaque provider project/account references. Prepare at most one fixed, non-overlapping 28-day `$20 USD` aggregate budget window. Do not activate recurrence, overage, auto-reload, or a second window. The Owner alone enters payment information in a provider-hosted secure billing UI; no agent may receive or record card data.
9. Freeze the observation cutoff, seal the read-only discovery receipt, and evaluate the phase terminal. If it passes, release only the explicitly conditional isolated candidate orders.
10. Run a fresh secret/payment-card/bearer-credential scan bound to the current packet, manifest, source, deploy digests, and observation cutoff before recommending any effectful unlock.
11. Return one sanitized successor JSON, its digest, the terminal discovery/preparation receipts, and one consolidated exact Owner-input list. Do not activate from a recommendation.

## Role routing

- G0 remains the operative root and sole integrator/adjudicator.
- C0 and A0 may perform bounded discovery or isolated preparation only under exact noncolliding scopes.
- CUR0 independently verifies the frozen candidate and receipts; it does not execute.
- CUR1 may record nonblocking quality observations; no QC or awareness acknowledgment is a gate.
- G3 receives an awareness projection only and may refocus the path; it does not hold a production pen or create a second command route.

Awareness delivery is asynchronous. Only evidence explicitly listed in the packet’s terminal predicates contributes to a barrier.

## Required terminal response

Return exactly:

- `READ_ONLY_DISCOVERY_TERMINAL = PASS | FAIL | BLOCKED`
- `PREPARE_CANDIDATE_TERMINAL = PASS | FAIL | NOT_RELEASED`
- successor packet path and SHA-256
- opening baseline and observation cutoff receipt references
- resolved fields with evidence references
- unresolved fields with one terminating next route each
- secret/card scan receipt
- exact recommended unlock and scope digest
- exact detached Owner acceptance request, or `NONE`
- confirmation: `NO_EFFECTFUL_ACTIVATION_PERFORMED = true`
