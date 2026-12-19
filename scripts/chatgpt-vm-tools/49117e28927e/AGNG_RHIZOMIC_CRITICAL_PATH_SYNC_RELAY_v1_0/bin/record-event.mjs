#!/usr/bin/env node
import crypto from "node:crypto";
import fs from "node:fs";
import path from "node:path";
import { args, createOnce, EVENT_TYPES, now, parseJsonFile, scanNoSecrets, sha256, shaFile, stable, validateConfig, validateMap, validateSidecar, appendLedger } from "./common.mjs";

const nullable=(v)=>v===undefined?null:v;
try {
  const a=args(); if (!a.config || !a.type || !a.node) throw new Error("usage: record-event.mjs --config <config> --type <event-type> --node <node-id> [--subject <file>] [--status <claim>] [--readback <file>] [--correlation <32hex>] [--strategy <n>] [--attempt <n>] [--error <class>] [--retryability <class>] [--detail <text>] [--next-strategy <text>] [--causation <event-id>]");
  const configFile=path.resolve(a.config); const config=validateConfig(parseJsonFile(configFile),configFile); if (config.status==="DRAFT_DORMANT") throw new Error("draft config cannot record events"); if (!EVENT_TYPES.includes(a.type)) throw new Error("unknown event type"); const map=validateMap(parseJsonFile(config.mapPath)); const node=map.nodes.get(a.node); if (!node) throw new Error("unknown node");
  const subjectPath=a.subject?path.resolve(a.subject):null; const readbackPath=a.readback?path.resolve(a.readback):null; if (subjectPath) { validateSidecar(subjectPath); scanNoSecrets(fs.readFileSync(subjectPath,"utf8"),"event subject"); } if (readbackPath) { validateSidecar(readbackPath); scanNoSecrets(fs.readFileSync(readbackPath,"utf8"),"event readback"); }
  const subject={pathOrNull:subjectPath,sha256OrNull:subjectPath?shaFile(subjectPath):null,claimedStatusOrNull:nullable(a.status),authoritativeReadbackPathOrNull:readbackPath,authoritativeReadbackSha256OrNull:readbackPath?shaFile(readbackPath):null};
  const blocker={errorClassOrNull:nullable(a.error),retryabilityOrNull:nullable(a.retryability),detailOrNull:nullable(a.detail),nextStrategyOrNull:nullable(a["next-strategy"])};
  const strategyEpoch=Number(a.strategy||0); const attemptOrdinal=Number(a.attempt||1); const correlationId=a.correlation||crypto.randomBytes(16).toString("hex"); const joinIdOrNull=node.joinIdOrNull;
  const semanticIdempotencyKey=sha256(`RHIZOMIC_EVENT_V1\n${stable({eventType:a.type,mapSha256:config.expectedMapSha256,nodeId:node.id,joinIdOrNull,actorEndpoint:config.endpointId,actorAccountableRoot:config.accountableRootId,correlationId,strategyEpoch,subject,blocker})}\n`);
  const eventId=`${config.endpointId}:${node.id}:${a.type}:s${strategyEpoch}:${semanticIdempotencyKey.slice(0,16)}`; const event={schemaVersion:"1.0.0",documentClass:"RHIZOMIC_COORDINATION_EVENT",eventId,eventType:a.type,mapSha256:config.expectedMapSha256,nodeId:node.id,joinIdOrNull,actorEndpoint:config.endpointId,actorAccountableRoot:config.accountableRootId,correlationId,causationIdOrNull:nullable(a.causation),semanticIdempotencyKey,strategyEpoch,attemptOrdinal,subject,blocker,issuedAtUtc:now(),secretMaterialIncluded:false};
  const file=path.join(config.eventRoot,`${semanticIdempotencyKey}.json`); const digest=createOnce(file,event); appendLedger(config,{eventClass:"RHIZOMIC_COORDINATION_EVENT_RECORDED",eventId,nodeId:node.id,eventType:a.type,eventSha256:digest}); process.stdout.write(`${JSON.stringify({status:"EVENT_RECORDED",file,sha256:digest,eventId,correlationId,semanticIdempotencyKey},null,2)}\n`);
} catch (e) { process.stderr.write(`${e.stack||e.message}\n`); process.exit(1); }
