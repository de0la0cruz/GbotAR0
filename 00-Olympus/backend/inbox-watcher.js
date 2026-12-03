#!/usr/bin/env node
// GAR-78 inbox-watcher — ingests files dropped into iCloud Drive/Chaucer/REALTIME/inbox-*/ (from Mini, Air, box, Muse,
// iPhone 16 / iPhone 12 Shortcuts) and POSTs each as an Olympus event to the local hub.
// Write-forward only: NEVER moves, edits, or deletes dropped files; a local sha256 ledger prevents re-ingest.
// Zero deps. Usage: node inbox-watcher.js [hubURL] [realtimeDir] [ledgerFile]
'use strict';
const fs = require('fs'), path = require('path'), http = require('http'), crypto = require('crypto'), os = require('os');
const HUB = process.argv[2] || 'http://127.0.0.1:8790';
const RT = process.argv[3] || path.join(os.homedir(), 'Library/Mobile Documents/com~apple~CloudDocs/Chaucer/REALTIME');
const LEDGER = process.argv[4] || path.join(os.homedir(), 'Desktop/GbotAR0/00-Olympus/state/inbox-watcher-ledger.ndjson');
const POLL_MS = 2000, SETTLE_MS = 1500, MAX_BYTES = 60000;
const log = m => console.log(new Date().toLocaleString('en-US', { timeZone: 'America/Detroit' }) + ' ET [inbox-watcher] ' + m);
const done = new Set();
fs.mkdirSync(path.dirname(LEDGER), { recursive: true });
try { for (const l of fs.readFileSync(LEDGER, 'utf8').split('\n')) { try { done.add(JSON.parse(l).sha); } catch {} } } catch {}
for (const d of ['inbox-mini', 'inbox-air', 'inbox-box', 'inbox-muse', 'inbox-iphone', 'inbox-iphone16', 'inbox-iphone12']) { try { fs.mkdirSync(path.join(RT, d), { recursive: true }); } catch {} }
function post(ev) {
  return new Promise(res => {
    const body = JSON.stringify(ev);
    const r = http.request(new URL('/api/event', HUB), { method: 'POST', timeout: 5000, headers: { 'content-type': 'application/json', 'content-length': Buffer.byteLength(body) } }, rs => { rs.resume(); res(rs.statusCode === 200); });
    r.on('error', () => res(false)); r.on('timeout', () => { r.destroy(); res(false); }); r.end(body);
  });
}
async function scan() {
  let dirs = []; try { dirs = fs.readdirSync(RT).filter(d => d.startsWith('inbox-')); } catch (e) { log('cannot read ' + RT + ' ' + e.code); return; }
  for (const d of dirs) {
    const dir = path.join(RT, d); let files = []; try { files = fs.readdirSync(dir); } catch { continue; }
    for (const f of files) {
      if (f.startsWith('.')) continue; const fp = path.join(dir, f); let st; try { st = fs.statSync(fp); } catch { continue; }
      if (!st.isFile() || st.size === 0 || st.size > MAX_BYTES || Date.now() - st.mtimeMs < SETTLE_MS) continue;
      let buf; try { buf = fs.readFileSync(fp); } catch { continue; }
      const sha = crypto.createHash('sha256').update(buf).digest('hex'); if (done.has(sha)) continue;
      const raw = buf.toString('utf8'); let j = null; try { j = JSON.parse(raw); } catch {}
      const dev = d.replace(/^inbox-/, '');
      const ev = (j && typeof j === 'object' && !Array.isArray(j)) ? { ...j } : { text: raw.trim() };
      ev.id = 'inbox-' + sha.slice(0, 20); ev.device = ev.device || dev; ev.host = ev.host || dev; ev.type = ev.type || 'inbox-note';
      ev.source = 'icloud-inbox/' + d + '/' + f; ev.data = { ...(ev.data || {}), inboxFile: d + '/' + f, sha256: sha, ingestedBy: 'gar78-inbox-watcher', ingestedAt: new Date().toISOString() };
      if (await post(ev)) { done.add(sha); fs.appendFileSync(LEDGER, JSON.stringify({ sha, file: d + '/' + f, id: ev.id, at: new Date().toISOString() }) + '\n'); log('ingested ' + d + '/' + f + ' -> ' + ev.id); }
      else log('hub unreachable; will retry ' + d + '/' + f);
    }
  }
}
log('watching ' + RT + ' -> ' + HUB);
(async function loop() { try { await scan(); } catch (e) { log('scan error ' + e.message); } setTimeout(loop, POLL_MS); })();
