# Sector 13 A — RLDLOMLAN Generation Routing Addendum

Protocol: `AGNG-SECTOR13A-RLDLOMLAN-GENERATION-ROUTING/1.0.0`

Status: `PACKAGE_VERIFIED_PARALLEL_ADDENDUM_NOT_ADOPTED`

This is a narrow, parallel addendum to
`AGNG-SECTOR13-G-RAG-OP-CONSTITUTIONAL/2.0.0`. It does not replace or mutate
that verified package. Upon Owner acceptance, it supersedes only Sector 13's
generation-output destination.

The exact, case-sensitive route is:

```text
<CANONICAL_PROJECT_ROOT>/GENERATIONS/RLDLOMLAN/<wave-set-id>/<run-id>/
```

`RLDLOMLAN` is an opaque Owner-defined identifier. This package does not
expand, normalize, rename, or reinterpret it.

## Effect

Every newly materialized logical output from the ten component-to-component
contracts—whether in-process, intermediate, partial, failed, resumed, or
final—must receive an immutable, digest-addressed representation beneath the
route above. A stage cannot be treated as handed off or complete until its
artifact and envelope are present there.

The live Neo4j files, Delta tables and transaction log, LanceDB cache,
LangGraph checkpoint database, Spark scratch/shuffle files, and Ollama/MLX
model caches remain in the isolated Sector 13 runtime root. They are mutable
runtime substrate, not the generation authority. Every meaningful record they
produce or admit is nevertheless exported to `RLDLOMLAN` with exact input and
output digests.

This distinction prevents generation artifacts from becoming a second live
database while ensuring that no substantive intermediate or final work is
lost outside the Owner-designated folder.

## Precedence

After explicit Owner acceptance:

1. Existing Owner instructions and constitutional authority remain supreme.
2. Sector 13 v2 remains authoritative for topology, components, schemas,
   custody, truth semantics, and execution.
3. Sector 13 A governs only newly generated artifact routing and retention.
4. The earlier route
   `06-synthetic-fan-in/generations/sector-13-g-rag-op/...` becomes
   `ROUTING_SUPERSEDED_NO_NEW_WRITES` for Sector 13.
5. Existing files in that earlier route remain untouched and may be referenced
   by digest; they are not moved, copied, deleted, or rewritten automatically.

## Constitutional continuity

- RASe exports immutable manifests and typed records.
- LinkML remains the domain-schema authority; strict Pydantic v2 forbids extra
  fields and coercive drift.
- Delta remains the append-only temporal processing ledger and never replaces
  the canonical source folder.
- LlamaIndex translates validated nodes and relations with LLM path extraction
  disabled.
- Ollama remains loopback-only and model-bound.
- MLX has numerical compute only, with no write or authority role.
- LanceDB remains a rebuildable model-bound vector cache.
- Apache Spark performs bounded derivation and returns typed records.
- `MINI/G0` alone admits exact digests to Neo4j and Delta.
- Neo4j exposes bounded, cited property-graph retrieval and never promotes
  inference, similarity, or recurrence to canon.
- `MINI/C0` coordinates and weaves; `MINI/A0` critiques and audits;
  `MINI/G0` performs durable registration. Children and Air mirrors remain
  capsule-scoped. Only the three Mini roots approve.
- Source, canon, both registries, closed waves, and prior candidates remain
  immutable. Generation is noncanonical and cannot auto-promote.
- Corpus text, vectors, graph payloads, and candidate prose remain off the
  public chain. Any public-safe digest publication remains a separate admitted
  Sector 12.5 operation.

## Package contents

- `docs/NORMATIVE_ADDENDUM.md` — complete routing and retention contract.
- `config/routing-map.v1.0.json` — ten component routes and closure gates.
- `schemas/generated-artifact-envelope.schema.json` — strict artifact
  envelope.
- `prompts/OWNER_PARALLEL_ADOPTION_PROMPT.md` — terminal steering prompt.
- `scripts/verify_package.py` and `tests/test_contracts.py` — zero-network
  contract verification.

Package verification establishes document integrity only. It does not claim
the addendum has been installed or adopted on either physical host.
