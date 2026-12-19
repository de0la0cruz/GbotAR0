#!/usr/bin/env node

import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { spawnSync } from "node:child_process";
import { fileURLToPath } from "node:url";
import { parseJsonStrictText } from "./common.mjs";

const packageRoot = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const temporary = fs.mkdtempSync(path.join(os.tmpdir(), "agng-triad-realignment-test-"));
const target = path.join(temporary, "target");
fs.mkdirSync(path.join(target, "CUR0_THREE_ROOT_HANDSHAKE_PEACH_ACTIVATION_v3"), { recursive: true });
fs.writeFileSync(path.join(target, "CUR0_THREE_ROOT_HANDSHAKE_PEACH_ACTIVATION_v3", "history.md"), "Historical CUR0 handshake custody evidence.\n");
fs.writeFileSync(path.join(target, "optional.md"), "Cursor is an optional BOUNDED_HARD_PEN and requiredForProgress=false.\n");
fs.writeFileSync(path.join(target, "current.json"), `${JSON.stringify({ applicationIntegrationRoot: "CUR0", cursorRequiredForGate: true }, null, 2)}\n`);

function runScanner() {
  const result = spawnSync(process.execPath, [path.join(packageRoot, "bin", "audit-cursor-dependencies.mjs"), "--target-root", target], { encoding: "utf8" });
  if (![0, 2].includes(result.status)) throw new Error(`scanner failed unexpectedly\n${result.stderr}`);
  return { status: result.status, report: parseJsonStrictText(result.stdout, "scanner output") };
}

const first = runScanner();
if (first.status !== 2 || first.report.counts.CURRENT_REQUIRED_DEPENDENCY < 1 || first.report.counts.HISTORICAL_PRESERVED < 1 || first.report.counts.CURRENT_OPTIONAL_HARD_PEN < 1) throw new Error("scanner did not distinguish required, historical, and optional Cursor references");
fs.unlinkSync(path.join(target, "current.json"));
const second = runScanner();
if (second.status !== 0 || second.report.currentBlockerCount !== 0 || second.report.terminal !== "CURSOR_CURRENT_REQUIRED_DEPENDENCY_AUDIT_GREEN") throw new Error("scanner did not green a required-dependency-free target");

const agng = path.join(temporary, ".agng");
const emit = spawnSync(process.execPath, [path.join(packageRoot, "bin", "emit-triad-realignment-peach.mjs"), "--agng-root", agng, "--package-root", packageRoot, "--sender", "C0", "--recipients", "A0,C0,G0", "--notify-cursor"], { encoding: "utf8" });
if (emit.status !== 0) throw new Error(`PEACH emitter failed\n${emit.stderr}`);
const emitted = parseJsonStrictText(emit.stdout, "emitter output");
if (emitted.emitted.length !== 4 || emitted.custodyEffectCount !== 0 || emitted.semanticOutcomeEstablishedCount !== 0) throw new Error("PEACH emitter counts invalid");
for (const root of ["a0", "c0", "g0"]) {
  const directory = path.join(agng, "inbox", root, "incoming");
  const jsonFiles = fs.readdirSync(directory).filter((name) => name.endsWith(".json"));
  if (jsonFiles.length !== 1) throw new Error(`missing canonical root incoming message for ${root}`);
  const message = JSON.parse(fs.readFileSync(path.join(directory, jsonFiles[0]), "utf8"));
  if (!message.deliveryRequiredForProgress || !message.acknowledgementRequiredForProgress || !message.completionCanSatisfyTriadGate || message.custodyEffectAllowed) throw new Error(`canonical root message policy invalid for ${root}`);
}
const cursorDirectory = path.join(agng, "inbox", "cur0", "incoming");
const cursorFile = fs.readdirSync(cursorDirectory).find((name) => name.endsWith(".json"));
const cursorMessage = JSON.parse(fs.readFileSync(path.join(cursorDirectory, cursorFile), "utf8"));
if (cursorMessage.deliveryRequiredForProgress || cursorMessage.acknowledgementRequiredForProgress || cursorMessage.completionCanSatisfyTriadGate || cursorMessage.custodyEffectAllowed) throw new Error("Cursor notice is not fully nonblocking/noncustodial");

fs.rmSync(temporary, { recursive: true, force: true });
process.stdout.write(`${JSON.stringify({ status: "TRIAD_REALIGNMENT_SELF_TEST_GREEN", tests: { scannerFindsRequiredCursorDependency: true, scannerSeparatesHistoricalEvidence: true, scannerAllowsExplicitBoundedHardPen: true, scannerGreensAfterRequiredDependencyRemoval: true, canonicalRootsReceiveIncomingReferences: true, cursorReceivesOptionalIncomingNotice: true, cursorNoticeCannotBlockOrSatisfyTriadGate: true, peachCreatesNoCustodyOrSemanticOutcome: true }, externalEffectCount: 0, custodyEffectCount: 0, secretMaterialCount: 0 }, null, 2)}\n`);
