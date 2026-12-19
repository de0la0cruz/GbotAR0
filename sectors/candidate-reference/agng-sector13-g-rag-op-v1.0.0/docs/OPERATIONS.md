# Operations

## Reference CLI sequence

The CLI is a reference and canary implementation. Live integration may call the
same modules from the existing Sector 12 runner, but may not weaken their
contracts.

```sh
node src/cli.mjs doctor \
  --bundle examples/graph-input-bundle.example.json

node src/cli.mjs build-graph \
  --bundle examples/graph-input-bundle.example.json \
  --out /absolute/derived/graph.json

node src/cli.mjs retrieve \
  --graph /absolute/derived/graph.json \
  --query examples/query.example.json \
  --out /absolute/derived/subgraph.json

node src/cli.mjs plan \
  --subgraph /absolute/derived/subgraph.json \
  --assignments examples/assignments.example.json \
  --series-id wave-set-current \
  --out /absolute/derived/run-0001.json
```

For each ready task, write a JSON fields file, build the signed-by-hash result,
then submit it to a new immutable run path:

```sh
node src/cli.mjs make-result \
  --run /absolute/derived/run-0001.json \
  --task T1A_ANCHOR \
  --fields /absolute/returned/t1a.fields.json \
  --out /absolute/returned/t1a.result.json

node src/cli.mjs submit \
  --run /absolute/derived/run-0001.json \
  --task T1A_ANCHOR \
  --result /absolute/returned/t1a.result.json \
  --out /absolute/derived/run-0002.json
```

Never overwrite a prior run file. Each accepted transition writes a successor.
The code refuses an immutable-path conflict.

## Live graph hydration

G0 builds the input bundle from current records without copying source prose or
vector blobs into the graph:

| Source table/artifact | Graph projection |
|---|---|
| Regular Expression mirror | `REGISTRY_ENTRY` locator nodes |
| Regular Exchange projection and occurrences | `EXCHANGE_ENTRY`, projection and `OCCURS_IN` edges |
| `source_revisions`, `chunks` | `SOURCE_REVISION`, `CHUNK`, `CHUNK_OF` |
| `ast_nodes`, `explicit_relations` | `AST_NODE`, structural and explicit edges |
| embedding/query receipts | model-bound `SSE_NEIGHBOR` and `SEMANTIC_NEIGHBOR` references |
| Spark candidate receipts | `SPARK_CANDIDATE` plus exact `CITES` edges |
| wave/series manifests | `WAVE_ARTIFACT`, `PRODUCED_IN`, secondary `CITES` |

Unknown or unmappable fields are quarantined; the adapter does not guess.

## Query formation

A query persists only its SHA-256 and seed node IDs. Seeds must originate from:

- an exact Tier 1A/1B lookup;
- a source-positioned AST node;
- an existing receipted RASe hybrid query; or
- a wave manifest selector.

Natural-language query text remains transient. Graph retrieval is bounded by
the active retrieval profile and returns per-lens ranks, not a fabricated
common score.

## Candidate tree

Use the resolved live candidate root and create:

```text
06-synthetic-fan-in/generations/sector-13-g-rag-op/<wave-set-id>/<run-id>/
  graph/graph-snapshot.receipt.json
  retrieval/evidence-subgraph.json
  tasks/<task-key>/<result-id>.json
  synthesis/draft.md
  critique/a0-critique.json
  synthesis/revision.md
  audit/a0-audit.json
  candidate/synthesis.md
  candidate/synthesis.md.receipt.json
  registration/g0-registration.json
  manifest.sha256
```

The graph database lives in the existing ignored runtime boundary, not this
generation tree. The generation tree contains immutable evidence receipts and
candidate artifacts.

## Registration

Only G0 may call `register-graph` or `register-run`, using the existing writer
lock plus a lease receipt bound to current epoch/fence. The example lease format
contains only a token digest, never the writer token itself.

## Completion states

- `SECTOR13_GRAPH_PROJECTION_GREEN`
- `SECTOR13_EVIDENCE_SUBGRAPH_GREEN`
- `SECTOR13_ORCHESTRATION_COMPLETE`
- `SECTOR13_CANARY_CANDIDATE_GREEN`
- `LIVE_SECTOR13_G_RAG_OP`

Any other outcome returns `BLOCKED_SECTOR13_<EXACT_REASON>`, `QUARANTINED`, or
`UNKNOWN` with original evidence preserved.
