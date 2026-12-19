#!/usr/bin/env node

import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { argument, lexicalCompare, parseJsonFile, sha256, writeJson } from "./common.mjs";

const packageRoot = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const targetRoot = path.resolve(argument("--target-root", process.cwd()));
const reportPath = argument("--report", null);
const registryPath = argument("--registry", path.join(packageRoot, "migration", "HISTORICAL_PACKAGE_SUPERSESSION_REGISTRY.v1.json"));
const registry = parseJsonFile(registryPath);
const terms = /\b(?:CUR0|CUR1|CURSOR_CODEX|CURSOR_GROK|CLAUDE_CURSOR|CURSOR|Cursor)\b|CUR0[-–](?:A0|C0|G0)/g;
const requiredPattern = /\b(?:required|requirement|must|gate|quorum|custody|handshake|executor|destination|watcher|accountableRoots?|canonicalRoots?|applicationIntegrationRoot|credential|deploy|pair_side|pairSide|acknowledgementRequiredForProgress)\b/i;
const optionalPattern = /\b(?:optional|nonblocking|non-blocking|bounded[_ -]?hard[_ -]?pen|requiredForProgress[^\n]*false|acknowledgementRequiredForProgress[^\n]*false|not required|inessential|noncustodial)\b/i;
const historicalPattern = /\b(?:historical|superseded|nonconsumable|evidence only|reference only|prior|deprecated)\b/i;
const skipNames = new Set([".git", "node_modules", ".next", "dist", "build", "coverage"]);
const skipSuffixes = [".sha256", ".tar", ".tar.gz", ".zip", ".png", ".jpg", ".jpeg", ".gif", ".pdf", ".sqlite", ".db"];
const selfRelativePrefix = path.relative(targetRoot, packageRoot).split(path.sep).join("/");

function walk(directory, prefix = "") {
  const results = [];
  for (const entry of fs.readdirSync(directory, { withFileTypes: true }).sort((a, b) => lexicalCompare(a.name, b.name))) {
    if (skipNames.has(entry.name)) continue;
    const relative = prefix ? `${prefix}/${entry.name}` : entry.name;
    if (selfRelativePrefix && selfRelativePrefix !== ".." && !selfRelativePrefix.startsWith("../") && (relative === selfRelativePrefix || relative.startsWith(`${selfRelativePrefix}/`))) continue;
    const absolute = path.join(directory, entry.name);
    if (entry.isSymbolicLink()) continue;
    if (entry.isDirectory()) results.push(...walk(absolute, relative));
    else if (entry.isFile() && !skipSuffixes.some((suffix) => relative.endsWith(suffix)) && entry.name !== "PACKAGE_MANIFEST.v1.json") results.push(relative);
  }
  return results;
}

function registryEntry(relative) {
  return registry.entries.find((entry) => relative.startsWith(entry.pathPrefix));
}

function classify(relative, line) {
  const registered = registryEntry(relative);
  if (registered?.classification === "HISTORICAL_PRESERVED_SUPERSEDED_NONCONSUMABLE" || registered?.classification === "EVIDENCE_ONLY") return { classification: "HISTORICAL_PRESERVED", registryClassification: registered.classification };
  if (registered?.classification?.startsWith("CURRENT_REQUIRES_TRIAD_DELTA")) return { classification: "CURRENT_REQUIRED_DEPENDENCY", registryClassification: registered.classification };
  if (optionalPattern.test(line) && !/required[^\n]*(?:true|CUR0|CUR1|Cursor)/i.test(line)) return { classification: "CURRENT_OPTIONAL_HARD_PEN", registryClassification: null };
  if (historicalPattern.test(line)) return { classification: "HISTORICAL_PRESERVED", registryClassification: null };
  if (requiredPattern.test(line)) return { classification: "CURRENT_REQUIRED_DEPENDENCY", registryClassification: null };
  if (/\b(?:example|design|previously|formerly|old)\b/i.test(line)) return { classification: "PROSE_OR_EXAMPLE", registryClassification: null };
  return { classification: "AMBIGUOUS", registryClassification: null };
}

const findings = [];
const scannedTextInventory = [];
const unreadable = [];
for (const relative of walk(targetRoot)) {
  const absolute = path.join(targetRoot, relative);
  let bytes;
  try { bytes = fs.readFileSync(absolute); } catch (error) { unreadable.push({ path: relative, error: error.message }); continue; }
  if (bytes.includes(0) || bytes.length > 8 * 1024 * 1024) continue;
  scannedTextInventory.push({ path: relative, sha256: sha256(bytes), bytes: bytes.length });
  const text = bytes.toString("utf8");
  const lines = text.split(/\r?\n/);
  lines.forEach((line, index) => {
    terms.lastIndex = 0;
    const matches = [...line.matchAll(terms)].map((match) => match[0]);
    if (!matches.length) return;
    const result = classify(relative, line);
    findings.push({ path: relative, line: index + 1, terms: [...new Set(matches)], excerpt: line.trim().slice(0, 500), ...result });
  });
}

const classifications = ["HISTORICAL_PRESERVED", "CURRENT_REQUIRED_DEPENDENCY", "CURRENT_OPTIONAL_HARD_PEN", "PROSE_OR_EXAMPLE", "AMBIGUOUS"];
const counts = Object.fromEntries(classifications.map((name) => [name, findings.filter((item) => item.classification === name).length]));
const currentBlockerCount = counts.CURRENT_REQUIRED_DEPENDENCY + counts.AMBIGUOUS + unreadable.length;
const report = {
  schemaVersion: "1.0.0",
  documentClass: "AGNG_CURSOR_DEPENDENCY_AUDIT",
  targetRoot,
  targetTextInventorySerialization: "LC_ALL=C lexical path order; <sha256><two spaces><decimal bytes><two spaces><target-relative path><LF>",
  targetTextInventoryDigestSha256: sha256(Buffer.from(scannedTextInventory.sort((a, b) => lexicalCompare(a.path, b.path)).map((item) => `${item.sha256}  ${item.bytes}  ${item.path}\n`).join(""))),
  scannedTextFileCount: scannedTextInventory.length,
  findingCount: findings.length,
  counts,
  unreadableCount: unreadable.length,
  currentBlockerCount,
  terminal: currentBlockerCount === 0 ? "CURSOR_CURRENT_REQUIRED_DEPENDENCY_AUDIT_GREEN" : "CURSOR_CURRENT_REQUIRED_DEPENDENCIES_REMAIN",
  mutationEffectCount: 0,
  findings,
  unreadable
};

if (reportPath) writeJson(path.resolve(reportPath), report);
process.stdout.write(`${JSON.stringify(report, null, 2)}\n`);
process.exitCode = currentBlockerCount === 0 ? 0 : 2;
