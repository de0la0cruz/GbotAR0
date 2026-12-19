'use strict';
const $ = id => document.getElementById(id);
let capability = new URLSearchParams(location.hash.slice(1)).get('session') || '';
history.replaceState(null, '', location.pathname);
let state = null, selected = null, fileInfo = null, busy = false, stopped = false;
let playing = false, angle = 0, frame = null, lastFrame = 0;
function notice(text, bad = false) { $('notice').textContent = text; $('notice').classList.toggle('error', bad); }
async function api(path, data) {
  if (!capability || stopped) throw new Error('Session unavailable. Reopen using the Studio launcher.');
  const r = await fetch('/api/' + path, {method: data === undefined ? 'GET' : 'POST',
    headers: {'Authorization':'Bearer ' + capability, ...(data === undefined ? {} : {'Content-Type':'application/json'})},
    body: data === undefined ? undefined : JSON.stringify(data), cache: 'no-store', credentials:'omit'});
  const value = await r.json(); if (!r.ok) throw new Error(value.error || 'Local operation failed.'); return value;
}
function updateControls() {
  document.querySelectorAll('button').forEach(b => { if (!b.dataset.tab && b.id !== 'motion') b.disabled = busy || stopped; });
  const ready = !!state?.initialized;
  ['transferSubmit','record','export','checkpoint'].forEach(id => $(id).disabled = busy || stopped || !ready);
  $('initialize').hidden = ready; $('transferForm').hidden = !ready;
}
async function action(fn) {
  if (busy || stopped) return;
  busy = true; updateControls();
  try { await fn(); } catch (e) { notice(e.message, true); }
  finally { busy = false; updateControls(); }
}
function showBlock(b) {
  selected = b.height; $('detail').textContent = JSON.stringify(b, null, 2);
  document.querySelectorAll('.block-button').forEach(x => x.classList.toggle('selected', Number(x.dataset.height) === selected));
}
function render() {
  $('blocks').textContent = state.initialized ? state.block_count : '0';
  $('supply').textContent = (state.supply || 0).toLocaleString();
  $('receipts').textContent = state.receipts || 0;
  $('integrity').textContent = state.initialized ? 'VERIFIED' : 'NOT INITIALIZED';
  $('chainShort').textContent = state.chain_id ? 'CHAIN / ' + state.chain_id.slice(0, 8).toUpperCase() : 'NO CHAIN INITIALIZED';
  $('balanceList').replaceChildren();
  for (const [name, n] of Object.entries(state.balances || {})) {
    const item = document.createElement('div'), value = document.createElement('b');
    item.textContent = name.toUpperCase(); value.textContent = n.toLocaleString(); item.append(value); $('balanceList').append(item);
  }
  $('blockList').replaceChildren();
  if (!state.initialized) { const p = document.createElement('p'); p.className='muted';p.textContent='Initialize the ledger to begin. No transactions have been invented.'; $('blockList').append(p); }
  for (const b of [...state.blocks].reverse()) {
    const button = document.createElement('button'); button.className='block-button';button.dataset.height = b.height;
    const label = document.createElement('span'), title=document.createElement('strong'), description=document.createElement('small'), hash=document.createElement('code');
    title.textContent = '#' + String(b.height).padStart(4,'0') + ' / ' + b.transactions.map(t=>t.event.type).join(' + ').toUpperCase();
    description.textContent = new Date(b.timestamp_ms).toLocaleString() + ' · local clock';
    hash.textContent = b.hash.slice(0,12) + '…';label.append(title, description);button.append(label, hash);button.onclick=()=>showBlock(b);$('blockList').append(button);
  }
  if (state.blocks.length) showBlock(state.blocks.find(b=>b.height===selected) || state.blocks.at(-1));
  updateControls(); draw();
}
async function reload() {
  try { state = await api('state');$('connection').textContent='LOCAL SESSION';render(); }
  catch(e){$('integrity').textContent='CHECK FAILED';throw e;}
}
function download(value, name) {
  const blob = new Blob([JSON.stringify(value,null,2)+'\n'], {type:'application/json'}), u=URL.createObjectURL(blob), a=document.createElement('a');
  a.href=u;a.download=name;a.click();setTimeout(()=>URL.revokeObjectURL(u),1000);
}
const operation = events => api('append', {operation_id:crypto.randomUUID(), events});
$('initialize').onclick=()=>action(async()=>{await api('initialize',{confirm:'DEMO ONLY'});await reload();notice('Demo ledger created. Its 1,000 units cannot leave this local prototype.');});
$('transferForm').onsubmit=e=>{e.preventDefault();action(async()=>{
  const amount=Number($('amount').value);if (!Number.isSafeInteger(amount)||amount<1||amount>1000)throw new Error('Enter a whole amount from 1 to 1,000.');
  const src=$('from').value; const r = await operation([{type:'transfer',from:src,to:$('to').value,amount,nonce:state.nonces[src]+1,memo:$('memo').value}]);
  selected=r.block.height;await reload();notice('Demo transfer recorded in block '+r.block.height+'. No real funds moved.');
});};
$('artifact').onchange=()=>action(async()=>{
  fileInfo=null;const f=$('artifact').files[0];if(!f)return;
  if(f.size>25*1024*1024)throw new Error('File exceeds the 25 MiB browser hashing limit.');
  $('fileDigest').textContent='Hashing locally…';
  const digest=await crypto.subtle.digest('SHA-256',await f.arrayBuffer());
  const hex=[...new Uint8Array(digest)].map(x=>x.toString(16).padStart(2,'0')).join('');
  fileInfo={sha256:hex,byte_length:f.size};$('fileDigest').textContent=hex+' · '+f.size.toLocaleString()+' bytes';
  notice('File hashed locally. Only its digest, size, and your chosen label can be recorded.');
});
$('record').onclick=()=>action(async()=>{
  if(!fileInfo)throw new Error('Choose a file first.');
  const r=await operation([{type:'receipt',...fileInfo,label:$('artifactLabel').value,evidence:$('evidence').value}]);
  selected=r.block.height;await reload();notice('Fingerprint receipt recorded. This is not source admission or proof of authorship.');
});
$('verify').onclick=()=>action(async()=>{await reload();notice(state.initialized?'All stored blocks, event hashes, Merkle roots, nonces and balances verified. This is not peer consensus.':'No ledger has been initialized.');});
$('export').onclick=()=>action(async()=>{download(await api('export'),'holocoin-ledger.json');notice('Plaintext ledger export requested. Confirm the download completed; keep private labels out of shared copies.');});
$('checkpoint').onclick=()=>action(async()=>{download(await api('checkpoint'),'holocoin-checkpoint.json');notice('Checkpoint export requested. Preserve it separately from the database to compare later revisions.');});
async function readJSON(input, limit){const f=$(input).files[0];if(!f)return null;if(f.size>limit)throw new Error('Selected file is too large.');return JSON.parse(await f.text());}
$('audit').onclick=()=>action(async()=>{
  const snapshot=await readJSON('auditFile',8*1024*1024);if(!snapshot)throw new Error('Select a snapshot JSON file.');
  const checkpoint=await readJSON('checkpointFile',4096);
  const r=await api('verify',{snapshot,checkpoint});$('auditResult').textContent=`Valid structure: ${r.blocks} blocks. Independent checkpoint checked: ${r.checkpoint_checked?'yes':'no'}. Nothing was imported.`;
  notice('Snapshot verification finished; the local ledger was not changed.');
});
$('stop').onclick=()=>action(async()=>{
  if(!window.confirm('Stop the local node? Committed blocks remain saved.'))return;
  await api('shutdown',{confirm:'STOP LOCAL NODE'});stopped=true;capability='';playing=false;cancelAnimationFrame(frame);$('motion').textContent='Play orbit';$('motion').setAttribute('aria-pressed','false');$('connection').textContent='STOPPED';notice('Local node stopped. Close this tab; restart the Studio launcher to reopen.');
});
const tabs=[...document.querySelectorAll('[data-tab]')];
function tab(b){tabs.forEach(t=>t.setAttribute('aria-selected',String(t===b)));document.querySelectorAll('[role=tabpanel]').forEach(p=>p.hidden=p.id!=='tab-'+b.dataset.tab);}
tabs.forEach((b,i)=>{b.onclick=()=>tab(b);b.onkeydown=e=>{if(['ArrowLeft','ArrowRight'].includes(e.key)){e.preventDefault();const x=tabs[(i+(e.key==='ArrowRight'?1:tabs.length-1))%tabs.length];tab(x);x.focus();}};});
function draw(){
  const canvas=$('canvas'), rect=canvas.getBoundingClientRect(), dpr=Math.min(devicePixelRatio||1,2);
  if(canvas.width!==Math.floor(rect.width*dpr)||canvas.height!==Math.floor(rect.height*dpr)){canvas.width=Math.floor(rect.width*dpr);canvas.height=Math.floor(rect.height*dpr);}
  const ctx=canvas.getContext('2d');ctx.setTransform(dpr,0,0,dpr,0,0);const w=rect.width,h=rect.height;ctx.clearRect(0,0,w,h);
  const glow=ctx.createRadialGradient(w*.5,h*.5,0,w*.5,h*.5,w*.48);glow.addColorStop(0,'rgba(94,151,205,.13)');glow.addColorStop(1,'rgba(94,151,205,0)');ctx.fillStyle=glow;ctx.fillRect(0,0,w,h);
  ctx.strokeStyle='rgba(110,151,184,.10)';ctx.lineWidth=1;
  for(let i=0;i<8;i++){ctx.beginPath();ctx.ellipse(w/2,h*.76,35+i*w*.049,8+i*h*.012,0,0,Math.PI*2);ctx.stroke();}
  const blocks=(state?.blocks||[]).slice(-16);
  if(!blocks.length){ctx.fillStyle='#a0b4cc';ctx.font='13px system-ui';ctx.textAlign='center';ctx.fillText('Your first block starts the chain.',w/2,h*.45);return;}
  const points=blocks.map((b,i)=>{const a=i*.84+angle, t=blocks.length===1?.5:i/(blocks.length-1), z=Math.cos(a);return {b,x:w*.5+Math.sin(a)*w*.24,y:h*.22+t*h*.5+z*16,z};});
  ctx.strokeStyle='rgba(128,238,211,.3)';ctx.lineWidth=1.4;ctx.beginPath();points.forEach((p,i)=>i?ctx.lineTo(p.x,p.y):ctx.moveTo(p.x,p.y));ctx.stroke();
  for(const p of [...points].sort((a,b)=>a.z-b.z)){
    const s=16+(p.z+1)*4,o=s*.45;ctx.strokeStyle=p.b.height===selected?'#ffd997':'#80eed3';ctx.fillStyle='rgba(128,238,211,.04)';ctx.lineWidth=1.3;
    ctx.beginPath();ctx.rect(p.x-s/2,p.y-s/2,s,s);ctx.fill();ctx.stroke();ctx.beginPath();ctx.rect(p.x-s/2+o,p.y-s/2-o,s,s);ctx.stroke();
    [[-1,-1],[1,-1],[1,1],[-1,1]].forEach(([x,y])=>{ctx.beginPath();ctx.moveTo(p.x+x*s/2,p.y+y*s/2);ctx.lineTo(p.x+x*s/2+o,p.y+y*s/2-o);ctx.stroke();});
    ctx.fillStyle='#bacbe0';ctx.font='10px ui-monospace, monospace';ctx.textAlign='left';ctx.fillText('#'+String(p.b.height).padStart(4,'0'),p.x+s+8,p.y+4);
  }
}
function animate(t){if(!playing)return;if(t-lastFrame>30){angle+=.006;draw();lastFrame=t;}frame=requestAnimationFrame(animate);}
$('motion').onclick=()=>{playing=!playing;$('motion').textContent=playing?'Pause orbit':'Play orbit';$('motion').setAttribute('aria-pressed',String(playing));if(playing)frame=requestAnimationFrame(animate);else cancelAnimationFrame(frame);};
document.addEventListener('visibilitychange',()=>{if(document.hidden&&playing)$('motion').click();});window.addEventListener('resize',draw);
(async()=>{try{await reload();notice('Local demo only. No real funds, peer consensus, signatures, or canonical admission.');}catch(e){notice(e.message,true);$('connection').textContent='NOT CONNECTED';}draw();})();
