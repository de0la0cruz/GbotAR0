#!/usr/bin/env node
'use strict';
/**
 * ollama-qwen-client.js: zero-dependency (Node >= 16) Ollama / Qwen helper for gbot-s1-status-monitor.
 *   node ollama-qwen-client.js --probe [--smoke]        JSON report: version, reachability, models, selected model
 *   node ollama-qwen-client.js --chat "prompt" [--model name] [--max-tokens N]
 *   node ollama-qwen-client.js --models                 list installed models
 * Env: OLLAMA_QN_BASE (default http://127.0.0.1:11434), OLLAMA_API_KEY (placeholder; Ollama ignores it),
 *      OLLAMA_QN_HOST (studio|air|mini|box; auto-detected otherwise)
 * Exit code 0 on success, 1 on unreachable / no usable model / chat failure.
 */
const fs = require('fs'), os = require('os'), path = require('path'), http = require('http'), https = require('https');

const BASE = (process.env.OLLAMA_QN_BASE || 'http://127.0.0.1:11434').replace(/\/+$/, '').replace(/\/v1$/, '');
const KEY = process.env.OLLAMA_API_KEY || 'ollama';
let CFG = {};
try { CFG = JSON.parse(fs.readFileSync(path.join(__dirname, 'ollama-qwen-config.json'), 'utf8')); } catch (e) { /* config optional */ }

function hostRole() {
  if (process.env.OLLAMA_QN_HOST) return process.env.OLLAMA_QN_HOST.toLowerCase();
  const h = os.hostname().toLowerCase();
  if (os.platform() === 'linux') return 'box';
  if (h.includes('studio')) return 'studio';
  if (h.includes('mini')) return 'mini';
  if (h.includes('air')) return 'air';
  return 'unknown';
}

function request(method, url, body, timeoutMs) {
  return new Promise((resolve) => {
    let u; try { u = new URL(url); } catch (e) { return resolve({ ok: false, error: 'bad url' }); }
    const data = body ? Buffer.from(JSON.stringify(body)) : null;
    const lib = u.protocol === 'https:' ? https : http;
    const req = lib.request({ method, hostname: u.hostname, port: u.port || (u.protocol === 'https:' ? 443 : 80), path: u.pathname + u.search, timeout: timeoutMs || 5000,
      headers: Object.assign({ Accept: 'application/json', Authorization: 'Bearer ' + KEY }, data ? { 'Content-Type': 'application/json', 'Content-Length': data.length } : {}) }, (res) => {
      const chunks = []; res.on('data', (c) => chunks.push(c));
      res.on('end', () => { const text = Buffer.concat(chunks).toString('utf8'); let json = null; try { json = JSON.parse(text); } catch (e) { /* non-json */ } resolve({ ok: res.statusCode >= 200 && res.statusCode < 300, status: res.statusCode, json, text }); });
    });
    req.on('timeout', () => { req.destroy(new Error('timeout')); });
    req.on('error', (e) => resolve({ ok: false, error: e.message }));
    if (data) req.write(data);
    req.end();
  });
}

async function listModels() {
  const r = await request('GET', BASE + '/api/tags', null, 5000);
  if (!r.ok || !r.json) return { reachable: false, error: r.error || ('HTTP ' + r.status), models: [] };
  const models = (r.json.models || []).map((m) => ({
    name: m.name, sizeBytes: m.size, params: m.details && m.details.parameter_size, quant: m.details && m.details.quantization_level,
    capabilities: m.capabilities || [],
  }));
  return { reachable: true, models };
}

const chatCapable = (m) => !(m.capabilities.length && !m.capabilities.includes('completion')) && !/embed/i.test(m.name);

function pickModel(models, explicit) {
  const usable = models.filter(chatCapable);
  const has = (n) => usable.find((m) => m.name === n || m.name === n + ':latest');
  if (explicit) { const m = has(explicit); return m ? { model: m.name, kind: 'explicit' } : null; }
  const host = (CFG.hosts || {})[hostRole()] || {};
  const order = [host.preferred].concat(host.fallbacks || [], (CFG.selection || {}).qwenPreference || [], (CFG.selection || {}).genericFallback || []).filter(Boolean);
  for (const n of order) { const m = has(n); if (m) return { model: m.name, kind: /qwen/i.test(m.name) ? 'qwen' : 'fallback' }; }
  const q = usable.find((m) => /qwen/i.test(m.name)); if (q) return { model: q.name, kind: 'qwen' };
  return usable[0] ? { model: usable[0].name, kind: 'fallback' } : null;
}

async function chat(model, prompt, maxTokens) {
  const t0 = Date.now();
  const r = await request('POST', BASE + '/v1/chat/completions', { model, messages: [{ role: 'user', content: prompt }], max_tokens: maxTokens, stream: false, temperature: 0 }, 300000);
  const ms = Date.now() - t0;
  if (!r.ok || !r.json) return { ok: false, model, ms, error: r.error || ('HTTP ' + r.status + ' ' + (r.text || '').slice(0, 200)) };
  const msg = (((r.json.choices || [])[0] || {}).message) || {};
  const reply = (msg.content || '').trim();
  return { ok: reply.length > 0 || !!msg.reasoning, model, ms, reply, completionTokens: r.json.usage && r.json.usage.completion_tokens, note: reply ? undefined : 'empty content (reasoning-only output)' };
}

function arg(name) { const i = process.argv.indexOf(name); return i > -1 ? process.argv[i + 1] : undefined; }
const flag = (name) => process.argv.includes(name);

async function main() {
  const role = hostRole();
  const maxTokens = parseInt(arg('--max-tokens') || (flag('--smoke') ? '16' : '256'), 10);
  const explicit = arg('--model');
  if (flag('--models')) { const l = await listModels(); console.log(JSON.stringify(l, null, 2)); process.exit(l.reachable ? 0 : 1); }
  if (flag('--probe')) {
    const ver = await request('GET', BASE + '/api/version', null, 3000);
    const l = await listModels();
    const sel = l.reachable ? pickModel(l.models, explicit) : null;
    const out = { host: role, base: BASE, node: process.version, checkedAt: new Date().toISOString(), ollamaVersion: ver.json && ver.json.version || null, apiReachable: l.reachable, error: l.error,
      models: l.models.map((m) => m.name), qwenModels: l.models.filter((m) => /qwen/i.test(m.name)).map((m) => m.name), selected: sel };
    if (flag('--smoke')) out.smoke = sel ? await chat(sel.model, 'Reply with the single word: pong', maxTokens) : { ok: false, error: 'no usable chat model installed' };
    console.log(JSON.stringify(out, null, 2));
    process.exit(out.apiReachable && (!flag('--smoke') || out.smoke.ok) ? 0 : 1);
  }
  if (flag('--chat')) {
    const prompt = arg('--chat'); if (!prompt) { console.error('usage: --chat "prompt"'); process.exit(2); }
    const l = await listModels(); if (!l.reachable) { console.error('Ollama unreachable at ' + BASE + ': ' + l.error); process.exit(1); }
    const sel = pickModel(l.models, explicit); if (!sel) { console.error('no usable chat model installed'); process.exit(1); }
    const r = await chat(sel.model, prompt, maxTokens);
    console.log(JSON.stringify(r, null, 2)); process.exit(r.ok ? 0 : 1);
  }
  console.error('usage: node ollama-qwen-client.js --probe [--smoke] | --chat "prompt" [--model m] [--max-tokens n] | --models'); process.exit(2);
}
main().catch((e) => { console.error(e.message); process.exit(1); });
