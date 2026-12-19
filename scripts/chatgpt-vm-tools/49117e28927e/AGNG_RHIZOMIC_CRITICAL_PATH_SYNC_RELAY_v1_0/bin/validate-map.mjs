#!/usr/bin/env node
import path from "node:path";
import { args, parseJsonFile, shaFile, validateMap } from "./common.mjs";

try {
  const a=args(); if (!a.map) throw new Error("usage: validate-map.mjs --map <map.json>"); const file=path.resolve(a.map); const digest=shaFile(file); const {map,nodes,joins}=validateMap(parseJsonFile(file),digest);
  process.stdout.write(`${JSON.stringify({status:"RHIZOMIC_MAP_VALID",mapSha256:digest,nodeCount:nodes.size,joinCount:joins.size,canonicalRoots:map.topology.canonicalRoots,requiredCursorDependencyCount:map.topology.requiredCursorDependencyCount,secretMaterialIncluded:false},null,2)}\n`);
} catch (e) { process.stderr.write(`${e.stack||e.message}\n`); process.exit(1); }

