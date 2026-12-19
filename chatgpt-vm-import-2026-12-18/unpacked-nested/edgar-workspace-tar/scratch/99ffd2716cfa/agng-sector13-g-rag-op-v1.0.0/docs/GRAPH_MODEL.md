# Evidence graph model

## Nodes

| Node kind | Typical source | Required evidence class |
|---|---|---|
| `REGISTRY_ENTRY` | Tier 1A JSON pointer | `REGISTRY_LEXICAL` |
| `EXCHANGE_ENTRY` | Tier 1B projection/occurrence | `EXCHANGE_OCCURRENCE` |
| `SOURCE_REVISION` | active source manifest | `SOURCE_EXPLICIT` |
| `CHUNK` | Sector 12 source-positioned chunk | `SOURCE_EXPLICIT` |
| `AST_NODE` | ASTsp row | `ASTSP_STRUCTURAL` |
| `SSE_NEIGHBOR` | existing embedding/query record | `SSE_RESONANCE_HYPOTHESIS` |
| `SPARK_CANDIDATE` | cited Spark capsule | `SPARK_PROPOSAL` |
| `WAVE_ARTIFACT` | generation manifest/receipt | `SOURCE_EXPLICIT` or `SYNTHETIC_INFERENCE` |
| `CLAIM` | explicitly typed claim/counterpoint/remainder | one admitted evidence class |

Every node has exactly one locator class:

- `REGISTRY`: registry digest plus JSON pointer;
- `SOURCE`: revision ID, relative path, exact line/offset range, and text digest;
- `ARTIFACT`: artifact ID, content digest, and candidate-root-relative path.

Generated artifacts are secondary evidence. Their source-bearing claims must
resolve through graph citations to registry/source locators.

## Edges

| Edge | Meaning | Epistemic rule |
|---|---|---|
| `REGISTRY_PROJECTS_TO_EXCHANGE` | verified Tier 1A→1B projection | parity, not conceptual identity |
| `OCCURS_IN` | exact exchange occurrence in chunk | occurrence, not truth |
| `STRUCTURES`, `AST_PARENT_OF`, `CHUNK_OF` | source-positioned structure | position, not entailment |
| `EXPLICIT_RELATION` | relation explicitly present in source | only explicit source assertion |
| `SEMANTIC_NEIGHBOR` | model/profile-bound similarity | hypothesis only |
| `CITES` | locator declared by an artifact | citation, not endorsement |
| `DERIVED_FROM`, `SYNTHESIZES` | generated derivation | synthetic inference |
| `COUNTERPOINT_TO` | admitted opposition/qualification | counterpoint, not contradiction proof |
| `REMAINDER_OF` | explicit or computed uncovered relation | incompleteness signal, not absence proof |
| `PRODUCED_IN` | artifact-to-wave membership | manifest fact |

No model may silently create `EXPLICIT_RELATION`. Model-proposed graph links
must use `SYNTHETIC_INFERENCE` or `RELATION_UNKNOWN` and remain candidates.

## Snapshot identity

A graph snapshot binds:

- exact source snapshot;
- exact live RASe runtime identity;
- every included green wave manifest and its observed artifact count;
- all five feed bindings;
- sorted nodes and edges.

Artifact counts are observations, never constants. A newly completed wave
requires a new graph snapshot, not mutation of the prior one.

## Remainder

The remainder lens has two phases:

1. explicit `REMAINDER_OF` and `COUNTERPOINT_TO` neighbors;
2. a bounded untraversed frontier adjacent to selected evidence.

The second phase identifies what the current traversal did not cover. It does
not assert that the corpus lacks a relation or that an unselected node is
irrelevant.
