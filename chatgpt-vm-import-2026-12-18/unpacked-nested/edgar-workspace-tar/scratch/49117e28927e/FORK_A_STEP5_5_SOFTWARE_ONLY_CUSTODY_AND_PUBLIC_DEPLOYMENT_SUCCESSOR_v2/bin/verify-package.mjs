#!/usr/bin/env node

import crypto from "node:crypto";
import fs from "node:fs";
import path from "node:path";
import { spawnSync } from "node:child_process";
import { fileURLToPath } from "node:url";

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const manifestPath = path.join(root, "PACKAGE_MANIFEST.v2.json");
const fail = (message) => { process.stderr.write(`PACKAGE_VERIFY_FAIL: ${message}\n`); process.exit(1); };
const digest = (bytes) => crypto.createHash("sha256").update(bytes).digest("hex");
const digestFile = (file) => digest(fs.readFileSync(file));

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
const safe = (relative) => typeof relative === "string" && relative && !path.isAbsolute(relative) && !relative.split("/").includes("..") && !relative.includes("\\");
function walk(directory, prefix = "") { const out = []; for (const entry of fs.readdirSync(directory, { withFileTypes: true }).sort((a, b) => Buffer.from(a.name).compare(Buffer.from(b.name)))) { const relative = prefix ? `${prefix}/${entry.name}` : entry.name; const absolute = path.join(directory, entry.name); const stat = fs.lstatSync(absolute); if (stat.isSymbolicLink()) fail(`symlink forbidden: ${relative}`); if (stat.isDirectory()) out.push(...walk(absolute, relative)); else if (stat.isFile()) out.push(relative); else fail(`special file forbidden: ${relative}`); } return out; }

if (!fs.statSync(manifestPath, { throwIfNoEntry: false })?.isFile()) fail("manifest missing"); const manifest = parse(manifestPath);
if (manifest.documentClass !== "FORK_A_STEP5_5_SOFTWARE_ONLY_EXECUTION_PACKAGE_MANIFEST" || manifest.packageStatus !== "DIRECT_OWNER_SOFTWARE_ONLY_SUCCESSOR_READY_NO_EFFECTS_YET") fail("manifest class/status mismatch");
const paths = manifest.payloadFiles?.map((entry) => entry.path) || []; if (!paths.length || new Set(paths).size !== paths.length || paths.join("\n") !== [...paths].sort().join("\n")) fail("payload path list invalid");
let totalBytes = 0; const lines = []; let jsonCount = 1;
for (const entry of manifest.payloadFiles) { if (!safe(entry.path) || !/^[0-9a-f]{64}$/.test(entry.sha256) || !Number.isSafeInteger(entry.bytes)) fail(`bad payload entry ${entry.path}`); const file = path.join(root, entry.path); const stat = fs.lstatSync(file, { throwIfNoEntry: false }); if (!stat?.isFile() || stat.isSymbolicLink() || stat.size !== entry.bytes || digestFile(file) !== entry.sha256 || (stat.mode & 0o777) !== 0o644) fail(`payload mismatch ${entry.path}`); if (entry.path.endsWith(".json")) { parse(file); jsonCount += 1; } totalBytes += stat.size; lines.push(`${entry.sha256}  ${entry.bytes}  ${entry.path}\n`); }
if (manifest.payloadCount !== paths.length || manifest.payloadBytes !== totalBytes || manifest.payloadAggregateSha256 !== digest(Buffer.from(lines.join("")))) fail("payload aggregate mismatch");
const actual = walk(root).filter((entry) => !["PACKAGE_MANIFEST.v2.json", "PACKAGE_MANIFEST.v2.json.sha256"].includes(entry)); if (actual.join("\n") !== paths.join("\n")) fail("inventory differs from manifest");
const manifestSha = digestFile(manifestPath); if (fs.readFileSync(`${manifestPath}.sha256`, "utf8") !== `${manifestSha}  PACKAGE_MANIFEST.v2.json\n`) fail("manifest sidecar mismatch");
const v1Archive = path.resolve(root, "..", "FORK_A_STEP5_TO_PUBLIC_DEPLOYMENT_EXECUTION_AUTHORIZATION_v1.tar.gz"); if (digestFile(v1Archive) !== "6d17d57ea19376fba52b285466d1e411a5618ed0b5b82dab2e6779a3d1b1629d") fail("v1 archive pin mismatch");
const machine = parse(path.join(root, "FORK_A_STEP5_5_SOFTWARE_ONLY_MACHINE_ORDER.v2.json")); if (machine.custodyLaw?.softwareOnly !== true || machine.custodyLaw?.dedicatedHardwareSignerCount !== 0 || machine.activation?.hardwareWalletCeremonyAllowed !== false || machine.activation?.hardwareWalletAbsenceCanBlock !== false || machine.validatorLaw?.separateFromCustody !== true) fail("machine order software-only law mismatch");
for (const [script, expected] of [["finalize-software-custody.mjs", "SOFTWARE_CUSTODY_FINALIZER_SELF_TEST_PASS"], ["finalize-public-deployment-v2.mjs", "PUBLIC_DEPLOYMENT_V2_FINALIZER_SELF_TEST_PASS"]]) { const test = spawnSync(process.execPath, [path.join(root, "bin", script), "--self-test"], { encoding: "utf8" }); if (test.status !== 0 || test.stdout.trim() !== expected) fail(`${script} self-test failed`); }
process.stdout.write(`${JSON.stringify({ schemaVersion: "2.0.0", documentClass: "FORK_A_STEP5_5_SOFTWARE_ONLY_PACKAGE_VERIFICATION_RECEIPT", status: "PACKAGE_VERIFY_GREEN", manifestSha256: manifestSha, payloadAggregateSha256: manifest.payloadAggregateSha256, payloadCount: paths.length, payloadBytes: totalBytes, strictJsonCount: jsonCount, duplicateKeyCount: 0, symlinkOrSpecialFileCount: 0, v1ArchiveSha256: "6d17d57ea19376fba52b285466d1e411a5618ed0b5b82dab2e6779a3d1b1629d", finalizerSelfTests: "PASS", softwareOnly: true, dedicatedHardwareSignerCount: 0, hardwareWalletWaitStateCount: 0, liveEffectCount: 0 }, null, 2)}\n`);

