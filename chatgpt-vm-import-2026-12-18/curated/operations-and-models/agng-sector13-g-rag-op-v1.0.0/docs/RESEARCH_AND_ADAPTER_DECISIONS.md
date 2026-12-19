# Research and adapter decisions

Sector 13 uses concepts from established graph/RAG/orchestration tools without
adding them as default dependencies.

## Microsoft GraphRAG

Microsoft's GraphRAG indexer creates a graph and community summaries from
unstructured text, and its query layer offers local, global, DRIFT, and basic
search. RASe already has registry, occurrence, structural, semantic, Spark, and
primary-citation evidence. Sector 13 therefore projects those typed records
directly instead of asking an LLM to rediscover factual edges.

- https://microsoft.github.io/graphrag/index/overview/
- https://microsoft.github.io/graphrag/query/overview/

## LangGraph

LangGraph supports deterministic plus model-driven steps, durable execution,
checkpoints, interrupts, and stateful agents. Sector 13 adopts the relevant
state-machine ideas but implements its small fixed graph directly so existing
Agentastic capsules, SQLite receipts, WRITE_FORWARD, and AEN fences remain the
only active execution/state planes.

- https://docs.langchain.com/oss/javascript/langgraph/overview
- https://docs.langchain.com/oss/javascript/langgraph/checkpointers

An adapter is eligible only if it persists to the existing custody boundary,
does not introduce LangSmith/cloud telemetry, and passes byte-equivalent state
transition tests.

## LlamaIndex Property Graph Index

LlamaIndex's `PropertyGraphIndex` orchestrates graph construction/query and can
use an existing graph/vector store. Its documented default construction uses
LLM and implicit path extractors. That default is unsuitable for RASe factual
edges; any future adapter must disable inferential extraction for primary graph
relations and label model proposals as `SYNTHETIC_INFERENCE`.

- https://developers.llamaindex.ai/python/framework/module_guides/indexing/lpg_index_guide/

## Neo4j

Neo4j supports vector indexes and graph queries, including combinations with
other Cypher predicates. It remains a scale adapter, not the default store,
because the live system already has SQLite/vector state and a single-writer
recovery contract.

- https://neo4j.com/docs/cypher-manual/current/indexes/semantic-indexes/vector-indexes/

Adoption requires measured SQLite limits, local-only deployment, a one-way
rebuildable projection, no independent authority, backup/recovery tests, and
proof that Neo4j failure cannot block ordinary RASe operation.

## Node SQLite

Node's built-in `node:sqlite` supplies a local SQLite API, including synchronous
database connections and prepared statements. It is already aligned with the
Sector 12 Node 24 runtime and requires no new package.

- https://nodejs.org/api/sqlite.html

## Ollama and MLX

Ollama's embeddings endpoint remains the live Tier 3 adapter under Sector 12's
loopback/model/dimension/truncation controls. MLX is designed for Apple
silicon's unified memory and may be valuable for a future measured local-model
workload, but it is not a graph store or custody/orchestration framework.

- https://docs.ollama.com/capabilities/embeddings
- https://ml-explore.github.io/mlx/build/html/usage/unified_memory.html

No new model or MLX runtime is installed by Sector 13.

## Apache Spark / GraphX

Apache GraphX is a distributed graph-processing component built on Spark. Its
name is unrelated to RASe's existing Spark capsule. GraphX becomes relevant
only if the corpus becomes a genuinely distributed graph-analytics workload
whose measured operations exceed the local architecture.

- https://spark.apache.org/docs/latest/graphx-programming-guide.html

Sector 13 does not install Apache Spark, create a cluster, or reinterpret
`SPARK_CANDIDATE` data as a DataFrame.
