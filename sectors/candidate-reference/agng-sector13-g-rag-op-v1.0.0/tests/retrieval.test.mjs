import assert from "node:assert/strict";
import test from "node:test";
import { retrieveEvidenceSubgraph, validateEvidenceSubgraph } from "../src/retrieval.mjs";
import { fixture } from "./helpers.mjs";

test("bounded retrieval returns anchor, structure, resonance, Spark and remainder lenses", async () => {
  const { graph, query, subgraph } = await fixture();
  validateEvidenceSubgraph(subgraph);
  const classes = new Set(subgraph.nodes.map((node) => node.evidenceClass));
  for (const evidenceClass of ["REGISTRY_LEXICAL", "EXCHANGE_OCCURRENCE", "ASTSP_STRUCTURAL", "SSE_RESONANCE_HYPOTHESIS", "SPARK_PROPOSAL", "REMAINDER"]) assert(classes.has(evidenceClass), evidenceClass);
  assert.equal(subgraph.queryTextPersisted, false);
  assert.equal(subgraph.epistemicBoundary.semanticSimilarityProvesContradiction, false);
  const again = retrieveEvidenceSubgraph(graph, query, { createdAtUtc: subgraph.createdAtUtc });
  assert.equal(again.subgraphSha256, subgraph.subgraphSha256);
});

test("retrieval fails closed when a required lens is unavailable", async () => {
  const { graph, query } = await fixture();
  const altered = structuredClone(graph);
  altered.edges = altered.edges.filter((edge) => !["edge:semantic", "edge:spark-sse", "edge:sse-source"].includes(edge.id));
  delete altered.snapshotSha256;
  const { canonicalJson, sha256 } = await import("../src/canonical.mjs");
  altered.snapshotSha256 = sha256(canonicalJson(altered));
  assert.throws(() => retrieveEvidenceSubgraph(altered, query), /SUBGRAPH_RESONANCE_EVIDENCE_MISSING/u);
});
