#!/usr/bin/env node

import crypto from "node:crypto";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { spawnSync } from "node:child_process";
import { fileURLToPath } from "node:url";

const arg = (name) => { const i = process.argv.indexOf(name); return i >= 0 ? process.argv[i + 1] : undefined; };
const fail = (message) => { process.stderr.write(`PUBLIC_DEPLOYMENT_V2_FINALIZE_FAIL: ${message}\n`); process.exit(1); };
const sha256 = (bytes) => crypto.createHash("sha256").update(bytes).digest("hex");
const shaFile = (file) => sha256(fs.readFileSync(file));
const canonical = (value) => Array.isArray(value) ? value.map(canonical) : value && typeof value === "object" ? Object.fromEntries(Object.keys(value).sort().map((key) => [key, canonical(value[key])])) : value;
const stable = (value) => JSON.stringify(canonical(value));
const exact = (value, expected, label) => { for (const [key, wanted] of Object.entries(expected)) if (value?.[key] !== wanted) fail(`${label}.${key} mismatch`); };
const packageRoot = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const bech32Charset = "qpzry9x8gf2tvdw0s3jn54khce6mua7l";
function polymod(values) { const generators = [0x3b6a57b2, 0x26508e6d, 0x1ea119fa, 0x3d4233dd, 0x2a1462b3]; let chk = 1; for (const value of values) { const top = chk >>> 25; chk = ((chk & 0x1ffffff) << 5) ^ value; for (let i = 0; i < 5; i += 1) if ((top >>> i) & 1) chk ^= generators[i]; } return chk >>> 0; }
function hrpExpand(hrp) { return [...hrp].map((c) => c.charCodeAt(0) >>> 5).concat([0], [...hrp].map((c) => c.charCodeAt(0) & 31)); }
function convertBits(data, from, to, pad) { let acc = 0; let bits = 0; const out = []; const maxv = (1 << to) - 1; for (const value of data) { if (value < 0 || value >>> from !== 0) return null; acc = ((acc << from) | value) & 0x7fffffff; bits += from; while (bits >= to) { bits -= to; out.push((acc >>> bits) & maxv); } } if (pad) { if (bits) out.push((acc << (to - bits)) & maxv); } else if (bits >= from || ((acc << (to - bits)) & maxv)) return null; return out; }
function createChecksum(hrp, words) { const mod = polymod(hrpExpand(hrp).concat(words, [0, 0, 0, 0, 0, 0])) ^ 1; return [0, 1, 2, 3, 4, 5].map((p) => (mod >>> (5 * (5 - p))) & 31); }
function encodeAddress(hrp, bytes) { const words = convertBits(bytes, 8, 5, true); return `${hrp}1${words.concat(createChecksum(hrp, words)).map((v) => bech32Charset[v]).join("")}`; }
function validateAddress(address) { if (typeof address !== "string" || address !== address.toLowerCase()) fail("address not lowercase"); const split = address.lastIndexOf("1"); const hrp = address.slice(0, split); const values = [...address.slice(split + 1)].map((c) => bech32Charset.indexOf(c)); if (hrp !== "agng" || values.some((v) => v < 0) || values.length < 6 || polymod(hrpExpand(hrp).concat(values)) !== 1) fail("address checksum/HRP invalid"); const bytes = convertBits(values.slice(0, -6), 5, 8, false); if (!bytes || bytes.length !== 20 || encodeAddress(hrp, bytes) !== address) fail("address payload/round-trip invalid"); }

class Parser {
  constructor(text, label) { this.t = text; this.l = label; this.i = 0; }
  error(message) { throw new Error(`${this.l}: ${message} at ${this.i}`); }
  ws() { while (/\s/.test(this.t[this.i] || "")) this.i += 1; }
  parse() { this.ws(); const value = this.value(); this.ws(); if (this.i !== this.t.length) this.error("trailing content"); return value; }
  value() { this.ws(); const c = this.t[this.i]; if (c === "{") return this.object(); if (c === "[") return this.array(); if (c === '"') return this.string(); for (const [word, value] of [["true", true], ["false", false], ["null", null]]) if (this.t.slice(this.i, this.i + word.length) === word) { this.i += word.length; return value; } const m = this.t.slice(this.i).match(/^-?(?:0|[1-9]\d*)(?:\.\d+)?(?:[eE][+-]?\d+)?/); if (!m) this.error("invalid value"); this.i += m[0].length; return Number(m[0]); }
  string() { const start = this.i++; let escaped = false; while (this.i < this.t.length) { const c = this.t[this.i]; if (!escaped && c === '"') { this.i += 1; return JSON.parse(this.t.slice(start, this.i)); } escaped = !escaped && c === "\\"; if (c.charCodeAt(0) < 32) this.error("control character"); this.i += 1; } this.error("unterminated string"); }
  object() { const out = {}; const keys = new Set(); this.i += 1; this.ws(); if (this.t[this.i] === "}") { this.i += 1; return out; } while (true) { this.ws(); if (this.t[this.i] !== '"') this.error("key expected"); const key = this.string(); if (keys.has(key)) this.error(`duplicate key ${key}`); keys.add(key); this.ws(); if (this.t[this.i++] !== ":") this.error("colon expected"); out[key] = this.value(); this.ws(); const c = this.t[this.i++]; if (c === "}") return out; if (c !== ",") this.error("comma expected"); } }
  array() { const out = []; this.i += 1; this.ws(); if (this.t[this.i] === "]") { this.i += 1; return out; } while (true) { out.push(this.value()); this.ws(); const c = this.t[this.i++]; if (c === "]") return out; if (c !== ",") this.error("comma expected"); } }
}

const parse = (file) => new Parser(fs.readFileSync(file, "utf8"), file).parse();
function resolve(base, reference, label) { if (typeof reference !== "string" || !reference || path.isAbsolute(reference) || reference.split("/").includes("..")) fail(`${label} reference invalid`); const file = path.resolve(base, reference); const stat = fs.lstatSync(file, { throwIfNoEntry: false }); if (!stat?.isFile() || stat.isSymbolicLink()) fail(`${label} missing or not regular`); return file; }
function findAllocations(value, seen = new Set()) { if (!value || typeof value !== "object" || seen.has(value)) return null; seen.add(value); if (Array.isArray(value) && value.length === 7 && value.every((row) => row && typeof row === "object" && typeof row.allocationClass === "string" && typeof row.accountAddress === "string")) return value; for (const child of Array.isArray(value) ? value : Object.values(value)) { const found = findAllocations(child, seen); if (found) return found; } return null; }
function typed(file, documentClass, status, label) { const value = parse(file); if (value.documentClass !== documentClass || value.status !== status) fail(`${label} class/status mismatch`); return value; }
async function fetchBounded(url, label) { let parsed; try { parsed = new URL(url); } catch { fail(`${label} URL invalid`); } if (parsed.protocol !== "https:") fail(`${label} must use HTTPS`); const controller = new AbortController(); const timer = setTimeout(() => controller.abort(), 15000); try { return await fetch(parsed, { redirect: "follow", signal: controller.signal, headers: { "user-agent": "fork-a-v2-finalizer/2" } }); } catch (error) { fail(`${label} fetch failed: ${error.message}`); } finally { clearTimeout(timer); } }

if (process.argv.includes("--self-test")) { if (stable({ b: 1, a: 2 }) !== '{"a":2,"b":1}') fail("stable JSON self-test failed"); const address = encodeAddress("agng", new Array(20).fill(0)); validateAddress(address); process.stdout.write("PUBLIC_DEPLOYMENT_V2_FINALIZER_SELF_TEST_PASS\n"); process.exit(0); }

const target = arg("--target"); const evidenceIndexFile = arg("--evidence"); const output = arg("--output");
if (!target || !evidenceIndexFile || !output) fail("usage: --target <repository> --evidence <v2-index.json> --output <directory>");
const targetRoot = path.resolve(target); const evidenceFile = path.resolve(evidenceIndexFile); const evidenceDir = path.dirname(evidenceFile); const index = parse(evidenceFile);
exact(index, { schemaVersion: "2.0.0", documentClass: "FORK_A_PUBLIC_DEPLOYMENT_EVIDENCE_INDEX_SOFTWARE_ONLY_CUSTODY" }, "index");
exact(index.fixedIdentity, { profile: "AGNG_AEN_VALUE_V1", chainId: "agng-aen-value-1", baseDenom: "aagng", totalSupplyBaseUnits: "1000000000000000000000000" }, "fixedIdentity");
const greenNames = ["accepted_step3_step4_lineage_verified", "step2_successor_status_reconciled", "hermetic_host_processprobe_and_capability_green", "software_only_production_custody_green", "validator_independence_green", "production_blockchain_service_green", "supabase_migrations_rls_grants_auth_green", "local_bridge_idempotency_and_restart_green", "netlify_preview_and_production_green", "exact_one_canary_committed_and_projected", "public_https_application_and_ledger_readback_green", "rollback_backup_monitoring_and_reboot_recovery_green", "zero_secret_or_cross_profile_effect", "zero_prohibited_hardware_dependency"];
if (Object.keys(index.greenPredicates || {}).sort().join("\n") !== [...greenNames].sort().join("\n") || greenNames.some((name) => index.greenPredicates[name] !== true)) fail("green predicate set not fully true");
if (index.source?.clean !== true || !/^[0-9a-f]{40,64}$/.test(index.source?.commitOid || "") || !/^[0-9a-f]{40,64}$/.test(index.source?.treeOid || "")) fail("source identity invalid");
const requiredPaths = ["step1Binding", "step2StatusReconciliation", "step3Result", "step4Acceptance", "hostCapabilityEvidence", "softwareCustodyEvidence", "softwareCustodyManifest", "validatorIndependenceEvidence", "validatorSetManifest", "deploymentIntent", "blockchainEvidence", "supabaseEvidence", "bridgeEvidence", "netlifyEvidence", "readOnlyPilotEvidence", "cutoverEvidence", "stabilizationEvidence", "rollbackEvidence", "migrationManifest", "productionBuildManifest", "serviceConfigManifest", "rollbackPlan", "publicBundleSecretScan", "independentAudit"];
if (Object.keys(index.paths || {}).sort().join("\n") !== [...requiredPaths].sort().join("\n")) fail("evidence path set mismatch");
const files = {}; for (const name of requiredPaths) files[name] = index.paths[name].startsWith("@evidence/") ? resolve(evidenceDir, index.paths[name].slice(10), name) : resolve(targetRoot, index.paths[name], name);
const digests = Object.fromEntries(Object.entries(files).map(([name, file]) => [name, shaFile(file)]));

const step1 = parse(files.step1Binding); const step3 = parse(files.step3Result); const step4 = parse(files.step4Acceptance);
if (step3.status !== "STEP3_EXECUTABLE_FREEZE_GREEN" || step4.status !== "ACCEPT_EXACT_EXECUTABLE_VALUE_PROFILE_FREEZE_ONLY" || stable(step3.digestSet) !== stable(step4.digestSet)) fail("Step 3/4 lineage mismatch");
for (const key of ["install", "start", "sign", "broadcast", "cutover", "publicRpc", "funding"]) if (step4.nonEffectBoundary?.[key] !== false) fail(`historical Step 4 boundary mismatch ${key}`);
const reconciliation = typed(files.step2StatusReconciliation, "FORK_A_STEP2_STEP1_STATUS_RECONCILIATION", "STEP2_SUCCESSOR_STATUS_RECONCILED_GREEN", "reconciliation"); exact(reconciliation, { step1BindingSha256: digests.step1Binding, successorValue: true }, "reconciliation");
const host = typed(files.hostCapabilityEvidence, "FORK_A_HOST_AND_CAPABILITY_GATE_EVIDENCE", "STEP4_5_STATUS_HOST_AND_CAPABILITY_GREEN", "host"); exact(host, { fullAenSuitePassed: true, processProbePassed: true, processProbeSkippedOrWeakened: false, hermeticHostActive: true, managedDenyBypassed: false }, "host"); if (!(host.sustainedLoadMaximum < 4)) fail("host load gate not green");

const custodyManifest = typed(files.softwareCustodyManifest, "FORK_A_SOFTWARE_ONLY_PRODUCTION_CUSTODY_MANIFEST", "SOFTWARE_ONLY_CUSTODY_MANIFEST_SEALED", "custodyManifest");
const custody = typed(files.softwareCustodyEvidence, "FORK_A_SOFTWARE_ONLY_PRODUCTION_CUSTODY_EVIDENCE", "OWNER_ACCEPTED_SOFTWARE_ONLY_PRODUCTION_CUSTODY_GREEN", "custody");
exact(custody, { manifestSha256: digests.softwareCustodyManifest, custodyMode: custodyManifest.custodyMode, softwareOnly: true, keyBackedRoleCount: 5, addressMatchCount: 5, validChallengeSignatureCount: 5, dedicatedHardwareSignerCount: 0, hardwareCeremonyRequired: false, policyQuorumTested: true, recoveryTested: true, unattendedRestartTested: true, singleWriterTested: true, denialAndReplayTestsPassed: true, addressesMatchAcceptedGenesis: true, modulePrivateKeyCount: 0, secretExportCount: 0, hardwareEquivalenceClaim: false, hostCompromiseRiskAcknowledged: true, lineageCurrent: true, independentAuditMismatchCount: 0, prohibitedHardwareDependencyCount: 0 }, "custody");
if (custody.implementationExecutionId === custody.auditExecutionId) fail("custody audit not independent");
if (custody.custodyMode === "SOFTWARE_ENCRYPTED_SINGLE_CHAIN_KEY_WITH_POLICY_APPROVAL_QUORUM" && (custody.onChainMultisig !== false || custody.chainSignatureThreshold !== 1)) fail("default custody truth mismatch");
const custodyRecheckOutput = fs.mkdtempSync(path.join(os.tmpdir(), "fork-a-custody-recheck-")); const custodyRecheck = spawnSync(process.execPath, [path.join(packageRoot, "bin", "finalize-software-custody.mjs"), "--manifest", files.softwareCustodyManifest, "--evidence", files.softwareCustodyEvidence, "--output", custodyRecheckOutput], { encoding: "utf8" }); fs.rmSync(custodyRecheckOutput, { recursive: true, force: true }); if (custodyRecheck.status !== 0) fail(`cryptographic custody recheck failed: ${custodyRecheck.stderr.trim()}`);

const validators = typed(files.validatorIndependenceEvidence, "FORK_A_VALIDATOR_INDEPENDENCE_EVIDENCE", "VALIDATOR_INDEPENDENCE_GREEN", "validators");
exact(validators, { manifestSha256: digests.validatorSetManifest, independentFailureDomains: true, duplicateConsensusIdentityCount: 0, duplicateSignStateWriterCount: 0, independentAttestation: true, matchesAcceptedGenesis: true }, "validators");
if (!Number.isInteger(validators.validatorCount) || validators.validatorCount < 4 || !Number.isInteger(validators.bftFaultTolerance) || validators.bftFaultTolerance < 1 || !Number.isInteger(validators.independentAdministratorCount) || validators.independentAdministratorCount < 2) fail("validator independence not green");
const intent = typed(files.deploymentIntent, "FORK_A_STEP5_IMMUTABLE_DEPLOYMENT_INTENT_SOFTWARE_ONLY_SUCCESSOR", "STEP5_DEPLOYMENT_INTENT_SOFTWARE_ONLY_GREEN", "intent"); exact(intent, { topology: "INDEPENDENT_VALIDATOR_PRODUCTION_WITH_OWNER_ACCEPTED_SOFTWARE_ONLY_CUSTODY_AND_OUTBOUND_BRIDGE", softwareCustodyManifestSha256: digests.softwareCustodyManifest, validatorSetManifestSha256: digests.validatorSetManifest }, "intent"); if (Date.parse(intent.expiresAtUtc) <= Date.now()) fail("deployment intent expired");
if (!/^[0-9a-f]{64}$/.test(intent.supersedesV1IntentSha256 || "") || intent.ownerAuthorizationSha256 !== shaFile(path.join(packageRoot, "OWNER_EXECUTIVE_OVERRIDE_SOFTWARE_ONLY_CUSTODY.v2.md"))) fail("deployment intent authority/supersession binding mismatch");
exact(intent.canary, { sourceAllocationClass: "DEVNET_LIQUIDITY_FIXTURE", destinationAllocationClass: "DEVELOPER_CONTRIBUTOR_ALLOCATION", denom: "aagng", amountBaseUnits: "1", maximumFeeBaseUnits: "1000000000000", idempotencyKey: index.canary.idempotencyKey }, "intent.canary");

const blockchain = typed(files.blockchainEvidence, "FORK_A_PRODUCTION_BLOCKCHAIN_EVIDENCE", "STEP6_PRODUCTION_BLOCKCHAIN_GREEN", "blockchain"); exact(blockchain, { chainId: "agng-aen-value-1", profile: "AGNG_AEN_VALUE_V1", serviceActive: true, serviceEnabled: true, exactBinaryAndGenesis: true, totalSupplyBaseUnits: "1000000000000000000000000", sevenAllocationsVerified: true, restartRecovery: true, validatorRpcPublic: false, unsafeRpcPublic: false, d1aDisjoint: true, singleSignerStateWriter: true }, "blockchain"); if (!(blockchain.heightAfter > blockchain.heightBefore)) fail("blockchain height continuity failed");
const supabase = typed(files.supabaseEvidence, "FORK_A_SUPABASE_PRODUCTION_EVIDENCE", "STEP7_SUPABASE_PRODUCTION_GREEN", "supabase"); exact(supabase, { projectRef: index.targets.supabaseProjectRef, projectUrl: index.targets.supabaseUrl, migrationsApplied: true, exposedTableWithoutRlsCount: 0, missingExplicitGrantCount: 0, twoPrincipalIsolationPassed: true, authPassed: true, advisorCriticalOrErrorCount: 0, secretCount: 0 }, "supabase");
const bridge = typed(files.bridgeEvidence, "FORK_A_LEDGER_BRIDGE_EVIDENCE", "STEP8_LEDGER_BRIDGE_GREEN", "bridge"); exact(bridge, { serviceActive: true, serviceEnabled: true, localAiApplicationServiceActive: true, localAiApplicationRequestResultPassed: true, localAiApplicationRestartPassed: true, outboundOnly: true, publicInboundRpc: false, leastPrivilegeIdentity: true, idempotencyPassed: true, duplicateDeliveryPassed: true, unknownOutcomeQuarantinePassed: true, restartRecoveryPassed: true, projectionRepairPassed: true, secretCount: 0 }, "bridge");
const netlify = typed(files.netlifyEvidence, "FORK_A_NETLIFY_PRODUCTION_EVIDENCE", "STEP9_NETLIFY_PRODUCTION_GREEN", "netlify"); exact(netlify, { siteId: index.targets.netlifySiteId, deployId: index.targets.netlifyDeployId, productionUrl: index.targets.netlifyProductionUrl, previewPassed: true, productionPublished: true, httpsPassed: true, secretScanningEnabled: true, publicBundleSecretCount: 0 }, "netlify");
const pilot = typed(files.readOnlyPilotEvidence, "FORK_A_PUBLIC_READ_ONLY_PILOT_EVIDENCE", "FORK_A_PUBLIC_READ_ONLY_PILOT_GREEN_AWAITING_PRODUCTION_CUSTODY", "pilot"); exact(pilot, { productionUrl: index.targets.netlifyProductionUrl, httpsPassed: true, authPassed: true, boundedChainStatusPassed: true, valueIntentInsertAllowed: false, signingPathReachable: false, broadcastPathReachable: false, fundingEffectCount: 0, mutationDenialTestPassed: true }, "pilot");
const cutover = typed(files.cutoverEvidence, "FORK_A_PUBLIC_CUTOVER_EVIDENCE", "STEP10_PUBLIC_CUTOVER_GREEN", "cutover"); exact(cutover, { productionUrl: index.targets.netlifyProductionUrl, publicHttpStatus: 200, canaryCommittedCount: 1, canaryDuplicateCommittedCount: 0, chainReadbackMatched: true, projectionMatched: true, uiReceiptMatched: true, supplyUnchanged: true }, "cutover");
const stabilization = typed(files.stabilizationEvidence, "FORK_A_DEPLOYMENT_STABILIZATION_EVIDENCE", "STEP11_STABILIZATION_GREEN", "stabilization"); exact(stabilization, { failedProbeCount: 0, hostRestartRecovery: true, bridgeRestartRecovery: true, projectionRepair: true, backupReadable: true, rollbackTested: true }, "stabilization"); if (!(stabilization.probeCount >= 3)) fail("stabilization probe count too low");
const rollback = typed(files.rollbackEvidence, "FORK_A_DEPLOYMENT_ROLLBACK_EVIDENCE", "ROLLBACK_READY_GREEN", "rollback"); exact(rollback, { maintenanceModeTested: true, bridgeFreezeTested: true, previousDeployRestoreTested: true, databaseRecoveryModeTested: true, chainResetForbidden: true }, "rollback");
const secretScan = typed(files.publicBundleSecretScan, "FORK_A_PUBLIC_BUNDLE_SECRET_SCAN", "ZERO_SECRET_GREEN", "secretScan"); exact(secretScan, { sourceCount: 0, buildCount: 0, publicBundleCount: 0, logCount: 0, evidenceCount: 0 }, "secretScan");
const audit = typed(files.independentAudit, "FORK_A_PUBLIC_DEPLOYMENT_INDEPENDENT_AUDIT", "INDEPENDENT_DEPLOYMENT_AUDIT_GREEN", "audit"); exact(audit, { mismatchCount: 0, publicProbeRechecked: true, providerIdsRechecked: true, canaryRechecked: true, secretScanRechecked: true, rollbackRechecked: true }, "audit"); if (audit.auditorExecutionId === audit.implementationExecutionId) fail("final audit not independent");

exact(index.canary, { sourceAllocationClass: "DEVNET_LIQUIDITY_FIXTURE", destinationAllocationClass: "DEVELOPER_CONTRIBUTOR_ALLOCATION", denom: "aagng", amountBaseUnits: "1", committedCount: 1, duplicateCommittedCount: 0, totalSupplyAfter: "1000000000000000000000000", projectionMatches: true }, "canary");
const allocations = findAllocations(step1); if (!allocations) fail("Step-1 allocation list not found"); const map = new Map(allocations.map((row) => [row.allocationClass, row])); if (map.size !== 7) fail("Step-1 allocation set invalid");
if (map.get("DEVNET_LIQUIDITY_FIXTURE")?.accountAddress !== index.canary.sourceAddress || map.get("DEVELOPER_CONTRIBUTOR_ALLOCATION")?.accountAddress !== index.canary.destinationAddress) fail("canary addresses differ from Step 1");
for (const row of allocations) validateAddress(row.accountAddress);
const fee = BigInt(index.canary.feeBaseUnits); if (fee < 0n || fee > 1000000000000n) fail("fee exceeds authority"); if (BigInt(index.canary.sourcePostBalance) !== BigInt(index.canary.sourcePreBalance) - 1n - fee || BigInt(index.canary.destinationPostBalance) !== BigInt(index.canary.destinationPreBalance) + 1n) fail("canary arithmetic mismatch");
if (index.secretCounts && Object.values(index.secretCounts).some((value) => value !== 0)) fail("secret counts not zero");
exact(index.liveProbes, { publicHttpStatus: 200, https: true, chainId: "agng-aen-value-1", validatorRpcPubliclyReachable: false, unsafeRpcPubliclyReachable: false }, "liveProbes"); if (!(index.liveProbes.heightAfter > index.liveProbes.heightBefore)) fail("live height continuity failed");

const publicResponse = await fetchBounded(index.targets.netlifyProductionUrl, "public application"); if (publicResponse.status !== 200) fail("public application status not 200");
const chainResponse = await fetchBounded(index.liveProbes.chainStatusUrl, "chain status gateway"); if (chainResponse.status !== 200) fail("chain status gateway status not 200"); let chainJson; try { chainJson = await chainResponse.json(); } catch { fail("chain status did not return JSON"); }
const serializedChain = JSON.stringify(chainJson); if (!serializedChain.includes("agng-aen-value-1") || !serializedChain.toLowerCase().includes(String(index.liveProbes.appHash).toLowerCase())) fail("live chain identity/readback mismatch");

const forbiddenPatterns = [/-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----/, /\bxprv[0-9A-Za-z]+/, /"(?:mnemonic|seedPhrase|seed_phrase|privateKey|private_key|priv_key|password)"\s*:\s*"[^"]+"/]; for (const file of Object.values(files)) { if (fs.statSync(file).size > 32 * 1024 * 1024) continue; const text = fs.readFileSync(file, "utf8"); for (const pattern of forbiddenPatterns) if (pattern.test(text)) fail(`secret-like material in ${file}`); }

const result = {
  schemaVersion: "2.0.0",
  documentClass: "FORK_A_PUBLIC_DEPLOYMENT_RESULT_SOFTWARE_ONLY_CUSTODY",
  status: "FORK_A_PUBLIC_DEPLOYMENT_GREEN_SOFTWARE_ONLY_CUSTODY",
  owner: "Edgar de la Cruz",
  deploymentId: intent.deploymentId,
  fixedIdentity: index.fixedIdentity,
  lineage: { step1BindingSha256: digests.step1Binding, step3ResultSha256: digests.step3Result, step4AcceptanceSha256: digests.step4Acceptance, deploymentIntentSha256: digests.deploymentIntent, softwareCustodyManifestSha256: digests.softwareCustodyManifest, softwareCustodyEvidenceSha256: digests.softwareCustodyEvidence },
  targets: index.targets,
  digests,
  canary: index.canary,
  liveReadback: index.liveProbes,
  stabilization: index.stabilization,
  security: { softwareOnlyCustodyGreen: true, softwareOnly: true, dedicatedHardwareSignerCount: 0, hardwareCeremonyRequired: false, validatorIndependenceGreen: true, bftFaultTolerance: validators.bftFaultTolerance, secretCount: 0 },
  recovery: { rollbackPlanSha256: digests.rollbackPlan, recoveryTested: true, unattendedRestartTested: true, chainResetForbidden: true }
};
const outDir = path.resolve(output); fs.mkdirSync(outDir, { recursive: true, mode: 0o700 }); const out = path.join(outDir, "FORK_A_PUBLIC_DEPLOYMENT_RESULT_SOFTWARE_ONLY_CUSTODY.v2.json"); const bytes = `${JSON.stringify(result, null, 2)}\n`; fs.writeFileSync(out, bytes, { mode: 0o600, flag: "wx" }); const digest = sha256(bytes); fs.writeFileSync(`${out}.sha256`, `${digest}  ${path.basename(out)}\n`, { mode: 0o600, flag: "wx" });
process.stdout.write(`${JSON.stringify({ status: result.status, output: out, sha256: digest, publicUrl: index.targets.netlifyProductionUrl, chainId: "agng-aen-value-1", softwareOnly: true, dedicatedHardwareSignerCount: 0 }, null, 2)}\n`);
