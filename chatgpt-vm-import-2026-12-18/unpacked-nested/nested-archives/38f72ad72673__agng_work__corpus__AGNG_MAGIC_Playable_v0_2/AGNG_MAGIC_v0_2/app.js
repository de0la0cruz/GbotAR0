'use strict';
(() => {
  const $ = id => document.getElementById(id);
  const enc = new TextEncoder(), dec = new TextDecoder('utf-8');
  const MAGIC = 'AGNG-HOLO-VAULT', AAD = enc.encode('AGNG-HOLO-VAULT|1');
  const ITERATIONS = 600000, MiB = 1024 * 1024;
  const MAX_FILE = 25 * MiB, MAX_TOTAL = 100 * MiB, MAX_FILES = 2500, MAX_JSON = 200 * MiB;
  const TEXT_EXT = /\.(txt|md|json|csv|tsv|log|yaml|yml|xml|html|htm|svg|sha256|py|js|css)$/i;
  const LENSES = [
    ['Time', 'time'], ['Place', 'place'], ['Embodiment', 'body'], ['Affect', 'feeling'],
    ['Attention', 'attention'], ['Association', 'association'], ['Evidence', 'evidence'],
    ['Custody', 'custody'], ['Agency', 'action'], ['Revision', 'revision'], ['Possibility', 'possibility']
  ];
  const PROMPTS = [
    ['ATTENTION', 'What appeared—and what does it establish?', 'attention'],
    ['CUSTODY', 'What can be cared for without being possessed?', 'custody'],
    ['GOODNESS', 'What deserves support, and who bears its cost?', 'good'],
    ['MEMORY', 'What can remain without continuing to command?', 'memory'],
    ['EVIDENCE', 'What would allow this interpretation to be corrected?', 'evidence'],
    ['RETURN', 'What is enough for this contribution?', 'return']
  ];
  let envelope = window.AGNG_SEALED_VAULT || null;
  let vault = null, vaultKey = null, keySalt = null, selectedId = null, dirty = false, demoMode = false;
  let busy = false, activeView = 'brain', textCache = new Map(), lastActivity = Date.now();
  let currentResults = [];
  const size = n => n >= MiB ? `${(n / MiB).toFixed(1)} MB` : n >= 1024 ? `${(n / 1024).toFixed(1)} KB` : `${n} B`;
  const setText = (id, text) => { $(id).textContent = text; };
  function status(text, error = false) { setText('app-status', text); $('app-status').classList.toggle('error', error); }
  function lockStatus(text, error = false) { setText('unlock-status', text); $('unlock-status').classList.toggle('error', error); }
  function element(tag, cls, text) { const el = document.createElement(tag); if (cls) el.className = cls; if (text !== undefined) el.textContent = text; return el; }
  function bytesTo64(bytes) { let s = ''; for (let i = 0; i < bytes.length; i += 32768) s += String.fromCharCode(...bytes.subarray(i, i + 32768)); return btoa(s); }
  function from64(s) { if (typeof s !== 'string' || s.length > MAX_JSON * 1.4) throw new Error('Encoded field exceeds its limit.'); const x = atob(s); const b = new Uint8Array(x.length); for (let i = 0; i < x.length; i++) b[i] = x.charCodeAt(i); return b; }
  async function digest(bytes) { return Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256', bytes))).map(x => x.toString(16).padStart(2, '0')).join(''); }
  async function streamBytes(stream, max) {
    const reader = stream.getReader(), pieces = []; let total = 0;
    try { while (true) { const {done, value} = await reader.read(); if (done) break; total += value.length; if (total > max) { await reader.cancel(); throw new Error('Expanded data exceeds the workspace limit.'); } pieces.push(value); } }
    finally { reader.releaseLock(); }
    const result = new Uint8Array(total); let p = 0; for (const x of pieces) { result.set(x, p); p += x.length; } return result;
  }
  async function compress(bytes) { return streamBytes(new Blob([bytes]).stream().pipeThrough(new CompressionStream('gzip')), MAX_JSON); }
  async function decompress(bytes) { return streamBytes(new Blob([bytes]).stream().pipeThrough(new DecompressionStream('gzip')), MAX_JSON); }
  async function derive(pass, salt) {
    const material = await crypto.subtle.importKey('raw', enc.encode(pass), 'PBKDF2', false, ['deriveKey']);
    return crypto.subtle.deriveKey({name:'PBKDF2',salt,iterations:ITERATIONS,hash:'SHA-256'}, material, {name:'AES-GCM',length:256}, false, ['encrypt','decrypt']);
  }
  function validateEnvelope(v) {
    if (!v || v.format !== MAGIC || v.version !== 1 || v.cipher !== 'AES-256-GCM' || v.kdf !== 'PBKDF2-HMAC-SHA256' || v.iterations !== ITERATIONS || v.compression !== 'gzip') throw new Error('Unsupported vault format.');
    if (typeof v.ciphertext !== 'string' || v.ciphertext.length > 180 * MiB || from64(v.salt).length !== 16 || from64(v.iv).length !== 12) throw new Error('Malformed vault header.');
  }
  function validPath(s) { return typeof s === 'string' && s.length > 0 && s.length <= 2048 && !s.startsWith('/') && !s.includes('\0') && !s.split(/[\\/]/).includes('..'); }
  function validateVault(v) {
    if (!v || v.schema !== 'agng-holo-archive-v1' || !Array.isArray(v.files) || v.files.length > MAX_FILES) throw new Error('Invalid or oversized archive.');
    const ids = new Set(); let total = 0;
    for (const f of v.files) {
      if (!f || typeof f.id !== 'string' || ids.has(f.id) || !validPath(f.name) || typeof f.data_b64 !== 'string' || !/^[a-f0-9]{64}$/.test(f.sha256) || !Number.isSafeInteger(f.bytes) || f.bytes < 0 || f.bytes > MAX_FILE) throw new Error('Invalid file record.');
      const raw = from64(f.data_b64); if (raw.length !== f.bytes) throw new Error('File length mismatch.');
      total += f.bytes; ids.add(f.id);
    }
    if (total > MAX_TOTAL) throw new Error('Archive exceeds 100 MiB of original data.');
    if (!Array.isArray(v.notes)) v.notes = [];
    if (v.notes.length > 10000 || v.notes.some(n => typeof n.id !== 'string' || typeof n.title !== 'string' || typeof n.body !== 'string' || n.body.length > 200000)) throw new Error('Invalid notes.');
    if (!v.provenance || typeof v.provenance !== 'object') v.provenance = {};
    return v;
  }
  async function seal(v, key, salt) {
    const bytes = enc.encode(JSON.stringify(v)); if (bytes.length > MAX_JSON) throw new Error('Workspace JSON exceeds limit.');
    const packed = await compress(bytes), iv = crypto.getRandomValues(new Uint8Array(12));
    const ciphertext = new Uint8Array(await crypto.subtle.encrypt({name:'AES-GCM',iv,additionalData:AAD,tagLength:128},key,packed));
    return {format:MAGIC,version:1,cipher:'AES-256-GCM',kdf:'PBKDF2-HMAC-SHA256',iterations:ITERATIONS,compression:'gzip',salt:bytesTo64(salt),iv:bytesTo64(iv),ciphertext:bytesTo64(ciphertext)};
  }
  async function unseal(v, pass) {
    validateEnvelope(v); const salt = from64(v.salt), key = await derive(pass, salt);
    const packed = new Uint8Array(await crypto.subtle.decrypt({name:'AES-GCM',iv:from64(v.iv),additionalData:AAD,tagLength:128}, key, from64(v.ciphertext)));
    return {data:validateVault(JSON.parse(dec.decode(await decompress(packed)))),key,salt};
  }
  function textFor(f) { if (!TEXT_EXT.test(f.name)) return null; if (!textCache.has(f.id)) textCache.set(f.id,dec.decode(from64(f.data_b64))); return textCache.get(f.id); }
  function markDirty() { dirty = true; updateSaveState(); }
  function updateSaveState() { setText('save-state', demoMode ? 'Sample · not your archive' : dirty ? 'Export to keep changes' : 'Snapshot loaded'); $('save-state').classList.toggle('dirty',dirty || demoMode); }
  function updateCounts() { setText('file-count',vault.files.length.toLocaleString()); setText('total-size',size(vault.files.reduce((n,f)=>n+f.bytes,0))); setText('note-count',vault.notes.length); updateSaveState(); }
  function enterWorkspace() {
    $('unlock-key').value = ''; $('unlock-key').type = 'password'; setText('show-key','Show');
    $('lock-screen').classList.add('hidden'); $('workspace').classList.remove('hidden');
    $('library-search').value = ''; $('inquiry-query').value = ''; $('category-filter').value = 'all';
    textCache.clear(); selectedId = null; currentResults = [];
    $('note-title').value = vault.draft?.title || ''; $('note-body').value = vault.draft?.body || '';
    updateCounts(); renderLibrary(); renderNotes(); renderProvenance(); switchView('brain');
    status(demoMode ? 'Sample only. None of your encrypted files is open.' : 'Archive unlocked in browser memory. No content is sent unless you explicitly enable and invoke local inference.');
    lastActivity = Date.now();
    window.dispatchEvent(new Event('agng-unlocked'));
  }
  async function unlock() {
    if (busy) return;
    if (!window.crypto?.subtle || !window.DecompressionStream) { lockStatus('Use a current browser with Web Crypto and Compression Streams. Open locally in Chrome, Edge or Safari; do not use a static Files preview.',true); return; }
    const pass = $('unlock-key').value; if (!pass) { lockStatus('Enter your archive key first.',true); return; }
    busy = true; $('unlock').disabled = true; lockStatus('Unlocking locally…');
    try { const r = await unseal(envelope,pass); vault = r.data; vaultKey = r.key; keySalt = r.salt; demoMode = false; enterWorkspace(); }
    catch (e) { lockStatus(e.message.includes('limit') || e.message.includes('format') || e.message.includes('Malformed') ? e.message : 'Could not unlock. The key is incorrect or the archive is altered.',true); }
    finally { busy = false; $('unlock').disabled = false; }
  }
  async function lockArchive() {
    if (!vault || busy) return;
    window.dispatchEvent(new Event('agng-locking'));
    if (demoMode) { vault = null; }
    else {
      busy = true;
      try {
        const draft = {title:$('note-title').value,body:$('note-body').value};
        if (draft.title || draft.body) { vault.draft = draft; markDirty(); } else delete vault.draft;
        envelope = await seal(vault,vaultKey,keySalt);
      } catch (e) { status('Could not safely lock: '+e.message,true); busy=false; return; }
      vault = null; busy = false;
    }
    vaultKey = null; keySalt = null; textCache.clear(); selectedId = null; currentResults = []; stopOrbit();
    ['file-list','reader-text','reader-title','reader-meta','passage-results','note-list','verification-output','provenance-summary'].forEach(id => $(id).replaceChildren());
    $('note-title').value=''; $('note-body').value=''; $('library-search').value=''; $('inquiry-query').value='';
    $('workspace').classList.add('hidden'); $('lock-screen').classList.remove('hidden');
    lockStatus(dirty && !demoMode ? 'Locked in memory. Changes are not on disk until you unlock and export.' : 'Archive locked. Use your key to return.');
    demoMode = false; $('unlock-key').focus();
  }
  function switchView(view) {
    activeView=view; document.querySelectorAll('.view').forEach(x=>x.classList.toggle('hidden',x.id !== 'view-'+view));
    document.querySelectorAll('.nav').forEach(x=>{const on=x.dataset.view===view;x.classList.toggle('active',on);if(on)x.setAttribute('aria-current','page');else x.removeAttribute('aria-current');});
    setText('current-view',({brain:'HOLOBRAIN',world:'HOLOWORLD',inquiry:'HOLOGOD / INQUIRY',journal:'JOURNAL',custody:'CUSTODY',magic:'MAGIC / BOUNDED ESSAYS'})[view]);
    if (view !== 'brain') stopOrbit(); else requestAnimationFrame(draw);
  }
  function renderLibrary() {
    if (!vault) return; const query=$('library-search').value.toLocaleLowerCase().trim(),cat=$('category-filter').value;
    const list=$('file-list'); list.replaceChildren();
    if(cat==='notes'){
      const notes=vault.notes.filter(n=>(n.title+' '+n.body).toLocaleLowerCase().includes(query));setText('results-count',notes.length+' notes');
      notes.forEach(n=>{const b=element('button','file-row');b.append(element('strong','',n.title),element('small','','USER NOTE · '+n.created));b.addEventListener('click',()=>showNote(n));list.append(b);});
      if(!notes.length) list.append(element('p','empty','No saved notes match.'));return;
    }
    const matches=vault.files.filter(f=> (cat==='all'|| (cat==='text'&&TEXT_EXT.test(f.name)) || (cat==='binary'&&!TEXT_EXT.test(f.name))) && (!query || f.name.toLocaleLowerCase().includes(query) || (textFor(f)||'').toLocaleLowerCase().includes(query)));
    setText('results-count',matches.length+' files');
    for(const f of matches){const b=element('button','file-row'+(f.id===selectedId?' selected':''));b.dataset.fileId=f.id;b.append(element('strong','',f.name),element('small','',`${size(f.bytes)} · ${TEXT_EXT.test(f.name)?'TEXT':'ATTACHMENT'} · ${f.sha256.slice(0,10)}`));b.addEventListener('click',()=>openFile(f.id));list.append(b);}
    if(!matches.length)list.append(element('p','empty','No matches. A missing match does not establish that the concept is absent.'));
  }
  function openFile(id,line=null) {
    const f=vault.files.find(x=>x.id===id);if(!f)return;selectedId=id;switchView('world');
    setText('reader-title',f.name);setText('reader-meta',`${size(f.bytes)} | SHA-256 ${f.sha256} | Captured artifact; admission not established`);
    const text=textFor(f);setText('reader-text',text===null?'Binary attachment preserved as original bytes. Use “Download original” to open it with an appropriate local application. This viewer does not execute or render embedded content.':text);
    $('download-original').disabled=false;renderLibrary();
    $('reader-text').scrollTop=line?Math.max(0,(line-3)*21.6):0;
    if(line) status(`Source match: ${f.name}, LF line ${line}. Original text is unchanged.`);
  }
  function showNote(n){selectedId=null;switchView('world');setText('reader-title',n.title);setText('reader-meta','User-created note | '+n.created+' | Not a source admission');setText('reader-text',n.body);$('download-original').disabled=true;}
  function download(data,name,type='application/json') {const url=URL.createObjectURL(new Blob([data],{type})),a=document.createElement('a');a.href=url;a.download=name;a.rel='noopener';a.click();setTimeout(()=>URL.revokeObjectURL(url),10000);}
  function cleanName(n){return n.split(/[\\/]/).pop().replace(/[\x00-\x1f<>:"|?*]/g,'_').slice(0,180)||'document';}
  function safeImportName(path){
    const bits=path.replace(/\\/g,'/').split('/');
    if(!validPath(path)||bits.some(x=>x.startsWith('.')||['node_modules','venv','__pycache__','credentials','secrets'].includes(x.toLowerCase())))return false;
    return !/^(id_rsa|id_ed25519|id_ecdsa|credentials.*|secrets?.*|.*recovery[_ -]?key.*)$/i.test(bits.at(-1))&&!/\.(pem|key|p12|pfx|keychain)$/i.test(path);
  }
  async function importFiles(fileList){
    if(!vault||busy)return;busy=true;let added=0,skipped=0,total=vault.files.reduce((s,f)=>s+f.bytes,0);const pairs=new Set(vault.files.map(f=>f.name+'|'+f.sha256));
    try{
      for(const f of Array.from(fileList)){
        const name=f.webkitRelativePath||f.name;
        if(!safeImportName(name)||f.size>MAX_FILE||total+f.size>MAX_TOTAL||vault.files.length>=MAX_FILES){skipped++;continue;}
        const bytes=new Uint8Array(await f.arrayBuffer()),sha=await digest(bytes);
        if(pairs.has(name+'|'+sha)){skipped++;continue;}
        vault.files.push({id:crypto.randomUUID(),name,bytes:bytes.length,sha256:sha,data_b64:bytesTo64(bytes),source_kind:'owner_selected_import',captured_at:new Date().toISOString(),admission:'NOT_ESTABLISHED'});total+=bytes.length;added++;pairs.add(name+'|'+sha);
      }
      if(added)markDirty();updateCounts();renderLibrary();renderProvenance();status(`${added} file(s) added; ${skipped} skipped (duplicate, excluded path or size/count limit). Export an encrypted copy to keep additions.`);
    }catch(e){if(added)markDirty();status('Import stopped: '+e.message,true);updateCounts();renderLibrary();}
    finally{busy=false;$('file-input').value='';$('folder-input').value='';}
  }
  function renderNotes(){if(!vault)return;const list=$('note-list');list.replaceChildren();setText('note-count',vault.notes.length);if(!vault.notes.length){list.append(element('p','empty','No notes yet. A note begins only when you choose to add one.'));return;}
    vault.notes.slice().reverse().forEach(n=>{const card=element('article','note-card');card.append(element('h4','',n.title),element('small','',n.created),element('p','',n.body.length>220?n.body.slice(0,220)+'…':n.body));const b=element('button','','Read note');b.addEventListener('click',()=>showNote(n));card.append(b);list.append(card);});}
  function saveNote(){if(!vault||busy)return;const body=$('note-body').value.trim();if(!body){status('Write a note before adding it.',true);return;}vault.notes.push({id:crypto.randomUUID(),title:$('note-title').value.trim()||'Untitled note',body,created:new Date().toISOString(),status:'OWNER_NOTE / NOT_ADMITTED'});delete vault.draft;$('note-title').value='';$('note-body').value='';markDirty();renderNotes();updateCounts();status('Note added to this browser session. Export to keep an encrypted copy.');}
  function searchPassages(query){if(!vault)return;const q=query.trim();$('passage-results').replaceChildren();if(q.length<2){status('Enter at least two characters.',true);return;}currentResults=[];const lower=q.toLocaleLowerCase();
    for(const f of vault.files){const text=textFor(f);if(text===null)continue;const lines=text.split('\n');let local=0;for(let i=0;i<lines.length;i++){if(lines[i].toLocaleLowerCase().includes(lower)){currentResults.push({file:f,line:i+1,text:lines.slice(Math.max(0,i-1),Math.min(lines.length,i+2)).join('\n').slice(0,2200)});local++;}if(local>=3||currentResults.length>=30)break;}if(currentResults.length>=30)break;}
    const out=$('passage-results');if(!currentResults.length)out.append(element('p','empty','No literal matches in the current readable files. This is not a semantic search of the full corpus.'));
    currentResults.forEach(r=>{const card=element('article','passage');card.append(element('h3','',r.file.name),element('small','',`LF ${r.line} · ${r.file.sha256.slice(0,12)} · quotation, not endorsement`),element('p','',r.text));const b=element('button','','Read original');b.addEventListener('click',()=>openFile(r.file.id,r.line));card.append(b);out.append(card);});status(`${currentResults.length} bounded literal match(es). Maximum 3 per file, 30 total. No model inference used.`);
  }
  function chooseLens(query){if(!vault)return;$('inquiry-query').value=query;switchView('inquiry');searchPassages(query);}
  function renderProvenance(){if(!vault)return;const p=vault.provenance;setText('provenance-summary',`Snapshot status: ${vault.status || 'NOT_ADMITTED'}\nCaptured files: ${vault.files.length}\nSource boundary: ${p.scope || 'Owner-selected files'}\nNot performed: Mini transfer; Studio transfer; iCloud synchronization; independent security audit; S13/S26 execution; canonical promotion.\nData import and encryption do not make source claims correct. This archive is not a full transcript of this conversation and is not proof that every included file was semantically read.`);}
  async function verifyAll(){if(!vault||busy)return;busy=true;setText('verification-output','Verifying original bytes…');const lines=[];let pass=0;try{for(const f of vault.files){const bytes=from64(f.data_b64),actual=await digest(bytes),ok=actual===f.sha256&&bytes.length===f.bytes;if(ok)pass++;lines.push(`${ok?'MATCH':'MISMATCH'} | ${f.name} | ${actual}`);}setText('verification-output',`${pass}/${vault.files.length} file byte fingerprints match.\nThis is an integrity check, not a semantic or independent audit.\n\n`+lines.join('\n'));status(`Integrity check finished: ${pass}/${vault.files.length} matched.`);}catch(e){status('Verification failed: '+e.message,true);}finally{busy=false;}}
  function openExport(requireNew=false){if(!vault||busy)return;$('export-dialog').dataset.requireNew=requireNew||demoMode?'yes':'no';$('new-password').value='';$('confirm-password').value='';setText('export-error','');setText('export-description',requireNew||demoMode?'Choose a new passphrase of at least 16 characters. A unique longer passphrase is stronger.':'Leave both fields empty to retain the current key, or choose a new passphrase of at least 16 characters.');$('export-dialog').showModal();}
  async function exportVault(event){event.preventDefault();if(busy||!vault)return;const pass=$('new-password').value,confirm=$('confirm-password').value,required=$('export-dialog').dataset.requireNew==='yes';
    if((required||pass)&& (pass.trim().length<16||pass!==confirm)){setText('export-error','Use at least 16 characters and match both fields.');return;}
    if(!pass&&confirm){setText('export-error','Both fields must match.');return;}
    busy=true;$('confirm-export').disabled=true;setText('export-error','Encrypting locally…');
    try{
      const draft={title:$('note-title').value,body:$('note-body').value};if(draft.title||draft.body)vault.draft=draft;else delete vault.draft;
      let salt=keySalt,key=vaultKey;if(pass){salt=crypto.getRandomValues(new Uint8Array(16));key=await derive(pass,salt);}
      const sealed=await seal(vault,key,salt);download(JSON.stringify(sealed),'AGNG_HoloArchive_'+new Date().toISOString().replace(/[:.]/g,'-')+'.agngvault');
      if(!demoMode){envelope=sealed;vaultKey=key;keySalt=salt;}dirty=false;updateSaveState();$('new-password').value='';$('confirm-password').value='';$('export-dialog').close();status('Encrypted download created. Check your Downloads folder; this is not an iCloud sync receipt.');
    }catch(e){setText('export-error','Export failed: '+e.message);}finally{busy=false;$('confirm-export').disabled=false;}
  }
  async function loadVaultFile(f){if(!f)return;if(f.size>180*MiB){lockStatus('Vault file exceeds the size limit.',true);return;}try{const v=JSON.parse(await f.text());validateEnvelope(v);envelope=v;dirty=false;lockStatus('Encrypted vault selected. Enter its passphrase to unlock.');$('unlock-key').focus();}catch(e){lockStatus('Could not read vault: '+e.message,true);}$('vault-input').value='';}
  async function demo(){if(busy)return;const content='AGNG / LOCAL SAMPLE\n\nThe work is a representation, not a person.\n\nAttention can begin a question without certifying an answer.\nCustody preserves a source without owning the life it describes.\nA return can revise what comes next.\n\nGenerated interface sample, not an original corpus quotation.\n';const raw=enc.encode(content);vault={schema:'agng-holo-archive-v1',status:'SYNTHETIC_DEMO / NOT_CANONICAL',files:[{id:'demo-source',name:'A_sample_of_return.txt',bytes:raw.length,sha256:await digest(raw),data_b64:bytesTo64(raw),source_kind:'synthetic_demo'}],notes:[],provenance:{scope:'One generated demonstration file; no encrypted personal sources opened.'}};demoMode=true;dirty=false;vaultKey=null;keySalt=null;enterWorkspace();}
  // Decorative navigation. Coordinates are illustration, not measured anatomy or a physical simulation.
  const canvas=$('constellation'), ctx=canvas.getContext('2d');let phase=.35,playing=false,animation=null,playStarted=0,hitPoints=[],drag=null,lastFrame=0;
  function draw(time=0){if(!vault||activeView!=='brain')return;const rect=canvas.getBoundingClientRect(),w=rect.width,h=rect.height,dpr=Math.min(devicePixelRatio||1,2);if(!w)return;if(canvas.width!==Math.floor(w*dpr)||canvas.height!==Math.floor(h*dpr)){canvas.width=Math.floor(w*dpr);canvas.height=Math.floor(h*dpr);}ctx.setTransform(dpr,0,0,dpr,0,0);ctx.clearRect(0,0,w,h);
    if(playing){phase+=Math.min((time-lastFrame)||16,40)*.00018;if(time-playStarted>90000){stopOrbit();status('Orbit paused after 90 seconds. The archive stays available.');}}lastFrame=time;
    const centerX=w*.5,centerY=h*.5;ctx.strokeStyle='#7188b51a';ctx.lineWidth=.7;
    for(let i=0;i<8;i++){ctx.beginPath();ctx.ellipse(centerX,centerY,Math.max(3,Math.min(w*.46,400)-i*22),Math.max(3,h*.41-i*9),0,0,Math.PI*2);ctx.stroke();}
    for(let i=0;i<85;i++){let x=((i*73+19)%997)/997*w,y=((i*131+43)%991)/991*h;ctx.fillStyle=i%3===0?'#c0b2ed65':'#9ec9dc40';ctx.beginPath();ctx.arc(x,y,i%9===0?1.4:.6,0,Math.PI*2);ctx.fill();}
    const length=w*.72, amplitude=Math.min(h*.28,92);const points=[[],[]];
    for(let i=0;i<=88;i++){const t=i/88,angle=t*Math.PI*5+phase;for(let s=0;s<2;s++){const a=angle+s*Math.PI,z=Math.sin(a),x=centerX+(t-.5)*length+(z*7),y=centerY-Math.cos(a)*amplitude+(t-.5)*-45;points[s].push({x,y,z});}}
    for(let i=0;i<89;i+=4){const a=points[0][i],b=points[1][i];ctx.strokeStyle='#9da4d538';ctx.lineWidth=1;ctx.beginPath();ctx.moveTo(a.x,a.y);ctx.lineTo(b.x,b.y);ctx.stroke();}
    ['#93e3d5','#b9a6ff'].forEach((color,s)=>{ctx.strokeStyle=color;ctx.lineWidth=1.65;ctx.shadowBlur=10;ctx.shadowColor=color;ctx.beginPath();points[s].forEach((p,i)=>i?ctx.lineTo(p.x,p.y):ctx.moveTo(p.x,p.y));ctx.stroke();ctx.shadowBlur=0;});
    hitPoints=[];LENSES.forEach(([label,query],i)=>{const idx=4+i*8,s=i%2,p=points[s][idx],r=4+(p.z+1)*1.7;ctx.fillStyle=s===0?'#a1f0df':'#ccbaff';ctx.shadowColor=ctx.fillStyle;ctx.shadowBlur=16;ctx.beginPath();ctx.arc(p.x,p.y,r,0,Math.PI*2);ctx.fill();ctx.shadowBlur=0;const labelY=p.y+(s===0?-20:25);ctx.textAlign='center';ctx.font=(w<500?'9':'11')+'px -apple-system, sans-serif';ctx.fillStyle='#d7e2f4';ctx.fillText(label,p.x,labelY);hitPoints.push({x:p.x,y:p.y,query});});
    if(playing)animation=requestAnimationFrame(draw);
  }
  function stopOrbit(){playing=false;if(animation)cancelAnimationFrame(animation);animation=null;setText('play','Play orbit');$('play').setAttribute('aria-pressed','false');}
  $('play').addEventListener('click',()=>{if(playing){stopOrbit();draw();}else{playing=true;playStarted=performance.now();lastFrame=playStarted;setText('play','Pause orbit');$('play').setAttribute('aria-pressed','true');animation=requestAnimationFrame(draw);}});
  $('reset-orbit').addEventListener('click',()=>{stopOrbit();phase=.35;draw();});
  canvas.addEventListener('pointerdown',e=>{drag={x:e.clientX,moved:false};});
  canvas.addEventListener('pointermove',e=>{if(drag&&e.buttons){const dx=e.clientX-drag.x;drag.moved=drag.moved||Math.abs(dx)>3;phase+=dx*.01;drag.x=e.clientX;if(!playing)draw();}});
  canvas.addEventListener('pointerup',e=>{if(drag&&!drag.moved){const r=canvas.getBoundingClientRect(),x=e.clientX-r.left,y=e.clientY-r.top;const p=hitPoints.find(p=>Math.hypot(p.x-x,p.y-y)<24);if(p)chooseLens(p.query);}drag=null;});
  canvas.addEventListener('pointerleave',()=>drag=null);window.addEventListener('resize',()=>{if(!playing)draw();});
  LENSES.forEach(([name,q])=>{const b=element('button','',name);b.addEventListener('click',()=>chooseLens(q));$('lens-buttons').append(b);});
  PROMPTS.forEach(([type,title,q])=>{const b=element('button','prompt-card');b.append(element('span','',type),element('strong','',title),element('small','',`Read passages matching “${q}” →`));b.addEventListener('click',()=>chooseLens(q));$('prompt-cards').append(b);});
  document.querySelectorAll('.nav').forEach(b=>b.addEventListener('click',()=>switchView(b.dataset.view)));
  $('unlock').addEventListener('click',unlock);$('unlock-key').addEventListener('keydown',e=>{if(e.key==='Enter')unlock();});$('show-key').addEventListener('click',()=>{const show=$('unlock-key').type==='password';$('unlock-key').type=show?'text':'password';setText('show-key',show?'Hide':'Show');});
  $('choose-vault').addEventListener('click',()=>$('vault-input').click());$('vault-input').addEventListener('change',e=>loadVaultFile(e.target.files[0]));$('demo').addEventListener('click',demo);$('lock').addEventListener('click',lockArchive);
  let searchTimer;$('library-search').addEventListener('input',()=>{clearTimeout(searchTimer);searchTimer=setTimeout(renderLibrary,180);});$('category-filter').addEventListener('change',renderLibrary);
  $('search-passages').addEventListener('click',()=>searchPassages($('inquiry-query').value));$('inquiry-query').addEventListener('keydown',e=>{if(e.key==='Enter')searchPassages($('inquiry-query').value);});
  $('import-files').addEventListener('click',()=>$('file-input').click());$('import-folder').addEventListener('click',()=>$('folder-input').click());$('file-input').addEventListener('change',e=>importFiles(e.target.files));$('folder-input').addEventListener('change',e=>importFiles(e.target.files));
  $('download-original').addEventListener('click',()=>{const f=vault?.files.find(f=>f.id===selectedId);if(!f)return;if(window.confirm('Download this original file in plaintext? Keep the downloaded copy private.'))download(from64(f.data_b64),cleanName(f.name),'application/octet-stream');});
  $('save-note').addEventListener('click',saveNote);$('clear-note').addEventListener('click',()=>{if(!$('note-body').value||window.confirm('Clear this unsaved draft?')){$('note-title').value='';$('note-body').value='';}});
  $('export-vault').addEventListener('click',()=>openExport(false));$('change-passphrase').addEventListener('click',()=>openExport(true));$('cancel-export').addEventListener('click',()=>$('export-dialog').close());$('export-form').addEventListener('submit',exportVault);$('verify-files').addEventListener('click',verifyAll);
  $('manifest-export').addEventListener('click',()=>{if(!vault||!window.confirm('Export a plaintext manifest containing source filenames and fingerprints? Keep it private.'))return;download(JSON.stringify({schema:vault.schema,status:vault.status,files:vault.files.map(({id,name,bytes,sha256,source_kind})=>({id,name,bytes,sha256,source_kind})),note_count:vault.notes.length},null,2),'AGNG_PRIVATE_SOURCE_MANIFEST.json');});
  ['pointerdown','keydown','touchstart'].forEach(e=>document.addEventListener(e,()=>lastActivity=Date.now(),{passive:true}));
  setInterval(()=>{if(vault&&!busy&&Date.now()-lastActivity>10*60*1000)lockArchive();},30000);
  window.addEventListener('beforeunload',e=>{if(vault&&(dirty||$('note-title').value||$('note-body').value)){e.preventDefault();e.returnValue='';}});

  // Narrow same-page integration. No credentials or automatic source transmission.
  window.AGNGBridge = Object.freeze({
    state:()=>({unlocked:!!vault,sample:demoMode}),
    files:()=>vault?vault.files.map(({id,name,sha256,source_kind})=>({id,name,sha256,source_kind})):[],
    read:id=>{const f=vault?.files.find(f=>f.id===id);return f?{id:f.id,name:f.name,sha256:f.sha256,text:textFor(f)}:null;},
    open:(id,line)=>{if(vault)openFile(id,line);},
    save:async(name,text,metadata)=>{
      if(!vault||busy)throw new Error('Unlock a ready archive first.');
      const target=vault,raw=enc.encode(text);
      if(raw.length>MAX_FILE||target.files.length>=MAX_FILES||target.files.reduce((a,f)=>a+f.bytes,0)+raw.length>MAX_TOTAL)throw new Error('Archive limit reached.');
      const sha=await digest(raw);if(vault!==target)throw new Error('Archive changed while saving.');
      const f={id:crypto.randomUUID(),name,bytes:raw.length,sha256:sha,data_b64:bytesTo64(raw),source_kind:'generated_local_model_draft',admission:'NOT_ADMITTED',metadata};
      if(!validPath(name))throw new Error('Invalid generated path.');target.files.push(f);markDirty();updateCounts();renderLibrary();return {id:f.id,sha256:sha};
    }
  });
  if(!window.crypto?.subtle)lockStatus('Cryptography is unavailable in this preview. Extract the ZIP and open index.html in a current desktop browser.',true);
})();
