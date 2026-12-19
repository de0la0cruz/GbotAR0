import { canonicalJson, nowIsoUtc, sha256, stableId } from "./canonical.mjs";
import { validateEvidenceSubgraph } from "./retrieval.mjs";
import { assertSafeId, assertSha256 } from "./security.mjs";

const TASK_BLUEPRINT = Object.freeze([
  { key: "T1A_ANCHOR", capability: "REGISTRY_ANCHOR", dependencies: [], defaultActor: "MINI/C0", requiredEvidence: ["REGISTRY_LEXICAL"] },
  { key: "T1B_EXCHANGE", capability: "EXCHANGE_ANCHOR", dependencies: [], defaultActor: "MINI/G0", requiredEvidence: ["EXCHANGE_OCCURRENCE"] },
  { key: "T2_STRUCTURE", capability: "ASTSP_STRUCTURE", dependencies: [], defaultActor: "MINI/C0", requiredEvidence: ["ASTSP_STRUCTURAL"] },
  { key: "T3_RESONANCE", capability: "SSE_RESONANCE", dependencies: [], defaultActor: "MINI/C0", requiredEvidence: ["SSE_RESONANCE_HYPOTHESIS"] },
  { key: "T4_SPARK", capability: "SPARK_CATALYSIS", dependencies: [], defaultActor: "MINI/C0", requiredEvidence: ["SPARK_PROPOSAL"] },
  { key: "GRAPH_REMAINDER", capability: "REMAINDER_AND_COUNTERPOINT", dependencies: ["T1A_ANCHOR", "T1B_EXCHANGE", "T2_STRUCTURE", "T3_RESONANCE", "T4_SPARK"], defaultActor: "MINI/A0", requiredEvidence: ["REMAINDER"] },
  { key: "WEAVE", capability: "CROSS_TIER_SYNTHESIS", dependencies: ["GRAPH_REMAINDER"], defaultActor: "MINI/C0", requiredEvidence: ["REGISTRY_LEXICAL", "EXCHANGE_OCCURRENCE", "ASTSP_STRUCTURAL", "SSE_RESONANCE_HYPOTHESIS", "SPARK_PROPOSAL", "REMAINDER"] },
  { key: "CRITIQUE", capability: "EPISTEMIC_CRITIQUE", dependencies: ["WEAVE"], defaultActor: "MINI/A0", requiredEvidence: [] },
  { key: "REVISE", capability: "BOUNDED_REVISION", dependencies: ["CRITIQUE"], defaultActor: "MINI/C0", requiredEvidence: [] },
  { key: "AUDIT", capability: "INDEPENDENT_AUDIT", dependencies: ["REVISE"], defaultActor: "MINI/A0", requiredEvidence: [] },
  { key: "REGISTER", capability: "SINGLE_WRITER_REGISTRATION", dependencies: ["AUDIT"], defaultActor: "MINI/G0", requiredEvidence: [] }
]);

function validActor(actor) {
  return typeof actor === "string" && /^(?:MINI|AIR)\/[A-Za-z0-9][A-Za-z0-9_-]{0,63}$/u.test(actor);
}

function assertAssignment(key, actor) {
  if (!validActor(actor)) throw new Error(`ORCHESTRATOR_ACTOR_INVALID:${key}`);
  if (["WEAVE", "REVISE"].includes(key) && actor !== "MINI/C0") throw new Error(`${key}_MUST_REMAIN_MINI_C0`);
  if (["CRITIQUE", "AUDIT"].includes(key) && actor !== "MINI/A0") throw new Error(`${key}_MUST_REMAIN_MINI_A0`);
  if (key === "REGISTER" && actor !== "MINI/G0") throw new Error("REGISTER_MUST_REMAIN_MINI_G0");
  if (key === "GRAPH_REMAINDER" && actor.startsWith("AIR/")) throw new Error("REMAINDER_CUSTODY_MUST_REMAIN_MINI");
}

function contentDigestFromRun(run) {
  const revise = run.tasks.find((task) => task.key === "REVISE")?.result;
  return revise?.contentSha256 ?? null;
}

function deriveState(tasks) {
  if (tasks.every((task) => task.status === "COMPLETE")) return "COMPLETE";
  const ready = tasks.filter((task) => task.status === "READY").map((task) => task.key);
  if (ready.includes("REGISTER")) return "REGISTER_READY";
  if (ready.includes("AUDIT")) return "AUDIT_READY";
  if (ready.includes("REVISE")) return "REVISION_READY";
  if (ready.includes("CRITIQUE")) return "CRITIQUE_READY";
  if (ready.includes("WEAVE")) return "WEAVE_READY";
  if (ready.includes("GRAPH_REMAINDER")) return "REMAINDER_READY";
  return "EVIDENCE_FAN_OUT";
}

function refreshTasks(tasks) {
  const complete = new Set(tasks.filter((task) => task.status === "COMPLETE").map((task) => task.key));
  return tasks.map((task) => {
    if (task.status === "COMPLETE") return task;
    return { ...task, status: task.dependencies.every((dependency) => complete.has(dependency)) ? "READY" : "BLOCKED" };
  });
}

function updateDigest(run) {
  const copy = structuredClone(run);
  delete copy.runSha256;
  copy.runSha256 = sha256(canonicalJson(copy));
  return copy;
}

export function createOrchestrationRun(subgraph, options = {}) {
  validateEvidenceSubgraph(subgraph);
  const assignments = options.assignments ?? {};
  for (const key of Object.keys(assignments)) if (!TASK_BLUEPRINT.some((item) => item.key === key)) throw new Error(`UNKNOWN_TASK_ASSIGNMENT:${key}`);
  const runId = stableId("grun", subgraph.subgraphId, options.seriesId ?? "UNSPECIFIED", options.runNonce ?? "1");
  let tasks = TASK_BLUEPRINT.map((blueprint) => {
    const assignedActor = assignments[blueprint.key] ?? blueprint.defaultActor;
    assertAssignment(blueprint.key, assignedActor);
    return {
      taskId: stableId("gtask", runId, blueprint.key),
      key: blueprint.key,
      capability: blueprint.capability,
      assignedActor,
      dependencies: [...blueprint.dependencies],
      requiredEvidence: [...blueprint.requiredEvidence],
      status: blueprint.dependencies.length ? "BLOCKED" : "READY",
      result: null
    };
  });
  tasks = refreshTasks(tasks);
  return updateDigest({
    schemaVersion: "1.0",
    documentClass: "SECTOR13_ORCHESTRATION_RUN",
    protocol: subgraph.protocol,
    runId,
    createdAtUtc: options.createdAtUtc ?? subgraph.createdAtUtc,
    seriesId: options.seriesId ?? "UNSPECIFIED",
    snapshotId: subgraph.snapshotId,
    snapshotSha256: subgraph.snapshotSha256,
    subgraphId: subgraph.subgraphId,
    subgraphSha256: subgraph.subgraphSha256,
    sourceSnapshotSha256: subgraph.sourceSnapshotSha256,
    state: deriveState(tasks),
    tasks,
    evidenceInventory: subgraph.nodes.map((node) => ({ nodeId: node.id, evidenceClass: node.evidenceClass, citation: node.citation })),
    boundaries: {
      g0SingleWriter: true,
      a0IndependentAudit: true,
      c0SynthesisCoordinator: true,
      airMayReturnCapsules: true,
      airMayApprove: false,
      airMayWriteCanonicalDatabase: false,
      outputStatus: "PROPOSED_NOT_CANONICAL_NOT_APPROVED",
      maximumRevisionPasses: 1
    }
  });
}

export function validateOrchestrationRun(run) {
  if (!run || run.documentClass !== "SECTOR13_ORCHESTRATION_RUN") throw new Error("ORCHESTRATION_RUN_IDENTITY_INVALID");
  const digest = run.runSha256;
  assertSha256(digest, "runSha256");
  const copy = structuredClone(run);
  delete copy.runSha256;
  if (sha256(canonicalJson(copy)) !== digest) throw new Error("ORCHESTRATION_RUN_DIGEST_MISMATCH");
  if (!Array.isArray(run.tasks) || run.tasks.length !== TASK_BLUEPRINT.length) throw new Error("ORCHESTRATION_TASK_SET_INVALID");
  assertSafeId(run.snapshotId, "orchestration snapshotId");
  assertSha256(run.snapshotSha256, "orchestration snapshotSha256");
  for (const blueprint of TASK_BLUEPRINT) {
    const task = run.tasks.find((item) => item.key === blueprint.key);
    if (!task || task.capability !== blueprint.capability || canonicalJson(task.dependencies) !== canonicalJson(blueprint.dependencies)) throw new Error(`ORCHESTRATION_TASK_INVALID:${blueprint.key}`);
    assertAssignment(task.key, task.assignedActor);
  }
  if (deriveState(run.tasks) !== run.state) throw new Error("ORCHESTRATION_STATE_MISMATCH");
  return run;
}

function assertResult(task, result, inventory, run) {
  if (!result || result.schemaVersion !== "1.0" || result.documentClass !== "SECTOR13_AGENT_TASK_RESULT") throw new Error("TASK_RESULT_IDENTITY_INVALID");
  if (result.taskId !== task.taskId || result.actor !== task.assignedActor) throw new Error("TASK_RESULT_BINDING_INVALID");
  assertSafeId(result.artifactId, "task result artifactId");
  assertSha256(result.artifactSha256, "task result artifactSha256");
  if (!Array.isArray(result.citationNodeIds)) throw new Error("TASK_RESULT_CITATIONS_INVALID");
  const evidenceById = new Map(inventory.map((item) => [item.nodeId, item.evidenceClass]));
  for (const nodeId of result.citationNodeIds) if (!evidenceById.has(nodeId)) throw new Error(`TASK_RESULT_CITATION_OUTSIDE_SUBGRAPH:${nodeId}`);
  for (const evidenceClass of task.requiredEvidence) {
    if (evidenceClass === "REMAINDER") {
      if (!result.evidenceClasses?.includes("REMAINDER") && !result.evidenceClasses?.includes("COUNTERPOINT")) throw new Error(`TASK_RESULT_REQUIRED_EVIDENCE_MISSING:${task.key}:${evidenceClass}`);
    } else if (!result.citationNodeIds.some((nodeId) => evidenceById.get(nodeId) === evidenceClass)) throw new Error(`TASK_RESULT_REQUIRED_EVIDENCE_MISSING:${task.key}:${evidenceClass}`);
  }
  if (!Array.isArray(result.evidenceClasses)) throw new Error("TASK_RESULT_EVIDENCE_CLASSES_INVALID");
  if (task.key === "T3_RESONANCE") {
    const claims = result.semanticClaims;
    if (!claims || Object.values(claims).some((value) => value !== false)) throw new Error("SEMANTIC_TASK_ILLICIT_CLAIM_PROMOTION");
  }
  if (task.key === "REVISE") {
    assertSha256(result.contentSha256, "revision contentSha256");
    if (result.revisionPass !== 1) throw new Error("REVISION_PASS_INVALID");
  }
  if (task.key === "AUDIT") {
    if (result.auditState !== "PASS" || result.auditedContentSha256 !== contentDigestFromRun(run)) throw new Error("AUDIT_RESULT_INVALID");
  }
  if (task.key === "REGISTER") {
    if (result.registrationState !== "REGISTERED_CANDIDATE" || result.registeredContentSha256 !== contentDigestFromRun(run)) throw new Error("REGISTRATION_RESULT_INVALID");
  }
}

export function submitTaskResult(run, taskKey, result, options = {}) {
  validateOrchestrationRun(run);
  const task = run.tasks.find((item) => item.key === taskKey);
  if (!task) throw new Error(`ORCHESTRATION_TASK_UNKNOWN:${taskKey}`);
  if (task.status === "COMPLETE") {
    if (task.result?.resultSha256 === result.resultSha256) return run;
    throw new Error(`ORCHESTRATION_TASK_CONFLICT:${taskKey}`);
  }
  if (task.status !== "READY") throw new Error(`ORCHESTRATION_TASK_NOT_READY:${taskKey}`);
  assertResult(task, result, run.evidenceInventory, run);
  const canonicalResult = structuredClone(result);
  const suppliedDigest = canonicalResult.resultSha256;
  delete canonicalResult.resultSha256;
  const computed = sha256(canonicalJson(canonicalResult));
  if (suppliedDigest !== computed) throw new Error("TASK_RESULT_DIGEST_MISMATCH");
  canonicalResult.resultSha256 = suppliedDigest;
  let tasks = run.tasks.map((item) => item.key === taskKey ? { ...item, status: "COMPLETE", completedAtUtc: options.completedAtUtc ?? nowIsoUtc(), result: canonicalResult } : item);
  tasks = refreshTasks(tasks);
  return updateDigest({ ...structuredClone(run), tasks, state: deriveState(tasks), updatedAtUtc: options.completedAtUtc ?? nowIsoUtc() });
}

export function buildTaskResult(task, fields, options = {}) {
  if (!task || !task.taskId || !task.assignedActor) throw new Error("TASK_REQUIRED");
  const result = {
    schemaVersion: "1.0",
    documentClass: "SECTOR13_AGENT_TASK_RESULT",
    taskId: task.taskId,
    actor: task.assignedActor,
    completedAtUtc: options.completedAtUtc ?? nowIsoUtc(),
    artifactId: fields.artifactId,
    artifactSha256: fields.artifactSha256,
    citationNodeIds: fields.citationNodeIds ?? [],
    evidenceClasses: fields.evidenceClasses ?? [],
    ...fields
  };
  result.resultSha256 = sha256(canonicalJson(result));
  return result;
}

export function readyTasks(run) {
  validateOrchestrationRun(run);
  return run.tasks.filter((task) => task.status === "READY").map((task) => ({ taskId: task.taskId, key: task.key, capability: task.capability, assignedActor: task.assignedActor }));
}
