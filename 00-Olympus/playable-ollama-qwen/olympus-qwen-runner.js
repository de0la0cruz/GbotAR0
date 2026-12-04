#!/usr/bin/env node
// 00-Olympus outage runner (GAR-63). Zero dependencies, Node 16+. No cloud calls: talks only to local Ollama
// (default http://127.0.0.1:11434) or a local Qwen Code CLI (`qwen`). Loads the Olympus context dump, memory
// dump and SOP-Olympus into a prompt pack so a local Qwen model can operate Olympus on its own.
// Usage:
//   node olympus-qwen-runner.js --dry-run            build + verify prompt pack, no model call
//   node olympus-qwen-runner.js --check              list installed Ollama models and the one that would be used
//   node olympus-qwen-runner.js --ask "question"     one-shot answer from the local model
//   node olympus-qwen-runner.js                      interactive chat (type /exit to quit)
// Options: --model NAME, --budget CHARS (default 24000), --ollama URL
'use strict';
const fs = require('fs'), path = require('path'), http = require('http'), crypto = require('crypto'), readline = require('readline'), { spawnSync } = require('child_process');
const ROOT = path.resolve(__dirname, '..');
const a = process.argv.slice(2), has = f => a.includes(f), val = (f, d) => { const i = a.indexOf(f); return i >= 0 ? a[i + 1] : d; };
const OLLAMA = val('--ollama', process.env.OLLAMA_HOST ? (/^https?:/.test(process.env.OLLAMA_HOST) ? process.env.OLLAMA_HOST : 'http://' + process.env.OLLAMA_HOST) : 'http://127.0.0.1:11434');
const BUDGET = parseInt(val('--budget', '24000'), 10);
const PREFER = ['qwen3-coder:30b', 'qwen2.5-coder:7b', 'qwen2.5:7b-instruct', 'qwen3.5:9b', 'qwen2.5-coder:3b', 'qwen2.5:1.5b-instruct', 'qwen2.5:0.5b'];
const SRC = ['sops/SOP-Olympus.md', 'dumps/olympus-memory-dump.md', 'dumps/olympus-context-dump.json'];

function buildPack() {
  const parts = [], files = [];
  for (const rel of SRC) {
    const p = path.join(ROOT, rel); const raw = fs.readFileSync(p, 'utf8');
    files.push({ file: rel, bytes: Buffer.byteLength(raw), sha256: crypto.createHash('sha256').update(raw).digest('hex') });
    let body = raw;
    if (rel.endsWith('.json')) { try { const j = JSON.parse(raw); body = JSON.stringify({ meta: j.meta, standingRules: j.standingRules, topology: j.topology, allocation: j.allocation, openTasks: (j.masterTaskList && j.masterTaskList.tasks || []).filter(t => t.status !== 'done').map(t => `${t.id} [${t.status}] ${t.title}`), apps: (j.apps || []).map(x => x.slug), backend: j.backend }); } catch {} }
    parts.push(`### ${rel}\n${body}`);
  }
  const share = Math.floor(BUDGET / parts.length);
  const system = 'You are Olympus, the offline operator of Edgar de la Cruz\'s GbotAR0 Pantheon Annex, running on a local Qwen model during a cloud outage. ' +
    'Follow the SOPs exactly: write-forward only, zero deletions, never touch secrets, never merge AGNG2 into GbotAR0, respect the Mac Mini 5 GB free-disk floor. ' +
    'Answer from the context below; say plainly when something is not in it. Times are America/Detroit (ET).\n\n' + parts.map(p => p.length > share ? p.slice(0, share) + '\n…[truncated for model budget]' : p).join('\n\n');
  return { system, files, chars: system.length, sha256: crypto.createHash('sha256').update(system).digest('hex') };
}
function req(method, p, body, timeout) {
  return new Promise((res, rej) => {
    const u = new URL(p, OLLAMA); const data = body ? JSON.stringify(body) : null;
    const r = http.request(u, { method, timeout: timeout || 3000, headers: data ? { 'content-type': 'application/json', 'content-length': Buffer.byteLength(data) } : {} }, s => { let b = ''; s.on('data', c => b += c); s.on('end', () => { try { res(JSON.parse(b)); } catch { rej(new Error('bad JSON from Ollama')); } }); });
    r.on('timeout', () => { r.destroy(new Error('timeout')); }); r.on('error', rej); if (data) r.write(data); r.end();
  });
}
async function pickModel() {
  let models = [];
  try { models = ((await req('GET', '/api/tags')).models || []).map(m => m.name); } catch (e) { return { models: [], model: null, error: 'Ollama not reachable at ' + OLLAMA + ': ' + e.message }; }
  const want = val('--model');
  const model = want || PREFER.find(m => models.includes(m)) || models.find(m => /qwen/i.test(m)) || null;
  return { models, model };
}
function qwenCli() { const r = spawnSync('sh', ['-c', 'command -v qwen'], { encoding: 'utf8' }); return r.status === 0 ? r.stdout.trim() : null; }
async function chat(model, messages) {
  const r = await req('POST', '/api/chat', { model, messages, stream: false, options: { num_ctx: 16384, temperature: 0.3 } }, 600000);
  return r.message ? r.message.content : JSON.stringify(r);
}
(async () => {
  const pack = buildPack();
  if (has('--dry-run')) {
    const out = path.join(ROOT, 'state', 'prompt-pack.txt'); fs.mkdirSync(path.dirname(out), { recursive: true }); fs.writeFileSync(out, pack.system);
    const ok = pack.files.length === SRC.length && pack.chars > 1000 && /write-forward/i.test(pack.system);
    console.log(JSON.stringify({ dryRun: true, ok, promptPackChars: pack.chars, promptPackSha256: pack.sha256, files: pack.files, writtenTo: path.relative(ROOT, out) }, null, 2));
    process.exit(ok ? 0 : 1);
  }
  const pick = await pickModel();
  if (has('--check')) { console.log(JSON.stringify({ ollama: OLLAMA, ...pick, qwenCli: qwenCli() }, null, 2)); process.exit(pick.model ? 0 : 2); }
  if (!pick.model) {
    const cli = qwenCli();
    if (cli) { const q = val('--ask', 'Summarize Olympus status and the next write-forward step.'); const r = spawnSync(cli, ['-p', pack.system + '\n\nQuestion: ' + q], { stdio: 'inherit' }); process.exit(r.status || 0); }
    console.error(pick.error || 'No Qwen model installed in Ollama. Run: ollama pull qwen2.5-coder:7b'); process.exit(2);
  }
  const messages = [{ role: 'system', content: pack.system }];
  const q = val('--ask');
  if (q) { messages.push({ role: 'user', content: q }); const t = Date.now(); const ans = await chat(pick.model, messages); console.log(`[olympus-qwen] model=${pick.model} ${((Date.now() - t) / 1000).toFixed(1)}s\n` + ans); return; }
  console.log(`[olympus-qwen] offline Olympus on ${pick.model} via ${OLLAMA}. Type /exit to quit.`);
  const rl = readline.createInterface({ input: process.stdin, output: process.stdout, prompt: 'olympus> ' }); rl.prompt();
  rl.on('line', async line => { if (line.trim() === '/exit') return rl.close(); messages.push({ role: 'user', content: line }); try { const ans = await chat(pick.model, messages); messages.push({ role: 'assistant', content: ans }); console.log(ans); } catch (e) { console.error('error:', e.message); } rl.prompt(); });
})();
