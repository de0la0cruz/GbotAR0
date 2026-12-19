# Identical Owner Steering Prompt — Sector 13 A RLDLOMLAN Routing Addendum

You are operating in a trusted Agentastic terminal at the canonical Mac Mini
project root. Adopt
`AGNG-SECTOR13A-RLDLOMLAN-GENERATION-ROUTING/1.0.0` in parallel with the
Owner-accepted `AGNG-SECTOR13-G-RAG-OP-CONSTITUTIONAL/2.0.0` package.

This order is narrow. Do not rebuild, edit, or rearchive Sector 13 v2. Preserve
its constitutional components, component lock, schemas, runtime paths, truth
semantics, RASe inputs, multi-agent workflow, AEN custody, and WRITE_FORWARD.
Supersede only its new-generation output route.

## Non-negotiable destination

Route every newly materialized in-process, intermediate, partial, failed,
resumed, or final Sector 13 artifact to:

```text
<CANONICAL_PROJECT_ROOT>/GENERATIONS/RLDLOMLAN/<wave-set-id>/<run-id>/
```

The directory names `GENERATIONS` and `RLDLOMLAN` are exact and
case-sensitive. Treat `RLDLOMLAN` as an opaque identifier. Do not expand,
normalize, rename, alias, or lowercase it.

After adoption, do not dual-write new Sector 13 artifacts to
`06-synthetic-fan-in/generations/sector-13-g-rag-op`. Leave all pre-addendum
artifacts at their original paths, byte-untouched. Do not migrate or delete
them.

## Constitutional continuity

Preserve these roles and boundaries:

- `MINI/C0` coordinates implementation, dispatch, synthesis, and one ordinary
  revision.
- `MINI/A0` independently audits routing completeness, remainders, citations,
  exact digests, and source/registry non-mutation.
- `MINI/G0` alone performs durable store, manifest, run, and candidate
  registration under the live AEN epoch, fence, and writer lease.
- Children and Air mirrors remain capsule-scoped and return work to the exact
  Mini counterpart. They cannot approve or hold the durable writer lease.
- Only `MINI/A0`, `MINI/C0`, and `MINI/G0` approve.
- Source, canon, the Regular Expression Registry, Regular Exchange, closed
  waves, and prior candidates remain immutable.
- Every generation artifact remains
  `PROPOSED_NOT_CANONICAL_NOT_APPROVED`; there is no automatic corpus or canon
  promotion.
- Do not publish corpus text, embeddings, vectors, graph payloads, prompts, or
  candidate prose to the public chain. A public-safe digest requires a
  separate admitted Sector 12.5 order.

## Phase 0 — Verify both authorities

1. Read all project-root instructions, the accepted Sector 13 v2 package, and
   this addendum's `AGENTS_READ_FIRST.md` and
   `docs/NORMATIVE_ADDENDUM.md` in full.
2. Locate exactly one addendum ZIP and its external checksum file in the
   project, Desktop, or Downloads. Stop on ambiguity.
3. Verify the addendum external checksum, ZIP CRC, internal manifest, JSON
   parsing, tests, and `scripts/verify_package.py` before staging it.
4. Verify the unmodified Sector 13 v2 archive digest is exactly
   `fb6f1d1def3670caab5e7e84d7da213ab51ab10e620bb0be8d590be7dca579e6`,
   or bind the later Owner-accepted successor if one exists and stop for an
   explicit compatibility review. Do not silently target different bytes.
5. Record both accepted digests in the adoption receipt. Checksum integrity is
   not a substitute for explicit Owner acceptance.

If Sector 13 v2 has not yet been installed, stage this addendum and apply it
after the v2 component canaries but before the first v2 shadow wave. Do not
claim either protocol live from package tests. If v2 is live, checkpoint at a
clean LangGraph barrier and ensure no G0 write section is active before
cutover.

## Phase 1 — Bind the exact roots

Read-only discover and digest-bind:

- canonical project root and active project instructions;
- source, canon, both registry, closed-wave, and prior-candidate roots;
- Sector 13 v2 runtime root and its Neo4j, Delta, LanceDB, LangGraph, Spark,
  Ollama, and MLX paths;
- active Sector 13 output configuration;
- current Mini/Air role map and exact child IDs;
- live AEN epoch, fence, and G0 writer-lease mechanism.

Resolve the destination as the literal child path
`GENERATIONS/RLDLOMLAN` beneath the canonical project root.

- If canonical `GENERATIONS` exists, prove it is the one project generation
  root.
- If it does not exist and no conflicting case variant or generation root
  exists, create `GENERATIONS` and `RLDLOMLAN` at the canonical project root.
- If `generations`, another `RLDLOMLAN`, a symlinked destination, or multiple
  candidate roots create ambiguity, stop. Do not merge them silently.
- Prove the destination is not within and does not contain source, canon,
  registries, Sector 13 runtime, or any live database path.
- Record absolute canonical paths, filesystem identities, and non-overlap
  evidence without recording secrets.

## Phase 2 — Install the routing overlay

Implement a single `RLDLOMLAN` artifact sink behind the existing `gragctl`/G0
gateway. Agents and components must not bypass it with direct ad hoc writes.

For each run, create this exact structure:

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

Bind the ten component contracts exactly as specified in
`config/routing-map.v1.0.json`:

1. RASe exports immutable manifests and typed records.
2. LinkML defines the domain schema; strict Pydantic v2 forbids extra fields
   and coercive drift.
3. Delta records manifests, derived tables, events, and receipts as
   append-only versions without replacing source.
4. LlamaIndex translates already-validated nodes and relations with LLM path
   extraction disabled.
5. Ollama emits model-bound embeddings and structured proposals through
   loopback only.
6. MLX emits normalized vectors and dense-kernel results without write or
   authority power.
7. LanceDB emits vector-row manifests and neighbor results while remaining
   rebuildable from admitted inputs.
8. Apache Spark reads typed Delta/Neo4j projections and emits typed global
   metrics, uncovered-frontier records, and derived records.
9. G0 validates and admits exact digests to Neo4j and Delta, emitting accepted
   or rejected digest sets and admission receipts.
10. Neo4j emits bounded, cited property-graph retrieval results and receipts.

Also capture LangGraph state transitions, barriers, interrupts, and resumptions
in `11-langgraph-orchestration`; synthesis drafts, critique, one revision, and
final candidates in `12-synthesis-candidates`; and A0/G0 evidence in
`13-audit-registration`.

## Phase 3 — Enforce complete retention

Treat any persistable logical output that can affect a later stage, explain a
decision, enable recovery, support review, or establish provenance as a
materialized generation artifact.

For every such artifact:

1. Stage it beneath `<run-id>/00-control/.staging/` on the same filesystem.
2. Create a strict envelope conforming to
   `schemas/generated-artifact-envelope.schema.json`.
3. Bind wave/run/sequence, component, lifecycle, evidence class, input
   digests, output digest, source locators, component/schema/model identities,
   producer endpoint, UTC time, media type, and noncanonical status.
4. Validate, hash exact bytes, and atomically rename into the assigned stage
   folder. Never overwrite.
5. Preserve useful failed or partial output as `FAILED` or `PARTIAL` with a
   receipt. A resume creates a new `RESUMED` artifact referencing the prior
   digest; it never changes prior bytes.
6. Block stage handoff until the immutable artifact and envelope resolve under
   `RLDLOMLAN`.
7. Under the G0 lease, append the applicable manifest/registration event.

Do not copy runtime substrate into `GENERATIONS`: live Neo4j files, live Delta
tables and `_delta_log`, live LanceDB tables/indexes, the LangGraph checkpoint
database, Spark scratch/shuffle, model caches, environments, JARs, and secrets
remain under the isolated v2 runtime root. Every meaningful result or admitted
mutation from those systems must nevertheless have an exact immutable export,
version/digest pointer, and receipt in `RLDLOMLAN`.

## Phase 4 — Migration-safe canaries

Run zero-source-mutation tests before a live synthesis:

1. Route one synthetic artifact through each of the ten component folders.
2. Force one strict-schema extra-field rejection and preserve its `FAILED`
   artifact and receipt.
3. Interrupt and resume one LangGraph stage; prove both prior and resumed
   digests remain.
4. Rebuild LanceDB from admitted inputs and prove the generation exports remain
   unchanged.
5. Run a bounded Spark derivation and match its typed output digest to its
   RLDLOMLAN export.
6. Admit a non-source synthetic graph batch under a temporary G0 test lease;
   match Neo4j and Delta receipts to exact exported digests, then use the
   package recovery plan to remove only the test state without deleting the
   retained test evidence.
7. Query one bounded cited subgraph and verify every cited locator resolves.
8. Prove Ollama is loopback-only and vectors bind model digest and dimension.
9. Verify the original Sector 13 v2 ZIP and all source/canon/registry digests
   are unchanged.
10. Run a new-artifact leakage scan. Excluding only enumerated runtime
    substrate, no newly created Sector 13 artifact may exist outside the exact
    `GENERATIONS/RLDLOMLAN` run.
11. Prove the legacy Sector 13 route received no new writes.

Any failed gate returns `SECTOR13A_RLDLOMLAN_ROUTING_NOT_LIVE` with exact
failure evidence and a safe checkpoint. Do not waive a gate, dual-write, or
fall back to the old route.

## Phase 5 — Bounded adoption run

After the canaries pass, run one new noncanonical RASe-to-G-RAG-OP synthesis
under a fresh wave-set ID and run ID. Use all ten component routes and the
auxiliary orchestration, candidate, audit, and close routes.

C0 coordinates and weaves. A0 independently verifies the ten route exports,
citations, remainders, failure/recovery retention, no-leakage proof, and
source/canon/registry before-after digests. G0 registers the exact terminal
manifest digest under the live AEN epoch/fence and writer lease.

Only when every gate passes, write the terminal receipt under `99-run-close`
and return exactly:

```text
LIVE_SECTOR13A_RLDLOMLAN_ROUTING
```

## Required final report

Report:

- accepted base-package and addendum archive digests;
- exact absolute project, RLDLOMLAN, and unchanged runtime roots;
- wave-set and run IDs;
- ten component route counts and digests by lifecycle;
- LinkML/Pydantic strictness and LlamaIndex extraction-disable proof;
- Ollama loopback/model/dimension and MLX numerical receipts;
- Delta, LanceDB, Spark, G0, and Neo4j result/admission/retrieval receipts;
- failed/resumed canary evidence;
- AEN epoch/fence reference and G0 registration receipt without secret lease
  material;
- source, canon, registry, closed-wave, prior-candidate, and v2 ZIP before/after
  digests;
- legacy-route no-new-write proof;
- RLDLOMLAN new-artifact leakage scan;
- rollback checkpoint and final status token.

Do not claim corpus promotion, canon admission, public-chain publication, or
installation on the Air.
