import assert from "node:assert/strict";
import test from "node:test";
import { buildGraphSnapshot, validateGraphSnapshot } from "../src/graph.mjs";
import { fixture } from "./helpers.mjs";

test("graph snapshot binds all five feeds and derives artifact count dynamically", async () => {
  const { graph } = await fixture();
  assert.equal(validateGraphSnapshot(graph).snapshotId, graph.snapshotId);
  assert.equal(graph.waveArtifactCountObserved, 16);
  assert.equal(graph.boundaries.canonicalAuthority, false);
  assert.equal(graph.boundaries.sparkMeansApacheSpark, false);
});

test("semantic edges cannot promote similarity to truth or authority", async () => {
  const { bundle } = await fixture();
  const altered = structuredClone(bundle);
  altered.edges.find((edge) => edge.type === "SEMANTIC_NEIGHBOR").attributes.semanticClaims.truth = true;
  assert.throws(() => buildGraphSnapshot(altered), /SEMANTIC_CLAIM_PROMOTION_FORBIDDEN/u);
});

test("every feed artifact must resolve to its exact evidence class", async () => {
  const { bundle } = await fixture();
  const altered = structuredClone(bundle);
  altered.feeds.tier1a.artifactIds = ["ex:agency"];
  assert.throws(() => buildGraphSnapshot(altered), /GRAPH_FEED_NODE_BINDING_INVALID/u);
});
