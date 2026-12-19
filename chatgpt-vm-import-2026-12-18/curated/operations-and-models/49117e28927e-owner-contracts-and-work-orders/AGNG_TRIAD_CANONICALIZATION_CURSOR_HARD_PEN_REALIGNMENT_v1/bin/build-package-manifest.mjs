#!/usr/bin/env node

import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { argument, filesBelow, lexicalCompare, sha256, shaFile, writeJson, writeSidecar } from "./common.mjs";

const packageRoot = path.resolve(argument("--package-root", path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..")));
const generatedAtUtc = argument("--generated-at-utc", "2026-08-12T12:00:00Z");
const manifestPath = path.join(packageRoot, "PACKAGE_MANIFEST.v1.json");
for (const relative of filesBelow(packageRoot)) {
  if (relative.endsWith(".sha256")) fs.unlinkSync(path.join(packageRoot, relative));
}
if (fs.existsSync(manifestPath)) fs.unlinkSync(manifestPath);
for (const relative of filesBelow(packageRoot)) {
  const absolute = path.join(packageRoot, relative);
  fs.chmodSync(absolute, 0o644);
  writeSidecar(absolute);
}
const payloadPaths = filesBelow(packageRoot).filter((relative) => relative !== "PACKAGE_MANIFEST.v1.json" && relative !== "PACKAGE_MANIFEST.v1.json.sha256").sort(lexicalCompare);
const payload = payloadPaths.map((relative) => {
  const absolute = path.join(packageRoot, relative);
  return { path: relative, sha256: shaFile(absolute), bytes: fs.statSync(absolute).size, mode: "0644" };
});
const aggregate = payload.map((item) => `${item.sha256}  ${item.bytes}  ${item.path}\n`).join("");
const manifest = {
  schemaVersion: "1.0.0",
  documentClass: "AGNG_TRIAD_CANONICALIZATION_CURSOR_HARD_PEN_REALIGNMENT_PACKAGE_MANIFEST",
  packageId: "AGNG_TRIAD_CANONICALIZATION_CURSOR_HARD_PEN_REALIGNMENT_V1",
  status: "SEALED_EXECUTABLE_SUCCESSOR_WORK_ORDER_NOT_APPLIED_TO_TARGET",
  generatedAtUtc,
  canonicalRootIds: ["A0", "C0", "G0"],
  cursorClass: "BOUNDED_HARD_PEN",
  cursorRequiredForProgress: false,
  payloadFileCount: payload.length,
  payloadByteCount: payload.reduce((sum, item) => sum + item.bytes, 0),
  payloadAggregateSerialization: "LC_ALL=C lexical path order; <sha256><two spaces><decimal bytes><two spaces><package-relative path><LF>",
  payloadAggregateSha256: sha256(Buffer.from(aggregate)),
  sidecarSerialization: "<sha256><two spaces><same-directory basename><LF>",
  manifestSelfIncluded: false,
  manifestSidecarIncluded: false,
  archiveIncluded: false,
  secretMaterialIncluded: false,
  payload
};
writeJson(manifestPath, manifest);
writeSidecar(manifestPath);
process.stdout.write(`${JSON.stringify({ status: "PACKAGE_MANIFEST_BUILT", manifestSha256: shaFile(manifestPath), payloadAggregateSha256: manifest.payloadAggregateSha256, payloadFileCount: manifest.payloadFileCount, payloadByteCount: manifest.payloadByteCount }, null, 2)}\n`);
