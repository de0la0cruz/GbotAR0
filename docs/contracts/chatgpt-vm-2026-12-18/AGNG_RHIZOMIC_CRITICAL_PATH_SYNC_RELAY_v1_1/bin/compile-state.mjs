#!/usr/bin/env node
import path from "node:path";
import { args, atomic, compile, parseJsonFile, validateConfig } from "./common.mjs";
try { const a=args(); if (!a.config) throw new Error("usage: compile-state.mjs --config <config>"); const f=path.resolve(a.config); const c=validateConfig(parseJsonFile(f),f); const state=compile(c); const out=path.join(c.stateRoot,"compiled.current.json"); const digest=atomic(out,state); process.stdout.write(`${JSON.stringify({status:"STATE_COMPILED",path:out,sha256:digest,eventCount:state.eventCount,nodeCount:Object.keys(state.nodeStates).length,joinCount:Object.keys(state.joinStates).length},null,2)}\n`); } catch(e) { process.stderr.write(`${e.stack||e.message}\n`); process.exit(1); }

