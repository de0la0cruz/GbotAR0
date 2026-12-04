#!/usr/bin/env node
// 00-Olympus tranched regex + graphify analyzer (GAR-63). Zero dependencies, read-only on every source.
// Usage: node tranched-graphify.js [--out ../dumps] [--tranche 4000] [--max-file-mb 2] root1 [root2 ...]
// Outputs: olympus-graph.json (nodes/edges), olympus-analysis.json (tranche counts, regex hits, effects,
// escalations, tone), olympus-graph.mmd (Mermaid), olympus-graph.html (self-contained SVG view).
// Privacy: matched text is never stored. Only counts, file paths and entity labels from a fixed vocabulary.
'use strict';
const fs = require('fs'), path = require('path');
const args = process.argv.slice(2); const opt = { out: path.join(__dirname, '..', 'dumps'), tranche: 4000, maxMB: 2 }; const roots = [];
for (let i = 0; i < args.length; i++) { if (args[i] === '--out') opt.out = args[++i]; else if (args[i] === '--tranche') opt.tranche = +args[++i]; else if (args[i] === '--max-file-mb') opt.maxMB = +args[++i]; else roots.push(args[i]); }
if (!roots.length) roots.push(path.join(__dirname, '..', '..'));
const EXT = /\.(md|txt|json|jsonl|ndjson|log|csv|html?|yaml|yml)$/i;
const SKIP = /(^|\/)(node_modules|\.git|\.cache|[^/]*venv[^/]*|site-packages|__pycache__|00-Olympus|Olympus)(\/|$)/;

const R = {
  externalEffects: {
    git_commit: /\bgit commit\b|\bcommitted\b|\bcommit [0-9a-f]{7,40}\b/gi,
    git_push: /\bgit push\b|\bpushed (?:to|on)\b|\bpush_files\b/gi,
    deployment: /\bdeploy(?:ed|ment|ing)?\b|\bvercel\b|github pages|\bnetlify\b/gi,
    file_transfer: /\bCopyToBox\b|\bCopyFromBox\b|\brsync\b|\bscp\b|uploaded? to (?:google )?drive|\bUploadFile\b|\bDownloadFile\b/gi,
    mcp_connector: /\bCallDynamicTool\b|\bmcp\b|\bconnector\b|\bcomposio\b/gi,
    social_post: /\bposted (?:to|on)\b|\btweet(?:ed)?\b|\bX post\b|\bbluesky\b|\bthreads post\b/gi,
    email_message: /\bsent (?:an )?email\b|\bSendToUser\b|\bslack message\b|\bimessage\b/gi
  },
  escalations: {
    blocker: /\bBLOCKER\b|\bblocked\b/gi,
    awaiting_approval: /awaiting (?:edgar'?s? )?approval|needs? (?:your |edgar'?s? )?approval|pending (?:edgar'?s? )?approval/gi,
    hold: /\bHOLD\b|\bheld at (?:the )?gate\b/g,
    stall_fail: /\bstall(?:ed|s)?\b|\btimed out\b|\bHOPFAIL\b|\bHOP_FAIL\b|\bFAIL\b/g,
    needs_browser: /NEEDS_BROWSER|sign-?in required|captcha/gi,
    escalation: /\bescalat\w*/gi
  },
  tone: {
    positive: /\b(?:thank(?:s| you)?|great|love|perfect|awesome|beautiful|excellent|amazing|well done|good job)\b/gi,
    frustration: /\b(?:fuck\w*|shit\w*|damn\w*|wtf|bullshit|frustrat\w*|annoy\w*|angry|ridiculous|useless)\b/gi,
    urgency: /\b(?:asap|immediately|urgent\w*|right now|now!|hurry)\b/gi,
    correction: /\b(?:wrong|not what i asked|that's not|incorrect|you lied|fabricat\w*|hallucinat\w*)\b/gi,
    warmth: /\b(?:please|kindly|appreciate|bless|grateful)\b/gi
  },
  secretsCountOnly: {
    github_token: /\bgh[pousr]_[A-Za-z0-9]{30,}\b|\bgithub_pat_[A-Za-z0-9_]{30,}\b/g,
    api_key_like: /\bsk-[A-Za-z0-9_-]{24,}\b|\bxox[abp]-[A-Za-z0-9-]{20,}\b|\bAKIA[0-9A-Z]{16}\b/g,
    private_key_block: /-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----/g
  }
};
const ENT = [
  ['host', 'Mac Studio', /\bmac ?studio\b|\bEdgarsMacStudio\b/gi], ['host', 'Mac Mini', /\bmac ?mini\b|\bEdgars-Mac-mini\b/gi],
  ['host', 'MacBook Air', /\bmacbook air\b|\bEdgars-MacBook-Air\b/gi], ['host', 'Linux box', /\blinux box\b|\/workspace\//gi],
  ['device', 'iPhone 12 Pro', /\biphone ?12\b/gi], ['device', 'iPhone 16 Pro', /\biphone ?16\b/gi],
  ['agent', 'GbotAR0', /\bGbotAR0\b/g], ['agent', 'GbotS1', /\bGbotS1\b/g], ['agent', 'GbotQ1', /\bGbotQ1\b/g], ['agent', 'GbotL1', /\bGbotL1\b/g], ['agent', 'GbotR1', /\bGbotR1\b/g],
  ['agent', 'AGNG2 Maintainer', /\bAGNG2\b/g], ['agent', 'Muse AI', /\bMuse\b/g], ['agent', 'Sapp0', /\bSapp0\b/gi], ['agent', 'Capp0', /\bCapp0\b/gi],
  ['app', 'Chaucer', /\bChaucer\b/g], ['app', 'Cosmos ledger', /\bCosmos\b/g], ['app', 'REGEX', /\bREGEX\b/g], ['app', 'Master Task List', /master[- ]task[- ]list/gi],
  ['app', 'Voice Live Transcript', /voice[- ]live[- ]transcript/gi], ['app', 'Co-Parenting Aide', /co-?parenting aide/gi], ['app', 'Fotos - Fam', /fotos[- ]fam/gi],
  ['app', 'Latest in AI', /latest[- ]in[- ]ai/gi], ['app', 'pornotheologist', /pornotheolog\w*/gi], ['app', 'CERG-R', /\bCERG-R\b/g], ['app', 'Gallery', /\b07 Gallery\b|\bGallery\b/g],
  ['app', 'Ollama/Qwen', /\bollama\b|\bqwen[\w.:-]*/gi], ['app', 'Google Drive', /google drive/gi], ['app', 'GitHub', /\bgithub\b/gi], ['app', 'X (Twitter)', /\bX posts?\b|\bx\.com\b/g]
];
const TASK = /\bGAR-(\d{1,3})\b/g, SOP = /\bSOP-[A-Z][A-Za-z0-9-]+/g;

function* walk(dir) {
  let ents; try { ents = fs.readdirSync(dir, { withFileTypes: true }); } catch { return; }
  for (const e of ents) {
    const p = path.join(dir, e.name); if (SKIP.test(p)) continue;
    if (e.isDirectory()) yield* walk(p);
    else if (e.isFile() && EXT.test(e.name)) yield p;
  }
}
const cnt = (re, t) => { re.lastIndex = 0; let n = 0; while (re.exec(t)) n++; return n; };
const nodes = new Map(), edges = new Map();
const node = (id, type, label) => { let n = nodes.get(id); if (!n) { n = { id, type, label, weight: 0, files: 0 }; nodes.set(id, n); } return n; };
const edge = (a, b, w) => { if (a === b) return; const k = a < b ? a + '|' + b : b + '|' + a; edges.set(k, (edges.get(k) || 0) + w); };

const totals = { externalEffects: {}, escalations: {}, tone: {}, secretsCountOnly: {} };
for (const g of Object.keys(totals)) for (const k of Object.keys(R[g])) totals[g][k] = 0;
const topFiles = { externalEffects: [], escalations: [], frustration: [] };
const tranches = []; let cur = null, filesRead = 0, bytesRead = 0, skippedLarge = 0, secretFiles = 0;
const t0 = Date.now(); const maxB = opt.maxMB * 1048576;
function newTranche() { cur = { tranche: tranches.length + 1, files: 0, bytes: 0, externalEffects: 0, escalations: 0, toneHits: 0, entityHits: 0, firstFile: null, lastFile: null }; tranches.push(cur); }
newTranche();
for (const root of roots) for (const f of walk(root)) {
  let st; try { st = fs.statSync(f); } catch { continue; }
  if (st.size > maxB) { skippedLarge++; continue; }
  let t; try { t = fs.readFileSync(f, 'utf8'); } catch { continue; }
  if (cur.files >= opt.tranche) newTranche();
  cur.files++; cur.bytes += st.size; cur.firstFile = cur.firstFile || f; cur.lastFile = f; filesRead++; bytesRead += st.size;
  const fileHits = { ee: 0, es: 0, fr: 0 };
  for (const g of Object.keys(totals)) for (const [k, re] of Object.entries(R[g])) {
    const n = cnt(re, t); if (!n) continue; totals[g][k] += n;
    if (g === 'externalEffects') { cur.externalEffects += n; fileHits.ee += n; node('effect:' + k, 'effect', k.replace(/_/g, ' ')).weight += n; }
    if (g === 'escalations') { cur.escalations += n; fileHits.es += n; }
    if (g === 'tone') { cur.toneHits += n; if (k === 'frustration') fileHits.fr += n; }
    if (g === 'secretsCountOnly') secretFiles++;
  }
  const present = [];
  for (const [type, label, re] of ENT) { const n = cnt(re, t); if (n) { const id = type + ':' + label; const nd = node(id, type, label); nd.weight += n; nd.files++; present.push(id); cur.entityHits += n; } }
  const tasks = new Set(); TASK.lastIndex = 0; let m; while ((m = TASK.exec(t))) tasks.add('GAR-' + m[1]);
  for (const g of tasks) { const nd = node('task:' + g, 'task', g); nd.weight++; nd.files++; present.push('task:' + g); }
  const sops = new Set(t.match(SOP) || []); for (const s of sops) { const nd = node('sop:' + s, 'sop', s); nd.weight++; nd.files++; present.push('sop:' + s); }
  for (const [k, re] of Object.entries(R.externalEffects)) { re.lastIndex = 0; if (re.test(t)) present.push('effect:' + k); }
  const P = [...new Set(present)].slice(0, 60);
  for (let i = 0; i < P.length; i++) for (let j = i + 1; j < P.length; j++) edge(P[i], P[j], 1);
  const rel = f;
  if (fileHits.ee) topFiles.externalEffects.push([rel, fileHits.ee]);
  if (fileHits.es) topFiles.escalations.push([rel, fileHits.es]);
  if (fileHits.fr) topFiles.frustration.push([rel, fileHits.fr]);
  if (filesRead % 20000 === 0) process.stderr.write(`[graphify] ${filesRead} files, tranche ${cur.tranche}, ${(bytesRead / 1e6).toFixed(0)} MB, ${((Date.now() - t0) / 1000).toFixed(0)}s\n`);
}
for (const k of Object.keys(topFiles)) topFiles[k] = topFiles[k].sort((a, b) => b[1] - a[1]).slice(0, 25).map(([file, hits]) => ({ file, hits }));
// prune graph: keep edges with weight >= 2 for readability
const E = [...edges].filter(([, w]) => w >= 2).map(([k, w]) => { const [source, target] = k.split('|'); return { source, target, weight: w }; }).sort((a, b) => b.weight - a.weight);
const N = [...nodes.values()].sort((a, b) => b.weight - a.weight);
const now = new Date();
const meta = { generatedAt: now.toISOString(), generatedAtET: now.toLocaleString('en-US', { timeZone: 'America/Detroit' }) + ' ET', generator: '00-Olympus/analyzer/tranched-graphify.js', roots, trancheSize: opt.tranche, maxFileMB: opt.maxMB, readOnly: true, privacy: 'counts and paths only; no matched text stored; secret patterns are counted, never captured' };
fs.mkdirSync(opt.out, { recursive: true });
fs.writeFileSync(path.join(opt.out, 'olympus-graph.json'), JSON.stringify({ meta, nodes: N, edges: E }, null, 1));
const toneTotal = Object.values(totals.tone).reduce((a, b) => a + b, 0) || 1;
const analysis = {
  meta,
  summary: { filesRead, bytesRead, mbRead: +(bytesRead / 1e6).toFixed(1), skippedLargeFiles: skippedLarge, tranches: tranches.length, seconds: +((Date.now() - t0) / 1000).toFixed(1),
    externalEffects: Object.values(totals.externalEffects).reduce((a, b) => a + b, 0), escalations: Object.values(totals.escalations).reduce((a, b) => a + b, 0), nodes: N.length, edges: E.length,
    filesWithSecretPatterns: secretFiles },
  externalEffects: totals.externalEffects, escalations: totals.escalations,
  tone: totals.tone, tonePct: Object.fromEntries(Object.entries(totals.tone).map(([k, v]) => [k, +(100 * v / toneTotal).toFixed(1)])),
  secretPatternsCountOnly: totals.secretsCountOnly,
  topEntities: N.slice(0, 40).map(n => ({ id: n.id, weight: n.weight, files: n.files })),
  topFiles, tranches
};
fs.writeFileSync(path.join(opt.out, 'olympus-analysis.json'), JSON.stringify(analysis, null, 1));
// Mermaid
const top = new Set(N.slice(0, 40).map(n => n.id)); const mid = id => id.replace(/[^A-Za-z0-9]/g, '_');
let mmd = 'graph LR\n'; for (const n of N.slice(0, 40)) mmd += `  ${mid(n.id)}["${n.label.replace(/"/g, "'")} (${n.type})"]\n`;
for (const e of E.filter(e => top.has(e.source) && top.has(e.target)).slice(0, 120)) mmd += `  ${mid(e.source)} ---|${e.weight}| ${mid(e.target)}\n`;
fs.writeFileSync(path.join(opt.out, 'olympus-graph.mmd'), mmd);
// Self-contained SVG/HTML (circular layout by type)
const TN = N.slice(0, 60), W = 1000, H = 1000, pos = {}; TN.forEach((n, i) => { const a = 2 * Math.PI * i / TN.length; pos[n.id] = [W / 2 + Math.cos(a) * 400, H / 2 + Math.sin(a) * 400]; });
const col = { host: '#4cd295', device: '#4cd295', app: '#f2c94c', task: '#7aa2ff', sop: '#c792ea', effect: '#ff9e64', agent: '#ff6b6b' };
const maxW = Math.max(1, ...E.map(e => e.weight));
let svg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${H}" style="background:#0c0f1b">`;
for (const e of E) if (pos[e.source] && pos[e.target]) svg += `<line x1="${pos[e.source][0].toFixed(0)}" y1="${pos[e.source][1].toFixed(0)}" x2="${pos[e.target][0].toFixed(0)}" y2="${pos[e.target][1].toFixed(0)}" stroke="#7aa2ff" stroke-opacity="${(0.05 + 0.6 * e.weight / maxW).toFixed(2)}"><title>${e.source} — ${e.target}: ${e.weight}</title></line>`;
for (const n of TN) { const [x, y] = pos[n.id]; svg += `<g><circle cx="${x.toFixed(0)}" cy="${y.toFixed(0)}" r="${(4 + Math.min(14, Math.sqrt(n.weight) / 3)).toFixed(1)}" fill="${col[n.type] || '#aaa'}"><title>${n.id} weight ${n.weight}, files ${n.files}</title></circle><text x="${(x + 10).toFixed(0)}" y="${(y + 4).toFixed(0)}" fill="#e9ecf5" font-size="13" font-family="sans-serif">${n.label.replace(/[<&]/g, '')}</text></g>`; }
svg += '</svg>';
fs.writeFileSync(path.join(opt.out, 'olympus-graph.html'), `<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Olympus graphify</title><body style="margin:0;background:#0f1220;color:#e9ecf5;font-family:-apple-system,sans-serif"><h3 style="margin:10px">00-Olympus graphify · ${meta.generatedAtET} · ${N.length} nodes / ${E.length} edges · ${filesRead} files in ${tranches.length} tranches</h3><p style="margin:10px;color:#9aa3bf">Hover a node or edge for counts. Colors: host/device green, app gold, task blue, SOP violet, external effect orange, agent red.</p>${svg}</body>`);
console.log(JSON.stringify(analysis.summary));
