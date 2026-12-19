# Sector 13 A — Normative RLDLOMLAN Generation Routing Addendum

## 1. Identity and scope

Protocol: `AGNG-SECTOR13A-RLDLOMLAN-GENERATION-ROUTING/1.0.0`

Parent protocol: `AGNG-SECTOR13-G-RAG-OP-CONSTITUTIONAL/2.0.0`

Adoption mode: `PARALLEL_NARROW_ADDENDUM`

This addendum changes one rule only: the destination and retention contract
for newly materialized Sector 13 outputs. It does not replace the five-part,
four-tier RASe input model, the eight constitutional components, the
Anchor–Structure–Resonance–Remainder synthesis, the authority model, or the
source/canon boundary.

The new root is exactly:

```text
<CANONICAL_PROJECT_ROOT>/GENERATIONS/RLDLOMLAN/<wave-set-id>/<run-id>/
```

The strings `GENERATIONS` and `RLDLOMLAN` are case-sensitive. `RLDLOMLAN` is
an opaque identifier and must not be expanded or altered.

## 2. Narrow supersession

Upon explicit Owner acceptance, the Sector 13 v2 generation route
`06-synthetic-fan-in/generations/sector-13-g-rag-op/<wave-set-id>/<run-id>/`
is superseded for new writes only. No other Sector 13 v2 clause is superseded.

- No dual-write is allowed after cutover.
- No new Sector 13 artifact may be silently routed to a lowercase or legacy
  generation directory.
- Pre-addendum artifacts remain byte-untouched at their original paths.
- A new run may cite a pre-addendum artifact by absolute locator and digest,
  but must not import it as though newly generated.
- Adoption is prospective. It does not rewrite history.

## 3. Meaning of “anything generated”

A **materialized generation artifact** is any persistable logical output,
state transition, checkpoint export, typed record, validation result,
candidate, retrieval result, metric, relation, vector result, rejection,
failure record, recovery record, receipt, audit, or final work product created
by Sector 13 processing.

All such artifacts are in scope, including lifecycle states:

- `IN_PROCESS`
- `INTERMEDIATE`
- `PARTIAL`
- `FAILED`
- `RESUMED`
- `FINAL`

In-memory buffers, token-by-token streams, Spark shuffle blocks, temporary JVM
files, operating-system logs, database page files, transaction scratch, and
model binaries/caches are runtime substrate, not generation artifacts. They
must remain in the isolated runtime root and must not be copied merely to
simulate completeness. Secrets are prohibited from both planes.

The practical completeness rule is strict: if a result can affect a later
stage, explain a decision, support recovery, establish provenance, or be
reviewed by a human or agent, it must be materialized under `RLDLOMLAN` before
handoff or closure.

## 4. Required run topology

```text
GENERATIONS/RLDLOMLAN/<wave-set-id>/<run-id>/
  00-control/
  01-rase-export/
  02-schema-guard/
  03-delta-ledger/
  04-llamaindex-translation/
  05-ollama-inference/
  06-mlx-kernels/
  07-lancedb-vector-cache/
  08-apache-spark-catalysis/
  09-g0-admission/
  10-neo4j-retrieval/
  11-langgraph-orchestration/
  12-synthesis-candidates/
  13-audit-registration/
  99-run-close/
```

`00-control` contains the run envelope, resolved route, component/model/schema
bindings, immutable input references, and initial manifest. `99-run-close`
contains the terminal receipt, final manifest, leakage scan, and status token.
The auxiliary orchestration, synthesis, and audit folders capture cross-stage
work without changing the ten constitutional component contracts.

## 5. Component-to-component contracts

| No. | Constitutional producer | Required RLDLOMLAN route | Required generated representations |
|---:|---|---|---|
| 1 | RASe | `01-rase-export/` | Immutable manifests, typed records, source locators, export receipts |
| 2 | LinkML + strict Pydantic v2 | `02-schema-guard/` | Schema/model digests, validation results, rejected records, drift failures |
| 3 | Delta Lake | `03-delta-ledger/` | Input/derived/event/receipt append records, version pointers, history exports |
| 4 | LlamaIndex | `04-llamaindex-translation/` | Already-validated node/relation translations and bounded retrieval plans; no LLM path extraction |
| 5 | loopback Ollama | `05-ollama-inference/` | Model-bound embeddings, structured candidate proposals, request/result/model receipts |
| 6 | Apple MLX | `06-mlx-kernels/` | Normalized vectors, dense-kernel outputs, numerical validation receipts; no authority action |
| 7 | LanceDB | `07-lancedb-vector-cache/` | Vector-row manifests, nearest-neighbor results, filter/query receipts, rebuild proof |
| 8 | Apache Spark | `08-apache-spark-catalysis/` | Global metrics, uncovered-frontier records, typed derived records, bounded job receipts |
| 9 | MINI/G0 admission gateway | `09-g0-admission/` | Accepted/rejected digest sets, validation decisions, Neo4j/Delta admission receipts |
| 10 | Neo4j | `10-neo4j-retrieval/` | Bounded cited subgraphs, query definitions, result records, provenance and retrieval receipts |

These routes capture exports of meaningful store and compute results. They do
not relocate the live Neo4j database, Delta transaction log, LanceDB table,
or checkpoint database into `GENERATIONS`.

## 6. Strict artifact envelope

Every artifact must have a sidecar or wrapper conforming to
`schemas/generated-artifact-envelope.schema.json`. At minimum it binds:

- protocol and addendum version;
- wave-set ID, run ID, sequence, component contract ID (`1`–`10`, or `0`
  for an auxiliary cross-component artifact), and lifecycle;
- evidence class and noncanonical status;
- exact input digests and output digest;
- source locators and relative RLDLOMLAN path;
- schema, engine, and model bindings when applicable;
- exact producer endpoint and UTC creation time;
- media type and G0-registration state.

Extra fields and coercive type drift are forbidden. No artifact is referred to
as immutable until its byte digest is fixed.

## 7. Atomic retention protocol

For each materialized result:

1. Bind the canonical project root, wave-set ID, run ID, stage, sequence, and
   current constitutional component lock.
2. Write to a same-filesystem staging location beneath
   `<run-id>/00-control/.staging/` using a collision-resistant temporary name.
3. Validate the logical record with LinkML and strict Pydantic where the
   domain schema applies; validate its artifact envelope in every case.
4. Compute SHA-256 over the exact bytes and place that digest in the envelope.
5. Atomically rename the artifact and envelope into the stage folder. Never
   overwrite an existing digest-addressed file.
6. Append a manifest event under the G0 single-writer lease when durable
   registration is required.
7. If processing fails before completion, freeze the useful staging bytes as
   a `FAILED` or `PARTIAL` artifact with a failure receipt; do not silently
   delete evidence needed for diagnosis or recovery.
8. A resumed stage creates new `RESUMED` artifacts referencing the prior
   artifact digest. It never mutates the prior artifact.

Recommended artifact basename:

```text
<sequence>__<producer>__<kind>__<lifecycle>__sha256-<digest>.<extension>
```

## 8. Runtime-substrate separation

The following remain bound beneath the dedicated Sector 13 runtime root:

- Neo4j data and log volumes;
- live Delta tables and `_delta_log`;
- live LanceDB tables and indexes;
- LangGraph checkpoint database;
- Spark shuffle, warehouse, and temporary work;
- Ollama/MLX model and compiler caches;
- isolated environments, JARs, component locks, and secrets.

The runtime root must be outside source, canon, all registries, and
`GENERATIONS`. `RLDLOMLAN` must likewise be outside the runtime root. Neither
may be a symlink into the other.

Every meaningful mutation admitted to a constitutional store must produce a
corresponding immutable input bundle, result export, version/digest pointer,
and receipt under the applicable RLDLOMLAN stage. A store mutation without
that evidence is incomplete and blocks the next barrier.

## 9. Authority and custody

- `MINI/C0` coordinates the adoption, dispatches bounded work, composes, and
  performs at most one ordinary revision.
- `MINI/A0` independently challenges remainders, audits routing completeness,
  verifies source/registry immutability, and checks the terminal leakage scan.
- `MINI/G0` alone performs durable manifest, Delta, LanceDB, Neo4j, run, and
  candidate registration under the live AEN epoch/fence and writer lease.
- Children and Air endpoints may create capsule-scoped outputs, but return
  them to the exact Mini counterpart. They hold no durable writer lease and
  cannot approve.
- Only `MINI/A0`, `MINI/C0`, and `MINI/G0` approve within their admitted
  domains.

WRITE_FORWARD remains exact-digest, receipt-bound, and failure-recoverable.
Network acknowledgment is not generation retention, G0 registration, root
approval, or completion.

## 10. Source, canon, and chain safety

All RLDLOMLAN artifacts remain
`PROPOSED_NOT_CANONICAL_NOT_APPROVED` unless a later, separate Owner process
admits specific bytes. Nothing in this addendum may:

- edit source or canon;
- modify the Regular Expression Registry or Regular Exchange;
- overwrite or delete closed wave outputs or earlier candidates;
- infer an explicit relation from similarity or recurrence;
- automatically promote a generation artifact into the corpus;
- publish private corpus text, vectors, graph data, prompts, or candidate
  prose to the public chain.

Sector 12.5 may publish only a separately admitted public-safe digest record.
Blockchain publication is not part of the local synthesis critical path.

## 11. Closure gates

A run cannot close unless all applicable gates pass:

1. Exact `GENERATIONS/RLDLOMLAN` path and non-overlap proof.
2. Run envelope and ten component route bindings present.
3. All materialized artifacts and envelopes hash-verify.
4. Every handoff input digest resolves to an earlier artifact or admitted
   source locator.
5. Failed, partial, and resumed states are represented without overwrite.
6. Delta/Neo4j/LanceDB mutations have matching exports and receipts.
7. LlamaIndex LLM path extraction remains disabled.
8. Ollama remains loopback-only and every vector is model/dimension-bound.
9. A0 verifies source, canon, and registry before/after digests.
10. A leakage scan finds no newly generated Sector 13 artifact outside
    `RLDLOMLAN`, excluding only the enumerated runtime substrate.
11. G0 registers the exact terminal manifest digest.
12. The terminal status remains noncanonical.

The only successful adoption token is:

```text
LIVE_SECTOR13A_RLDLOMLAN_ROUTING
```

Until a physical-host adoption run produces that token with receipts, this
addendum remains `PACKAGE_VERIFIED_PARALLEL_ADDENDUM_NOT_ADOPTED`.
