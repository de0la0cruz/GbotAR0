'use strict';
(()=>{
 const $=id=>document.getElementById(id),B=window.AGNGBridge;
 let entries=[],packet=null,config=null,active=null,result=null,epoch=0;
 const el=(tag,text)=>{const x=document.createElement(tag);x.textContent=text;return x;};
 const findFile=(suffix)=>B.files().find(f=>f.name.endsWith(suffix));
 function readRef(id){
  if(id==='X1'){const f=findFile('X1_2026-10-29_supplied_transcription.txt');if(f)B.open(f.id,1);return;}
  if(id==='W-MAGIC'){const f=findFile('AGNG_MAGIC/Research.txt');if(f)B.open(f.id,1);return;}
  const f=B.files().find(f=>f.name==='AGNG Tree3 — Aphorisms of Return and Common Life.txt');
  if(!f)return;const t=B.read(f.id).text;const i=t.split('\n').findIndex(l=>l.startsWith(id+' —'));if(i>=0)B.open(f.id,i+1);
 }
 function selectEntry(e){
  $('magic-title').textContent=e.title;$('magic-meta').textContent=e.entry_id+' · GENERATED · OWNER REVIEW ONLY';$('magic-text').textContent=e.text;
  $('magic-refs').replaceChildren();for(const id of e.references){const b=el('button',id+' ↗');b.addEventListener('click',()=>readRef(id));$('magic-refs').append(b);}
  document.querySelectorAll('#magic-shelf button').forEach(b=>b.classList.toggle('selected',b.dataset.entry===e.entry_id));
 }
 function load(){
  epoch++;entries=[];packet=null;result=null;$('magic-output').textContent='';$('magic-save').disabled=true;
  const f=findFile('AGNG_MAGIC/Essays.json');
  if(f){try{const parsed=JSON.parse(B.read(f.id).text);if(!Array.isArray(parsed)||parsed.length>100)throw Error();entries=parsed.filter(x=>x&&typeof x.title==='string'&&typeof x.text==='string'&&Array.isArray(x.references));}catch{} }
  $('magic-shelf').replaceChildren();$('magic-count').textContent=String(entries.length);
  for(const e of entries){const b=el('button',e.title);b.dataset.entry=e.entry_id;b.append(el('small',e.entry_id+' · authored starter essay'));b.addEventListener('click',()=>selectEntry(e));$('magic-shelf').append(b);}
  if(entries.length)selectEntry(entries[0]);else{$('magic-title').textContent='No Magic essays in this vault';$('magic-meta').textContent='Open the Magic edition vault to read its nine authored essays.';$('magic-text').textContent='This sample is not your source archive.';$('magic-refs').replaceChildren();}
  $('magic-consent').checked=false;refreshEnable();
 }
 function makePacket(){
  const f=B.files().find(f=>f.name==='AGNG Tree3 — Aphorisms of Return and Common Life.txt');
  if(!f)throw Error('The selected Tree3 source is missing. No replacement is inferred.');
  const lines=B.read(f.id).text.split('\n'),ids=['T3-A001','T3-A008','T3-A030','T3-A044','T3-A045','T3-A048','T3-A068'],out=[];
  for(const id of ids){const i=lines.findIndex(l=>l.startsWith(id+' —'));if(i<0)throw Error('Required source anchor missing: '+id);out.push({id,source:f.name,sha256:f.sha256,locator:`LF ${i+1}–${i+2}`,text:lines.slice(i,i+2).join('\n')});}
  if($('magic-use-journal').checked){const jf=findFile('X1_2026-10-29_supplied_transcription.txt');if(!jf)throw Error('X1 is unavailable.');out.push({id:'X1',source:jf.name,sha256:jf.sha256,locator:'Full supplied transcription; no audio metadata verification',text:B.read(jf.id).text});}
  return out;
 }
 function invalidate(){packet=null;$('magic-packet').textContent='Selection changed. Preview it again.';$('magic-consent').checked=false;refreshEnable();}
 function refreshEnable(){$('magic-generate').disabled=!B.state().unlocked||B.state().sample||!config?.enabled||!packet||!$('magic-consent').checked||!!active;}
 async function check(){
  if(!/^https?:$/.test(location.protocol)){$('magic-server').textContent='Local model adapter requires the included loopback launcher. Reading and encrypted export remain available.';return;}
  try{const r=await fetch('/api/config',{cache:'no-store'});if(!r.ok)throw Error('Adapter unavailable');config=await r.json();
   if(!config.enabled){$('magic-server').textContent='Adapter OFF. No model connection attempted. See START_HERE for explicit local-only enablement.';refreshEnable();return;}
   const rr=await fetch('/api/status',{cache:'no-store'});const q=await rr.json();$('magic-server').textContent=q.ready?`${q.model} present locally · digest ${q.digest.slice(0,12)} · ${q.attempts_remaining} attempt(s) left. Hardware fit and output quality remain unverified.`:'Not ready: '+q.error;config.enabled=!!q.ready;
  }catch(e){config=null;$('magic-server').textContent='Local adapter not reachable: '+e.message;}refreshEnable();
 }
 async function generate(){
  if($('magic-generate').disabled)return;const thisEpoch=epoch,sourcePacket=packet.map(s=>({...s})),question=$('magic-question').value.trim();
  if(!question){$('magic-status').textContent='Enter a bounded question.';return;}
  active={id:crypto.randomUUID(),abort:new AbortController()};result=null;$('magic-output').textContent='';$('magic-save').disabled=true;$('magic-cancel').disabled=false;refreshEnable();$('magic-status').textContent='RUNNING · one local request. No automatic next essay.';
  try{const r=await fetch('/api/generate',{method:'POST',headers:{'Content-Type':'application/json','X-AGNG-CSRF':config.csrf},body:JSON.stringify({request_id:active.id,question,sources:sourcePacket}),signal:active.abort.signal});const data=await r.json();if(!r.ok)throw Error(data.error||'Local request failed');if(epoch!==thisEpoch||!B.state().unlocked)return;
   const cited=[...data.text.matchAll(/\[(T3-A\d{3}|X1)\]/g)].map(m=>m[1]);const unknown=[...new Set(cited.filter(id=>!sourcePacket.some(s=>s.id===id)))];
   result={...data,question,sources:sourcePacket,entry_id:'SATOSHI-'+crypto.randomUUID(),evidence_class:'GENERATED_LOCAL_MODEL_DRAFT',status:'NOT_CANONICAL / NOT_S26_AUDITED',unknown_citation_labels:unknown};
   $('magic-output').textContent=data.text;$('magic-status').textContent=`${data.partial?'PARTIAL':'RETURNED'} · ${cited.length} citation-label occurrence(s); ${unknown.length} unknown label(s). Meaning and support still require review.`;$('magic-save').disabled=false;
  }catch(e){if(epoch===thisEpoch)$('magic-status').textContent=e.name==='AbortError'?'STOPPED · response discarded. Check your local runtime for remaining work.':'ERROR · '+e.message;}
  finally{active=null;$('magic-cancel').disabled=true;refreshEnable();}
 }
 function cancel(){if(active){const a=active;if(config?.csrf)fetch('/api/cancel',{method:'POST',headers:{'Content-Type':'application/json','X-AGNG-CSRF':config.csrf},body:JSON.stringify({request_id:a.id})}).catch(()=>{});a.abort.abort();}}
 $('magic-check').addEventListener('click',check);$('magic-preview').addEventListener('click',()=>{try{packet=makePacket();$('magic-packet').textContent=JSON.stringify(packet,null,2);$('magic-consent').checked=false;refreshEnable();}catch(e){$('magic-status').textContent=e.message;}});
 $('magic-use-journal').addEventListener('change',invalidate);$('magic-question').addEventListener('input',()=>{$('magic-consent').checked=false;refreshEnable();});$('magic-consent').addEventListener('change',refreshEnable);$('magic-generate').addEventListener('click',generate);$('magic-cancel').addEventListener('click',cancel);
 $('magic-save').addEventListener('click',async()=>{if(!result)return;try{const saved=result;await B.save('AGNG_MAGIC/Drafts/'+saved.entry_id+'.json',JSON.stringify(saved,null,2),{provider:'LOCAL_OLLAMA',canonical_run:false});$('magic-save').disabled=true;$('magic-status').textContent='Saved to browser-memory workspace. Export encrypted copy to preserve it.';}catch(e){$('magic-status').textContent=e.message;}});
 document.querySelectorAll('[data-magic-ref]').forEach(b=>b.addEventListener('click',()=>readRef(b.dataset.magicRef)));
 window.addEventListener('agng-unlocked',load);window.addEventListener('agng-locking',()=>{epoch++;cancel();packet=null;result=null;entries=[];['magic-text','magic-output','magic-meta','magic-refs','magic-shelf'].forEach(id=>$(id).replaceChildren());$('magic-question').value='';$('magic-packet').textContent='Locked. No source packet available.';$('magic-consent').checked=false;$('magic-use-journal').checked=false;$('magic-title').textContent='Unlock to read';$('magic-save').disabled=true;});
})();
