#!/usr/bin/env node
'use strict';
/**
 * voice-live-transcript — live text feed for voice calls (GbotAR0 sub-app).
 * Zero dependencies, Node 16+. Binds 127.0.0.1 only.
 *
 *   node server.js [--port 8787] [--watch-dir <path>] [--data-dir <path>]
 *
 * Ingest:  POST /api/stream/delta   word/chunk streaming (true real-time, bidirectional)
 *          POST /api/utterance      complete turns
 *          --watch-dir              saved voice-calls/*.json (read-only)
 * Output:  GET /events (SSE), GET /, GET /api/calls, GET /api/calls/:id[?format=md], GET /health
 */
const http = require('http');
const fs = require('fs');
const path = require('path');

const args = process.argv.slice(2);
function arg(name, dflt) {
  const i = args.indexOf('--' + name);
  return i >= 0 && i + 1 < args.length ? args[i + 1] : dflt;
}
const PORT = Number(arg('port', process.env.PORT || 8787));
const HOST = '127.0.0.1';
const DATA_DIR = path.resolve(arg('data-dir', path.join(__dirname, 'data')));
const CALLS_DIR = path.join(DATA_DIR, 'calls');
const WATCH_DIR = arg('watch-dir', null);
const MAX_BODY = 1024 * 1024;
const ID_RE = /^[A-Za-z0-9._-]{1,128}$/;

fs.mkdirSync(CALLS_DIR, { recursive: true });

// ---------- state ----------
/** calls: callId -> { callId, createdAt, updatedAt, turns: Map<streamId, turn>, order: [] } */
const calls = new Map();
const clients = new Set();

function iso(ts) {
  if (ts === undefined || ts === null || ts === '') return new Date().toISOString();
  const d = typeof ts === 'number' ? new Date(ts) : new Date(String(ts));
  return isNaN(d.getTime()) ? new Date().toISOString() : d.toISOString();
}
function getCall(callId, ts) {
  let c = calls.get(callId);
  if (!c) {
    c = { callId, createdAt: iso(ts), updatedAt: iso(ts), turns: new Map(), order: [] };
    calls.set(callId, c);
    return { call: c, created: true };
  }
  return { call: c, created: false };
}
function getTurn(call, streamId, role, ts) {
  let t = call.turns.get(streamId);
  if (!t) {
    t = { id: streamId, role, text: '', final: false, startedAt: iso(ts), updatedAt: iso(ts), lastSeq: -1, source: 'live' };
    call.turns.set(streamId, t);
    call.order.push(streamId);
  }
  return t;
}
function publicTurn(t) {
  return { id: t.id, role: t.role, text: t.text, final: t.final, startedAt: t.startedAt, updatedAt: t.updatedAt };
}
function callSummary(c) {
  return { callId: c.callId, createdAt: c.createdAt, updatedAt: c.updatedAt, turns: c.order.length,
    live: c.order.some((id) => !c.turns.get(id).final) };
}
function callFull(c) {
  return Object.assign(callSummary(c), { transcript: c.order.map((id) => publicTurn(c.turns.get(id))) });
}
function toMarkdown(c) {
  const lines = ['# Voice call ' + c.callId, '', '_Started ' + c.createdAt + '_', ''];
  for (const id of c.order) {
    const t = c.turns.get(id);
    const who = t.role === 'user' ? 'User' : 'Assistant';
    lines.push('**[' + t.startedAt + '] ' + who + ':** ' + t.text.trim() + (t.final ? '' : ' _(in progress)_'), '');
  }
  return lines.join('\n');
}

// ---------- persistence (append-only JSONL, replayed on start) ----------
function persist(callId, rec) {
  try { fs.appendFileSync(path.join(CALLS_DIR, callId + '.jsonl'), JSON.stringify(rec) + '\n'); }
  catch (e) { console.error('persist failed:', e.message); }
}
/** Apply a delta to state. Returns {ok, ignored?, turn, call, created}. */
function applyDelta(p) {
  const { call, created } = getCall(p.callId, p.timestamp);
  const t = getTurn(call, p.streamId, p.role, p.timestamp);
  if (t.final) return { ok: true, ignored: 'stream already final', turn: t, call, created };
  if (typeof p.seq === 'number') {
    if (p.seq <= t.lastSeq) return { ok: true, ignored: 'duplicate or out-of-order seq', turn: t, call, created };
    t.lastSeq = p.seq;
  }
  t.text += p.delta;
  t.updatedAt = iso(p.timestamp);
  if (p.final) t.final = true;
  call.updatedAt = t.updatedAt;
  return { ok: true, turn: t, call, created };
}
function applyUtterance(p) {
  const { call, created } = getCall(p.callId, p.timestamp);
  if (call.turns.has(p.streamId) && call.turns.get(p.streamId).final) return { ok: true, ignored: 'already ingested', turn: call.turns.get(p.streamId), call, created };
  const t = getTurn(call, p.streamId, p.role, p.timestamp);
  t.text = p.text; t.final = true; t.updatedAt = iso(p.timestamp);
  if (p.source) t.source = p.source;
  call.updatedAt = t.updatedAt;
  return { ok: true, turn: t, call, created };
}
function replay() {
  for (const f of fs.readdirSync(CALLS_DIR)) {
    if (!f.endsWith('.jsonl')) continue;
    for (const line of fs.readFileSync(path.join(CALLS_DIR, f), 'utf8').split('\n')) {
      if (!line.trim()) continue;
      try {
        const r = JSON.parse(line);
        if (r.type === 'delta') applyDelta(r); else if (r.type === 'utterance') applyUtterance(r);
      } catch (_) { /* skip corrupt line */ }
    }
  }
}

// ---------- SSE (zero buffering) ----------
function sseFrame(event, data) { return 'event: ' + event + '\ndata: ' + JSON.stringify(data) + '\n\n'; }
function broadcast(event, data) {
  const frame = sseFrame(event, data);
  for (const res of clients) { try { res.write(frame); } catch (_) { clients.delete(res); } }
}
function openSSE(req, res) {
  if (req.socket) { req.socket.setNoDelay(true); req.socket.setKeepAlive(true); }
  res.writeHead(200, {
    'Content-Type': 'text/event-stream; charset=utf-8',
    'Cache-Control': 'no-cache, no-transform',
    'Connection': 'keep-alive',
    'X-Accel-Buffering': 'no',
  });
  res.flushHeaders();
  res.write('retry: 1000\n' + sseFrame('hello', { ok: true, calls: calls.size, activeClients: clients.size + 1 }));
  clients.add(res);
  req.on('close', () => clients.delete(res));
}
setInterval(() => { for (const res of clients) { try { res.write(': hb\n\n'); } catch (_) { clients.delete(res); } } }, 15000).unref();

// ---------- HTTP helpers ----------
function send(res, code, body, type) {
  const buf = Buffer.from(typeof body === 'string' ? body : JSON.stringify(body));
  res.writeHead(code, { 'Content-Type': type || 'application/json; charset=utf-8', 'Content-Length': buf.length, 'Cache-Control': 'no-store' });
  res.end(buf);
}
function readJson(req, res, cb) {
  const ct = String(req.headers['content-type'] || '');
  if (!/^application\/json/i.test(ct)) return send(res, 415, { ok: false, error: 'Content-Type must be application/json' });
  let size = 0; const chunks = [];
  req.on('data', (c) => {
    size += c.length;
    if (size > MAX_BODY) { send(res, 413, { ok: false, error: 'body too large' }); req.destroy(); return; }
    chunks.push(c);
  });
  req.on('end', () => {
    if (res.writableEnded) return;
    let obj;
    try { obj = JSON.parse(Buffer.concat(chunks).toString('utf8')); } catch (_) { return send(res, 400, { ok: false, error: 'invalid JSON' }); }
    if (!obj || typeof obj !== 'object' || Array.isArray(obj)) return send(res, 400, { ok: false, error: 'JSON object required' });
    cb(obj);
  });
}
function checkCommon(b, res) {
  if (typeof b.callId !== 'string' || !ID_RE.test(b.callId)) { send(res, 400, { ok: false, error: 'callId required: 1-128 chars [A-Za-z0-9._-]' }); return false; }
  if (b.role !== 'user' && b.role !== 'assistant') { send(res, 400, { ok: false, error: 'role must be "user" or "assistant"' }); return false; }
  return true;
}
let autoId = 0;

function handleDelta(b, res) {
  if (!checkCommon(b, res)) return;
  const streamId = b.streamId !== undefined ? b.streamId : b.turnId;
  if (typeof streamId !== 'string' || !ID_RE.test(streamId)) return send(res, 400, { ok: false, error: 'streamId (or turnId) required: 1-128 chars [A-Za-z0-9._-]' });
  if (typeof b.delta !== 'string') return send(res, 400, { ok: false, error: 'delta must be a string' });
  if (b.seq !== undefined && (typeof b.seq !== 'number' || !isFinite(b.seq))) return send(res, 400, { ok: false, error: 'seq must be a number' });
  const existing = calls.get(b.callId) && calls.get(b.callId).turns.get(streamId);
  if (existing && existing.role !== b.role) return send(res, 409, { ok: false, error: 'streamId already used by role ' + existing.role });
  const p = { type: 'delta', callId: b.callId, streamId, role: b.role, delta: b.delta, seq: b.seq, final: b.final === true, timestamp: iso(b.timestamp) };
  const r = applyDelta(p);
  if (r.ignored) return send(res, 200, { ok: true, ignored: r.ignored });
  persist(p.callId, p);                              // incremental persistence
  if (r.created) broadcast('call', callSummary(r.call));
  broadcast('delta', { callId: p.callId, streamId, role: p.role, delta: p.delta, seq: p.seq, final: p.final, timestamp: p.timestamp, text: r.turn.text });
  send(res, 200, { ok: true, streamId, length: r.turn.text.length, final: r.turn.final });
}
function handleUtterance(b, res) {
  if (!checkCommon(b, res)) return;
  if (typeof b.text !== 'string' || !b.text.trim()) return send(res, 400, { ok: false, error: 'text required' });
  const streamId = (typeof b.streamId === 'string' && ID_RE.test(b.streamId)) ? b.streamId : 'utt-' + Date.now().toString(36) + '-' + (++autoId);
  const p = { type: 'utterance', callId: b.callId, streamId, role: b.role, text: b.text, timestamp: iso(b.timestamp), source: 'api' };
  const r = applyUtterance(p);
  if (r.ignored) return send(res, 200, { ok: true, ignored: r.ignored });
  persist(p.callId, p);
  if (r.created) broadcast('call', callSummary(r.call));
  broadcast('utterance', { callId: p.callId, streamId, role: p.role, text: p.text, final: true, timestamp: p.timestamp });
  send(res, 200, { ok: true, streamId });
}

// ---------- watcher (read-only on source files) ----------
const seenFiles = new Map(); // file -> "mtimeMs:size"
function ingestVoiceCallFile(file) {
  let d;
  try { d = JSON.parse(fs.readFileSync(file, 'utf8')); } catch (_) { return 0; }
  if (!d || !Array.isArray(d.turns)) return 0;
  const callId = (typeof d.callId === 'string' && ID_RE.test(d.callId)) ? d.callId : path.basename(file, '.json').replace(/[^A-Za-z0-9._-]/g, '_').slice(0, 128);
  let n = 0;
  // Assign IDs from the saved sequence, including turns a previous scan ingested.
  const savedIds = new Set();
  for (const t of d.turns) {
    if (!t || typeof t.text !== 'string' || !t.text.trim()) continue;
    const role = (t.speaker || t.role) === 'assistant' ? 'assistant' : (t.speaker || t.role) === 'user' ? 'user' : null;
    if (!role) continue;
    const streamId = (typeof t.id === 'string' && ID_RE.test(t.id)) ? t.id : 'file-' + savedIds.size;
    if (savedIds.has(streamId)) continue;
    savedIds.add(streamId);
    const p = { type: 'utterance', callId, streamId, role, text: t.text, timestamp: iso(t.atMs), source: 'watch' };
    const r = applyUtterance(p);
    if (r.ignored) continue;
    persist(callId, p);
    if (r.created) broadcast('call', callSummary(r.call));
    broadcast('utterance', { callId, streamId, role, text: p.text, final: true, timestamp: p.timestamp });
    n++;
  }
  return n;
}
function scanWatchDir() {
  let files;
  try { files = fs.readdirSync(WATCH_DIR).filter((f) => f.endsWith('.json')); } catch (_) { return; }
  for (const f of files) {
    const full = path.join(WATCH_DIR, f);
    let st; try { st = fs.statSync(full); } catch (_) { continue; }
    const sig = st.mtimeMs + ':' + st.size;
    if (seenFiles.get(full) === sig) continue;
    seenFiles.set(full, sig);
    ingestVoiceCallFile(full);
  }
}

// ---------- server ----------
const server = http.createServer((req, res) => {
  const u = new URL(req.url, 'http://127.0.0.1');
  const p = u.pathname;
  if (req.method === 'GET' && p === '/') return send(res, 200, UI_HTML, 'text/html; charset=utf-8');
  if (req.method === 'GET' && p === '/events') return openSSE(req, res);
  if (req.method === 'GET' && p === '/health') return send(res, 200, { ok: true, callsCount: calls.size, activeClients: clients.size });
  if (req.method === 'GET' && p === '/api/calls') {
    return send(res, 200, { ok: true, calls: [...calls.values()].map(callSummary).sort((a, b) => b.updatedAt.localeCompare(a.updatedAt)) });
  }
  const m = p.match(/^\/api\/calls\/([^/]+)$/);
  if (req.method === 'GET' && m) {
    const c = calls.get(decodeURIComponent(m[1]));
    if (!c) return send(res, 404, { ok: false, error: 'call not found' });
    if (u.searchParams.get('format') === 'md' || /text\/markdown/.test(req.headers.accept || '')) return send(res, 200, toMarkdown(c), 'text/markdown; charset=utf-8');
    return send(res, 200, Object.assign({ ok: true }, callFull(c)));
  }
  if (req.method === 'POST' && p === '/api/stream/delta') return readJson(req, res, (b) => handleDelta(b, res));
  if (req.method === 'POST' && p === '/api/utterance') return readJson(req, res, (b) => handleUtterance(b, res));
  send(res, 404, { ok: false, error: 'not found' });
});
server.on('connection', (s) => s.setNoDelay(true));

replay();
server.listen(PORT, HOST, () => {
  const addr = server.address();
  console.log('LISTENING http://' + HOST + ':' + addr.port);
  console.log('data: ' + CALLS_DIR + (WATCH_DIR ? ' | watching: ' + WATCH_DIR : ''));
  if (WATCH_DIR) { scanWatchDir(); setInterval(scanWatchDir, 1500).unref(); }
});
for (const sig of ['SIGINT', 'SIGTERM']) process.on(sig, () => { for (const r of clients) r.end(); server.close(() => process.exit(0)); setTimeout(() => process.exit(0), 500).unref(); });

// ---------- UI ----------
const UI_HTML = `<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Voice Live Transcript · GbotAR0</title>
<style>
:root{--bg:#0f1115;--panel:#171a21;--line:#262b36;--fg:#e8eaf0;--mut:#8b93a5;--user:#1f6feb;--asst:#2a2f3a;--ok:#2ea043;--bad:#f85149}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--fg);font:15px/1.45 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;display:flex;flex-direction:column;height:100vh}
header{display:flex;gap:10px;align-items:center;padding:10px 14px;background:var(--panel);border-bottom:1px solid var(--line);flex-wrap:wrap}
h1{font-size:15px;margin:0 8px 0 0}select,button{background:#222733;color:var(--fg);border:1px solid var(--line);border-radius:6px;padding:6px 10px;font:inherit;cursor:pointer}
button:hover{background:#2b3140}label{color:var(--mut);font-size:13px;display:flex;gap:4px;align-items:center}
#conn{display:flex;align-items:center;gap:6px;margin-left:auto;font-size:13px;color:var(--mut)}#dot{width:10px;height:10px;border-radius:50%;background:var(--bad)}#dot.on{background:var(--ok);box-shadow:0 0 6px var(--ok)}
main{flex:1;overflow-y:auto;padding:16px;display:flex;flex-direction:column;gap:10px}
.turn{max-width:78%;padding:9px 13px;border-radius:14px;word-wrap:break-word;white-space:pre-wrap}
.turn.user{align-self:flex-start;background:var(--user);border-bottom-left-radius:4px}
.turn.assistant{align-self:flex-end;background:var(--asst);border:1px solid var(--line);border-bottom-right-radius:4px}
.meta{font-size:11px;color:rgba(255,255,255,.6);margin-bottom:2px;text-transform:uppercase;letter-spacing:.04em}
.turn.live .txt::after{content:"";display:inline-block;width:2px;height:1em;background:currentColor;margin-left:2px;vertical-align:text-bottom;animation:blink 1s steps(1) infinite}
.turn.live{outline:1px dashed rgba(255,255,255,.35)}
@keyframes blink{50%{opacity:0}}.empty{color:var(--mut);text-align:center;margin-top:30px}
</style></head><body>
<header><h1>🎙 Voice Live Transcript</h1>
<select id="sel" title="Call"></select>
<label><input type="checkbox" id="auto" checked> auto-scroll</label>
<button id="copy">Copy Markdown</button><button id="dl">Export .md</button>
<div id="conn"><span id="dot"></span><span id="ctext">connecting…</span></div></header>
<main id="feed"><div class="empty">Waiting for a call…</div></main>
<script>
(function(){
var feed=document.getElementById('feed'),sel=document.getElementById('sel'),dot=document.getElementById('dot'),ctext=document.getElementById('ctext'),auto=document.getElementById('auto');
var current=null,els={}; // streamId -> element (current call only)
function fmt(ts){try{return new Date(ts).toLocaleTimeString()}catch(e){return ''}}
function scroll(){if(auto.checked)feed.scrollTop=feed.scrollHeight}
function render(t){
  var el=els[t.id];
  if(!el){feed.querySelector('.empty')&&feed.querySelector('.empty').remove();
    el=document.createElement('div');el.innerHTML='<div class="meta"></div><div class="txt"></div>';feed.appendChild(el);els[t.id]=el;}
  el._t=el._t||t.startedAt;el.className='turn '+t.role+(t.final?'':' live');
  el.firstChild.textContent=(t.role==='user'?'User':'Assistant')+' · '+fmt(el._t)+(t.final?'':' · live');
  el.lastChild.textContent=t.text;
  scroll();
}
function clear(){feed.innerHTML='<div class="empty">No transcript yet for this call.</div>';els={}}
function loadCalls(keep){return fetch('/api/calls').then(function(r){return r.json()}).then(function(j){
  var prev=sel.value;sel.innerHTML='';
  j.calls.forEach(function(c){var o=document.createElement('option');o.value=c.callId;o.textContent=(c.live?'● ':'')+c.callId+' ('+c.turns+')';sel.appendChild(o)});
  if(!j.calls.length)return;
  var want=keep&&prev&&j.calls.some(function(c){return c.callId===prev})?prev:j.calls[0].callId;
  sel.value=want;if(want!==current)select(want);});}
function select(id){current=id;clear();return fetch('/api/calls/'+encodeURIComponent(id)).then(function(r){return r.json()}).then(function(c){
  if(c.transcript&&c.transcript.length){feed.innerHTML='';els={};c.transcript.forEach(render)}});}
sel.onchange=function(){select(sel.value)};
function onDelta(d){
  // every delta is rendered the instant it arrives; user and assistant streams are independent elements
  if(!current){loadCalls(false).then(function(){});return}
  if(d.callId!==current)return;
  var el=els[d.streamId];
  render({id:d.streamId,role:d.role,text:d.text,final:d.final===true,startedAt:(el&&el._t)||d.timestamp});
}
var es=new EventSource('/events');
es.onopen=function(){dot.className='on';ctext.textContent='live'};
es.onerror=function(){dot.className='';ctext.textContent='reconnecting…'};
es.addEventListener('hello',function(){loadCalls(true)});
es.addEventListener('call',function(){loadCalls(true)});
es.addEventListener('delta',function(e){onDelta(JSON.parse(e.data))});
es.addEventListener('utterance',function(e){var u=JSON.parse(e.data);onDelta({callId:u.callId,streamId:u.streamId,role:u.role,text:u.text,final:true,timestamp:u.timestamp})});
function md(){return fetch('/api/calls/'+encodeURIComponent(current)+'?format=md').then(function(r){return r.text()})}
document.getElementById('copy').onclick=function(){if(!current)return;md().then(function(t){return navigator.clipboard.writeText(t)}).then(function(){ctext.textContent='copied'},function(){ctext.textContent='copy blocked'})};
document.getElementById('dl').onclick=function(){if(!current)return;md().then(function(t){var a=document.createElement('a');a.href=URL.createObjectURL(new Blob([t],{type:'text/markdown'}));a.download=current+'.md';a.click()})};
loadCalls(false);
})();
</script></body></html>`;
