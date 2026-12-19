import { existsSync, lstatSync, realpathSync } from "node:fs";
import { isAbsolute, relative, resolve, sep } from "node:path";

const FORBIDDEN_KEYS = new Set(["__proto__", "prototype", "constructor"]);
const CONTROL_OR_BIDI_RE = /[\u0000-\u0008\u000b\u000c\u000e-\u001f\u007f\u202a-\u202e\u2066-\u2069]/u;

export function parseStrictJson(text, label = "JSON") {
  if (typeof text !== "string") throw new Error(`${label} must be UTF-8 text.`);
  assertNoDuplicateJsonKeys(text, label);
  let value;
  try { value = JSON.parse(text); } catch { throw new Error(`${label} is malformed JSON.`); }
  rejectDangerousKeys(value, label);
  return value;
}

function assertNoDuplicateJsonKeys(text, label) {
  const tokens = [];
  for (let index = 0; index < text.length;) {
    const char = text[index];
    if (/\s/u.test(char)) { index += 1; continue; }
    if ("{}[]:,".includes(char)) { tokens.push({ type: char }); index += 1; continue; }
    if (char === '"') {
      const start = index++;
      let escaped = false;
      let closed = false;
      for (; index < text.length; index += 1) {
        const current = text[index];
        if (escaped) { escaped = false; continue; }
        if (current === "\\") { escaped = true; continue; }
        if (current === '"') { index += 1; closed = true; break; }
      }
      if (!closed) throw new Error(`${label} has an unterminated string.`);
      let value;
      try { value = JSON.parse(text.slice(start, index)); } catch { throw new Error(`${label} has an invalid string token.`); }
      tokens.push({ type: "string", value });
      continue;
    }
    const start = index;
    while (index < text.length && !/[\s{}\[\],:]/u.test(text[index])) index += 1;
    if (start === index) throw new Error(`${label} tokenization failed.`);
    tokens.push({ type: "primitive" });
  }
  const stack = [];
  for (let index = 0; index < tokens.length; index += 1) {
    const token = tokens[index];
    if (token.type === "{") stack.push({ type: "object", keys: new Set() });
    else if (token.type === "[") stack.push({ type: "array" });
    else if (token.type === "}" || token.type === "]") stack.pop();
    else if (token.type === "string" && tokens[index + 1]?.type === ":") {
      const object = stack.at(-1);
      if (object?.type === "object") {
        if (object.keys.has(token.value)) throw new Error(`${label} contains duplicate key '${token.value}'.`);
        object.keys.add(token.value);
      }
    }
  }
}

function rejectDangerousKeys(value, label, path = "$") {
  if (!value || typeof value !== "object") return;
  if (Array.isArray(value)) { value.forEach((item, index) => rejectDangerousKeys(item, label, `${path}[${index}]`)); return; }
  for (const key of Object.keys(value)) {
    if (FORBIDDEN_KEYS.has(key)) throw new Error(`${label} contains forbidden key at ${path}.${key}.`);
    rejectDangerousKeys(value[key], label, `${path}.${key}`);
  }
}

export function assertSha256(value, label) {
  if (typeof value !== "string" || !/^[0-9a-f]{64}$/u.test(value)) throw new Error(`${label} must be a lowercase SHA-256 digest.`);
  return value;
}

export function assertSafeId(value, label) {
  if (typeof value !== "string" || !/^[A-Za-z0-9][A-Za-z0-9._:-]{0,159}$/u.test(value)) throw new Error(`${label} is invalid.`);
  return value;
}

export function assertSafeText(value, label, maxBytes = 8192) {
  if (typeof value !== "string" || !value || Buffer.byteLength(value) > maxBytes || CONTROL_OR_BIDI_RE.test(value)) throw new Error(`${label} is unsafe or invalid.`);
  return value;
}

export function assertWithin(base, candidate, label = "path") {
  const root = resolve(base);
  const target = resolve(candidate);
  const rel = relative(root, target);
  if (rel === "" || (!rel.startsWith(`..${sep}`) && rel !== ".." && !isAbsolute(rel))) return target;
  throw new Error(`${label} escapes configured base.`);
}

export function assertNoSymlinkComponents(base, candidate) {
  const root = realpathSync(base);
  const target = assertWithin(root, candidate);
  let cursor = root;
  for (const part of relative(root, target).split(sep).filter(Boolean)) {
    cursor = resolve(cursor, part);
    if (!existsSync(cursor)) break;
    if (lstatSync(cursor).isSymbolicLink()) throw new Error(`SYMLINK_COMPONENT_FORBIDDEN:${cursor}`);
  }
  return target;
}

export function pathsOverlap(left, right) {
  const a = resolve(left);
  const b = resolve(right);
  const aToB = relative(a, b);
  const bToA = relative(b, a);
  const within = (value) => value === "" || (!value.startsWith(`..${sep}`) && value !== ".." && !isAbsolute(value));
  return within(aToB) || within(bToA);
}

export function publicError(error) {
  return (error instanceof Error ? error.message : String(error)).replace(/[\r\n\t]+/gu, " ").slice(0, 600);
}
