import assert from "node:assert/strict";
import test from "node:test";
import { buildTaskResult, createOrchestrationRun, readyTasks, submitTaskResult } from "../src/orchestrator.mjs";
import { completeRun, fixture } from "./helpers.mjs";

test("five RASe evidence tasks fan out, then converge through remainder, weave, audit and G0 registration", async () => {
  const { subgraph, assignments } = await fixture();
  const initial = createOrchestrationRun(subgraph, { assignments, seriesId: "series-test" });
  assert.deepEqual(readyTasks(initial).map((item) => item.key).sort(), ["T1A_ANCHOR", "T1B_EXCHANGE", "T2_STRUCTURE", "T3_RESONANCE", "T4_SPARK"].sort());
  assert.equal(initial.tasks.find((task) => task.key === "T3_RESONANCE").assignedActor, "AIR/A0");
  const { run } = completeRun(subgraph, assignments);
  assert.equal(run.state, "COMPLETE");
  assert.equal(run.tasks.find((task) => task.key === "REGISTER").assignedActor, "MINI/G0");
});

test("barriers prevent early synthesis and role substitution", async () => {
  const { subgraph } = await fixture();
  const run = createOrchestrationRun(subgraph);
  const weave = run.tasks.find((task) => task.key === "WEAVE");
  const result = buildTaskResult(weave, { artifactId: "too-early", artifactSha256: "1".repeat(64), citationNodeIds: [], evidenceClasses: [] });
  assert.throws(() => submitTaskResult(run, "WEAVE", result), /TASK_NOT_READY/u);
  assert.throws(() => createOrchestrationRun(subgraph, { assignments: { REGISTER: "AIR/G0" } }), /REGISTER_MUST_REMAIN_MINI_G0/u);
});

test("SSE task cannot turn similarity into contradiction", async () => {
  const { subgraph } = await fixture();
  const run = createOrchestrationRun(subgraph);
  const task = run.tasks.find((item) => item.key === "T3_RESONANCE");
  const result = buildTaskResult(task, { artifactId: "bad-semantic", artifactSha256: "2".repeat(64), citationNodeIds: ["sse:neighbor"], evidenceClasses: ["SSE_RESONANCE_HYPOTHESIS"], semanticClaims: { truth: false, identity: false, implication: false, contradiction: true, authority: false } });
  assert.throws(() => submitTaskResult(run, "T3_RESONANCE", result), /ILLICIT_CLAIM_PROMOTION/u);
});
