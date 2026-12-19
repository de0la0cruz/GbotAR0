# Architecture

## Purpose

Sector 13 synthesizes completed RASe wave outputs without collapsing the five
ways those outputs were produced. It does so in two planes:

- an evidence plane that projects existing identities, locators, relations,
  vector-neighbor records, Spark candidates, and wave artifacts into a typed
  directed graph; and
- an execution plane that allocates bounded graph-derived tasks to agents and
  converges them through deterministic barriers.

## Evidence flow

```mermaid
flowchart LR
  A["1A Registry"] --> G["Derived evidence graph"]
  X["1B Exchange"] --> G
  T["2 ASTsp"] --> G
  E["3 SSE"] --> G
  S["4 Spark interface"] --> G
  G --> Q["Cited subgraph"]
```

The graph stores references and typed relations. It does not duplicate the
canonical corpus or vector blobs. Every node binds a registry pointer, exact
source locator, or content-addressed artifact locator. Every semantic edge
binds the active model profile and retains the explicit false claims that
similarity does not prove truth, identity, implication, contradiction, or
authority.

## Storage

The additive migration creates only `sector13_*` tables inside the current
Sector 12 SQLite database. This preserves the existing single-writer/multi-
reader model and avoids a second authority or recovery plane. Graph snapshots
are immutable; orchestration runs are updateable only until `COMPLETE`, after
which they are immutable.

The reference code can also materialize canonical JSON snapshots for testing,
transport, and receipts. SQLite registration requires an unexpired G0 writer
lease bound to the live AEN epoch and fence.

## Retrieval

Retrieval begins from seed node IDs produced by an existing RASe exact/hybrid
query or a wave-scoped manifest selector. It expands four bounded lenses:

1. anchor: Tier 1A registry plus Tier 1B exchange evidence;
2. structure: source/chunk/AST neighborhoods and explicit relations;
3. resonance: model-bound SSE neighbors and their primary sources;
4. Spark: cited proposals and their input evidence.

A fifth, derived remainder pass selects explicit counterpoints/remainders first,
then a bounded untraversed frontier. Raw lexical, AST, cosine, and Spark values
are never added together. Each lens retains its own rank and reason.

## Orchestration

Five RASe workers run independently against the same subgraph digest. The
remainder worker cannot begin until they all return. C0 cannot weave until the
remainder result closes. A0 critiques, C0 makes one bounded revision, A0 audits
the exact content digest, and G0 registers that exact digest.

This is a deterministic state machine implemented directly in Node. A later
LangGraph adapter may mirror the same states but may not change them, add an
agent-memory authority, or bypass the existing receipt/fence contracts.

## Canon and public-chain boundary

The result is a local candidate, not canon. Sector 13 never modifies source.
An optional AEN commitment may contain only the already-authorized public
metadata/digests under Sector 12.5. Chain inclusion does not turn the candidate
into source canon and is not proof that the local synthesis is epistemically
valid.
