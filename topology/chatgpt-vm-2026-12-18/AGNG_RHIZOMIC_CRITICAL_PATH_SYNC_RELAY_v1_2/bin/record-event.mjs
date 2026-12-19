#!/usr/bin/env node
import fs from "node:fs";
import path from "node:path";
import { appendLedger, args, correlation, createOnce, EVENT_TYPES, eventSemanticKey, loadHistory, parseJsonFile, scanNoSecrets, shaFile, validateConfig, validateEvent, validateEventSequence, validateIntent, validateSidecar } from "./common.mjs";

const nullable = (value) => value === undefined ? null : value;
try {
  const a = args();
  if (!a.config || !a.type || !a.node) throw new Error("usage: record-event.mjs --config <config> --type <event-type> --node <node-id> [--intent <intent.json>] [--subject <file>] [--status <claim>] [--readback <file>] [--strategy <n>] [--attempt <n>] [--error <class>] [--retryability <class>] [--detail <text>] [--next-strategy <text>] [--causation <prior-event-id>] [--at <RFC3339>]");
  const configFile = path.resolve(a.config); const config = validateConfig(parseJsonFile(configFile), configFile); if (config.status === "DRAFT_DORMANT") throw new Error("draft config cannot record events"); if (!EVENT_TYPES.includes(a.type)) throw new Error("unknown event type");
  const history = loadHistory(config); const node = history.index.nodes.get(a.node); if (!node) throw new Error("unknown node");
  let boundIntent = null; if (a.intent) { const intentFile = path.resolve(a.intent); validateSidecar(intentFile); boundIntent = validateIntent(parseJsonFile(intentFile), history.index); if (boundIntent.targetEndpoint !== config.endpointId || boundIntent.targetAccountableRoot !== config.accountableRootId || boundIntent.nodeId !== node.id || boundIntent.mapSha256 !== config.expectedMapSha256) throw new Error("intent does not address this endpoint/node/map"); }
  const subjectPath = a.subject ? path.resolve(a.subject) : null; const readbackPath = a.readback ? path.resolve(a.readback) : null;
  if (subjectPath) { validateSidecar(subjectPath); scanNoSecrets(fs.readFileSync(subjectPath, "utf8"), "event subject"); }
  if (readbackPath) { validateSidecar(readbackPath); scanNoSecrets(fs.readFileSync(readbackPath, "utf8"), "event readback"); }
  const subject = { pathOrNull: subjectPath, sha256OrNull: subjectPath ? shaFile(subjectPath) : null, claimedStatusOrNull: nullable(a.status), authoritativeReadbackPathOrNull: readbackPath, authoritativeReadbackSha256OrNull: readbackPath ? shaFile(readbackPath) : null };
  const blocker = { errorClassOrNull: nullable(a.error), retryabilityOrNull: nullable(a.retryability), detailOrNull: nullable(a.detail), nextStrategyOrNull: nullable(a["next-strategy"]) };
  const strategyEpoch = boundIntent?.strategyEpoch ?? Number(a.strategy || 0); const attemptOrdinal = Number(a.attempt || 1); const correlationId = boundIntent?.correlationId || correlation(config.expectedMapSha256, node.id, node.joinIdOrNull); const causationIdOrNull = nullable(a.causation);
  const partial = { eventType: a.type, mapSha256: config.expectedMapSha256, nodeId: node.id, joinIdOrNull: node.joinIdOrNull, actorEndpoint: config.endpointId, actorAccountableRoot: config.accountableRootId, correlationId, causationIdOrNull, strategyEpoch, subject, blocker };
  const semanticIdempotencyKey = eventSemanticKey(partial); const file = path.join(config.eventRoot, `${semanticIdempotencyKey}.json`);
  if (fs.existsSync(file)) { const digest = validateSidecar(file); const existing = validateEvent(parseJsonFile(file), history.index); if (existing.semanticIdempotencyKey !== semanticIdempotencyKey) throw new Error("existing event key mismatch"); process.stdout.write(`${JSON.stringify({ status: "IDENTICAL_EVENT_ALREADY_RECORDED", file, sha256: digest, eventId: existing.eventId, correlationId, semanticIdempotencyKey }, null, 2)}\n`); process.exit(0); }
  const issuedAtUtc = a.at || new Date().toISOString(); if (!Number.isFinite(Date.parse(issuedAtUtc)) || !issuedAtUtc.endsWith("Z")) throw new Error("--at must be RFC3339 UTC");
  const eventId = `${config.endpointId}:${node.id}:${a.type}:s${strategyEpoch}:${semanticIdempotencyKey.slice(0, 16)}`;
  const event = { schemaVersion: "1.1.0", documentClass: "RHIZOMIC_COORDINATION_EVENT", eventId, ...partial, semanticIdempotencyKey, attemptOrdinal, issuedAtUtc, secretMaterialIncluded: false };
  validateEvent(event, history.index); validateEventSequence([...history.events, event], history.index);
  const digest = createOnce(file, event); appendLedger(config, { eventClass: "RHIZOMIC_COORDINATION_EVENT_RECORDED", eventId, nodeId: node.id, eventType: a.type, eventSha256: digest, boundIntentSha256OrNull: a.intent ? shaFile(path.resolve(a.intent)) : null });
  process.stdout.write(`${JSON.stringify({ status: "EVENT_RECORDED", file, sha256: digest, eventId, correlationId, semanticIdempotencyKey }, null, 2)}\n`);
} catch (error) { process.stderr.write(`${error.stack || error.message}\n`); process.exit(1); }
