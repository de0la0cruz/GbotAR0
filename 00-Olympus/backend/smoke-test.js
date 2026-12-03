#!/usr/bin/env node
// Smoke test for the 00-Olympus backend: node backend/smoke-test.js http://127.0.0.1:8790
'use strict';
const http = require('http'); const base = process.argv[2] || 'http://127.0.0.1:8790';
const get = p => new Promise((res, rej) => http.get(base + p, r => { let b = ''; r.on('data', c => b += c); r.on('end', () => res({ code: r.statusCode, type: r.headers['content-type'], body: b })); }).on('error', rej));
const post = (p, o) => new Promise((res, rej) => { const d = JSON.stringify(o); const r = http.request(base + p, { method: 'POST', headers: { 'content-type': 'application/json', 'content-length': Buffer.byteLength(d) } }, s => { let b = ''; s.on('data', c => b += c); s.on('end', () => res({ code: s.statusCode, body: b })); }); r.on('error', rej); r.end(d); });
(async () => {
  const results = []; const ok = (name, cond, info) => results.push({ name, pass: !!cond, info });
  const root = await get('/'); ok('GET /', root.code === 200 && /00-Olympus/.test(root.body), root.code);
  const st = await get('/api/state'); let s = {}; try { s = JSON.parse(st.body); } catch {} ok('GET /api/state', st.code === 200 && s.schema === 'olympus.state/v1' && s.hosts.length >= 4, `${s.hosts && s.hosts.length} hosts, ${s.tasks && s.tasks.tasks.length} tasks, ollama=${s.ollama && s.ollama.reachable}`);
  for (const p of ['/api/context-dump', '/api/memory-dump', '/api/sop', '/api/graph', '/api/analysis', '/api/allocation']) { const r = await get(p); ok('GET ' + p, r.code === 200 && r.body.length > 100, r.body.length + ' bytes'); }
  // SSE: open stream, then POST an event and confirm it arrives on the stream.
  const marker = 'smoke-' + Date.now();
  const got = await new Promise(resolve => {
    const t0 = Date.now(); let buf = ''; let hello = false;
    const req = http.get(base + '/api/events', r => {
      ok('SSE content-type', /text\/event-stream/.test(r.headers['content-type']), r.headers['content-type']);
      r.on('data', c => { buf += c; if (!hello && /event: hello/.test(buf)) { hello = true; post('/api/event', { type: 'smoke-test', text: marker, source: 'backend/smoke-test.js' }).then(p => ok('POST /api/event', p.code === 200 && JSON.parse(p.body).ok, p.code)); }
        if (buf.includes(marker)) { req.destroy(); resolve(Date.now() - t0); } });
    });
    setTimeout(() => { req.destroy(); resolve(-1); }, 8000);
  });
  ok('SSE broadcast received', got >= 0, got + ' ms after stream open');
  const pass = results.every(r => r.pass); console.log(JSON.stringify({ base, pass, results }, null, 1)); process.exit(pass ? 0 : 1);
})().catch(e => { console.error(e); process.exit(1); });
