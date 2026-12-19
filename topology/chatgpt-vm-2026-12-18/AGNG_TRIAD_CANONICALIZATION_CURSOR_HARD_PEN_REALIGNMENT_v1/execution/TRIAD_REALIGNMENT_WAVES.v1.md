# Triad realignment workflow as successor work-order waves

Each wave has one accountable root and independent verification. Roots may dispatch bounded subwork to current children, but the root seals the result. Cursor is never accountable for a wave.

## Wave 0 — Package verification and immutable target baseline

Accountable: first canonical root receiving the order. Audit: A0.

Actions:

- verify the package manifest, sidecars, schemas, and self-test;
- identify the target repository/worktree and current authoritative tip;
- record source OID/tree when Git exists, otherwise seal a lexical path/hash/byte-count inventory;
- record dirty files and preserve unrelated Owner changes;
- freeze a migration ID, epoch, fence, and semantic idempotency key;
- prohibit source effects until baseline verification is green.

Pass: exact baseline receipt exists; secret count zero; no historical file is scheduled for in-place rewrite.

## Wave 1 — Complete Cursor dependency inventory and classification

Accountable: C0. Independent audit: A0.

Run the scanner across current source, contracts, schemas, work orders, fixtures, PEACH configs, CI, deployment configs, and ledger surfaces.

Classify every occurrence:

- `HISTORICAL_PRESERVED`: immutable evidence, allowed only behind a superseded/nonconsumable marker;
- `CURRENT_REQUIRED_DEPENDENCY`: must be migrated;
- `CURRENT_OPTIONAL_HARD_PEN`: allowed only with explicit nonblocking semantics;
- `PROSE_OR_EXAMPLE`: must not imply current authority;
- `AMBIGUOUS`: fail closed pending exact classification.

The audit must expressly cover `Cursor`, `CUR0`, `CUR1`, `CURSOR_CODEX`, `CURSOR_GROK`, `CLAUDE_CURSOR`, `CUR0-C0`, `CUR0-G0`, and `CUR0-A0` spellings.

Pass: every match classified; no ambiguous current authority match.

## Wave 2 — Canonical role, epoch, pair, and supersession commit

Accountable: C0. External publication: G0. Independent audit: A0.

Create a new triad successor head, never a rewrite of an old Cursor head. It must bind:

- canonical roots `[A0,C0,G0]`;
- canonical pairs `[A0-C0,A0-G0,C0-G0]`;
- exact role map;
- historical supersession registry digest;
- predecessor head;
- new epoch/fence/revision/high-water;
- Cursor class `BOUNDED_HARD_PEN`;
- Cursor required-dependency count `0`;
- triad high-impact threshold `3 of 3`;
- direct Owner predicates preserved.

Historical Cursor handshake/custody packages become `HISTORICAL_PRESERVED_SUPERSEDED_NONCONSUMABLE`. Do not decrement old counters or claim they never occurred.

Pass: all three roots independently read the same new head and A0 verifies lineage.

## Wave 3 — Handshake, custody, and peer-ledger canonicalization

Accountable pair lanes:

- A0-C0: A0 and C0; G0 is nonparty verifier.
- A0-G0: A0 and G0; C0 is nonparty verifier.
- C0-G0: C0 and G0; A0 is nonparty verifier.

For each pair, establish or reattest exact current dual-end subjects under the new triad epoch. The pair receipt must include common subject, custody, epoch, fence, revision/high-water, endpoint readbacks, and independent verifier verdict.

No Cursor endpoint appears as party, verifier, custody holder, or required destination. A historical Cursor pair digest may appear only inside the supersession lineage.

Pass: three pair rows current, dual-ended, pairwise verified, and collectively bind the same triad head. A package or PEACH ACK alone is not sufficient.

## Wave 4 — PEACH triad topology migration

Accountable: G0 for operational rollout; C0 for watcher/config source; A0 for audit.

Required autonomous inbox/watcher roots are exactly A0, C0, G0. Current children may receive through exact delegation. Remove CUR0 from required root enums and CUR1 from custodial-child bindings.

Every referential envelope must land in the recipient's `incoming/`, bind a sidecar-verified `subjectPath@subjectSha256`, carry a unique source/idempotency tuple, and distinguish transport from semantic effect.

Cursor may receive the optional notice template. Its envelope must set all four nonblocking booleans to false/false/false/false as defined in the constitution. No wave waits for its delivery or ACK.

Pass:

- A0, C0, G0 each show one current supervised watcher or exact approved pull-equivalent;
- root-to-root test matrix succeeds for all six directed routes;
- historical flat inbox is not replayed;
- Cursor unavailable test does not block any triad route or gate;
- transport effect count and unauthorized semantic effect count are zero.

## Wave 5 — Blockchain and Regular Exchange ownership migration

Accountable source/integration: C0. External operations: G0. Independent audit: A0.

Replace every current Step 3/4/5/5.5 and post-deployment field that requires CUR0:

- `cur0Destination` becomes `a0Destination` where an audit/acceptance destination is required;
- `C0_G0_CUR0` executor sets become exact C0/G0/A0 lane maps;
- `applicationIntegrationRoot: CUR0` becomes `applicationIntegrationRoot: C0`;
- UI work goes to C0 or an exact A0->A1 delegation;
- provider and public deployment effects remain G0;
- A0 receives immutable audit inputs and emits the independent verdict.

Step 4 remains a direct Owner acceptance when the governing chain order requires it. Triad receipts prove the technical candidate; they do not forge Owner acceptance.

Pass: source tests, runtime/genesis digests, D1A separation, transaction policy, software-only custody, and all exact Step 3/4/5 preconditions are green without Cursor.

## Wave 6 — Netlify, Supabase, local app, and public-cloud path

Accountable application/source: C0. Accountable provider/deployment: G0. Independent audit: A0.

Required sequence:

1. build and test local application against the exact chain/bridge interface;
2. apply Supabase changes through versioned migrations and preview/staging;
3. discover the current Supabase CLI/library versions and hosted-versus-self-hosted mode, then enforce explicit Data API grants where needed, RLS, and production security checks;
4. produce a Netlify Deploy Preview under nonproduction configuration;
5. run end-to-end staging tests from UI to Supabase and blockchain read/write paths;
6. seal exact preview, migration, build, environment-name (not secret), and chain endpoint readbacks;
7. obtain A0/C0/G0 convergence at the designated public-deploy gate;
8. run the admitted production deploy and post-deploy canaries;
9. roll back or fail closed on mismatch.

No Cursor installation, token, ACK, build, receipt, or availability is a prerequisite. Cursor is not a credential recipient.

Pass: the live public URL, Supabase project/migration head, blockchain network/genesis/runtime, local app build, and Regular Exchange interface all bind the same release and pass independent canaries.

## Wave 7 — Cursor bounded hard-pen placement

Accountable: C0 for source-task boundary. Audit: A0.

Publish the optional Cursor role notice. If Cursor is reachable, request only a noncustodial acknowledgment. Remove or disable any current Cursor watcher requirement, root identity, custody record, verifier role, deployment credential, and quorum vote.

Future Cursor work must use the bounded-work contract. A canonical root owns admission of every output.

Pass: Cursor absent simulation is green; a forged Cursor root receipt is rejected; a valid bounded output remains advisory until canonical-root admission.

## Wave 8 — Negative, restart, and adversarial verification

Accountable test implementation: C0. Operational fault tests: G0. Independent audit: A0.

Mandatory tests:

- all canonical root routes and pair readbacks;
- common epoch/fence/high-water enforcement;
- two-of-three cannot pass a 3-of-3 high-impact gate;
- Cursor receipt cannot fill a missing root receipt;
- Cursor silence cannot block;
- CUR1 cannot inherit custody;
- stale Cursor package cannot become current by filename or transport ACK;
- historical sealed bytes remain unchanged;
- missing direct Owner predicate still blocks where required;
- PEACH sidecar mismatch, duplicate, path escape, message-supplied command, and secret-like payload reject;
- provider preview cannot be promoted without exact production order;
- Supabase migration divergence and Netlify deploy mismatch fail closed;
- restart reconstructs the same triad tip and processed-message cursor.

Pass: all tests green, no unauthorized external effect, zero secrets in evidence.

## Wave 9 — Independent convergence and final seal

Each root emits a separate completion receipt over the same:

- target baseline and final source identity;
- role, pair, supersession, and PEACH topology digests;
- blockchain/runtime/genesis and custody digests;
- Netlify/Supabase/local-app/Regular Exchange release readbacks;
- direct Owner predicate state;
- post-migration Cursor dependency audit;
- test inventory and result digest.

A0 checks all three receipts and seals the final convergence audit. G0 publishes the operational tip. C0 seals source provenance.

Pass only when:

```text
canonicalRootReceiptCount = 3
canonicalRootReceiptMatchCount = 3
hiddenCursorRequiredDependencyCount = 0
cursorVoteCount = 0
cursorCustodyCount = 0
cursorRequiredPeachAckCount = 0
historicalRewriteCount = 0
secretMaterialCount = 0
applicableOwnerPredicateMismatchCount = 0
```

Terminal: `TRIAD_CANONICAL_CURRENT_CURSOR_NONESSENTIAL_GREEN`.
