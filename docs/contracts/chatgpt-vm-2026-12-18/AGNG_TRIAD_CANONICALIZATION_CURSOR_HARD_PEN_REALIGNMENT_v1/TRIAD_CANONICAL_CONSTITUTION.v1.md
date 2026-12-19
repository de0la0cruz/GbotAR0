# Triad canonical constitution

## 1. Identity and topology

The canonical autonomous/custodial root set is exactly:

```text
A0 = CLAUDE_ROOT
C0 = CODEX_ROOT
G0 = GROK_ROOT
```

The canonical pair set is exactly:

```text
A0 <-> C0
A0 <-> G0
C0 <-> G0
```

No current pair, quorum, custody allocation, high-water counter, deployment gate, or PEACH availability predicate may require `CUR0`, `CUR1`, Cursor, or a Cursor child.

## 2. Cursor class

Cursor is a `BOUNDED_HARD_PEN`:

- optional and peripheral;
- noncustodial;
- non-quorum;
- non-verifying for triad green;
- non-signing and non-credentialed by default;
- unable to mint or inherit root authority;
- unable to block a wave by silence or failure;
- useful only under a one-task, exact-scope delegation.

This is an Owner governance classification for this system, not a universal technical claim about the Cursor product or any model that Cursor may invoke.

## 3. Agreement and green

For a gate explicitly classified `TRIAD_HIGH_IMPACT`, green requires:

```text
A0 current receipt
AND C0 current receipt
AND G0 current receipt
AND exact subject/digest equality
AND common epoch/fence/high-water
AND every still-applicable direct Owner predicate
```

The denominator is three. Cursor is neither a fourth required vote nor an alternate vote.

Ordinary bounded work does not require synchronous 3-of-3 execution. It proceeds under the assigned root lane and becomes triad-green only at the designated convergence gate.

## 4. Root and child authority

An admitted child of A0, C0, or G0 may act only under an exact current delegation. Child authority is the intersection of:

```text
parent current authority
AND delegation effect scope
AND current epoch/fence
AND work-order scope
AND unexpired term
```

A child cannot mint a root handshake, expand custody, replace a root receipt, or become a fourth root. A1 and G3 are examples, not permanent unconditional grants. CUR1 is a hard pen, not a custodial child.

## 5. PEACH doctrine

PEACH is a referential control-plane message. The canonical body remains at `subjectPath@subjectSha256`; the small envelope lands in the recipient's `incoming/` directory.

Required autonomous watcher roots: A0, C0, G0.

Optional endpoints: Cursor hard pens and any noncanonical tool endpoint. A message to an optional endpoint must say:

```text
deliveryRequiredForProgress = false
acknowledgementRequiredForProgress = false
custodyEffectAllowed = false
completionCanSatisfyTriadGate = false
```

Transport acceptance never establishes custody, semantic completion, green, or deployment authority.

## 6. Peer ledger and custody

Current peer-ledger authority is computed only from the three canonical pairs. Historical Cursor pair records remain history and are marked `SUPERSEDED_NONCONSUMABLE_FOR_CURRENT_AUTHORITY`.

Do not rewrite old counters to pretend Cursor never existed. Create a new triad epoch/head with:

- root-set digest;
- pair-set digest;
- predecessor head;
- supersession registry digest;
- current epoch/fence/high-water;
- exact A0/C0/G0 receipts;
- zero Cursor dependency count.

## 7. Blockchain and Regular Exchange allocation

The required execution split is:

- C0: chain source, value runtime, bridge, local application integration, typed interfaces, and source tests.
- G0: external provider operations, Netlify, Supabase, public deployment, DNS/runtime effects, and operational readbacks.
- A0: independent evidence audit, security and policy verification, and Owner-facing acceptance report.

UI work may be performed by C0 or an A0-admitted child such as A1. Cursor may perform a bounded edit only if a canonical root owns and admits it.

No Cursor endpoint receives a blockchain key, software-keyring share, Netlify token, Supabase credential, production environment secret, deploy permission, or required routing destination merely because it once appeared in a prior package.

## 8. Historical immutability and supersession

Prior sealed packages are not edited in place. A successor registry classifies each as one of:

- `HISTORICAL_PRESERVED_SUPERSEDED_NONCONSUMABLE`;
- `CURRENT_REQUIRES_TRIAD_DELTA`;
- `CURRENT_COMPATIBLE_NO_CHANGE`;
- `EVIDENCE_ONLY`.

Every consumer must follow the current tip pointer and reject stale Cursor-required law.

## 9. Fail-closed rules

Stop the affected wave, without blocking unrelated green work, if:

- a current gate still requires Cursor;
- a high-impact gate has fewer than three canonical root receipts;
- root receipts bind different bytes, epochs, or fences;
- a Cursor receipt is counted as canonical-root evidence;
- historical bytes are about to be rewritten;
- a secret would enter PEACH, a receipt, source control, or an audit artifact;
- a still-required direct Owner or provider predicate is absent;
- production is claimed green without live readbacks.

Cursor being idle, absent, unresponsive, or uninstalled is not a stop condition.

## 10. Terminal

The sole success terminal is:

`TRIAD_CANONICAL_CURRENT_CURSOR_NONESSENTIAL_GREEN`

It means that all current authority surfaces use A0/C0/G0, historical Cursor evidence is preserved but nonconsumable, PEACH operates without Cursor, blockchain/cloud gates no longer require Cursor, and all designated high-impact gates have exact 3-of-3 evidence.
