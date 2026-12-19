#!/usr/bin/env node
import path from "node:path";
import { args, compile, endpointForNode, loadHistory, parseJsonFile, validateConfig } from "./common.mjs";

const ACTIONABLE_PLANNING=(status)=>status==="READY_NOW"||status.startsWith("REPAIR_REQUIRED")||status.startsWith("EXECUTABLE_CONTINUOUS")||status.startsWith("READY_SUBJECT_TO");
const uniq=(items)=>[...new Map(items.map((x)=>[`${x.requestClass}|${x.targetEndpoint}|${x.nodeId}|${x.joinIdOrNull||""}`,x])).values()];
try {
  const a=args(); if (!a.config) throw new Error("usage: plan-relays.mjs --config <config>"); const file=path.resolve(a.config); const config=validateConfig(parseJsonFile(file),file); const compiled=compile(config); const {map,index}=loadHistory(config); const localActions=[]; const relays=[];
  const dependents=new Map(map.nodes.map((n)=>[n.id,map.nodes.filter((m)=>m.dependencies.includes(n.id)).map((m)=>m.executorEndpoint).filter((x)=>x!==n.executorEndpoint).sort()]));
  for (const node of map.nodes) {
    const state=compiled.nodeStates[node.id]; const depsDone=node.dependencies.every((id)=>compiled.nodeStates[id].terminal||compiled.nodeStates[id].contributionCommitted); const ready=ACTIONABLE_PLANNING(node.planningStatus)||depsDone&&node.dependencies.length>0;
    const witnesses=dependents.get(node.id)||[]; const witness=witnesses[0]||(["A0","C0","G0"].filter((x)=>x!==node.accountableRoot).sort()[0]); const localWitness=witness===config.endpointId || (node.executorEndpoint==="A1"&&config.endpointId==="A0");
    if (!state.terminal && state.latestEventTypeOrNull==="BLOCKED_RCA_OPENED") {
      const requestClass=state.latestBlockerRetryabilityOrNull==="RETRYABLE_TRANSIENT"?"PROGRESS_OR_BLOCKER_EVIDENCE_REQUIRED":"RCA_OR_SUCCESSOR_REQUIRED"; const reason=`${node.id} reported ${state.latestBlockerErrorClassOrNull}/${state.latestBlockerRetryabilityOrNull}; it remains nonterminal`;
      if (node.executorEndpoint===config.endpointId) localActions.push({nodeId:node.id,reason,requiredEvidence:["ACTION_STARTED","BLOCKED_RCA_OPENED","NOT_APPLICABLE_PROVED","TERMINAL"]});
      else if (localWitness) relays.push({requestClass,targetEndpoint:node.executorEndpoint,targetAccountableRoot:node.accountableRoot,nodeId:node.id,joinIdOrNull:node.joinIdOrNull,reason,requiredEvidenceEventTypes:["ACTION_STARTED","BLOCKED_RCA_OPENED","NOT_APPLICABLE_PROVED","TERMINAL"]});
    } else if (!state.terminal && state.semanticReceipt && state.latestEventAtUtcOrNull && Date.now()-Date.parse(state.latestEventAtUtcOrNull)>config.retryPolicy.absurdityNoProgressSeconds*1000) {
      const reason=`${node.id} has action proof but no new high-water event within ${config.retryPolicy.absurdityNoProgressSeconds} seconds`;
      if (node.executorEndpoint===config.endpointId) localActions.push({nodeId:node.id,reason,requiredEvidence:["CONTRIBUTION_COMMITTED","BLOCKED_RCA_OPENED","TERMINAL"]});
      else if (localWitness) relays.push({requestClass:"PROGRESS_OR_BLOCKER_EVIDENCE_REQUIRED",targetEndpoint:node.executorEndpoint,targetAccountableRoot:node.accountableRoot,nodeId:node.id,joinIdOrNull:node.joinIdOrNull,reason,requiredEvidenceEventTypes:["CONTRIBUTION_COMMITTED","BLOCKED_RCA_OPENED","TERMINAL"]});
    }
    if (ready && !state.semanticReceipt && !state.terminal) {
      if (node.executorEndpoint===config.endpointId) localActions.push({nodeId:node.id,reason:`${node.planningStatus}; dependenciesReady=${depsDone}`,requiredEvidence:["ACTION_STARTED","BLOCKED_RCA_OPENED","NOT_APPLICABLE_PROVED"]});
      else if (localWitness) relays.push({requestClass:"ACTION_START_REQUIRED",targetEndpoint:node.executorEndpoint,targetAccountableRoot:node.accountableRoot,nodeId:node.id,joinIdOrNull:node.joinIdOrNull,reason:`Mapped actionable node ${node.id} has no semantic action receipt`,requiredEvidenceEventTypes:["ACTION_STARTED","BLOCKED_RCA_OPENED","NOT_APPLICABLE_PROVED"]});
    }
  }
  for (const join of map.joins) {
    const state=compiled.joinStates[join.id]; const localCommitted=state.committedContributorNodeIds.filter((id)=>index.nodes.get(id).executorEndpoint===config.endpointId); if (!localCommitted.length) continue;
    if (state.missingContributorNodeIds.length) for (const missing of state.missingContributorNodeIds) { const target=endpointForNode(index,missing); if (target.endpoint!==config.endpointId) relays.push({requestClass:"COMPLEMENT_ACTION_REQUIRED",targetEndpoint:target.endpoint,targetAccountableRoot:target.root,nodeId:missing,joinIdOrNull:join.id,reason:`Local contribution is present for ${join.id}; missing complement ${missing}`,requiredEvidenceEventTypes:["ACTION_STARTED","BLOCKED_RCA_OPENED","NOT_APPLICABLE_PROVED","CONTRIBUTION_COMMITTED"]}); }
    if (join.preworkAllowed && state.firstContributorNodeIdOrNull && index.nodes.get(state.firstContributorNodeIdOrNull).executorEndpoint===config.endpointId && !state.consumerActionStarted) { const target=endpointForNode(index,join.consumerNodeId); if (target.endpoint!==config.endpointId) relays.push({requestClass:"PARTIAL_PREWORK_AVAILABLE",targetEndpoint:target.endpoint,targetAccountableRoot:target.root,nodeId:join.consumerNodeId,joinIdOrNull:join.id,reason:`First exact component for ${join.id} is present; lawful prework may begin`,requiredEvidenceEventTypes:["ACTION_STARTED","BLOCKED_RCA_OPENED","NOT_APPLICABLE_PROVED"]}); }
    if (state.joinReady && !state.consumerActionStarted && state.lastContributorNodeIdOrNull && index.nodes.get(state.lastContributorNodeIdOrNull).executorEndpoint===config.endpointId) { const target=endpointForNode(index,join.consumerNodeId); if (target.endpoint===config.endpointId) localActions.push({nodeId:join.consumerNodeId,reason:`All exact components for ${join.id} are present and local executor is consumer`,requiredEvidence:["CONSUMER_ACTION_STARTED","BLOCKED_RCA_OPENED"]}); else relays.push({requestClass:"JOIN_READY_CONSUMER_ACTION_REQUIRED",targetEndpoint:target.endpoint,targetAccountableRoot:target.root,nodeId:join.consumerNodeId,joinIdOrNull:join.id,reason:`Last exact component for ${join.id} is present; consumer must start integration`,requiredEvidenceEventTypes:["CONSUMER_ACTION_STARTED","BLOCKED_RCA_OPENED","NOT_APPLICABLE_PROVED"]}); }
  }
  const plan={schemaVersion:"1.0.0",documentClass:"RHIZOMIC_RELAY_PLAN",status:"PLANNED_NO_PUBLICATION_EFFECT",endpointId:config.endpointId,accountableRootId:config.accountableRootId,mapSha256:config.expectedMapSha256,localActions:uniq(localActions),relayDirectives:uniq(relays),compiledEventCount:compiled.eventCount,plannedAtUtc:new Date().toISOString(),secretMaterialIncluded:false}; process.stdout.write(`${JSON.stringify(plan,null,2)}\n`);
} catch(e) { process.stderr.write(`${e.stack||e.message}\n`); process.exit(1); }
