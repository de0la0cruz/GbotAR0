#!/usr/bin/env node

import crypto from "node:crypto";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { fileURLToPath } from "node:url";

const packageRoot = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const arg = (name) => { const i = process.argv.indexOf(name); return i >= 0 ? process.argv[i + 1] : undefined; };
const fail = (message) => { process.stderr.write(`BOOTSTRAP_FAIL: ${message}\n`); process.exit(1); };
const sha = (file) => crypto.createHash("sha256").update(fs.readFileSync(file)).digest("hex");
const target = arg("--target"); const output = arg("--output");
if (!target || !output || !path.isAbsolute(target) || !path.isAbsolute(output)) fail("usage: --target <absolute-repository> --output <absolute-run-parent>");
const targetStat = fs.statSync(target, { throwIfNoEntry: false }); if (!targetStat?.isDirectory()) fail("target is not a directory");
const manifest = path.join(packageRoot, "PACKAGE_MANIFEST.v2.json"); if (!fs.statSync(manifest, { throwIfNoEntry: false })?.isFile()) fail("verify package first: manifest missing");
const now = new Date(); const runId = `fork-a-software-custody-${now.toISOString().replace(/[-:.]/g, "").replace("Z", "Z")}-${crypto.randomBytes(8).toString("hex")}`; const runRoot = path.join(output, runId);
fs.mkdirSync(runRoot, { recursive: false, mode: 0o700 });
const write = (name, value) => fs.writeFileSync(path.join(runRoot, name), `${JSON.stringify(value, null, 2)}\n`, { mode: 0o600, flag: "wx" });
write("STATUS.v2.json", {
  schemaVersion: "2.0.0",
  documentClass: "FORK_A_SOFTWARE_ONLY_CUSTODY_RUN_STATUS",
  status: "BOOTSTRAPPED_EXECUTION_REQUIRED",
  runId,
  currentWave: "W0_ADMIT_OVERRIDE_AND_RECONCILE_V1",
  targetRepository: path.resolve(target),
  hostIdentitySha256: crypto.createHash("sha256").update(os.hostname()).digest("hex"),
  packageManifestSha256: sha(manifest),
  softwareOnlyCustodyGreen: false,
  validatorIndependenceGreen: false,
  publicDeploymentGreen: false,
  hardwareWalletRequired: false,
  dedicatedHardwareSignerCount: 0,
  liveEffectCount: 0,
  createdAtUtc: now.toISOString()
});
fs.writeFileSync(path.join(runRoot, "NEXT_PROMPT.md"), `Execute ${packageRoot} against ${path.resolve(target)}. Read README order and resume Wave 0. No Ledger or hardware-wallet wait state is permitted. Preserve existing green evidence and exact Step-1 addresses first.\n`, { mode: 0o600, flag: "wx" });
process.stdout.write(`${JSON.stringify({ status: "SOFTWARE_CUSTODY_RUN_BOOTSTRAPPED", runRoot, runId, liveEffectCount: 0 }, null, 2)}\n`);

