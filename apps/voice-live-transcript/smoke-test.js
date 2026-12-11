#!/usr/bin/env node
'use strict';
// Smoke test: ephemeral port, temp data dir, no network beyond 127.0.0.1. Exits 0 on success.
const { spawn } = require('child_process');
const http = require('http');
const fs = require('fs');
const os = require('os');
const path = require('path');

const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'vlt-smoke-'));
const dataDir = path.join(tmp, 'data'), watchDir = path.join(tmp, 'voice-calls');
fs.mkdirSync(watchDir);
let child, passed = 0, base;
function ok(cond, msg) { if (!cond) throw new Error('FAIL: ' + msg); passed++; console.log('  ok - ' + msg); }
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

function req(method, p, body, headers) {
  return new Promise((resolve, reject) => {
    const data = body === undefined ? null : (typeof body === 'string' ? body : JSON.stringify(body));
    const r = http.request(base + p, { method, headers: Object.assign(data ? { 'Content-Type': 'application/json', 'Content-Length': Buffer.byteLength(data) } : {}, headers || {}) }, (res) => {
      let b = ''; res.on('data', (c) => (b += c)); res.on('end', () => resolve({ status: res.statusCode, headers: res.headers, body: b }));
    });
    r.on('error', reject); if (data) r.write(data); r.end();
  });
}
const post = (p, o) => req('POST', p, o);

// SSE client recording arrival time of each frame
function sse() {
  const frames = [], waiters = [];
  let resp;
  const ready = new Promise((resolve, reject) => {
    http.get(base + '/events', (res) => {
      resp = res; res.setEncoding('utf8'); let buf = '';
      resolve(res);
      res.on('data', (chunk) => {
        buf += chunk; let i;
        while ((i = buf.indexOf('\n\n')) >= 0) {
          const raw = buf.slice(0, i); buf = buf.slice(i + 2);
          const ev = (raw.match(/^event: (.*)$/m) || [])[1], dl = (raw.match(/^data: (.*)$/m) || [])[1];
          if (!ev) continue;
          const f = { event: ev, data: JSON.parse(dl), at: process.hrtime.bigint() };
          frames.push(f);
          waiters.slice().forEach((w) => w(f));
        }
      });
    }).on('error', reject);
  });
  function waitFor(pred, ms = 2000) {
    const hit = frames.find(pred); if (hit) return Promise.resolve(hit);
    return new Promise((resolve, reject) => {
      const t = setTimeout(() => reject(new Error('timeout waiting for SSE frame')), ms);
      const w = (f) => { if (pred(f)) { clearTimeout(t); waiters.splice(waiters.indexOf(w), 1); resolve(f); } };
      waiters.push(w);
    });
  }
  return { ready, frames, waitFor, close: () => resp && resp.destroy() };
}

async function main() {
  // sample voice-call file in the real saved schema, for the watcher
  const saved = { callId: 'call-saved-1', agentId: 'x', turns: [
    { id: 'turn-a', speaker: 'user', text: 'saved user line', atMs: 1790706977000 },
    { id: 'turn-b', speaker: 'assistant', text: 'saved assistant line', atMs: 1790706978000 } ], nudges: [], events: [] };
  const savedPath = path.join(watchDir, 'call-saved-1.json');
  fs.writeFileSync(savedPath, JSON.stringify(saved));
  const savedHash = require('crypto').createHash('sha256').update(fs.readFileSync(savedPath)).digest('hex');

  child = spawn(process.execPath, [path.join(__dirname, 'server.js'), '--port', '0', '--data-dir', dataDir, '--watch-dir', watchDir], { stdio: ['ignore', 'pipe', 'inherit'] });
  base = await new Promise((resolve, reject) => {
    const t = setTimeout(() => reject(new Error('server start timeout')), 5000);
    child.stdout.on('data', (d) => { const m = String(d).match(/LISTENING (http:\/\/127\.0\.0\.1:\d+)/); if (m) { clearTimeout(t); resolve(m[1]); } });
    child.on('exit', (c) => reject(new Error('server exited ' + c)));
  });
  console.log('server at ' + base);

  console.log('# basics');
  let r = await req('GET', '/health');
  let h = JSON.parse(r.body);
  ok(r.status === 200 && h.ok === true && typeof h.callsCount === 'number' && typeof h.activeClients === 'number', '/health shape');
  r = await req('GET', '/');
  ok(r.status === 200 && /text\/html/.test(r.headers['content-type']) && /Voice Live Transcript/.test(r.body) && /EventSource/.test(r.body), 'GET / serves live UI');

  console.log('# SSE headers');
  const s = sse(); const res = await s.ready;
  ok(/text\/event-stream/.test(res.headers['content-type']) && /no-cache/.test(res.headers['cache-control']) && res.headers['x-accel-buffering'] === 'no', 'SSE headers (no-cache, X-Accel-Buffering: no)');
  await s.waitFor((f) => f.event === 'hello');
  h = JSON.parse((await req('GET', '/health')).body);
  ok(h.activeClients === 1, 'health reports 1 active SSE client');

  console.log('# complete-turn ingest via /api/utterance');
  r = await post('/api/utterance', { callId: 'call-smoke', role: 'user', text: 'hello from user' });
  ok(r.status === 200, 'POST /api/utterance user');
  await s.waitFor((f) => f.event === 'utterance' && f.data.role === 'user' && f.data.text === 'hello from user');
  r = await post('/api/utterance', { callId: 'call-smoke', role: 'assistant', text: 'hello from assistant' });
  await s.waitFor((f) => f.event === 'utterance' && f.data.role === 'assistant');
  ok(true, 'utterances broadcast over SSE');

  console.log('# validation');
  ok((await post('/api/utterance', { callId: '../etc', role: 'user', text: 'x' })).status === 400, 'path-traversal callId rejected');
  ok((await post('/api/utterance', { callId: 'c', role: 'bot', text: 'x' })).status === 400, 'bad role rejected');
  ok((await post('/api/stream/delta', { callId: 'c', role: 'user', delta: 'x' })).status === 400, 'delta without streamId rejected');
  ok((await req('POST', '/api/utterance', 'x', { 'Content-Type': 'text/plain' })).status === 415, 'non-JSON content type rejected');

  console.log('# concurrent interleaved streaming deltas (user + assistant)');
  const callId = 'call-stream';
  const uWords = ['Can ', 'you ', 'hear ', 'me ', 'now?'], aWords = ['Yes, ', 'I ', 'can ', 'hear ', 'you ', 'clearly.'];
  const isD = (sid, seq) => (f) => f.event === 'delta' && f.data.streamId === sid && f.data.seq === seq;
  let finalSentAt = null; const arrivals = [];
  const max = Math.max(uWords.length, aWords.length);
  for (let i = 0; i < max; i++) {
    const batch = [];
    if (i < uWords.length) batch.push({ sid: 'u1', role: 'user', delta: uWords[i], seq: i });
    if (i < aWords.length) batch.push({ sid: 'a1', role: 'assistant', delta: aWords[i], seq: i });
    // fire both streams at the same instant
    const sent = process.hrtime.bigint();
    await Promise.all(batch.map((b) => post('/api/stream/delta', { callId, streamId: b.sid, role: b.role, delta: b.delta, seq: b.seq, final: false })));
    for (const b of batch) {
      const f = await s.waitFor(isD(b.sid, b.seq), 1000);
      ok(f.data.final === false && f.data.role === b.role && f.data.delta === b.delta, 'delta ' + b.role + '#' + b.seq + ' "' + b.delta.trim() + '" arrived over SSE before any final');
      arrivals.push({ f, ms: Number(f.at - sent) / 1e6 });
    }
  }
  ok(!s.frames.some((f) => f.event === 'delta' && f.data.streamId.match(/^[ua]1$/) && f.data.final), 'no final frame emitted yet while deltas streamed');
  ok(arrivals.every((a) => a.ms < 500), 'each delta flushed immediately (max ' + Math.max(...arrivals.map((a) => a.ms)).toFixed(1) + ' ms)');
  // user and assistant interleaving observed in the SSE order
  const order = s.frames.filter((f) => f.event === 'delta' && /^[ua]1$/.test(f.data.streamId)).map((f) => f.data.role[0]);
  ok(order.slice(0, 4).includes('u') && order.slice(0, 4).includes('a'), 'frames interleave user and assistant (' + order.join('') + ')');
  // mid-stream, the call is live and text is partial
  let c = JSON.parse((await req('GET', '/api/calls/' + callId)).body);
  ok(c.live === true && c.transcript.find((t) => t.id === 'u1').final === false, 'mid-stream transcript is partial/live');
  // incremental persistence before final
  const jl = fs.readFileSync(path.join(dataDir, 'calls', callId + '.jsonl'), 'utf8').trim().split('\n').map(JSON.parse);
  ok(jl.length === uWords.length + aWords.length && jl.every((x) => x.type === 'delta' && !x.final), 'every delta persisted to JSONL before final');
  // duplicate seq ignored
  r = JSON.parse((await post('/api/stream/delta', { callId, streamId: 'u1', role: 'user', delta: 'DUP', seq: 0 })).body);
  ok(r.ignored, 'duplicate seq ignored');

  finalSentAt = process.hrtime.bigint();
  await Promise.all([
    post('/api/stream/delta', { callId, streamId: 'u1', role: 'user', delta: '', seq: 99, final: true }),
    post('/api/stream/delta', { callId, streamId: 'a1', role: 'assistant', delta: '', seq: 99, final: true }) ]);
  const fu = await s.waitFor((f) => f.event === 'delta' && f.data.streamId === 'u1' && f.data.final === true);
  const fa = await s.waitFor((f) => f.event === 'delta' && f.data.streamId === 'a1' && f.data.final === true);
  ok(arrivals.every((a) => a.f.at < finalSentAt && a.f.at < fu.at && a.f.at < fa.at), 'all deltas arrived strictly before final: true was sent');
  ok(fu.data.text === uWords.join('') && fa.data.text === aWords.join(''), 'final frames carry full accumulated text');
  c = JSON.parse((await req('GET', '/api/calls/' + callId)).body);
  ok(c.live === false && c.transcript.every((t) => t.final), 'streams locked in on final');
  ok(JSON.parse((await post('/api/stream/delta', { callId, streamId: 'u1', role: 'user', delta: 'late' })).body).ignored, 'delta after final ignored');

  console.log('# API + markdown');
  const list = JSON.parse((await req('GET', '/api/calls')).body);
  ok(list.calls.some((x) => x.callId === 'call-smoke') && list.calls.some((x) => x.callId === callId), '/api/calls lists calls');
  const md = (await req('GET', '/api/calls/call-smoke?format=md')).body;
  ok(/User:\*\* hello from user/.test(md) && /Assistant:\*\* hello from assistant/.test(md), 'markdown transcript');
  ok((await req('GET', '/api/calls/nope')).status === 404, 'unknown call 404');

  console.log('# watcher ingests saved voice-calls/*.json');
  // file present at startup is ingested by the initial scan; a file dropped later is ingested + broadcast live
  const latePath = path.join(watchDir, 'call-saved-2.json');
  const lateSaved = { callId: 'call-saved-2', turns: [{ speaker: 'user', text: 'late saved line', atMs: 1790706979000 }] };
  fs.writeFileSync(latePath, JSON.stringify(lateSaved));
  await s.waitFor((f) => f.event === 'utterance' && f.data.callId === 'call-saved-2' && f.data.text === 'late saved line', 5000);
  ok(true, 'later-dropped voice-call file broadcast over SSE');
  lateSaved.turns.push({ speaker: 'assistant', text: 'appended saved line', atMs: 1790706980000 });
  fs.writeFileSync(latePath, JSON.stringify(lateSaved));
  await s.waitFor((f) => f.event === 'utterance' && f.data.callId === 'call-saved-2' && f.data.text === 'appended saved line', 5000);
  const lateCall = JSON.parse((await req('GET', '/api/calls/call-saved-2')).body);
  ok(lateCall.transcript.length === 2 && lateCall.transcript.every((t, i) => t.id === 'file-' + i), 'updated saved file adds each ID-less turn once');
  c = JSON.parse((await req('GET', '/api/calls/call-saved-1')).body);
  ok(c.transcript.length === 2 && c.transcript[0].role === 'user' && c.transcript[1].text === 'saved assistant line', 'saved call ingested (speaker->role)');
  ok(require('crypto').createHash('sha256').update(fs.readFileSync(savedPath)).digest('hex') === savedHash, 'source voice-call file unmodified');

  console.log('# health');
  h = JSON.parse((await req('GET', '/health')).body);
  ok(h.ok && h.callsCount === 4 && h.activeClients === 1, '/health: callsCount=4 activeClients=1');
  s.close();
  console.log('\nPASS ' + passed + '/' + passed + ' checks');
}

main().then(() => cleanup(0), (e) => { console.error(e.message); console.error('\nFAILED after ' + passed + ' checks'); cleanup(1); });
function cleanup(code) {
  try { child && child.kill(); } catch (_) {}
  try { fs.rmSync(tmp, { recursive: true, force: true }); } catch (_) {}
  process.exit(code);
}
