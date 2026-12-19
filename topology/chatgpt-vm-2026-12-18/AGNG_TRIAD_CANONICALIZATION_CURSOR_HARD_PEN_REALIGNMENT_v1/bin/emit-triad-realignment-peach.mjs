#!/usr/bin/env node

import fs from "node:fs";
import path from "node:path";
import { argument, atomicWrite, parseJsonFile, shaFile, validateSidecar } from "./common.mjs";

const agngRoot = path.resolve(argument("--agng-root", ""));
const packageRoot = path.resolve(argument("--package-root", ""));
const sender = argument("--sender", "OWNER").toUpperCase();
const recipientArgument = argument("--recipients", "A0,C0,G0");
const notifyCursor = process.argv.includes("--notify-cursor");
const canonicalRecipients = [...new Set(recipientArgument.split(",").map((value) => value.trim().toUpperCase()).filter(Boolean))];
if (!argument("--agng-root", null) || !argument("--package-root", null)) throw new Error("--agng-root and --package-root are required");
if (!["OWNER", "A0", "C0", "G0"].includes(sender)) throw new Error(`invalid sender ${sender}`);
if (canonicalRecipients.some((recipient) => !["A0", "C0", "G0"].includes(recipient))) throw new Error("--recipients may contain only A0,C0,G0; use --notify-cursor for optional CUR0 notice");

const manifestPath = path.join(packageRoot, "PACKAGE_MANIFEST.v1.json");
const manifestSha = validateSidecar(manifestPath);
const manifest = parseJsonFile(manifestPath);
if (manifest.packageId !== "AGNG_TRIAD_CANONICALIZATION_CURSOR_HARD_PEN_REALIGNMENT_V1") throw new Error("wrong package manifest");
const subjectPath = path.join(packageRoot, "execution", "PASTE_THIS_TO_ANY_MODEL.v1.md");
const subjectSha = shaFile(subjectPath);
const createdAtUtc = new Date().toISOString();
const suffix = `${manifestSha.slice(0, 12)}-${Date.now()}`;
const recipients = canonicalRecipients.map((id) => ({ id, recipientClass: "CANONICAL_ROOT", required: true }));
if (notifyCursor) recipients.push({ id: "CUR0", recipientClass: "OPTIONAL_BOUNDED_HARD_PEN", required: false });
const emitted = [];

for (const recipient of recipients) {
  const message = {
    schemaVersion: "1.0.0",
    documentClass: "PEACH_TRIAD_REALIGNMENT_REFERENCE",
    messageId: `PEACH-TRIAD-REALIGN-${recipient.id}-${suffix}`,
    semanticIdempotencyKey: `AGNG_TRIAD_REALIGNMENT_V1:${recipient.id}:${manifestSha}`,
    senderEndpointId: sender,
    recipientEndpointId: recipient.id,
    recipientClass: recipient.recipientClass,
    createdAtUtc,
    subjectPath,
    subjectSha256: subjectSha,
    effectClass: "REFERENTIAL_WORK_ORDER_NOTICE",
    deliveryRequiredForProgress: recipient.required,
    acknowledgementRequiredForProgress: recipient.required,
    custodyEffectAllowed: false,
    completionCanSatisfyTriadGate: recipient.required,
    instructions: "VERIFY_PACKAGE_THEN_EXECUTE_IDENTITY_APPROPRIATE_LANE"
  };
  const incoming = path.join(agngRoot, "inbox", recipient.id.toLowerCase(), "incoming");
  fs.mkdirSync(incoming, { recursive: true, mode: 0o755 });
  const file = path.join(incoming, `${message.messageId}.json`);
  const bytes = `${JSON.stringify(message, null, 2)}\n`;
  if (fs.existsSync(file)) {
    if (fs.readFileSync(file, "utf8") !== bytes) throw new Error(`idempotency conflict at ${file}`);
  } else atomicWrite(file, bytes);
  const sidecar = `${shaFile(file)}  ${path.basename(file)}\n`;
  if (fs.existsSync(`${file}.sha256`)) {
    if (fs.readFileSync(`${file}.sha256`, "utf8") !== sidecar) throw new Error(`sidecar conflict at ${file}.sha256`);
  } else atomicWrite(`${file}.sha256`, sidecar);
  emitted.push({ recipientEndpointId: recipient.id, recipientClass: recipient.recipientClass, path: file, sha256: shaFile(file), deliveryRequiredForProgress: recipient.required });
}

process.stdout.write(`${JSON.stringify({ status: "PEACH_TRIAD_REALIGNMENT_REFERENCES_EMITTED", packageManifestSha256: manifestSha, subjectSha256: subjectSha, emitted, custodyEffectCount: 0, semanticOutcomeEstablishedCount: 0, cursorDeliveryRequiredForProgress: false }, null, 2)}\n`);
