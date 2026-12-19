import assert from "node:assert/strict";
import { mkdtemp, mkdir, readFile, rm } from "node:fs/promises";
import { tmpdir } from "node:os";
import { join } from "node:path";
import test from "node:test";
import { finalizeSynthesisCandidate } from "../src/candidate.mjs";
import { Sector13Store } from "../src/store.mjs";
import { completeRun, fixture } from "./helpers.mjs";

test("candidate stays disjoint, cited and noncanonical", async () => {
  const { subgraph, assignments } = await fixture();
  const completed = completeRun(subgraph, assignments, "A complete, cited synthetic candidate.");
  const root = await mkdtemp(join(tmpdir(), "sector13-candidate-"));
  try {
    const corpus = join(root, "corpus");
    const output = join(root, "outputs");
    await mkdir(corpus);
    const candidate = await finalizeSynthesisCandidate({ actor: "MINI/G0", run: completed.run, content: completed.content, citationNodeIds: completed.citationNodeIds, corpusRoot: corpus, outputRoot: output, relativePath: "06-synthetic-fan-in/generations/sector-13-g-rag-op/run/test.md", createdAtUtc: "2026-08-29T01:16:00.000Z" });
    assert.equal(candidate.status, "PROPOSED_NOT_CANONICAL_NOT_APPROVED");
    assert.equal(candidate.boundaries.automaticPromotionAllowed, false);
    assert.match(await readFile(candidate.outputPath, "utf8"), /complete, cited/u);
    await assert.rejects(() => finalizeSynthesisCandidate({ actor: "MINI/C0", run: completed.run, content: completed.content, citationNodeIds: completed.citationNodeIds, corpusRoot: corpus, outputRoot: output, relativePath: "bad.md" }), /MINI_G0/u);
  } finally { await rm(root, { recursive: true, force: true }); }
});

test("SQLite projection enforces G0 single-writer and remains internally sound", async () => {
  const { graph, subgraph, assignments } = await fixture();
  const { run } = completeRun(subgraph, assignments);
  const root = await mkdtemp(join(tmpdir(), "sector13-store-"));
  const databasePath = join(root, "sector12.sqlite");
  const lease = { holder: "MINI/G0", tokenSha256: "f".repeat(64), epochId: "epoch-test", fence: 7, expiresAtUtc: "2099-01-01T00:00:00.000Z" };
  try {
    const store = new Sector13Store(databasePath);
    try {
      assert.throws(() => store.registerSnapshot("MINI/C0", lease, graph), /REQUIRES_MINI_G0/u);
      assert.equal(store.registerSnapshot("MINI/G0", lease, graph).state, "GRAPH_SNAPSHOT_REGISTERED");
      assert.equal(store.registerRun("MINI/G0", lease, graph.snapshotId, run).runState, "COMPLETE");
      assert.deepEqual(store.verifyIntegrity(), { state: "SECTOR13_DATABASE_VERIFIED", snapshots: 1, nodes: graph.nodes.length, edges: graph.edges.length, runs: 1 });
    } finally { store.close(); }
  } finally { await rm(root, { recursive: true, force: true }); }
});
