#!/usr/bin/env node

import fs from "node:fs";
import path from "node:path";
import { spawnSync } from "node:child_process";
import { fileURLToPath } from "node:url";
import { argument, fail, filesBelow, lexicalCompare, parseJsonFile, scanSecretMaterial, sha256, shaFile, validateSidecar } from "./common.mjs";

const packageRoot = path.resolve(argument("--package-root", path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..")));
const skipSelfTest = process.argv.includes("--skip-self-test");
const manifestPath = path.join(packageRoot, "PACKAGE_MANIFEST.v1.json");
const manifestSha = validateSidecar(manifestPath);
const manifest = parseJsonFile(manifestPath);
if (manifest.documentClass !== "AGNG_TRIAD_CANONICALIZATION_CURSOR_HARD_PEN_REALIGNMENT_PACKAGE_MANIFEST" || manifest.packageId !== "AGNG_TRIAD_CANONICALIZATION_CURSOR_HARD_PEN_REALIGNMENT_V1" || manifest.cursorClass !== "BOUNDED_HARD_PEN" || manifest.cursorRequiredForProgress !== false || manifest.manifestSelfIncluded !== false || manifest.manifestSidecarIncluded !== false || manifest.secretMaterialIncluded !== false) fail("manifest identity or authority boundary invalid");
const actual = filesBelow(packageRoot).filter((relative) => !["PACKAGE_MANIFEST.v1.json", "PACKAGE_MANIFEST.v1.json.sha256"].includes(relative)).sort(lexicalCompare);
const expected = manifest.payload.map((item) => item.path);
if (new Set(expected).size !== expected.length || actual.length !== expected.length || actual.some((item, index) => item !== expected[index])) fail("payload inventory mismatch or nonlexical manifest");
let payloadBytes = 0;
let jsonCount = 0;
let secretMatchCount = 0;
for (const item of manifest.payload) {
  const absolute = path.join(packageRoot, item.path);
  const stat = fs.statSync(absolute);
  if (!stat.isFile() || stat.size !== item.bytes || shaFile(absolute) !== item.sha256 || item.mode !== "0644") fail(`payload mismatch ${item.path}`);
  payloadBytes += stat.size;
  if (!item.path.endsWith(".sha256")) validateSidecar(absolute);
  if (item.path.endsWith(".json")) { parseJsonFile(absolute); jsonCount += 1; }
  if (!item.path.endsWith(".sha256")) secretMatchCount += scanSecretMaterial(fs.readFileSync(absolute, "utf8")).length;
}
const aggregate = manifest.payload.map((item) => `${item.sha256}  ${item.bytes}  ${item.path}\n`).join("");
if (payloadBytes !== manifest.payloadByteCount || manifest.payload.length !== manifest.payloadFileCount || sha256(Buffer.from(aggregate)) !== manifest.payloadAggregateSha256) fail("payload aggregate mismatch");
if (secretMatchCount !== 0) fail(`secret-like material detected: ${secretMatchCount}`);
const order = parseJsonFile(path.join(packageRoot, "execution", "TRIAD_REALIGNMENT_MACHINE_ORDER.v1.json"));
if (JSON.stringify(order.canonicalRootIds) !== JSON.stringify(["A0", "C0", "G0"]) || JSON.stringify(order.canonicalPairIds) !== JSON.stringify(["A0-C0", "A0-G0", "C0-G0"]) || order.cursorClass?.requiredForProgress !== false || order.requiredFinalCounts?.hiddenCursorRequiredDependencyCount !== 0 || order.successTerminal !== "TRIAD_CANONICAL_CURRENT_CURSOR_NONESSENTIAL_GREEN") fail("machine order canonical topology invalid");
const role = parseJsonFile(path.join(packageRoot, "templates", "TRIAD_ROLE_MAP.v1.json"));
if (role.canonicalRoots.map((item) => item.rootId).join(",") !== "A0,C0,G0" || role.canonicalPairs.join(",") !== "A0-C0,A0-G0,C0-G0" || role.cursor.class !== "BOUNDED_HARD_PEN" || role.cursor.requiredForProgress !== false || role.highImpactGate.requiredRootReceiptCount !== 3 || role.highImpactGate.totalRootCount !== 3) fail("role-map fixture invalid");
const registry = parseJsonFile(path.join(packageRoot, "migration", "HISTORICAL_PACKAGE_SUPERSESSION_REGISTRY.v1.json"));
if (registry.silentDeletionAllowed !== false || registry.historicalRewriteAllowed !== false || registry.entries.length < 10) fail("supersession registry invalid");
let selfTest = "SKIPPED_BY_EXPLICIT_FLAG";
if (!skipSelfTest) {
  const result = spawnSync(process.execPath, [path.join(packageRoot, "bin", "self-test.mjs")], { encoding: "utf8" });
  if (result.status !== 0) fail(`self-test failed\n${result.stderr}`);
  const parsed = JSON.parse(result.stdout);
  if (parsed.status !== "TRIAD_REALIGNMENT_SELF_TEST_GREEN" || parsed.tests?.cursorNoticeCannotBlockOrSatisfyTriadGate !== true || parsed.externalEffectCount !== 0 || parsed.custodyEffectCount !== 0 || parsed.secretMaterialCount !== 0) fail("self-test result invalid");
  selfTest = parsed.status;
}
process.stdout.write(`${JSON.stringify({ status: "TRIAD_REALIGNMENT_PACKAGE_VERIFIED", packageRoot, manifestSha256: manifestSha, payloadAggregateSha256: manifest.payloadAggregateSha256, payloadFileCount: manifest.payloadFileCount, payloadByteCount: manifest.payloadByteCount, strictJsonCount: jsonCount + 1, duplicateKeyCount: 0, sidecarMismatchCount: 0, symlinkOrSpecialFileCount: 0, secretMaterialCount: 0, canonicalRootIds: ["A0", "C0", "G0"], cursorRequiredForProgress: false, selfTest, appliedToTarget: false, externalEffectCount: 0 }, null, 2)}\n`);
