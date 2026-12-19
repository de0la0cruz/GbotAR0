#!/usr/bin/env node

import crypto from "node:crypto";
import fs from "node:fs";
import path from "node:path";

const fail = (message) => { process.stderr.write(`SOFTWARE_CUSTODY_FINALIZE_FAIL: ${message}\n`); process.exit(1); };
const arg = (name) => { const i = process.argv.indexOf(name); return i >= 0 ? process.argv[i + 1] : undefined; };
const sha256 = (bytes) => crypto.createHash("sha256").update(bytes).digest("hex");
const shaFile = (file) => sha256(fs.readFileSync(file));
const shaPattern = /^[0-9a-f]{64}$/;
const addressPattern = /^agng1[023456789acdefghjklmnpqrstuvwxyz]{38}$/;
const bech32Charset = "qpzry9x8gf2tvdw0s3jn54khce6mua7l";

function polymod(values) { const generators = [0x3b6a57b2, 0x26508e6d, 0x1ea119fa, 0x3d4233dd, 0x2a1462b3]; let chk = 1; for (const value of values) { const top = chk >>> 25; chk = ((chk & 0x1ffffff) << 5) ^ value; for (let i = 0; i < 5; i += 1) if ((top >>> i) & 1) chk ^= generators[i]; } return chk >>> 0; }
function hrpExpand(hrp) { return [...hrp].map((c) => c.charCodeAt(0) >>> 5).concat([0], [...hrp].map((c) => c.charCodeAt(0) & 31)); }
function convertBits(data, from, to, pad) { let acc = 0; let bits = 0; const out = []; const maxv = (1 << to) - 1; for (const value of data) { if (value < 0 || value >>> from !== 0) return null; acc = ((acc << from) | value) & 0x7fffffff; bits += from; while (bits >= to) { bits -= to; out.push((acc >>> bits) & maxv); } } if (pad) { if (bits) out.push((acc << (to - bits)) & maxv); } else if (bits >= from || ((acc << (to - bits)) & maxv)) return null; return out; }
function createChecksum(hrp, words) { const mod = polymod(hrpExpand(hrp).concat(words, [0, 0, 0, 0, 0, 0])) ^ 1; return [0, 1, 2, 3, 4, 5].map((p) => (mod >>> (5 * (5 - p))) & 31); }
function encodeAddress(hrp, bytes) { const words = convertBits(bytes, 8, 5, true); return `${hrp}1${words.concat(createChecksum(hrp, words)).map((v) => bech32Charset[v]).join("")}`; }
function validateAddress(address) { if (!addressPattern.test(address) || address !== address.toLowerCase()) fail(`noncanonical address ${address}`); const split = address.lastIndexOf("1"); const hrp = address.slice(0, split); const values = [...address.slice(split + 1)].map((c) => bech32Charset.indexOf(c)); if (hrp !== "agng" || values.some((v) => v < 0) || values.length < 6 || polymod(hrpExpand(hrp).concat(values)) !== 1) fail(`Bech32 checksum/HRP invalid ${address}`); const bytes = convertBits(values.slice(0, -6), 5, 8, false); if (!bytes || bytes.length !== 20 || encodeAddress(hrp, bytes) !== address) fail(`Bech32 payload/canonical round-trip invalid ${address}`); return bytes; }
const canonical = (value) => Array.isArray(value) ? value.map(canonical) : value && typeof value === "object" ? Object.fromEntries(Object.keys(value).sort().map((key) => [key, canonical(value[key])])) : value;
const stable = (value) => JSON.stringify(canonical(value));
const challengeBytes = (challenge) => Buffer.from(`AGNG_FORK_A_SOFTWARE_CUSTODY_CHALLENGE_V2\n${stable(challenge)}\n`);
function verifySignature(role, bytes) { const publicKey = Buffer.from(role.publicKeyHex, "hex"); const spki = Buffer.concat([Buffer.from("3036301006072a8648ce3d020106052b8104000a032200", "hex"), publicKey]); let key; try { key = crypto.createPublicKey({ key: spki, format: "der", type: "spki" }); } catch { fail(`invalid secp256k1 public key ${role.allocationClass}`); } const signature = Buffer.from(role.signatureHex, "hex"); const options = role.signatureEncoding === "IEEE_P1363_64" ? { key, dsaEncoding: "ieee-p1363" } : key; if (!crypto.verify("sha256", bytes, options, signature)) fail(`challenge signature invalid ${role.allocationClass}`); }

class Parser {
  constructor(text, label) { this.t = text; this.l = label; this.i = 0; }
  error(message) { throw new Error(`${this.l}: ${message} at ${this.i}`); }
  ws() { while (/\s/.test(this.t[this.i] || "")) this.i += 1; }
  parse() { this.ws(); const value = this.value(); this.ws(); if (this.i !== this.t.length) this.error("trailing content"); return value; }
  value() { this.ws(); const c = this.t[this.i]; if (c === "{") return this.object(); if (c === "[") return this.array(); if (c === '"') return this.string(); for (const [word, value] of [["true", true], ["false", false], ["null", null]]) { if (this.t.slice(this.i, this.i + word.length) === word) { this.i += word.length; return value; } } const m = this.t.slice(this.i).match(/^-?(?:0|[1-9]\d*)(?:\.\d+)?(?:[eE][+-]?\d+)?/); if (!m) this.error("invalid value"); this.i += m[0].length; return Number(m[0]); }
  string() { const start = this.i++; let escaped = false; while (this.i < this.t.length) { const c = this.t[this.i]; if (!escaped && c === '"') { this.i += 1; return JSON.parse(this.t.slice(start, this.i)); } escaped = !escaped && c === "\\"; if (c.charCodeAt(0) < 32) this.error("control character"); this.i += 1; } this.error("unterminated string"); }
  object() { const out = {}; const keys = new Set(); this.i += 1; this.ws(); if (this.t[this.i] === "}") { this.i += 1; return out; } while (true) { this.ws(); if (this.t[this.i] !== '"') this.error("key expected"); const key = this.string(); if (keys.has(key)) this.error(`duplicate key ${key}`); keys.add(key); this.ws(); if (this.t[this.i++] !== ":") this.error("colon expected"); out[key] = this.value(); this.ws(); const c = this.t[this.i++]; if (c === "}") return out; if (c !== ",") this.error("comma expected"); } }
  array() { const out = []; this.i += 1; this.ws(); if (this.t[this.i] === "]") { this.i += 1; return out; } while (true) { out.push(this.value()); this.ws(); const c = this.t[this.i++]; if (c === "]") return out; if (c !== ",") this.error("comma expected"); } }
}

const parse = (file) => new Parser(fs.readFileSync(file, "utf8"), file).parse();
const exact = (value, expected, label) => { for (const [key, wanted] of Object.entries(expected)) if (value?.[key] !== wanted) fail(`${label}.${key} expected ${JSON.stringify(wanted)} got ${JSON.stringify(value?.[key])}`); };
const regular = (file, label) => { const stat = fs.lstatSync(file, { throwIfNoEntry: false }); if (!stat?.isFile() || stat.isSymbolicLink()) fail(`${label} missing or not regular`); return path.resolve(file); };
const forbiddenSecretPatterns = [
  /-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----/,
  /\bxprv[0-9A-Za-z]+/,
  /"(?:mnemonic|seedPhrase|seed_phrase|privateKey|private_key|priv_key|password|keyPassword|recoveryPhrase)"\s*:\s*"[^"]+"/,
  /\b(?:NETLIFY_AUTH_TOKEN|SUPABASE_SERVICE_ROLE_KEY|DATABASE_PASSWORD)\s*=/
];

function validate(manifestFile, evidenceFile) {
  regular(manifestFile, "manifest"); regular(evidenceFile, "evidence");
  const manifest = parse(manifestFile); const evidence = parse(evidenceFile);
  exact(manifest, { schemaVersion: "2.0.0", documentClass: "FORK_A_SOFTWARE_ONLY_PRODUCTION_CUSTODY_MANIFEST", status: "SOFTWARE_ONLY_CUSTODY_MANIFEST_SEALED", profile: "AGNG_AEN_VALUE_V1", chainId: "agng-aen-value-1" }, "manifest");
  for (const name of ["step1BindingSha256", "step3ResultSha256", "step4AcceptanceSha256", "custodyIntentSha256", "challengeSetSha256"]) if (!shaPattern.test(manifest[name] || "")) fail(`manifest.${name} invalid`);
  exact(manifest.backend, { implementation: "AGNG_CHAIN_NATIVE_COSMOS_SDK_COMPATIBLE_KEYRING", persistent: true, encryptedAtRest: true, headlessCompatible: true, testOrMemoryBackend: false, plaintextSecretStorage: false }, "manifest.backend");
  if (!["file", "pass", "OTHER_VERIFIED_SOFTWARE_ONLY"].includes(manifest.backend?.backendName)) fail("backend not admitted");
  if (!["PRIVATE_FILE_DESCRIPTOR", "PRIVATE_FIFO", "PROCESS_CREDENTIAL_FILE", "SOFTWARE_CREDENTIAL_AGENT"].includes(manifest.backend?.unlockDeliveryMode)) fail("unlock delivery mode not admitted");
  if (!shaPattern.test(manifest.backend?.signerHomeSha256 || "") || !shaPattern.test(manifest.backend?.serviceIdentitySha256 || "")) fail("backend digest invalid");
  const requiredRoles = ["FOUNDER_ORIGINATOR_ALLOCATION", "GENESIS_VALIDATOR_BOOTSTRAP_STAKE", "FUTURE_VALIDATOR_AND_SECURITY_ALLOCATION", "DEVELOPER_CONTRIBUTOR_ALLOCATION", "DEVNET_LIQUIDITY_FIXTURE"];
  if (!Array.isArray(manifest.roles) || manifest.roles.length !== 5) fail("manifest must contain five roles");
  const roleNames = manifest.roles.map((role) => role.allocationClass).sort(); if (roleNames.join("\n") !== [...requiredRoles].sort().join("\n")) fail("role set mismatch");
  const addresses = new Set();
  const challengeLines = [];
  for (const role of manifest.roles) {
    validateAddress(role.accountAddress || "");
    if (addresses.has(role.accountAddress)) fail(`duplicate address ${role.accountAddress}`); addresses.add(role.accountAddress);
    exact(role, { algorithm: "eth_secp256k1", addressMatchesStep1: true, addressMatchesGenesis: true, publicKeyAddressBindingVerifiedByAgngCodec: true, challengeSignatureVerified: true }, `role.${role.allocationClass}`);
    if (!/^(02|03)[0-9a-f]{64}$/.test(role.publicKeyHex || "")) fail(`bad public key ${role.allocationClass}`);
    for (const name of ["keyAliasSha256", "challengeSha256", "signatureSha256"]) if (!shaPattern.test(role[name] || "")) fail(`bad ${name} ${role.allocationClass}`);
    exact(role.challenge, { domain: "AGNG_FORK_A_SOFTWARE_CUSTODY_CHALLENGE_V2", allocationClass: role.allocationClass, accountAddress: role.accountAddress, chainId: "agng-aen-value-1", step1BindingSha256: manifest.step1BindingSha256, custodyIntentSha256: manifest.custodyIntentSha256 }, `role.${role.allocationClass}.challenge`);
    if (!/^[0-9a-f]{64}$/.test(role.challenge?.nonceHex || "") || !Number.isFinite(Date.parse(role.challenge?.issuedAtUtc)) || !Number.isFinite(Date.parse(role.challenge?.expiresAtUtc)) || Date.parse(role.challenge.expiresAtUtc) <= Date.parse(role.challenge.issuedAtUtc)) fail(`challenge time/nonce invalid ${role.allocationClass}`);
    const bytes = challengeBytes(role.challenge); if (role.challengeSha256 !== sha256(bytes)) fail(`challenge digest mismatch ${role.allocationClass}`);
    if (!["IEEE_P1363_64", "DER"].includes(role.signatureEncoding) || !/^[0-9a-f]+$/.test(role.signatureHex || "") || (role.signatureEncoding === "IEEE_P1363_64" && role.signatureHex.length !== 128) || role.signatureSha256 !== sha256(Buffer.from(role.signatureHex, "hex"))) fail(`signature encoding/digest mismatch ${role.allocationClass}`);
    verifySignature(role, bytes); challengeLines.push(`${role.allocationClass}  ${role.challengeSha256}  ${role.signatureSha256}\n`);
  }
  if (manifest.challengeSetSha256 !== sha256(Buffer.from(challengeLines.sort().join("")))) fail("challenge set aggregate mismatch");
  exact(manifest.policy, { policyQuorumMisrepresentedAsOnChainMultisig: false, publicInboundSignerApi: false, singleWriterSignerProcess: true, defaultDeny: true, exactCanaryOnly: true, unknownOutcomeQuarantine: true, idempotencyAndReplayProtection: true, rateAndAmountLimits: true }, "manifest.policy");
  if (!Number.isInteger(manifest.policy?.policyApprovalThreshold) || manifest.policy.policyApprovalThreshold < 2 || !Number.isInteger(manifest.policy?.policyApprovalPrincipalCount) || manifest.policy.policyApprovalPrincipalCount < manifest.policy.policyApprovalThreshold) fail("policy threshold invalid");
  if (manifest.custodyMode === "SOFTWARE_ENCRYPTED_SINGLE_CHAIN_KEY_WITH_POLICY_APPROVAL_QUORUM") { exact(manifest.policy, { onChainMultisig: false, chainSignatureThreshold: 1 }, "manifest.policy.defaultMode"); }
  else if (manifest.custodyMode === "SOFTWARE_ONLY_ON_CHAIN_MULTISIG") { if (manifest.policy?.onChainMultisig !== true || !Number.isInteger(manifest.policy?.chainSignatureThreshold) || manifest.policy.chainSignatureThreshold < 2) fail("software multisig threshold invalid"); }
  else fail("custody mode invalid");
  exact(manifest.recovery, { unlockMaterialStoredSeparately: true, isolatedRestorePassed: true, fiveAddressReadbackPassed: true, challengeVerificationPassed: true, temporaryPrivateMaterialDestroyed: true, unattendedRestartPassed: true, corruptBundleDenied: true, failedUnlockDenied: true, twoWriterDenied: true }, "manifest.recovery");
  if (!shaPattern.test(manifest.recovery?.encryptedBundleSha256 || "")) fail("recovery digest invalid");
  exact(manifest.security, { softwareOnly: true, dedicatedHardwareSignerCount: 0, hardwareCeremonyRequired: false, secureEnclaveOrBiometricSignatureRequired: false, secretExportCount: 0, repositorySecretCount: 0, logSecretCount: 0, evidenceSecretCount: 0, promptOrChatSecretCount: 0, hardwareEquivalenceClaim: false, coldStorageClaim: false, hostCompromiseRiskAcknowledged: true, addressesMatchAcceptedGenesis: true, modulePrivateKeyCount: 0 }, "manifest.security");
  if (!Number.isFinite(Date.parse(manifest.createdAtUtc))) fail("manifest createdAtUtc invalid");
  exact(evidence, { schemaVersion: "2.0.0", documentClass: "FORK_A_SOFTWARE_ONLY_PRODUCTION_CUSTODY_EVIDENCE", status: "OWNER_ACCEPTED_SOFTWARE_ONLY_PRODUCTION_CUSTODY_GREEN", manifestSha256: shaFile(manifestFile), custodyMode: manifest.custodyMode, softwareOnly: true, keyBackedRoleCount: 5, addressMatchCount: 5, validChallengeSignatureCount: 5, dedicatedHardwareSignerCount: 0, hardwareCeremonyRequired: false, onChainMultisig: manifest.policy.onChainMultisig, chainSignatureThreshold: manifest.policy.chainSignatureThreshold, policyApprovalThreshold: manifest.policy.policyApprovalThreshold, policyQuorumTested: true, recoveryTested: true, unattendedRestartTested: true, singleWriterTested: true, denialAndReplayTestsPassed: true, addressesMatchAcceptedGenesis: true, modulePrivateKeyCount: 0, secretExportCount: 0, hardwareEquivalenceClaim: false, hostCompromiseRiskAcknowledged: true, lineageCurrent: true, independentAuditMismatchCount: 0, prohibitedHardwareDependencyCount: 0 }, "evidence");
  if (!Number.isInteger(evidence.lineageRepeatCount) || evidence.lineageRepeatCount < 0) fail("lineageRepeatCount invalid");
  if (!evidence.implementationExecutionId || !evidence.auditExecutionId || evidence.implementationExecutionId === evidence.auditExecutionId) fail("audit execution is not independent");
  for (const file of [manifestFile, evidenceFile]) { const text = fs.readFileSync(file, "utf8"); for (const pattern of forbiddenSecretPatterns) if (pattern.test(text)) fail(`secret-like material in ${file}`); }
  return { manifest, evidence, manifestSha256: shaFile(manifestFile), evidenceSha256: shaFile(evidenceFile) };
}

if (process.argv.includes("--self-test")) {
  const address = encodeAddress("agng", new Array(20).fill(0)); if (address.length !== 43 || validateAddress(address).length !== 20) fail("Bech32 self-test failed");
  const pair = crypto.generateKeyPairSync("ec", { namedCurve: "secp256k1" }); const exported = pair.publicKey.export({ format: "der", type: "spki" }); const compressed = crypto.ECDH.convertKey(exported.subarray(exported.length - 65), "secp256k1", undefined, undefined, "compressed"); const challenge = { domain: "AGNG_FORK_A_SOFTWARE_CUSTODY_CHALLENGE_V2", allocationClass: "DEVNET_LIQUIDITY_FIXTURE", accountAddress: address, chainId: "agng-aen-value-1", step1BindingSha256: "0".repeat(64), custodyIntentSha256: "1".repeat(64), nonceHex: "2".repeat(64), issuedAtUtc: "2026-08-11T00:00:00Z", expiresAtUtc: "2026-08-12T00:00:00Z" }; const bytes = challengeBytes(challenge); const signature = crypto.sign("sha256", bytes, { key: pair.privateKey, dsaEncoding: "ieee-p1363" }); verifySignature({ allocationClass: challenge.allocationClass, publicKeyHex: compressed.toString("hex"), signatureEncoding: "IEEE_P1363_64", signatureHex: signature.toString("hex") }, bytes);
  process.stdout.write("SOFTWARE_CUSTODY_FINALIZER_SELF_TEST_PASS\n");
  process.exit(0);
}

const manifestFile = arg("--manifest"); const evidenceFile = arg("--evidence"); const output = arg("--output");
if (!manifestFile || !evidenceFile || !output) fail("usage: --manifest <json> --evidence <json> --output <directory>");
const result = validate(path.resolve(manifestFile), path.resolve(evidenceFile));
fs.mkdirSync(path.resolve(output), { recursive: true, mode: 0o700 });
const receipt = {
  schemaVersion: "2.0.0",
  documentClass: "FORK_A_SOFTWARE_ONLY_PRODUCTION_CUSTODY_FINALIZATION_RECEIPT",
  status: "OWNER_ACCEPTED_SOFTWARE_ONLY_PRODUCTION_CUSTODY_GREEN",
  manifestSha256: result.manifestSha256,
  evidenceSha256: result.evidenceSha256,
  custodyMode: result.manifest.custodyMode,
  keyBackedRoleCount: 5,
  addressMatchCount: 5,
  softwareOnly: true,
  dedicatedHardwareSignerCount: 0,
  secretExportCount: 0,
  lineageCurrent: true
};
const out = path.join(path.resolve(output), "FORK_A_SOFTWARE_ONLY_PRODUCTION_CUSTODY_FINALIZATION_RECEIPT.v2.json");
const bytes = `${JSON.stringify(receipt, null, 2)}\n`; fs.writeFileSync(out, bytes, { mode: 0o600, flag: "wx" }); const digest = sha256(bytes); fs.writeFileSync(`${out}.sha256`, `${digest}  ${path.basename(out)}\n`, { mode: 0o600, flag: "wx" });
process.stdout.write(`${JSON.stringify({ status: receipt.status, output: out, sha256: digest }, null, 2)}\n`);
