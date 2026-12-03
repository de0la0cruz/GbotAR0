#!/usr/bin/env node
// GAR-70 mirror-bridge — subscribes to an Olympus hub SSE stream and APPENDS each event
// (one JSON line) to every target file. Write-forward only: append, never truncate/rewrite.
// Zero deps. Usage: node mirror-bridge.js <hubURL> <target1.ndjson> [target2.ndjson ...]
'use strict';
const http = require('http'), fs = require('fs'), path = require('path');
const HUB = process.argv[2]; const TARGETS = process.argv.slice(3);
if (!HUB || !TARGETS.length) { console.error('usage: mirror-bridge.js <hub> <targets...>'); process.exit(2); }
const seen = new Set();
for (const t of TARGETS) {
  fs.mkdirSync(path.dirname(t), { recursive: true });
  try { for (const l of fs.readFileSync(t, 'utf8').split('\n')) { try { seen.add(JSON.parse(l).id); } catch {} } } catch {}
}
const log = m => console.log(new Date().toLocaleString('en-US', { timeZone: 'America/Detroit' }) + ' ET [bridge] ' + m);
function write(ev) {
  if (!ev || !ev.id || seen.has(ev.id)) return; seen.add(ev.id);
  const line = JSON.stringify({ ...ev, mirroredBy: 'gar70-mirror-bridge', mirroredAt: new Date().toISOString() }) + '\n';
  for (const t of TARGETS) { try { fs.appendFileSync(t, line); } catch (e) { log('append fail ' + t + ' ' + e.code); } }
  log('mirrored ' + ev.id + ' -> ' + TARGETS.length + ' targets');
}
function connect() {
  const req = http.get(new URL('/api/events', HUB), res => {
    log('connected ' + HUB + ' status ' + res.statusCode); let buf = '';
    res.setEncoding('utf8');
    res.on('data', c => { buf += c; let i; while ((i = buf.indexOf('\n\n')) >= 0) { const blk = buf.slice(0, i); buf = buf.slice(i + 2);
      let evn = 'message', data = ''; for (const l of blk.split('\n')) { if (l.startsWith('event:')) evn = l.slice(6).trim(); else if (l.startsWith('data:')) data += l.slice(5).trim(); }
      if (!data) continue; let j; try { j = JSON.parse(data); } catch { continue; }
      if (evn === 'olympus-event') write(j); else if (evn === 'hello' && Array.isArray(j.recent)) j.recent.forEach(write); } });
    res.on('end', () => { log('stream ended; reconnect 5s'); setTimeout(connect, 5000); });
  });
  req.on('error', e => { log('error ' + e.code + '; reconnect 10s'); setTimeout(connect, 10000); });
}
connect();
