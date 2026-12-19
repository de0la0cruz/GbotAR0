'use strict';

// Runtime checks execute the actual application script in a deliberately minimal
// simulated DOM. This is not a browser, a rendering test, or a browser Web Crypto
// compatibility test. No decrypted source contents or phrases are logged.
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const assert = require('node:assert/strict');
const { webcrypto, createHash } = require('node:crypto');
const { setTimeout: delay } = require('node:timers/promises');

const root = __dirname;
const htmlPath = path.join(root, 'AGNG2_TET_HOLO/index.html');
const html = fs.readFileSync(htmlPath, 'utf8');
const qaSource = fs.readFileSync(path.join(root, 'qa-vault.js'), 'utf8');
const phrase = 'qa-only-archive-test-2026';
const appScripts = [...html.matchAll(/<script\b([^>]*)>([\s\S]*?)<\/script>/gi)]
  .filter(m => !/\bsrc\s*=/.test(m[1])).map(m => m[2]);
assert(appScripts.length, 'Inline application script must exist');

class EventTarget {
  constructor() { this.listeners = new Map(); }
  addEventListener(name, handler) {
    if (!this.listeners.has(name)) this.listeners.set(name, []);
    this.listeners.get(name).push(handler);
  }
  removeEventListener(name, handler) {
    this.listeners.set(name, (this.listeners.get(name) || []).filter(h => h !== handler));
  }
  async fire(name, props = {}) {
    const event = { type: name, target: this, defaultPrevented: false,
      preventDefault() { this.defaultPrevented = true; }, ...props };
    for (const handler of this.listeners.get(name) || []) await handler(event);
    return event;
  }
}

const blobURLs = new Map();
const downloads = [];
let clock = 1000;
let nextFrame = null;
const canvasContext = new Proxy({}, { get: (obj, key) => key in obj ? obj[key] : () => {},
  set: (obj, key, value) => { obj[key] = value; return true; } });
class Element extends EventTarget {
  constructor(tagName = 'div') {
    super(); this.tagName = tagName.toUpperCase(); this.children = [];
    this._text = ''; this.value = ''; this.disabled = false; this.hidden = false;
    this.open = false; this.files = []; this.style = {}; this.dataset = {};
    this.attributes = {}; this.className = ''; this.parentElement = null;
  }
  set textContent(value) { this._text = String(value); this.children = []; }
  get textContent() { return this._text + this.children.map(c => c.textContent).join(''); }
  set innerHTML(_value) { throw Error('Unexpected innerHTML sink: review untrusted rendering'); }
  append(...children) { for (const child of children) { child.parentElement = this; this.children.push(child); } }
  appendChild(child) { this.append(child); return child; }
  replaceChildren(...children) { this._text = ''; this.children = []; this.append(...children); }
  setAttribute(name, value) { this.attributes[name] = String(value); }
  getAttribute(name) { return this.attributes[name] ?? null; }
  showModal() { this.open = true; }
  close() { this.open = false; }
  focus() {}
  remove() { if (this.parentElement) this.parentElement.children = this.parentElement.children.filter(c => c !== this); }
  click() { if (this.tagName === 'A') downloads.push({ filename: this.download, blob: blobURLs.get(this.href) }); else return this.fire('click'); }
  getContext() { return canvasContext; }
  getBoundingClientRect() { return { width: 760, height: 390 }; }
  setPointerCapture() {}
}

const elements = new Map();
for (const match of html.matchAll(/<([a-z][a-z0-9]*)\b([^>]*\bid="([^"]+)"[^>]*)>/gi)) {
  const el = new Element(match[1]); el.id = match[3];
  el.disabled = /\bdisabled(?:\s|=|$)/.test(match[2]);
  el.hidden = /\bhidden(?:\s|=|$)/.test(match[2]);
  elements.set(el.id, el);
}
const modes = [...html.matchAll(/data-mode="([^"]+)"/g)].map(m => {
  const el = new Element('button'); el.dataset.mode = m[1]; return el;
});
const doc = new EventTarget();
doc.getElementById = id => { assert(elements.has(id), `Missing simulated element: ${id}`); return elements.get(id); };
doc.createElement = tag => new Element(tag);
doc.querySelectorAll = selector => { assert.equal(selector, '[data-mode]'); return modes; };
doc.body = new Element('body');
doc.documentElement = { lang: 'en' };
doc.hidden = false;
const winEvents = new EventTarget();
const speech = new EventTarget();
speech.cancel = () => {};
speech.getVoices = () => [{ name: 'Simulated local voice', lang: 'en-US', localService: true, default: true }];
speech.speak = () => {};
const context = {
  console, document: doc, crypto: webcrypto, TextEncoder, TextDecoder,
  Uint8Array, ArrayBuffer, Blob, atob, btoa, performance: { now: () => clock },
  setTimeout: () => 1, clearTimeout: () => {},
  requestAnimationFrame: fn => { nextFrame = fn; return 1; }, cancelAnimationFrame: () => {},
  ResizeObserver: class { constructor(fn) { this.fn = fn; } observe() { this.fn(); } disconnect() {} },
  devicePixelRatio: 1, matchMedia: () => ({ matches: false, addEventListener() {} }),
  speechSynthesis: speech, SpeechSynthesisUtterance: class { constructor(text) { this.text = text; } },
  URL: { createObjectURL(blob) { const url = `blob:test-${blobURLs.size}`; blobURLs.set(url, blob); return url; }, revokeObjectURL(url) { blobURLs.delete(url); } },
  addEventListener: winEvents.addEventListener.bind(winEvents),
  removeEventListener: winEvents.removeEventListener.bind(winEvents),
  confirm: () => true,
  location: { protocol: 'file:', hostname: '' }, isSecureContext: true,
};
context.window = context;
context.globalThis = context;
vm.createContext(context);
vm.runInContext(qaSource, context, { filename: 'qa-vault.js' });
for (const script of appScripts) vm.runInContext(script, context, { filename: htmlPath });
const $ = id => doc.getElementById(id);

async function until(predicate, description) {
  const deadline = Date.now() + 12000;
  while (!predicate()) { if (Date.now() > deadline) throw Error(`Timed out: ${description}; message=${$('unlockMessage').textContent}`); await delay(10); }
}
async function unlockWith(p) {
  $('passphrase').value = p;
  await $('unlockForm').fire('submit');
  await until(() => !$('unlockButton').disabled, 'unlock completion');
}
async function decryptEnvelope(envelope, p) {
  const raw = await webcrypto.subtle.importKey('raw', new TextEncoder().encode(p), 'PBKDF2', false, ['deriveKey']);
  const key = await webcrypto.subtle.deriveKey({ name: 'PBKDF2', hash: 'SHA-256', salt: Buffer.from(envelope.salt, 'base64'), iterations: envelope.iterations }, raw, { name: 'AES-GCM', length: 256 }, false, ['decrypt']);
  const bytes = await webcrypto.subtle.decrypt({ name: 'AES-GCM', iv: Buffer.from(envelope.iv, 'base64') }, key, Buffer.from(envelope.ciphertext, 'base64'));
  return JSON.parse(new TextDecoder().decode(bytes));
}
function assertLocked() {
  assert.equal($('count').textContent, 'Locked');
  assert.equal($('unlockPanel').hidden, false);
  assert.equal($('search').disabled, true);
  assert.equal($('search').value, '');
  assert.equal($('passphrase').value, '');
  assert.equal($('exportPhrase').value, '');
  assert.equal($('readerTitle').textContent, 'Every source keeps its own voice.');
  assert.equal($('readerText').textContent, 'The visual field is a way to explore. The source text is where the record lives.');
  assert.equal($('sourceList').textContent, 'Your sources will appear here.');
  assert.equal($('scope').textContent, 'The archive’s scope becomes visible after unlocking. No device-wide source inventory is implied.');
  assert.equal($('exportDialog').open, false);
  assert.equal($('playButton').disabled, true);
  assert.equal($('lockButton').disabled, true);
}

(async () => {
  const baseline = await decryptEnvelope(context.AGNG_VAULT, phrase);
  assert.equal(baseline.documents.length, 29);
  await unlockWith('incorrect-test-phrase');
  assert.equal($('count').textContent, 'Locked');
  assert.match($('unlockMessage').textContent, /incorrect|damaged/i);
  console.log('PASS wrong phrase rejected without exposing documents');

  await unlockWith(phrase);
  assert.equal($('count').textContent, '29 sources');
  assert.equal($('sourceList').children.length, 29);
  assert.equal($('readerTitle').textContent, baseline.documents[0].title);
  assert.equal($('passphrase').value, '');
  console.log('PASS correct QA phrase unlocks 29 sources and clears phrase input');

  const query = baseline.documents[0].title;
  $('search').value = query; await $('search').fire('input');
  const expected = baseline.documents.filter(d => `${d.title}\n${d.text || ''}`.toLocaleLowerCase().includes(query.toLocaleLowerCase().trim())).length;
  assert.equal($('sourceList').children.length, expected);
  $('search').value = '__no_document_matches_this_qa_query__'; await $('search').fire('input');
  assert.equal($('sourceList').textContent, 'No sources match this phrase.');
  $('search').value = ''; await $('search').fire('input');
  console.log('PASS title/content search filters sources and handles zero results');

  await $('playButton').fire('click');
  assert.match($('playButton').textContent, /Pause/);
  assert.equal($('motionState').textContent, 'Tour in motion');
  await $('nextButton').fire('click');
  assert.equal($('readerTitle').textContent, baseline.documents[1].title);
  assert.equal($('tourPosition').textContent, '2 / 29');
  clock += 10001; const frame = nextFrame; frame(clock);
  assert.equal($('readerTitle').textContent, baseline.documents[2].title);
  await $('playButton').fire('click');
  assert.match($('playButton').textContent, /Play/);
  assert.equal($('motionState').textContent, 'At rest');
  assert.equal($('progress').style.width, '0%');
  console.log('PASS Play/Pause, manual next source, and timed tour advance');

  await $('exportButton').fire('click');
  assert.equal($('exportDialog').open, true);
  assert.equal($('exportPhrase').value, '');
  await $('confirmExport').fire('click');
  assert.equal(downloads.length, 1);
  assert.equal(downloads[0].filename, 'AGNG_TET_Archive.agng');
  const exportedText = await downloads[0].blob.text();
  const envelope = JSON.parse(exportedText);
  assert.equal(envelope.format, 'AGNG-TET-VAULT-1');
  assert.equal(envelope.kdf, 'PBKDF2-SHA256');
  assert.equal(envelope.iterations, 310000);
  assert.equal(Buffer.from(envelope.salt, 'base64').length, 16);
  assert.equal(Buffer.from(envelope.iv, 'base64').length, 12);
  assert.notEqual(envelope.salt, context.AGNG_VAULT.salt);
  assert.notEqual(envelope.iv, context.AGNG_VAULT.iv);
  const exportedData = await decryptEnvelope(envelope, phrase);
  assert.equal(exportedData.documents.length, 29);
  for (const key of Object.keys(baseline).filter(key => key !== 'documents')) assert.deepEqual(exportedData[key], baseline[key], `Root metadata field ${key}`);
  for (let i = 0; i < 29; i++) {
    const a = baseline.documents[i], b = exportedData.documents[i];
    for (const key of ['title', 'text', 'bytesBase64', 'sha256']) assert.equal(b[key], a[key], `Roundtrip field ${key}, source ${i + 1}`);
    if (typeof a.filename === 'string') assert.equal(b.filename, a.filename, `Original filename, source ${i + 1}`);
    if (a.bytesBase64) assert.deepEqual(Buffer.from(b.bytesBase64, 'base64'), Buffer.from(a.bytesBase64, 'base64'));
  }
  console.log('PASS encrypted export uses PBKDF2-SHA256/310000 + AES-256-GCM; all 29 originals roundtrip byte-for-byte');

  $('search').value = 'private query';
  $('exportPhrase').value = 'private draft';
  await $('lockButton').fire('click');
  assertLocked();
  console.log('PASS Lock clears source DOM, search, phrase fields, and interactive state');

  $('vaultFile').files = [{ name: 'roundtrip.agng', size: Buffer.byteLength(exportedText), text: async () => exportedText }];
  await $('vaultFile').fire('change');
  await unlockWith(phrase);
  assert.equal($('count').textContent, '29 sources');
  assert.equal($('readerTitle').textContent, baseline.documents[0].title);
  console.log('PASS downloaded encrypted envelope reimports and unlocks all 29 sources');

  await $('exportButton').fire('click');
  $('exportPhrase').value = 'private draft to clear';
  $('search').value = 'private query to clear';
  await winEvents.fire('pagehide', { persisted: true });
  assertLocked();
  console.log('PASS pagehide clears DOM/session state and closes export dialog');
  console.log(`APP_SHA256 ${createHash('sha256').update(html).digest('hex')}`);
  console.log('LIMITATION: simulated DOM/canvas + Node Web Crypto; no browser rendering, native downloads, speech engines, or browser secure-context compatibility tested.');
})().catch(err => { console.error('FAIL', err.stack); process.exitCode = 1; });
