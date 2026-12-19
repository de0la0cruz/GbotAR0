# Evaluation and acceptance

## Package gates

- package manifest covers every file and contains no symlink/hardlink;
- every JSON file parses strictly without duplicate/dangerous keys;
- package contains no private keys, credentials, or executable shell bridge;
- Node version is at least 24.15;
- dependency count is zero;
- unit and policy tests pass from the package and a fresh ZIP extraction.

## Graph gates

- every chosen green wave manifest is bound and counts are observed dynamically;
- all five feeds are present and digest-bound;
- every feed artifact ID resolves to the exact evidence class;
- every edge endpoint exists and every edge class is admitted;
- semantic edges bind model profile, similarity, and non-promotion claims;
- graph rebuild from identical inputs is byte-identical apart from explicitly
  excluded wall-clock receipt fields;
- graph is recoverable without source mutation.

## Retrieval gates

- anchor contains both Tier 1A and Tier 1B evidence;
- structure contains ASTsp evidence;
- resonance contains SSE hypothesis evidence;
- Spark contains a cited noncanonical proposal;
- remainder contains explicit counterpoint/remainder or bounded frontier;
- every selected node has a valid locator;
- retrieval budgets and depth are respected;
- query text is not persisted;
- raw cross-tier scores are not summed.

## Orchestration gates

- exactly five evidence tasks are initially ready;
- dependent tasks cannot run early;
- exact actor bindings are enforced;
- one lost worker can resume without duplicate acceptance;
- result replay is idempotent only for exact bytes;
- critique/audit stay with A0, weave/revision with C0, registration with G0;
- only one revision pass is admitted;
- audit and registration bind the exact revised content digest.

## Candidate gates

- candidate materially uses all five RASe parts and a remainder/counterpoint;
- every evidence-bearing claim resolves to original registry/source evidence;
- generated predecessors remain secondary citations;
- inference is labeled and epistemic boundaries are explicit;
- source, registries, and existing waves are byte-unchanged;
- output is disjoint, immutable, hashed, and noncanonical;
- no private content entered a public-chain transaction.

## Performance gates

Measure, do not assume:

- graph hydration wall time and peak memory;
- graph snapshot size and database growth;
- p50/p95 bounded retrieval latency by lens;
- five-task fan-out versus serial baseline;
- capsule/receipt overhead;
- recovery time after interrupted worker and interrupted G0 write;
- candidate end-to-end critical path.

An external graph/orchestration/compute adapter is considered only when an
agreed threshold is missed repeatedly on representative live workloads and the
adapter's custody, privacy, backup, and recovery costs are measured.

## Final terminal

Package verification alone returns:

```text
PACKAGE_VERIFIED_CANDIDATE_NOT_ACTIVE
```

The physical Mini may return `LIVE_SECTOR13_G_RAG_OP` only after installation,
shadow, canary, audit, and adoption gates pass.
