#!/usr/bin/env node
// 00-Olympus · GbotAR0 Pantheon Annex — real-time backend (GAR-63)
// Zero dependencies. Node 16+. Write-forward only: events are appended, never rewritten.
'use strict';
const http = require('http');
const fs = require('fs');
const path = require('path');
const os = require('os');
const crypto = require('crypto');

const ROOT = path.resolve(__dirname, '..');
const STATE_DIR = path.join(ROOT, 'state');
const EVENTS = path.join(STATE_DIR, 'events.ndjson');
const HOST_ID = process.env.OLYMPUS_HOST_ID || os.hostname();
const BIND = process.env.OLYMPUS_BIND || '127.0.0.1';
const BASE_PORT = parseInt(process.env.OLYMPUS_PORT || '8790', 10);
const PEERS = (process.env.OLYMPUS_PEERS || '').split(',').map(s => s.trim()).filter(Boolean);
const OLLAMA = process.env.OLLAMA_HOST ? (/^https?:/.test(process.env.OLLAMA_HOST) ? process.env.OLLAMA_HOST : 'http://' + process.env.OLLAMA_HOST) : 'http://127.0.0.1:11434';
const STARTED = new Date();
fs.mkdirSync(STATE_DIR, { recursive: true });

const readJSON = (p, d) => { try { return JSON.parse(fs.readFileSync(p, 'utf8')); } catch { return d; } };
const readText = (p) => { try { return fs.readFileSync(p, 'utf8'); } catch { return null; } };
const etNow = () => new Date().toLocaleString('en-US', { timeZone: 'America/Detroit' }) + ' ET';

const clients = new Set();
const seen = new Set();
let recent = [];
// Load tail of existing events (read-only) so new clients get history.
(function loadRecent() {
  const t = readText(EVENTS); if (!t) return;
  for (const line of t.trim().split('\n').slice(-200)) { try { const e = JSON.parse(line); recent.push(e); seen.add(e.id); } catch {} }
})();

let ollamaStatus = { checkedAt: null, reachable: false, models: [] };
function probeOllama() {
  const u = new URL('/api/tags', OLLAMA);
  const req = http.get(u, { timeout: 1500 }, res => {
    let b = ''; res.on('data', c => b += c); res.on('end', () => {
      try { ollamaStatus = { checkedAt: new Date().toISOString(), reachable: true, endpoint: OLLAMA, models: (JSON.parse(b).models || []).map(m => ({ name: m.name, size: m.size })) }; }
      catch { ollamaStatus = { checkedAt: new Date().toISOString(), reachable: false, endpoint: OLLAMA, models: [] }; }
    });
  });
  req.on('timeout', () => req.destroy());
  req.on('error', () => { ollamaStatus = { checkedAt: new Date().toISOString(), reachable: false, endpoint: OLLAMA, models: [] }; });
}

function liveMasterTaskList() {
  // Read-only view of GAR-61's master task list (sibling app in the GbotAR0 tree). Never written here.
  const cands = [path.join(ROOT, '..', 'apps', 'master-task-list', 'master-task-list.json')];
  for (const c of cands) { const j = readJSON(c, null); if (j && Array.isArray(j.tasks)) return { source: path.relative(ROOT, c), updatedAt: j.updatedAt, tasks: j.tasks.map(t => ({ id: t.id, title: t.title, status: t.status, lane: t.priorityLane, refs: t.refs })) }; }
  return null;
}

function state() {
  const manifest = readJSON(path.join(ROOT, 'olympus.manifest.json'), {});
  const ctx = readJSON(path.join(ROOT, 'dumps', 'olympus-context-dump.json'), {});
  const alloc = readJSON(path.join(ROOT, 'allocation', 'agent-allocation.json'), null);
  const mtl = liveMasterTaskList();
  return {
    schema: 'olympus.state/v1', title: '00-Olympus · GbotAR0 Pantheon Annex',
    servedBy: { host: HOST_ID, platform: os.platform(), node: process.version, pid: process.pid, startedAt: STARTED.toISOString(), now: new Date().toISOString(), nowET: etNow(), loadavg: os.loadavg(), freeMemMB: Math.round(os.freemem() / 1048576) },
    connectedClients: clients.size, peers: PEERS,
    hosts: manifest.topology ? manifest.topology.hosts : [], devices: manifest.topology ? manifest.topology.devices : [],
    apps: manifest.consolidated || [], sops: manifest.sops || [],
    tasks: mtl ? mtl : { source: 'dumps/olympus-context-dump.json (snapshot)', tasks: (ctx.masterTaskList && ctx.masterTaskList.tasks) || [] },
    allocation: alloc,
    contextDump: { path: 'dumps/olympus-context-dump.json', generatedAt: ctx.meta && ctx.meta.generatedAt, bytes: fileSize('dumps/olympus-context-dump.json') },
    memoryDump: { path: 'dumps/olympus-memory-dump.md', bytes: fileSize('dumps/olympus-memory-dump.md') },
    ollama: ollamaStatus, recentEvents: recent.slice(-50)
  };
}
function fileSize(rel) { try { return fs.statSync(path.join(ROOT, rel)).size; } catch { return null; } }

function sse(res, event, data) { res.write(`event: ${event}\nid: ${data && data.id || Date.now()}\ndata: ${JSON.stringify(data)}\n\n`); }
function broadcast(event, data) { for (const c of clients) { try { sse(c, event, data); } catch {} } }

function relay(ev) {
  for (const p of PEERS) {
    try {
      const u = new URL('/api/event', p); const body = JSON.stringify(ev);
      const req = http.request(u, { method: 'POST', timeout: 3000, headers: { 'content-type': 'application/json', 'content-length': Buffer.byteLength(body), 'x-olympus-relay': HOST_ID } });
      req.on('error', () => {}); req.on('timeout', () => req.destroy()); req.end(body);
    } catch {}
  }
}

function acceptEvent(input, relayedFrom) {
  const ev = {
    id: typeof input.id === 'string' && input.id.length < 80 ? input.id : crypto.randomUUID(),
    ts: input.ts || new Date().toISOString(), tsET: input.tsET || etNow(),
    host: input.host || HOST_ID, type: String(input.type || 'note').slice(0, 40),
    source: String(input.source || 'unknown').slice(0, 80), device: String(input.device || '').slice(0, 80),
    text: String(input.text || '').slice(0, 4000), data: input.data && typeof input.data === 'object' ? input.data : undefined,
    relayedFrom: relayedFrom || undefined
  };
  if (seen.has(ev.id)) return { ev, duplicate: true };
  seen.add(ev.id);
  fs.appendFileSync(EVENTS, JSON.stringify(ev) + '\n'); // write-forward append only
  recent.push(ev); if (recent.length > 500) recent = recent.slice(-500);
  broadcast('olympus-event', ev);
  if (!relayedFrom) relay(ev); // single-hop relay; id dedupe prevents loops
  return { ev, duplicate: false };
}

function send(res, code, type, body) { res.writeHead(code, { 'content-type': type, 'cache-control': 'no-store', 'access-control-allow-origin': '*', 'access-control-allow-headers': 'content-type' }); res.end(body); }
function serveFile(res, rel, type) { const t = readText(path.join(ROOT, rel)); if (t === null) return send(res, 404, 'text/plain', 'not found: ' + rel); send(res, 200, type, t); }

const server = http.createServer((req, res) => {
  const u = new URL(req.url, 'http://x');
  if (req.method === 'OPTIONS') return send(res, 204, 'text/plain', '');
  if (req.method === 'GET' && (u.pathname === '/' || u.pathname === '/index.html')) return serveFile(res, 'backend/dashboard.html', 'text/html; charset=utf-8');
  if (req.method === 'GET' && u.pathname === '/healthz') return send(res, 200, 'application/json', JSON.stringify({ ok: true, host: HOST_ID, pid: process.pid, clients: clients.size }));
  if (req.method === 'GET' && u.pathname === '/api/state') return send(res, 200, 'application/json', JSON.stringify(state()));
  if (req.method === 'GET' && u.pathname === '/api/context-dump') return serveFile(res, 'dumps/olympus-context-dump.json', 'application/json');
  if (req.method === 'GET' && u.pathname === '/api/memory-dump') return serveFile(res, 'dumps/olympus-memory-dump.md', 'text/markdown; charset=utf-8');
  if (req.method === 'GET' && u.pathname === '/api/sop') return serveFile(res, 'sops/SOP-Olympus.md', 'text/markdown; charset=utf-8');
  if (req.method === 'GET' && u.pathname === '/api/graph') return serveFile(res, 'dumps/olympus-graph.json', 'application/json');
  if (req.method === 'GET' && u.pathname === '/api/analysis') return serveFile(res, 'dumps/olympus-analysis.json', 'application/json');
  if (req.method === 'GET' && u.pathname === '/api/allocation') return serveFile(res, 'allocation/agent-allocation.json', 'application/json');
  if (req.method === 'GET' && u.pathname === '/api/events') {
    req.socket.setTimeout(0); req.socket.setNoDelay(true); req.socket.setKeepAlive(true);
    res.writeHead(200, { 'content-type': 'text/event-stream; charset=utf-8', 'cache-control': 'no-cache, no-transform', connection: 'keep-alive', 'x-accel-buffering': 'no', 'access-control-allow-origin': '*' });
    res.write(': olympus stream open\nretry: 2000\n\n');
    clients.add(res);
    sse(res, 'hello', { id: 'hello-' + Date.now(), host: HOST_ID, clients: clients.size, recent: recent.slice(-20) });
    broadcast('presence', { id: 'presence-' + Date.now(), clients: clients.size });
    req.on('close', () => { clients.delete(res); broadcast('presence', { id: 'presence-' + Date.now(), clients: clients.size }); });
    return;
  }
  if (req.method === 'POST' && u.pathname === '/api/event') {
    let b = ''; let over = false;
    req.on('data', c => { b += c; if (b.length > 65536) { over = true; req.destroy(); } });
    req.on('end', () => {
      if (over) return;
      let j; try { j = JSON.parse(b || '{}'); } catch { return send(res, 400, 'application/json', JSON.stringify({ ok: false, error: 'invalid JSON' })); }
      const r = acceptEvent(j, req.headers['x-olympus-relay']);
      send(res, 200, 'application/json', JSON.stringify({ ok: true, duplicate: r.duplicate, event: r.ev, clients: clients.size }));
    });
    return;
  }
  send(res, 404, 'application/json', JSON.stringify({ ok: false, error: 'not found', endpoints: ['/', '/api/state', '/api/events', 'POST /api/event', '/api/context-dump', '/api/memory-dump', '/api/sop', '/api/graph', '/api/analysis', '/api/allocation', '/healthz'] }));
});

setInterval(() => { for (const c of clients) { try { c.write(': hb ' + Date.now() + '\n\n'); } catch {} } }, 15000).unref();
setInterval(() => { probeOllama(); broadcast('state-tick', { id: 'tick-' + Date.now(), nowET: etNow(), clients: clients.size, ollama: { reachable: ollamaStatus.reachable, models: ollamaStatus.models.map(m => m.name) } }); }, 10000).unref();
probeOllama();

function listen(port, tries) {
  const onErr = e => { if (e.code === 'EADDRINUSE' && tries > 0) { listen(port + 1, tries - 1); } else { console.error(e); process.exit(1); } };
  server.once('error', onErr);
  server.listen(port, BIND);
}
server.on('listening', () => {
  server.removeAllListeners('error');
  const port = server.address().port;
  const info = { host: HOST_ID, bind: BIND, port, pid: process.pid, startedAt: STARTED.toISOString(), startedAtET: etNow(), peers: PEERS };
  fs.writeFileSync(path.join(STATE_DIR, `server.${HOST_ID}.json`), JSON.stringify(info, null, 2));
  console.log(`[olympus] ${HOST_ID} listening on http://${BIND}:${port} pid=${process.pid}`);
});
listen(BASE_PORT, 9);
