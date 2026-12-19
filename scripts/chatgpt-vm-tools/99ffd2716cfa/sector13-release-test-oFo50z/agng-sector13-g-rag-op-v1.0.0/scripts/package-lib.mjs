import { createHash } from "node:crypto";
import { lstat, readFile, readdir } from "node:fs/promises";
import { relative, resolve, sep } from "node:path";
import { canonicalJson } from "../src/canonical.mjs";
import { parseStrictJson } from "../src/security.mjs";

const MANIFEST = "MANIFEST.sha256";
const LINE_RE = /^([0-9a-f]{64})  ([A-Za-z0-9._/-]+)$/u;

export function digest(bytes) { return createHash("sha256").update(bytes).digest("hex"); }

export async function collectPackageFiles(root) {
  const files = [];
  async function walk(directory) {
    for (const entry of await readdir(directory, { withFileTypes: true })) {
      const absolute = resolve(directory, entry.name);
      const rel = relative(root, absolute).split(sep).join("/");
      if (entry.isSymbolicLink()) throw new Error(`PACKAGE_SYMLINK_FORBIDDEN:${rel}`);
      if (entry.isDirectory()) await walk(absolute);
      else if (entry.isFile()) {
        const file = await lstat(absolute);
        if (file.nlink !== 1) throw new Error(`PACKAGE_HARDLINK_FORBIDDEN:${rel}`);
        if (rel !== MANIFEST) files.push(rel);
      } else throw new Error(`PACKAGE_NONREGULAR_ENTRY_FORBIDDEN:${rel}`);
    }
  }
  await walk(root);
  return files.sort((left, right) => left.localeCompare(right));
}

export async function buildManifest(root) {
  const lines = [];
  for (const path of await collectPackageFiles(root)) lines.push(`${digest(await readFile(resolve(root, path)))}  ${path}`);
  return `${lines.join("\n")}\n`;
}

export async function verifyPackage(root) {
  const manifestBytes = await readFile(resolve(root, MANIFEST));
  const listed = new Map();
  for (const line of manifestBytes.toString("utf8").split("\n").filter(Boolean)) {
    const match = LINE_RE.exec(line);
    if (!match || match[2].startsWith("/") || match[2].includes("..") || match[2].includes("//") || match[2] === MANIFEST || listed.has(match[2])) throw new Error(`MANIFEST_LINE_INVALID:${line.slice(0, 120)}`);
    listed.set(match[2], match[1]);
  }
  const actual = await collectPackageFiles(root);
  if (JSON.stringify(actual) !== JSON.stringify([...listed.keys()].sort((left, right) => left.localeCompare(right)))) throw new Error("PACKAGE_FILE_SET_MISMATCH");
  let jsonCount = 0;
  for (const path of actual) {
    const bytes = await readFile(resolve(root, path));
    if (digest(bytes) !== listed.get(path)) throw new Error(`PACKAGE_DIGEST_MISMATCH:${path}`);
    if (path.endsWith(".json")) { parseStrictJson(bytes.toString("utf8"), `package JSON ${path}`); jsonCount += 1; }
    const leaf = path.split("/").at(-1);
    if (/^(?:\.env|.*\.(?:pem|key|p12|mobileprovision)|id_(?:rsa|ed25519))$/iu.test(leaf)) throw new Error(`PACKAGE_SECRET_FILE_FORBIDDEN:${path}`);
    if (/-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----/u.test(bytes.toString("utf8"))) throw new Error(`PACKAGE_PRIVATE_KEY_BYTES_FORBIDDEN:${path}`);
  }
  const packageJson = parseStrictJson(await readFile(resolve(root, "package.json"), "utf8"), "package.json");
  if (packageJson.name !== "agng-sector13-g-rag-op" || packageJson.version !== "1.0.0" || packageJson.engines?.node !== ">=24.15.0" || Object.keys(packageJson.dependencies ?? {}).length !== 0) throw new Error("PACKAGE_IDENTITY_INVALID");
  const policy = parseStrictJson(await readFile(resolve(root, "config/policy.v1.0.json"), "utf8"), "policy");
  if (policy.status !== "VERIFIED_CANDIDATE_NOT_ACTIVE" || policy.topology.parts !== 5 || policy.topology.tiers !== 4 || policy.spark.meansApacheSparkByDefault !== false || policy.graph.canonicalAuthority !== false || policy.graph.semanticSimilarityMayBecomeExplicitRelation !== false || policy.runtime.newDaemonRequired !== false || policy.authority.g0SingleDurableWriter !== true || policy.generation.autoWritesSource !== false || policy.publicChain.privateCorpusAllowed !== false) throw new Error("PACKAGE_POLICY_BOUNDARY_INVALID");
  const required = [
    "AGENTS_READ_FIRST.md","README.md","config/policy.v1.0.json","docs/ARCHITECTURE.md","docs/GAP_ANALYSIS.md","docs/GRAPH_MODEL.md","docs/MULTI_AGENT_ORCHESTRATION.md","docs/INSTALL_AND_CUTOVER.md","docs/SECURITY_AUTHORITY_AND_PRIVACY.md","docs/EVALUATION_AND_ACCEPTANCE.md","docs/RESEARCH_AND_ADAPTER_DECISIONS.md","machine/authority-matrix.json","machine/installation-plan.json","migrations/001_sector13_graph_rag.sql","prompts/OWNER_IDENTICAL_SECTOR13_INSTALL_PROMPT.md","prompts/CURRENT_SESSION_ADOPTION_TEMPLATE.md","prompts/RASE_WAVE_SYNTHESIS_USE_PROMPT.md","src/graph.mjs","src/retrieval.mjs","src/orchestrator.mjs","src/store.mjs","src/candidate.mjs","src/cli.mjs","tests/graph.test.mjs","tests/retrieval.test.mjs","tests/orchestrator.test.mjs","tests/candidate-store.test.mjs"
  ];
  for (const path of required) if (!actual.includes(path)) throw new Error(`REQUIRED_COMPONENT_MISSING:${path}`);
  const sourceFiles = actual.filter((path) => path.startsWith("src/") && path.endsWith(".mjs"));
  for (const path of sourceFiles) {
    const source = await readFile(resolve(root, path), "utf8");
    if (/child_process|execSync|spawnSync|shell\s*:\s*true|sandbox-exec|dtrace|csrutil/iu.test(source)) throw new Error(`FORBIDDEN_EXECUTOR_PRESENT:${path}`);
  }
  return {
    schemaVersion: "1.0",
    documentClass: "SECTOR13_PACKAGE_VERIFICATION",
    state: "PACKAGE_VERIFIED_CANDIDATE_NOT_ACTIVE",
    fileCount: actual.length,
    jsonCount,
    manifestSha256: digest(manifestBytes),
    packageIdentitySha256: digest(canonicalJson({ name: packageJson.name, version: packageJson.version, protocol: policy.protocol })),
    dependencyCount: 0,
    topology: { tiers: policy.topology.tiers, parts: policy.topology.parts }
  };
}
