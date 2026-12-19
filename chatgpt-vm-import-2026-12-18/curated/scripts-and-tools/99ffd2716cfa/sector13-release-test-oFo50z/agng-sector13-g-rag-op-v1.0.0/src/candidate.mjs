import { mkdir } from "node:fs/promises";
import { resolve } from "node:path";
import { canonicalJson, immutableWrite, nowIsoUtc, sha256, stableId } from "./canonical.mjs";
import { validateOrchestrationRun } from "./orchestrator.mjs";
import { assertNoSymlinkComponents, assertWithin, pathsOverlap } from "./security.mjs";

const REQUIRED_CLASSES = ["REGISTRY_LEXICAL", "EXCHANGE_OCCURRENCE", "ASTSP_STRUCTURAL", "SSE_RESONANCE_HYPOTHESIS", "SPARK_PROPOSAL"];

export async function finalizeSynthesisCandidate(options) {
  const run = validateOrchestrationRun(options.run);
  if (run.state !== "COMPLETE") throw new Error("CANDIDATE_REQUIRES_COMPLETE_ORCHESTRATION_RUN");
  if (options.actor !== "MINI/G0") throw new Error("CANDIDATE_FINALIZATION_REQUIRES_MINI_G0");
  if (pathsOverlap(options.corpusRoot, options.outputRoot)) throw new Error("CANDIDATE_OUTPUT_MUST_BE_DISJOINT_FROM_SOURCE_CORPUS");
  if (options.registryRoot && pathsOverlap(options.registryRoot, options.outputRoot)) throw new Error("CANDIDATE_OUTPUT_MUST_BE_DISJOINT_FROM_REGISTRY");
  const content = String(options.content ?? "").normalize("NFC").trim();
  if (!content || Buffer.byteLength(content) > (options.maxBytes ?? 512 * 1024)) throw new Error("CANDIDATE_CONTENT_INVALID");
  const contentSha256 = sha256(content);
  const revision = run.tasks.find((task) => task.key === "REVISE")?.result;
  const audit = run.tasks.find((task) => task.key === "AUDIT")?.result;
  const registration = run.tasks.find((task) => task.key === "REGISTER")?.result;
  if (revision?.contentSha256 !== contentSha256 || audit?.auditedContentSha256 !== contentSha256 || registration?.registeredContentSha256 !== contentSha256) throw new Error("CANDIDATE_CONTENT_NOT_BOUND_THROUGH_REVISION_AUDIT_REGISTRATION");
  const ids = [...new Set(options.citationNodeIds ?? [])];
  const inventory = new Map(run.evidenceInventory.map((item) => [item.nodeId, item]));
  for (const id of ids) if (!inventory.has(id)) throw new Error(`CANDIDATE_CITATION_OUTSIDE_SUBGRAPH:${id}`);
  const classes = new Set(ids.map((id) => inventory.get(id).evidenceClass));
  for (const evidenceClass of REQUIRED_CLASSES) if (!classes.has(evidenceClass)) throw new Error(`CANDIDATE_REQUIRED_EVIDENCE_MISSING:${evidenceClass}`);
  const remainderResult = run.tasks.find((task) => task.key === "GRAPH_REMAINDER")?.result;
  if (!remainderResult?.evidenceClasses?.some((item) => item === "REMAINDER" || item === "COUNTERPOINT")) throw new Error("CANDIDATE_REMAINDER_RESULT_MISSING");
  await mkdir(options.outputRoot, { recursive: true, mode: 0o700 });
  const outputPath = assertWithin(options.outputRoot, resolve(options.outputRoot, options.relativePath), "candidate output path");
  assertNoSymlinkComponents(options.outputRoot, outputPath);
  const createdAtUtc = options.createdAtUtc ?? registration.completedAtUtc ?? run.updatedAtUtc ?? nowIsoUtc();
  const candidate = {
    schemaVersion: "1.0",
    documentClass: "SECTOR13_GRAPH_RAG_SYNTHESIS_CANDIDATE",
    protocol: run.protocol,
    candidateId: stableId("gragcand", run.runId, contentSha256),
    createdAtUtc,
    status: "PROPOSED_NOT_CANONICAL_NOT_APPROVED",
    runId: run.runId,
    runSha256: run.runSha256,
    subgraphId: run.subgraphId,
    subgraphSha256: run.subgraphSha256,
    sourceSnapshotSha256: run.sourceSnapshotSha256,
    contentSha256,
    citationNodeIds: ids.sort(),
    citations: ids.sort().map((id) => ({ nodeId: id, evidenceClass: inventory.get(id).evidenceClass, citation: inventory.get(id).citation })),
    taskResultDigests: Object.fromEntries(run.tasks.map((task) => [task.key, task.result.resultSha256])),
    boundaries: {
      sourceCorpusMutated: false,
      sourceRegistryMutated: false,
      graphIsCanonicalAuthority: false,
      semanticLinksAreHypotheses: true,
      sparkInputsRemainNoncanonical: true,
      automaticPromotionAllowed: false,
      publicChainPayloadContainsPrivateContent: false,
      promotionRequiresSeparateOwnerCustody: true
    }
  };
  candidate.candidateSha256 = sha256(canonicalJson(candidate));
  await immutableWrite(outputPath, `${content}\n`, 0o600);
  await immutableWrite(`${outputPath}.receipt.json`, canonicalJson(candidate), 0o600);
  return { ...candidate, outputPath, receiptPath: `${outputPath}.receipt.json` };
}
