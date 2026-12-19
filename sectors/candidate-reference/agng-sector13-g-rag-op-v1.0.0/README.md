# AGNG Sector 13 — Graph-RAG Orchestration Pipeline (G-RAG-OP)

Protocol: `AGNG-SECTOR13-G-RAG-OP/1.0.0`

Sector 13 adds the missing higher-order synthesis layer over the already-green
RASe engine. It consumes immutable wave manifests and the five existing RASe
feeds, materializes a rebuildable evidence graph, retrieves a bounded cited
subgraph, and coordinates multiple agents through explicit barriers to produce
a new candidate.

It does not rebuild RASe, rewrite either registry, re-embed the corpus, or turn
generated work into canon.

## Four tiers, five parts

| RASe surface | Sector 13 input | Evidence class | Authority boundary |
|---|---|---|---|
| Tier 1A | Regular Expression Registry | `REGISTRY_LEXICAL` | Immutable lexical authority |
| Tier 1B | Regular Exchange | `EXCHANGE_OCCURRENCE` | Digest-bound deterministic projection |
| Tier 2 | ASTsp | `ASTSP_STRUCTURAL` | Source-positioned structural evidence |
| Tier 3 | SSE | `SSE_RESONANCE_HYPOTHESIS` | Model-bound similarity, never truth |
| Tier 4 interface | Spark Data | `SPARK_PROPOSAL` | Existing cited `SPARK_CANDIDATE`, noncanonical |

“Tier 4 Spark Data” is the Sector 13 interface name. It does not silently
reclassify the existing Spark capsule as canon, and it does not mean Apache
Spark is installed or required.

```mermaid
flowchart TD
  W["Frozen green wave manifests"] --> H["G0 evidence-graph hydration"]
  H --> R["Bounded Graph-RAG retrieval"]
  R --> F["Five-part agent fan-out"]
  F --> B["Remainder and evidence barrier"]
  B --> S["Weave, critique, revise, audit"]
  S --> C["Cited noncanonical candidate"]
```

## Default stack

The reference engine is dependency-free beyond Node 24 and reuses the live
Sector 12 SQLite database, source locators, SSE vector identities, loopback
Ollama adapter, output root, Agentastic fabric, AEN custody, and WRITE_FORWARD
state. Sector 13 adds only prefixed SQLite tables and derived artifacts.

Neo4j, Microsoft GraphRAG, LlamaIndex, LangGraph, Apache Spark/GraphX, and MLX
are not default dependencies. `docs/RESEARCH_AND_ADAPTER_DECISIONS.md` states
the measured conditions under which an adapter may later be justified.

## State machine

The orchestrator runs five independent evidence tasks, then admits the
remainder pass only after all five complete. Weaving cannot begin until the
remainder closes; critique, one revision, A0 audit, and G0 registration follow
in order.

```mermaid
flowchart TD
  P["Five evidence tasks"] --> R["Graph remainder"]
  R --> W["C0 weave"]
  W --> K["A0 critique"]
  K --> V["C0 revision"]
  V --> A["A0 audit"]
  A --> G["G0 registration"]
```

The five evidence tasks may be assigned to exact live Mini children or Air
counterparts. The package never invents child IDs. `MINI/C0` retains synthesis
coordination, `MINI/A0` retains independent audit, and `MINI/G0` remains the
only durable graph/run/candidate registrar.

## Output

Candidates are written beneath the existing whole-system generation surface:

```text
06-synthetic-fan-in/generations/sector-13-g-rag-op/<wave-set-id>/<run-id>/
```

Each run contains its graph/subgraph digests, task capsules, candidate,
citations, A0 audit, G0 registration, and manifest. All prose remains:

```text
PROPOSED_NOT_CANONICAL_NOT_APPROVED
```

Only Edgar may later select material for a separate source/canon admission
process.

## Package verification

From the extracted package directory:

```sh
npm test
npm run verify
```

The reference CLI supports `doctor`, `build-graph`, `verify-graph`, `retrieve`,
`plan`, `make-result`, `submit`, `register-graph`, `register-run`, `verify-db`,
and `finalize`. See `docs/OPERATIONS.md`.

Package status is `VERIFIED_CANDIDATE_NOT_ACTIVE`. Use the complete Owner prompt
at `prompts/OWNER_IDENTICAL_SECTOR13_INSTALL_PROMPT.md` for discovery,
integration, shadow execution, canary synthesis, and live adoption.
