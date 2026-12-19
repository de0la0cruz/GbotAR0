import { canonicalJson, sha256, stableId } from "./canonical.mjs";
import { assertSafeId, assertSha256 } from "./security.mjs";

export const PROTOCOL = "AGNG-SECTOR13-G-RAG-OP/1.0.0";

export const EVIDENCE_CLASSES = Object.freeze([
  "SOURCE_EXPLICIT",
  "REGISTRY_LEXICAL",
  "EXCHANGE_OCCURRENCE",
  "ASTSP_STRUCTURAL",
  "SSE_RESONANCE_HYPOTHESIS",
  "SPARK_PROPOSAL",
  "SYNTHETIC_INFERENCE",
  "RELATION_UNKNOWN",
  "COUNTERPOINT",
  "REMAINDER"
]);

export const NODE_KINDS = Object.freeze([
  "REGISTRY_ENTRY",
  "EXCHANGE_ENTRY",
  "SOURCE_REVISION",
  "AST_NODE",
  "CHUNK",
  "SSE_NEIGHBOR",
  "SPARK_CANDIDATE",
  "WAVE_ARTIFACT",
  "CLAIM"
]);

export const EDGE_TYPES = Object.freeze([
  "REGISTRY_PROJECTS_TO_EXCHANGE",
  "OCCURS_IN",
  "STRUCTURES",
  "AST_PARENT_OF",
  "EXPLICIT_RELATION",
  "CHUNK_OF",
  "SEMANTIC_NEIGHBOR",
  "CITES",
  "DERIVED_FROM",
  "PRODUCED_IN",
  "COUNTERPOINT_TO",
  "REMAINDER_OF",
  "SYNTHESIZES"
]);

const NODE_EVIDENCE = Object.freeze({
  REGISTRY_ENTRY: ["REGISTRY_LEXICAL"],
  EXCHANGE_ENTRY: ["EXCHANGE_OCCURRENCE"],
  SOURCE_REVISION: ["SOURCE_EXPLICIT"],
  AST_NODE: ["ASTSP_STRUCTURAL"],
  CHUNK: ["SOURCE_EXPLICIT"],
  SSE_NEIGHBOR: ["SSE_RESONANCE_HYPOTHESIS"],
  SPARK_CANDIDATE: ["SPARK_PROPOSAL"],
  WAVE_ARTIFACT: ["SOURCE_EXPLICIT", "SYNTHETIC_INFERENCE"],
  CLAIM: EVIDENCE_CLASSES
});

const EDGE_EVIDENCE = Object.freeze({
  REGISTRY_PROJECTS_TO_EXCHANGE: ["EXCHANGE_OCCURRENCE"],
  OCCURS_IN: ["EXCHANGE_OCCURRENCE"],
  STRUCTURES: ["ASTSP_STRUCTURAL"],
  AST_PARENT_OF: ["ASTSP_STRUCTURAL"],
  EXPLICIT_RELATION: ["SOURCE_EXPLICIT"],
  CHUNK_OF: ["ASTSP_STRUCTURAL", "SOURCE_EXPLICIT"],
  SEMANTIC_NEIGHBOR: ["SSE_RESONANCE_HYPOTHESIS"],
  CITES: ["SOURCE_EXPLICIT", "REGISTRY_LEXICAL", "EXCHANGE_OCCURRENCE", "ASTSP_STRUCTURAL", "SSE_RESONANCE_HYPOTHESIS", "SPARK_PROPOSAL"],
  DERIVED_FROM: ["SYNTHETIC_INFERENCE", "SPARK_PROPOSAL"],
  PRODUCED_IN: ["SOURCE_EXPLICIT"],
  COUNTERPOINT_TO: ["COUNTERPOINT"],
  REMAINDER_OF: ["REMAINDER"],
  SYNTHESIZES: ["SYNTHETIC_INFERENCE"]
});

const REQUIRED_FEEDS = Object.freeze({
  tier1a: "REGISTRY_LEXICAL",
  tier1b: "EXCHANGE_OCCURRENCE",
  tier2: "ASTSP_STRUCTURAL",
  tier3: "SSE_RESONANCE_HYPOTHESIS",
  tier4: "SPARK_PROPOSAL"
});

function assertUtc(value, label) {
  if (typeof value !== "string" || !/^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d{3})?Z$/u.test(value) || Number.isNaN(Date.parse(value))) throw new Error(`${label} must be UTC ISO-8601.`);
}

function assertCitation(citation, label) {
  if (!citation || typeof citation !== "object" || Array.isArray(citation)) throw new Error(`${label} missing.`);
  if (!["REGISTRY", "SOURCE", "ARTIFACT"].includes(citation.type)) throw new Error(`${label}.type invalid.`);
  assertSha256(citation.sha256, `${label}.sha256`);
  if (citation.type === "REGISTRY") {
    if (typeof citation.jsonPointer !== "string" || !citation.jsonPointer.startsWith("/")) throw new Error(`${label}.jsonPointer invalid.`);
  } else if (citation.type === "SOURCE") {
    assertSafeId(citation.revisionId, `${label}.revisionId`);
    if (typeof citation.sourcePath !== "string" || !citation.sourcePath || citation.sourcePath.startsWith("/")) throw new Error(`${label}.sourcePath must be a relative path.`);
    for (const key of ["startLine", "endLine", "startOffset", "endOffset"]) if (!Number.isInteger(citation[key]) || citation[key] < 0) throw new Error(`${label}.${key} invalid.`);
    if (citation.endLine < citation.startLine || citation.endOffset < citation.startOffset) throw new Error(`${label} range invalid.`);
  } else {
    assertSafeId(citation.artifactId, `${label}.artifactId`);
    if (typeof citation.relativePath !== "string" || !citation.relativePath || citation.relativePath.startsWith("/") || citation.relativePath.includes("..")) throw new Error(`${label}.relativePath invalid.`);
  }
}

export function validateGraphBundle(bundle) {
  if (!bundle || bundle.schemaVersion !== "1.0" || bundle.documentClass !== "SECTOR13_RASE_GRAPH_INPUT_BUNDLE" || bundle.protocol !== PROTOCOL) throw new Error("GRAPH_BUNDLE_IDENTITY_INVALID");
  assertSha256(bundle.sourceSnapshotSha256, "sourceSnapshotSha256");
  assertSha256(bundle.raSeRuntimeIdentitySha256, "raSeRuntimeIdentitySha256");
  assertUtc(bundle.frozenAtUtc, "frozenAtUtc");
  if (!Array.isArray(bundle.waves) || bundle.waves.length < 1) throw new Error("GRAPH_BUNDLE_REQUIRES_WAVES");
  const waveIds = new Set();
  for (const [index, wave] of bundle.waves.entries()) {
    assertSafeId(wave.waveId, `waves[${index}].waveId`);
    if (waveIds.has(wave.waveId)) throw new Error("DUPLICATE_WAVE_ID");
    waveIds.add(wave.waveId);
    assertSha256(wave.manifestSha256, `waves[${index}].manifestSha256`);
    if (!Number.isInteger(wave.artifactCount) || wave.artifactCount < 0) throw new Error("WAVE_ARTIFACT_COUNT_INVALID");
    if (wave.status !== "GREEN") throw new Error(`WAVE_NOT_GREEN:${wave.waveId}`);
  }
  if (!bundle.feeds || typeof bundle.feeds !== "object" || Array.isArray(bundle.feeds)) throw new Error("GRAPH_FEEDS_INVALID");
  for (const [key, evidenceClass] of Object.entries(REQUIRED_FEEDS)) {
    const feed = bundle.feeds[key];
    if (!feed || feed.evidenceClass !== evidenceClass) throw new Error(`GRAPH_FEED_INVALID:${key}`);
    assertSha256(feed.bindingSha256, `feeds.${key}.bindingSha256`);
    if (!Array.isArray(feed.artifactIds)) throw new Error(`GRAPH_FEED_ARTIFACTS_INVALID:${key}`);
    for (const id of feed.artifactIds) assertSafeId(id, `feeds.${key}.artifactId`);
  }
  if (bundle.feeds.tier4.authorityClass !== "SPARK_CANDIDATE_NONCANONICAL") throw new Error("TIER4_SPARK_AUTHORITY_INVALID");
  if (!Array.isArray(bundle.nodes) || !Array.isArray(bundle.edges)) throw new Error("GRAPH_NODES_OR_EDGES_INVALID");
  const nodeIds = new Set();
  for (const [index, node] of bundle.nodes.entries()) {
    assertSafeId(node.id, `nodes[${index}].id`);
    if (nodeIds.has(node.id)) throw new Error(`DUPLICATE_NODE_ID:${node.id}`);
    nodeIds.add(node.id);
    if (!NODE_KINDS.includes(node.kind)) throw new Error(`NODE_KIND_INVALID:${node.id}`);
    if (!NODE_EVIDENCE[node.kind].includes(node.evidenceClass)) throw new Error(`NODE_EVIDENCE_INVALID:${node.id}`);
    assertCitation(node.citation, `nodes[${index}].citation`);
    if (node.attributes !== undefined && (!node.attributes || typeof node.attributes !== "object" || Array.isArray(node.attributes))) throw new Error(`NODE_ATTRIBUTES_INVALID:${node.id}`);
  }
  for (const [key, evidenceClass] of Object.entries(REQUIRED_FEEDS)) {
    if (bundle.feeds[key].artifactIds.length < 1) throw new Error(`GRAPH_FEED_EMPTY:${key}`);
    for (const id of bundle.feeds[key].artifactIds) {
      const node = bundle.nodes.find((item) => item.id === id);
      if (!node || node.evidenceClass !== evidenceClass) throw new Error(`GRAPH_FEED_NODE_BINDING_INVALID:${key}:${id}`);
    }
  }
  const edgeIds = new Set();
  for (const [index, edge] of bundle.edges.entries()) {
    assertSafeId(edge.id, `edges[${index}].id`);
    if (edgeIds.has(edge.id)) throw new Error(`DUPLICATE_EDGE_ID:${edge.id}`);
    edgeIds.add(edge.id);
    if (!EDGE_TYPES.includes(edge.type)) throw new Error(`EDGE_TYPE_INVALID:${edge.id}`);
    if (!nodeIds.has(edge.from) || !nodeIds.has(edge.to)) throw new Error(`EDGE_ENDPOINT_MISSING:${edge.id}`);
    if (!EDGE_EVIDENCE[edge.type].includes(edge.evidenceClass)) throw new Error(`EDGE_EVIDENCE_INVALID:${edge.id}`);
    const attributes = edge.attributes ?? {};
    if (!attributes || typeof attributes !== "object" || Array.isArray(attributes)) throw new Error(`EDGE_ATTRIBUTES_INVALID:${edge.id}`);
    if (attributes.assertionClass === "CANONICAL_TRUTH" && edge.type !== "EXPLICIT_RELATION") throw new Error(`DERIVED_EDGE_CANNOT_ASSERT_CANONICAL_TRUTH:${edge.id}`);
    if (edge.type === "SEMANTIC_NEIGHBOR") {
      if (typeof attributes.similarity !== "number" || attributes.similarity < -1 || attributes.similarity > 1) throw new Error(`SEMANTIC_SIMILARITY_INVALID:${edge.id}`);
      assertSha256(attributes.modelProfileSha256, `edges[${index}].modelProfileSha256`);
      const claims = attributes.semanticClaims;
      if (!claims || Object.values(claims).some((value) => value !== false)) throw new Error(`SEMANTIC_CLAIM_PROMOTION_FORBIDDEN:${edge.id}`);
    }
  }
  return bundle;
}

export function buildGraphSnapshot(bundle, options = {}) {
  validateGraphBundle(bundle);
  const nodes = [...bundle.nodes].sort((left, right) => left.id.localeCompare(right.id));
  const edges = [...bundle.edges].sort((left, right) => left.id.localeCompare(right.id));
  const waves = [...bundle.waves].sort((left, right) => left.waveId.localeCompare(right.waveId));
  const snapshotKey = canonicalJson({ sourceSnapshotSha256: bundle.sourceSnapshotSha256, raSeRuntimeIdentitySha256: bundle.raSeRuntimeIdentitySha256, waves, feeds: bundle.feeds, nodes, edges });
  const snapshot = {
    schemaVersion: "1.0",
    documentClass: "SECTOR13_GRAPH_SNAPSHOT",
    protocol: PROTOCOL,
    snapshotId: stableId("grag", sha256(snapshotKey)),
    createdAtUtc: options.createdAtUtc ?? bundle.frozenAtUtc,
    frozenAtUtc: bundle.frozenAtUtc,
    sourceSnapshotSha256: bundle.sourceSnapshotSha256,
    raSeRuntimeIdentitySha256: bundle.raSeRuntimeIdentitySha256,
    waves,
    waveArtifactCountObserved: waves.reduce((total, wave) => total + wave.artifactCount, 0),
    feeds: bundle.feeds,
    nodes,
    edges,
    boundaries: {
      canonicalAuthority: false,
      derivedRebuildableProjection: true,
      sourceTextOnPublicChain: false,
      graphInferencePromotesTruth: false,
      sparkMeansApacheSpark: false
    }
  };
  snapshot.snapshotSha256 = sha256(canonicalJson(snapshot));
  return snapshot;
}

export function validateGraphSnapshot(snapshot) {
  if (!snapshot || snapshot.documentClass !== "SECTOR13_GRAPH_SNAPSHOT" || snapshot.protocol !== PROTOCOL) throw new Error("GRAPH_SNAPSHOT_IDENTITY_INVALID");
  const digest = snapshot.snapshotSha256;
  assertSha256(digest, "snapshotSha256");
  const copy = structuredClone(snapshot);
  delete copy.snapshotSha256;
  if (sha256(canonicalJson(copy)) !== digest) throw new Error("GRAPH_SNAPSHOT_DIGEST_MISMATCH");
  validateGraphBundle({
    schemaVersion: "1.0",
    documentClass: "SECTOR13_RASE_GRAPH_INPUT_BUNDLE",
    protocol: snapshot.protocol,
    sourceSnapshotSha256: snapshot.sourceSnapshotSha256,
    raSeRuntimeIdentitySha256: snapshot.raSeRuntimeIdentitySha256,
    frozenAtUtc: snapshot.frozenAtUtc,
    waves: snapshot.waves,
    feeds: snapshot.feeds,
    nodes: snapshot.nodes,
    edges: snapshot.edges
  });
  return snapshot;
}

export function graphIndex(snapshot) {
  validateGraphSnapshot(snapshot);
  const nodes = new Map(snapshot.nodes.map((node) => [node.id, node]));
  const adjacency = new Map(snapshot.nodes.map((node) => [node.id, []]));
  for (const edge of snapshot.edges) {
    adjacency.get(edge.from).push({ edge, other: edge.to, direction: "OUT" });
    adjacency.get(edge.to).push({ edge, other: edge.from, direction: "IN" });
  }
  for (const entries of adjacency.values()) entries.sort((left, right) => left.edge.id.localeCompare(right.edge.id));
  return { nodes, adjacency };
}
