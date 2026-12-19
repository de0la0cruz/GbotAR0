#!/usr/bin/env node
import { readFile } from "node:fs/promises";
import { resolve } from "node:path";
import { canonicalJson, immutableWrite } from "./canonical.mjs";
import { finalizeSynthesisCandidate } from "./candidate.mjs";
import { buildGraphSnapshot, validateGraphSnapshot } from "./graph.mjs";
import { buildTaskResult, createOrchestrationRun, readyTasks, submitTaskResult, validateOrchestrationRun } from "./orchestrator.mjs";
import { retrieveEvidenceSubgraph, validateEvidenceSubgraph } from "./retrieval.mjs";
import { parseStrictJson, publicError } from "./security.mjs";
import { Sector13Store } from "./store.mjs";

function parseArgs(argv) {
  const [command, ...rest] = argv;
  const flags = {};
  for (let index = 0; index < rest.length; index += 1) {
    const token = rest[index];
    if (!token.startsWith("--")) throw new Error(`UNEXPECTED_ARGUMENT:${token}`);
    const key = token.slice(2);
    if (flags[key] !== undefined) throw new Error(`DUPLICATE_FLAG:--${key}`);
    if (rest[index + 1] && !rest[index + 1].startsWith("--")) flags[key] = rest[++index];
    else flags[key] = true;
  }
  return { command, flags };
}

function required(flags, key) {
  if (typeof flags[key] !== "string" || !flags[key]) throw new Error(`MISSING_FLAG:--${key}`);
  return flags[key];
}

async function readJson(path, label) {
  return parseStrictJson(await readFile(resolve(path), "utf8"), label);
}

async function writeJson(path, value) {
  const absolute = resolve(path);
  await immutableWrite(absolute, canonicalJson(value), 0o600);
  return absolute;
}

async function main() {
  const { command, flags } = parseArgs(process.argv.slice(2));
  if (command === "doctor") {
    const bundle = await readJson(required(flags, "bundle"), "graph input bundle");
    const snapshot = buildGraphSnapshot(bundle, { createdAtUtc: bundle.frozenAtUtc });
    return { state: "SECTOR13_INPUT_BUNDLE_READY", nodeVersion: process.version, snapshotId: snapshot.snapshotId, snapshotSha256: snapshot.snapshotSha256, observedWaveArtifactCount: snapshot.waveArtifactCountObserved, dependenciesRequired: 0 };
  }
  if (command === "build-graph") {
    const bundle = await readJson(required(flags, "bundle"), "graph input bundle");
    const snapshot = buildGraphSnapshot(bundle);
    return { state: "GRAPH_SNAPSHOT_BUILT_NOT_REGISTERED", outputPath: await writeJson(required(flags, "out"), snapshot), snapshotId: snapshot.snapshotId, snapshotSha256: snapshot.snapshotSha256 };
  }
  if (command === "verify-graph") {
    const snapshot = validateGraphSnapshot(await readJson(required(flags, "graph"), "graph snapshot"));
    return { state: "GRAPH_SNAPSHOT_VERIFIED", snapshotId: snapshot.snapshotId, snapshotSha256: snapshot.snapshotSha256, nodes: snapshot.nodes.length, edges: snapshot.edges.length };
  }
  if (command === "retrieve") {
    const snapshot = await readJson(required(flags, "graph"), "graph snapshot");
    const query = await readJson(required(flags, "query"), "graph query");
    const subgraph = retrieveEvidenceSubgraph(snapshot, query);
    return { state: "EVIDENCE_SUBGRAPH_BUILT", outputPath: await writeJson(required(flags, "out"), subgraph), subgraphId: subgraph.subgraphId, subgraphSha256: subgraph.subgraphSha256, lensCounts: Object.fromEntries(Object.entries(subgraph.lenses).map(([key, value]) => [key, value.length])) };
  }
  if (command === "plan") {
    const subgraph = validateEvidenceSubgraph(await readJson(required(flags, "subgraph"), "evidence subgraph"));
    const assignments = flags.assignments ? await readJson(flags.assignments, "actor assignments") : {};
    const run = createOrchestrationRun(subgraph, { assignments, seriesId: flags["series-id"] ?? "UNSPECIFIED", runNonce: flags["run-nonce"] ?? "1" });
    return { state: run.state, outputPath: await writeJson(required(flags, "out"), run), runId: run.runId, runSha256: run.runSha256, readyTasks: readyTasks(run) };
  }
  if (command === "make-result") {
    const run = validateOrchestrationRun(await readJson(required(flags, "run"), "orchestration run"));
    const task = run.tasks.find((item) => item.key === required(flags, "task"));
    if (!task) throw new Error("TASK_NOT_FOUND");
    const fields = await readJson(required(flags, "fields"), "task result fields");
    const result = buildTaskResult(task, fields);
    return { state: "TASK_RESULT_BUILT_NOT_SUBMITTED", outputPath: await writeJson(required(flags, "out"), result), taskId: task.taskId, resultSha256: result.resultSha256 };
  }
  if (command === "submit") {
    const run = validateOrchestrationRun(await readJson(required(flags, "run"), "orchestration run"));
    const result = await readJson(required(flags, "result"), "task result");
    const updated = submitTaskResult(run, required(flags, "task"), result);
    return { state: updated.state, outputPath: await writeJson(required(flags, "out"), updated), runId: updated.runId, runSha256: updated.runSha256, readyTasks: readyTasks(updated) };
  }
  if (command === "register-graph") {
    const store = new Sector13Store(resolve(required(flags, "db")));
    try { return store.registerSnapshot(required(flags, "actor"), await readJson(required(flags, "lease"), "writer lease"), await readJson(required(flags, "graph"), "graph snapshot")); }
    finally { store.close(); }
  }
  if (command === "register-run") {
    const store = new Sector13Store(resolve(required(flags, "db")));
    try { return store.registerRun(required(flags, "actor"), await readJson(required(flags, "lease"), "writer lease"), required(flags, "snapshot-id"), await readJson(required(flags, "run"), "orchestration run")); }
    finally { store.close(); }
  }
  if (command === "verify-db") {
    const store = new Sector13Store(resolve(required(flags, "db")), { readOnly: true });
    try { return store.verifyIntegrity(); } finally { store.close(); }
  }
  if (command === "finalize") {
    const run = await readJson(required(flags, "run"), "orchestration run");
    const citations = await readJson(required(flags, "citations"), "candidate citation list");
    const content = await readFile(resolve(required(flags, "content")), "utf8");
    return finalizeSynthesisCandidate({ actor: required(flags, "actor"), run, content, citationNodeIds: citations, corpusRoot: required(flags, "corpus-root"), registryRoot: flags["registry-root"], outputRoot: required(flags, "output-root"), relativePath: required(flags, "relative-path") });
  }
  throw new Error("USAGE: agng-sector13 <doctor|build-graph|verify-graph|retrieve|plan|make-result|submit|register-graph|register-run|verify-db|finalize> [flags]");
}

try { process.stdout.write(`${JSON.stringify(await main(), null, 2)}\n`); }
catch (error) { process.stderr.write(`${JSON.stringify({ state: "SECTOR13_COMMAND_FAILED", error: publicError(error) })}\n`); process.exitCode = 1; }
