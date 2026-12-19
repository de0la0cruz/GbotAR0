#!/usr/bin/env node
import path from "node:path";
import { spawnSync } from "node:child_process";
import { atomic, parseJsonText, shaFile } from "./common.mjs";

try {
  const index=process.argv.indexOf("--package-root");
  const root=path.resolve(index>=0?process.argv[index+1]:path.resolve(path.dirname(new URL(import.meta.url).pathname),".."));
  const tests=[];
  const commands=[
    ["self-test",[path.join(root,"bin/self-test.mjs")]],
    ["map-validation",[path.join(root,"bin/validate-map.mjs"),"--map",path.join(root,"maps/CURRENT_SYSTEM_CRITICAL_PATH_MAP.v1.json")]]
  ];
  for (const [name,arguments_] of commands) {
    const result=spawnSync(process.execPath,arguments_,{encoding:"utf8"});
    if (result.status!==0) throw new Error(`${name} failed\n${result.stdout}\n${result.stderr}`);
    tests.push({name,status:"PASS",result:parseJsonText(result.stdout,name)});
  }
  const evidence={schemaVersion:"1.2.0",documentClass:"RHIZOMIC_SYNC_BUILD_AND_TEST_EVIDENCE",status:"PASS",packageId:"AGNG_RHIZOMIC_CRITICAL_PATH_SYNC_RELAY_V1_2",nodeVersion:process.version,platform:process.platform,architecture:process.arch,mapSha256:shaFile(path.join(root,"maps/CURRENT_SYSTEM_CRITICAL_PATH_MAP.v1.json")),tests,sourceMutationEffectCount:0,externalEffectCount:0,unknownEffectCount:0,secretMaterialIncluded:false};
  const out=path.join(root,"verification/BUILD_AND_TEST_EVIDENCE.v1.2.json"); const digest=atomic(out,evidence);
  process.stdout.write(`${JSON.stringify({status:"TEST_EVIDENCE_WRITTEN",path:out,sha256:digest,testCount:tests.length},null,2)}\n`);
} catch(e) { process.stderr.write(`${e.stack||e.message}\n`); process.exit(1); }
