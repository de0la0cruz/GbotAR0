import { readFile } from "node:fs/promises";
import { sha256 } from "../src/canonical.mjs";
import { buildGraphSnapshot } from "../src/graph.mjs";
import { buildTaskResult, createOrchestrationRun, submitTaskResult } from "../src/orchestrator.mjs";
import { retrieveEvidenceSubgraph } from "../src/retrieval.mjs";

export async function fixture() {
  const bundle = JSON.parse(await readFile(new URL("../examples/graph-input-bundle.example.json", import.meta.url), "utf8"));
  const query = JSON.parse(await readFile(new URL("../examples/query.example.json", import.meta.url), "utf8"));
  const assignments = JSON.parse(await readFile(new URL("../examples/assignments.example.json", import.meta.url), "utf8"));
  const graph = buildGraphSnapshot(bundle, { createdAtUtc: "2026-08-29T01:00:00.000Z" });
  const subgraph = retrieveEvidenceSubgraph(graph, query, { createdAtUtc: "2026-08-29T01:01:00.000Z" });
  return { bundle, query, assignments, graph, subgraph };
}

function citationIds(subgraph, evidenceClasses) {
  return subgraph.nodes.filter((node) => evidenceClasses.includes(node.evidenceClass)).map((node) => node.id);
}

export function completeRun(subgraph, assignments, content = "A complete, cited synthetic candidate.") {
  let run = createOrchestrationRun(subgraph, { assignments, seriesId: "series-test", runNonce: "1", createdAtUtc: "2026-08-29T01:02:00.000Z" });
  const initial = {
    T1A_ANCHOR: ["REGISTRY_LEXICAL"],
    T1B_EXCHANGE: ["EXCHANGE_OCCURRENCE"],
    T2_STRUCTURE: ["ASTSP_STRUCTURAL"],
    T3_RESONANCE: ["SSE_RESONANCE_HYPOTHESIS"],
    T4_SPARK: ["SPARK_PROPOSAL"]
  };
  let counter = 0;
  for (const [key, classes] of Object.entries(initial)) {
    const task = run.tasks.find((item) => item.key === key);
    const fields = {
      artifactId: `artifact-${++counter}`,
      artifactSha256: String(counter).repeat(64).slice(0, 64),
      citationNodeIds: citationIds(subgraph, classes),
      evidenceClasses: classes
    };
    if (key === "T3_RESONANCE") fields.semanticClaims = { truth: false, identity: false, implication: false, contradiction: false, authority: false };
    run = submitTaskResult(run, key, buildTaskResult(task, fields, { completedAtUtc: `2026-08-29T01:0${counter + 2}:00.000Z` }), { completedAtUtc: `2026-08-29T01:0${counter + 2}:01.000Z` });
  }
  const remainderTask = run.tasks.find((item) => item.key === "GRAPH_REMAINDER");
  run = submitTaskResult(run, "GRAPH_REMAINDER", buildTaskResult(remainderTask, { artifactId: "artifact-remainder", artifactSha256: "6".repeat(64), citationNodeIds: citationIds(subgraph, ["REMAINDER", "COUNTERPOINT"]), evidenceClasses: ["REMAINDER", "COUNTERPOINT"] }), { completedAtUtc: "2026-08-29T01:10:00.000Z" });
  const allClasses = ["REGISTRY_LEXICAL", "EXCHANGE_OCCURRENCE", "ASTSP_STRUCTURAL", "SSE_RESONANCE_HYPOTHESIS", "SPARK_PROPOSAL", "REMAINDER"];
  const weaveTask = run.tasks.find((item) => item.key === "WEAVE");
  run = submitTaskResult(run, "WEAVE", buildTaskResult(weaveTask, { artifactId: "artifact-weave", artifactSha256: "7".repeat(64), citationNodeIds: citationIds(subgraph, allClasses), evidenceClasses: allClasses }), { completedAtUtc: "2026-08-29T01:11:00.000Z" });
  const critiqueTask = run.tasks.find((item) => item.key === "CRITIQUE");
  run = submitTaskResult(run, "CRITIQUE", buildTaskResult(critiqueTask, { artifactId: "artifact-critique", artifactSha256: "8".repeat(64), citationNodeIds: citationIds(subgraph, ["COUNTERPOINT", "REMAINDER"]), evidenceClasses: ["COUNTERPOINT", "REMAINDER"] }), { completedAtUtc: "2026-08-29T01:12:00.000Z" });
  const contentSha256 = sha256(content);
  const reviseTask = run.tasks.find((item) => item.key === "REVISE");
  run = submitTaskResult(run, "REVISE", buildTaskResult(reviseTask, { artifactId: "artifact-revision", artifactSha256: contentSha256, citationNodeIds: citationIds(subgraph, allClasses), evidenceClasses: allClasses, contentSha256, revisionPass: 1 }), { completedAtUtc: "2026-08-29T01:13:00.000Z" });
  const auditTask = run.tasks.find((item) => item.key === "AUDIT");
  run = submitTaskResult(run, "AUDIT", buildTaskResult(auditTask, { artifactId: "artifact-audit", artifactSha256: "a".repeat(64), citationNodeIds: citationIds(subgraph, allClasses), evidenceClasses: allClasses, auditState: "PASS", auditedContentSha256: contentSha256 }), { completedAtUtc: "2026-08-29T01:14:00.000Z" });
  const registerTask = run.tasks.find((item) => item.key === "REGISTER");
  run = submitTaskResult(run, "REGISTER", buildTaskResult(registerTask, { artifactId: "artifact-registration", artifactSha256: "b".repeat(64), citationNodeIds: citationIds(subgraph, allClasses), evidenceClasses: allClasses, registrationState: "REGISTERED_CANDIDATE", registeredContentSha256: contentSha256 }), { completedAtUtc: "2026-08-29T01:15:00.000Z" });
  return { run, content, contentSha256, citationNodeIds: citationIds(subgraph, ["REGISTRY_LEXICAL", "EXCHANGE_OCCURRENCE", "ASTSP_STRUCTURAL", "SSE_RESONANCE_HYPOTHESIS", "SPARK_PROPOSAL"]) };
}
