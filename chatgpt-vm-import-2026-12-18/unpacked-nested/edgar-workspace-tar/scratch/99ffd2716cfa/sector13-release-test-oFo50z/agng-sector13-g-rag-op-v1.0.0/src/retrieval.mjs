import { canonicalJson, sha256, stableId } from "./canonical.mjs";
import { graphIndex, validateGraphSnapshot } from "./graph.mjs";
import { assertSafeId, assertSha256 } from "./security.mjs";

const LENSES = Object.freeze({
  anchor: {
    edgeTypes: new Set(["REGISTRY_PROJECTS_TO_EXCHANGE", "OCCURS_IN", "CITES"]),
    evidence: new Set(["REGISTRY_LEXICAL", "EXCHANGE_OCCURRENCE"])
  },
  structure: {
    edgeTypes: new Set(["OCCURS_IN", "STRUCTURES", "AST_PARENT_OF", "EXPLICIT_RELATION", "CHUNK_OF", "CITES"]),
    evidence: new Set(["ASTSP_STRUCTURAL", "SOURCE_EXPLICIT"])
  },
  resonance: {
    edgeTypes: new Set(["SEMANTIC_NEIGHBOR", "CITES", "CHUNK_OF"]),
    evidence: new Set(["SSE_RESONANCE_HYPOTHESIS", "SOURCE_EXPLICIT"])
  },
  spark: {
    edgeTypes: new Set(["CITES", "DERIVED_FROM", "PRODUCED_IN"]),
    evidence: new Set(["SPARK_PROPOSAL", "SOURCE_EXPLICIT", "SYNTHETIC_INFERENCE"])
  }
});

function budget(value, fallback) {
  const parsed = value ?? fallback;
  if (!Number.isInteger(parsed) || parsed < 1 || parsed > 1000) throw new Error("RETRIEVAL_BUDGET_INVALID");
  return parsed;
}

function expand(index, seeds, lens, maxNodes, maxDepth) {
  const queue = [...new Set(seeds)].sort().map((id) => ({ id, depth: 0, via: "SEED" }));
  const visited = new Map();
  while (queue.length && visited.size < maxNodes) {
    const current = queue.shift();
    if (visited.has(current.id)) continue;
    const node = index.nodes.get(current.id);
    if (!node) continue;
    if (current.depth === 0 || lens.evidence.has(node.evidenceClass)) visited.set(current.id, { nodeId: current.id, depth: current.depth, via: current.via });
    if (current.depth >= maxDepth) continue;
    const next = (index.adjacency.get(current.id) ?? [])
      .filter((item) => lens.edgeTypes.has(item.edge.type))
      .sort((left, right) => {
        if (left.edge.type === "SEMANTIC_NEIGHBOR" && right.edge.type === "SEMANTIC_NEIGHBOR") return (right.edge.attributes?.similarity ?? -1) - (left.edge.attributes?.similarity ?? -1) || left.edge.id.localeCompare(right.edge.id);
        return left.edge.id.localeCompare(right.edge.id);
      });
    for (const item of next) if (!visited.has(item.other)) queue.push({ id: item.other, depth: current.depth + 1, via: item.edge.id });
  }
  return [...visited.values()].map((record, indexValue) => ({ ...record, lensRank: indexValue + 1 }));
}

function requiredEvidence(records, index, required, label) {
  const classes = new Set(records.map((record) => index.nodes.get(record.nodeId)?.evidenceClass));
  for (const evidenceClass of required) if (!classes.has(evidenceClass)) throw new Error(`SUBGRAPH_${label}_EVIDENCE_MISSING:${evidenceClass}`);
}

function citationKey(citation) {
  return canonicalJson(citation).trim();
}

export function retrieveEvidenceSubgraph(snapshot, query, options = {}) {
  validateGraphSnapshot(snapshot);
  if (!query || query.schemaVersion !== "1.0" || query.documentClass !== "SECTOR13_GRAPH_QUERY") throw new Error("GRAPH_QUERY_IDENTITY_INVALID");
  assertSha256(query.querySha256, "querySha256");
  if (!Array.isArray(query.seedNodeIds) || query.seedNodeIds.length < 1) throw new Error("GRAPH_QUERY_REQUIRES_SEEDS");
  const index = graphIndex(snapshot);
  for (const id of query.seedNodeIds) {
    assertSafeId(id, "seedNodeId");
    if (!index.nodes.has(id)) throw new Error(`QUERY_SEED_NOT_FOUND:${id}`);
  }
  const maxDepth = budget(query.maxDepth, 2);
  const budgets = {
    anchor: budget(query.budgets?.anchor, 48),
    structure: budget(query.budgets?.structure, 64),
    resonance: budget(query.budgets?.resonance, 48),
    spark: budget(query.budgets?.spark, 32),
    remainder: budget(query.budgets?.remainder, 24)
  };
  const anchor = expand(index, query.seedNodeIds, LENSES.anchor, budgets.anchor, maxDepth);
  requiredEvidence(anchor, index, ["REGISTRY_LEXICAL", "EXCHANGE_OCCURRENCE"], "ANCHOR");
  const structure = expand(index, [...query.seedNodeIds, ...anchor.map((item) => item.nodeId)], LENSES.structure, budgets.structure, maxDepth);
  requiredEvidence(structure, index, ["ASTSP_STRUCTURAL"], "STRUCTURE");
  const resonance = expand(index, [...query.seedNodeIds, ...anchor.map((item) => item.nodeId), ...structure.map((item) => item.nodeId)], LENSES.resonance, budgets.resonance, maxDepth);
  requiredEvidence(resonance, index, ["SSE_RESONANCE_HYPOTHESIS"], "RESONANCE");
  const spark = expand(index, [...query.seedNodeIds, ...anchor.map((item) => item.nodeId), ...structure.map((item) => item.nodeId), ...resonance.map((item) => item.nodeId)], LENSES.spark, budgets.spark, maxDepth);
  requiredEvidence(spark, index, ["SPARK_PROPOSAL"], "SPARK");

  const selectedBeforeRemainder = new Set([...anchor, ...structure, ...resonance, ...spark].map((item) => item.nodeId));
  const explicitRemainder = [];
  const frontier = [];
  for (const selectedId of [...selectedBeforeRemainder].sort()) {
    for (const item of index.adjacency.get(selectedId) ?? []) {
      if (selectedBeforeRemainder.has(item.other)) continue;
      if (["REMAINDER_OF", "COUNTERPOINT_TO"].includes(item.edge.type)) explicitRemainder.push({ nodeId: item.other, via: item.edge.id, reason: item.edge.evidenceClass });
      else frontier.push({ nodeId: item.other, via: item.edge.id, reason: "UNTRAVERSED_FRONTIER" });
    }
  }
  const remainderSeen = new Set();
  const remainder = [...explicitRemainder, ...frontier]
    .sort((left, right) => left.reason.localeCompare(right.reason) || left.nodeId.localeCompare(right.nodeId))
    .filter((item) => !remainderSeen.has(item.nodeId) && remainderSeen.add(item.nodeId))
    .slice(0, budgets.remainder)
    .map((item, indexValue) => ({ ...item, lensRank: indexValue + 1, evidenceClass: item.reason === "COUNTERPOINT" ? "COUNTERPOINT" : "REMAINDER" }));
  if (remainder.length < 1) throw new Error("SUBGRAPH_REMAINDER_EVIDENCE_MISSING");

  const selectedIds = new Set([...selectedBeforeRemainder, ...remainder.map((item) => item.nodeId)]);
  const nodes = [...selectedIds].sort().map((id) => index.nodes.get(id));
  const edges = snapshot.edges.filter((edge) => selectedIds.has(edge.from) && selectedIds.has(edge.to));
  const citations = [];
  const citationSeen = new Set();
  for (const node of nodes) {
    const key = citationKey(node.citation);
    if (!citationSeen.has(key)) { citationSeen.add(key); citations.push(node.citation); }
  }
  const createdAtUtc = options.createdAtUtc ?? query.createdAtUtc ?? snapshot.createdAtUtc;
  const subgraph = {
    schemaVersion: "1.0",
    documentClass: "SECTOR13_EVIDENCE_SUBGRAPH",
    protocol: snapshot.protocol,
    subgraphId: stableId("subgraph", snapshot.snapshotId, query.querySha256, canonicalJson(query.seedNodeIds)),
    createdAtUtc,
    snapshotId: snapshot.snapshotId,
    snapshotSha256: snapshot.snapshotSha256,
    sourceSnapshotSha256: snapshot.sourceSnapshotSha256,
    querySha256: query.querySha256,
    queryTextPersisted: false,
    budgets,
    lenses: { anchor, structure, resonance, spark, remainder },
    nodes,
    edges,
    citations,
    epistemicBoundary: {
      lexicalOccurrenceProvesTruth: false,
      astPositionProvesEntailment: false,
      semanticSimilarityProvesIdentity: false,
      semanticSimilarityProvesContradiction: false,
      sparkProposalIsCanon: false,
      remainderIsAbsenceProof: false
    }
  };
  subgraph.subgraphSha256 = sha256(canonicalJson(subgraph));
  return subgraph;
}

export function validateEvidenceSubgraph(subgraph) {
  if (!subgraph || subgraph.documentClass !== "SECTOR13_EVIDENCE_SUBGRAPH") throw new Error("EVIDENCE_SUBGRAPH_IDENTITY_INVALID");
  const digest = subgraph.subgraphSha256;
  assertSha256(digest, "subgraphSha256");
  const copy = structuredClone(subgraph);
  delete copy.subgraphSha256;
  if (sha256(canonicalJson(copy)) !== digest) throw new Error("EVIDENCE_SUBGRAPH_DIGEST_MISMATCH");
  for (const lens of ["anchor", "structure", "resonance", "spark", "remainder"]) if (!Array.isArray(subgraph.lenses?.[lens]) || subgraph.lenses[lens].length < 1) throw new Error(`EVIDENCE_SUBGRAPH_LENS_MISSING:${lens}`);
  return subgraph;
}
