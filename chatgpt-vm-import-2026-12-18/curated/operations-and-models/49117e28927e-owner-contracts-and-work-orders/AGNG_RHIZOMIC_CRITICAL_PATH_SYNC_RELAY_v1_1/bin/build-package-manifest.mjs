#!/usr/bin/env node
import fs from "node:fs";
import path from "node:path";
import { atomic, sha256, shaFile } from "./common.mjs";

const walk=(root,dir=root)=>fs.readdirSync(dir,{withFileTypes:true}).flatMap((e)=>{ const p=path.join(dir,e.name); if (e.isSymbolicLink()) throw new Error(`symlink forbidden: ${p}`); if (e.isDirectory()) return walk(root,p); if (!e.isFile()) throw new Error(`special file forbidden: ${p}`); return [path.relative(root,p).split(path.sep).join("/")]; });
try {
  const i=process.argv.indexOf("--package-root");
  const root=path.resolve(i>=0?process.argv[i+1]:path.resolve(path.dirname(new URL(import.meta.url).pathname),".."));
  const manifestRel="PACKAGE_MANIFEST.v1.1.json";
  const excluded=new Set([manifestRel,"PACKAGE_MANIFEST.v1.json"]);
  const payload=walk(root).filter((rel)=>!rel.endsWith(".sha256")&&!excluded.has(rel)).sort().map((relativePath)=>{ const file=path.join(root,relativePath); return {relativePath,sha256:shaFile(file),byteCount:fs.statSync(file).size}; });
  for (const item of payload) fs.writeFileSync(`${path.join(root,item.relativePath)}.sha256`,`${item.sha256}  ${path.basename(item.relativePath)}\n`,{mode:0o644});
  const aggregateBytes=payload.map((x)=>`${x.sha256}  ${x.byteCount}  ${x.relativePath}\n`).join("");
  const manifest={schemaVersion:"1.1.0",documentClass:"RHIZOMIC_SYNC_PACKAGE_MANIFEST",status:"FINAL_SOURCE_AND_TEST_PACKAGE",packageId:"AGNG_RHIZOMIC_CRITICAL_PATH_SYNC_RELAY_V1_1",supersedesPackageId:"AGNG_RHIZOMIC_CRITICAL_PATH_SYNC_RELAY_V1_0",predecessorArchiveSha256:"04adcb5d5e836dafd30b1d87efc72ab7c04d2b9399c667c43d80bace8ee9a7d8",predecessorManifestSha256:"4f20cf00395da69af15e73b76f613d5d904cc60d57582ae10aae77be1fed2dba",generatedAtUtc:"2026-08-12T00:00:00.000Z",payloadEntryCount:payload.length,payloadByteCount:payload.reduce((n,x)=>n+x.byteCount,0),payloadAggregateSha256:sha256(aggregateBytes),mapSha256:shaFile(path.join(root,"maps/CURRENT_SYSTEM_CRITICAL_PATH_MAP.v1.json")),manifestSelfExcluded:true,sidecarsExcludedFromPayload:true,archiveExcludedFromPayload:true,payload,secretMaterialIncluded:false};
  const out=path.join(root,manifestRel); const digest=atomic(out,manifest); fs.writeFileSync(`${out}.sha256`,`${digest}  ${path.basename(out)}\n`,{mode:0o644}); process.stdout.write(`${JSON.stringify({status:"PACKAGE_MANIFEST_BUILT",path:out,sha256:digest,payloadEntryCount:payload.length,payloadAggregateSha256:manifest.payloadAggregateSha256},null,2)}\n`);
} catch(e) { process.stderr.write(`${e.stack||e.message}\n`); process.exit(1); }
