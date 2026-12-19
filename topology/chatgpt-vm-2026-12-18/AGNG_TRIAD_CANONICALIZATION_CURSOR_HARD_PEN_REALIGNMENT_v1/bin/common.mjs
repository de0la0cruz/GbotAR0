#!/usr/bin/env node

import crypto from "node:crypto";
import fs from "node:fs";
import path from "node:path";

export function fail(message) {
  throw new Error(message);
}

export function sha256(bytes) {
  return crypto.createHash("sha256").update(bytes).digest("hex");
}

export function shaFile(file) {
  return sha256(fs.readFileSync(file));
}

export function lexicalCompare(a, b) {
  return Buffer.from(a).compare(Buffer.from(b));
}

export function parseJsonStrictText(text, label = "JSON") {
  let i = 0;
  const ws = () => { while (i < text.length && /\s/.test(text[i])) i += 1; };
  const stringToken = () => {
    if (text[i] !== '"') fail(`${label}: expected string at byte ${i}`);
    const start = i;
    i += 1;
    while (i < text.length) {
      const c = text[i++];
      if (c === '"') return JSON.parse(text.slice(start, i));
      if (c === "\\") {
        if (i >= text.length) fail(`${label}: truncated escape`);
        const escaped = text[i++];
        if (escaped === "u") {
          const hex = text.slice(i, i + 4);
          if (!/^[0-9a-fA-F]{4}$/.test(hex)) fail(`${label}: invalid unicode escape`);
          i += 4;
        } else if (!'"\\/bfnrt'.includes(escaped)) fail(`${label}: invalid escape`);
      } else if (c.charCodeAt(0) < 0x20) fail(`${label}: control character in string`);
    }
    fail(`${label}: unterminated string`);
  };
  const numberToken = () => {
    const rest = text.slice(i);
    const match = rest.match(/^-?(?:0|[1-9][0-9]*)(?:\.[0-9]+)?(?:[eE][+-]?[0-9]+)?/);
    if (!match) fail(`${label}: invalid number at byte ${i}`);
    i += match[0].length;
  };
  const value = (location) => {
    ws();
    if (text[i] === "{") return object(location);
    if (text[i] === "[") return array(location);
    if (text[i] === '"') { stringToken(); return; }
    if (text.startsWith("true", i)) { i += 4; return; }
    if (text.startsWith("false", i)) { i += 5; return; }
    if (text.startsWith("null", i)) { i += 4; return; }
    numberToken();
  };
  const object = (location) => {
    i += 1;
    ws();
    const keys = new Set();
    if (text[i] === "}") { i += 1; return; }
    while (true) {
      ws();
      const key = stringToken();
      if (keys.has(key)) fail(`${label}: duplicate key ${JSON.stringify(key)} at ${location}`);
      keys.add(key);
      ws();
      if (text[i++] !== ":") fail(`${label}: expected colon after ${key}`);
      value(`${location}/${key.replaceAll("~", "~0").replaceAll("/", "~1")}`);
      ws();
      if (text[i] === "}") { i += 1; return; }
      if (text[i++] !== ",") fail(`${label}: expected comma in object`);
    }
  };
  const array = (location) => {
    i += 1;
    ws();
    if (text[i] === "]") { i += 1; return; }
    let index = 0;
    while (true) {
      value(`${location}/${index++}`);
      ws();
      if (text[i] === "]") { i += 1; return; }
      if (text[i++] !== ",") fail(`${label}: expected comma in array`);
    }
  };
  value("");
  ws();
  if (i !== text.length) fail(`${label}: trailing bytes at ${i}`);
  return JSON.parse(text);
}

export function parseJsonFile(file) {
  return parseJsonStrictText(fs.readFileSync(file, "utf8"), file);
}

export function atomicWrite(file, bytes) {
  fs.mkdirSync(path.dirname(file), { recursive: true, mode: 0o755 });
  const temporary = `${file}.tmp-${process.pid}-${crypto.randomBytes(6).toString("hex")}`;
  fs.writeFileSync(temporary, bytes, { mode: 0o644, flag: "wx" });
  fs.chmodSync(temporary, 0o644);
  fs.renameSync(temporary, file);
}

export function writeJson(file, value) {
  atomicWrite(file, `${JSON.stringify(value, null, 2)}\n`);
}

export function sidecarBytes(file) {
  return `${shaFile(file)}  ${path.basename(file)}\n`;
}

export function writeSidecar(file) {
  atomicWrite(`${file}.sha256`, sidecarBytes(file));
}

export function validateSidecar(file, sidecar = `${file}.sha256`) {
  if (!fs.existsSync(file) || !fs.existsSync(sidecar)) fail(`missing file or sidecar: ${file}`);
  const expected = sidecarBytes(file);
  const actual = fs.readFileSync(sidecar, "utf8");
  if (actual !== expected) fail(`sidecar mismatch: ${sidecar}`);
  return shaFile(file);
}

export function filesBelow(directory, prefix = "") {
  const result = [];
  for (const entry of fs.readdirSync(directory, { withFileTypes: true }).sort((a, b) => lexicalCompare(a.name, b.name))) {
    const relative = prefix ? `${prefix}/${entry.name}` : entry.name;
    const absolute = path.join(directory, entry.name);
    if (entry.isSymbolicLink() || (!entry.isFile() && !entry.isDirectory())) fail(`unsafe member: ${relative}`);
    if (entry.isDirectory()) result.push(...filesBelow(absolute, relative));
    else result.push(relative);
  }
  return result;
}

export function argument(name, fallback) {
  const index = process.argv.indexOf(name);
  return index >= 0 ? process.argv[index + 1] : fallback;
}

export function scanSecretMaterial(text) {
  const patterns = [
    /-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----/,
    /\bxprv[1-9A-HJ-NP-Za-km-z]{20,}\b/,
    /\b(?:seed|mnemonic|private[_ -]?key)\s*[:=]\s*["'][A-Za-z0-9+/=_-]{24,}["']/i,
    /\b(?:service_role|SUPABASE_SERVICE_ROLE_KEY|NETLIFY_AUTH_TOKEN)\s*[:=]\s*["'][^"']{16,}["']/i
  ];
  return patterns.filter((pattern) => pattern.test(text)).map((pattern) => String(pattern));
}
