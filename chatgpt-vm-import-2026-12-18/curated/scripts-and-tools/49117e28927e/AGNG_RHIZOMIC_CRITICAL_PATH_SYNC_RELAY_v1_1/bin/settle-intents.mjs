#!/usr/bin/env node
import fs from "node:fs";
import path from "node:path";
import { appendLedger, args, atomic, findIntentSatisfaction, listJson, loadHistory, parseJsonFile, shaFile, validateConfig, validateIntent, validateRelayState } from "./common.mjs";

try {
  const a = args(); if (!a.config) throw new Error("usage: settle-intents.mjs --config <config>"); const configFile = path.resolve(a.config); const config = validateConfig(parseJsonFile(configFile), configFile); const history = loadHistory(config); const settled = []; const unchanged = [];
  for (const stateFile of listJson(path.join(config.intentRoot, "state"))) {
    const stateLock = `${stateFile}.lock`; try { fs.mkdirSync(stateLock, { mode: 0o700 }); } catch (error) { if (error.code === "EEXIST") throw new Error(`relay state lock already held for ${stateFile}`); throw error; }
    try {
    const state = validateRelayState(parseJsonFile(stateFile)); const intent = validateIntent(parseJsonFile(state.currentIntentPath), history.index); if (shaFile(state.currentIntentPath) !== state.currentIntentSha256 || intent.semanticIdempotencyKey !== state.currentIntentSemanticIdempotencyKey) throw new Error(`relay state intent binding mismatch ${stateFile}`); const evidence = findIntentSatisfaction(intent, history.events);
    if (!evidence) { unchanged.push({ coordinationKey: state.coordinationKey, status: state.status }); continue; }
    if (state.status === "SATISFIED") { if (state.satisfiedByEventSha256OrNull !== evidence._sha256) throw new Error(`settled state evidence drift ${stateFile}`); unchanged.push({ coordinationKey: state.coordinationKey, status: state.status }); continue; }
    const next = { ...state, status: "SATISFIED", satisfiedByEventPathOrNull: evidence._file, satisfiedByEventSha256OrNull: evidence._sha256, updatedAtUtc: evidence.issuedAtUtc }; validateRelayState(next); atomic(stateFile, next); appendLedger(config, { eventClass: "RHIZOMIC_RELAY_INTENT_SATISFIED", coordinationKey: state.coordinationKey, intentSha256: state.currentIntentSha256, evidenceEventSha256: evidence._sha256, evidenceEventType: evidence.eventType }); settled.push({ coordinationKey: state.coordinationKey, intentSha256: state.currentIntentSha256, eventPath: evidence._file, eventSha256: evidence._sha256, eventType: evidence.eventType });
    } finally { fs.rmdirSync(stateLock); }
  }
  process.stdout.write(`${JSON.stringify({ schemaVersion: "1.1.0", documentClass: "RHIZOMIC_INTENT_SETTLEMENT_RESULT", status: "SETTLEMENT_COMPLETE", endpointId: config.endpointId, settledCount: settled.length, settled, unchangedCount: unchanged.length, unchanged, secretMaterialIncluded: false }, null, 2)}\n`);
} catch (error) { process.stderr.write(`${error.stack || error.message}\n`); process.exit(1); }
