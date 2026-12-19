
'use strict';
const D=JSON.parse(document.getElementById('atlas-data').textContent);
const $=s=>document.querySelector(s);
const arr=x=>Array.isArray(x)?x:[];
const str=x=>x==null?'':typeof x==='string'?x:typeof x==='number'?String(x):JSON.stringify(x);
const label=x=>str(x).replace(/[_-]+/g,' ').toLowerCase().replace(/^./,c=>c.toUpperCase());
const E=new Map(arr(D.evidence).map(x=>[x.id,x]));
const B=new Map(arr(D.bridges).map(x=>[x.id,x]));
const S=new Map(arr(D.sources).map(x=>[x.id,x]));
const keys=['overview','routes','bridges','generations','sources'];
const names={overview:'Overview',routes:'Reading routes',bridges:'Connections',generations:'Generations',sources:'Source artifacts'};
const explanations={overview:'A sustained reading of the corpus and the new possibilities its connections open.',routes:'Enter from a question. Each route offers several connections and a prompt for further work.',bridges:'New interpretive connections, with the source passages they draw upon and the questions they leave open.',generations:'New literary work generated from the research. Its source connections remain available for inspection.',sources:'The artifacts available to this reading, with provenance and an explicit account of coverage.'};
let active='overview',query='',filter='',focusId=null;
function el(tag,cls,text){const n=document.createElement(tag);if(cls)n.className=cls;if(text!=null)n.textContent=str(text);return n;}
function append(p,...children){children.filter(Boolean).forEach(c=>p.append(c));return p;}
function rich(parent,value){
 const parts=str(value).split(/(\*\*[^*]+\*\*|\[[^\]\n]+\])/g);
 parts.forEach(part=>{
  if(part.startsWith('**')&&part.endsWith('**'))parent.append(el('strong','',part.slice(2,-2)));
  else if(part.startsWith('[')&&part.endsWith(']')){
   const refs=part.slice(1,-1).split(';').map(t=>t.trim());
   if(refs.some(r=>B.has(r)||E.has(r)||S.has(r.split(':')[0]))){
    parent.append(document.createTextNode('['));refs.forEach((r,i)=>{if(i)parent.append(document.createTextNode('; '));if(B.has(r)||E.has(r)||S.has(r.split(':')[0]))parent.append(refButton(r,true));else parent.append(document.createTextNode(r));});parent.append(document.createTextNode(']'));
   }else parent.append(document.createTextNode(part));
  }else parent.append(document.createTextNode(part));
 });return parent;
}
function para(text,cls=''){return rich(el('p',cls),text);}
function refButton(id,inline=false){const b=el('button','refbutton'+(inline?' inline':''),id);b.type='button';b.title=B.has(id)?'Read connection: '+B.get(id).title:E.has(id)?'Inspect source evidence':'Inspect source artifact';b.addEventListener('click',()=>openReference(id));return b;}
function refRow(ids){const p=el('div','refrow');arr(ids).forEach(id=>p.append(refButton(str(id))));return p;}
function chips(list){const p=el('div','concepts');arr(list).forEach(v=>p.append(el('span','concept',str(v))));return p;}
function note(title,text){if(!text)return null;const n=el('div','note');append(n,el('span','label',title),para(text));return n;}
function safeSourceLink(source){try{const u=new URL(source.library_url);if(u.protocol!=='https:'||u.hostname!=='chatgpt.com'||u.pathname!=='/library')return null;const a=el('a','openlink','Open source in ChatGPT ↗');a.href=u.href;a.target='_blank';a.rel='noopener noreferrer';return a;}catch{return null;}}
function showDialog(title,body){$('#detail-title').textContent=title;$('#detail-body').replaceChildren(body);const d=$('#detail-dialog');if(!d.open)d.showModal();}
function openReference(id){
 if(B.has(id)){if($('#detail-dialog').open)$('#detail-dialog').close();query='';filter='';$('#search').value='';focusId=id;setTab('bridges');return;}
 if(E.has(id)){showDialog('Source evidence',evidenceBlock(E.get(id)));return;}
 const sid=id.split(':')[0];if(S.has(sid)){showDialog('Source artifact',sourceCard(S.get(sid)));return;}
 showDialog('Reference',para('This reference is preserved as written. Its full record is not included in this reader: '+id));
}
function evidenceBlock(e){const n=el('section','evidence');const s=S.get(e.source_id);append(n,el('span','entryid',e.id),el('h4','',s?s.title:e.source_id||'Source not supplied'),el('div','locator',str(e.source_id)+' · physical LF lines '+str(e.start_line)+(e.end_line!==e.start_line?'–'+str(e.end_line):'')),el('blockquote','',e.quote),para(e.meaning,'small'),el('span','tag',label(e.evidence_class||'Source artifact')));if(s)append(n,safeSourceLink(s));return n;}
function bridgeCard(b){const n=el('article','card bridge');n.id='item-'+b.id;append(n,append(el('div','row'),el('span','entryid',b.id),el('span','tag','Generated interpretation')),el('h3','',b.title),para(b.proposal),chips(b.concepts),note('What this makes possible',b.operation));
 const detail=el('details');const summary=el('summary','',arr(b.evidence_refs).length+' source anchors · reasoning and limits');detail.append(summary);
 append(detail,note('Interpretive step',b.interpretive_leap),note('Counterreading',b.counterreading));
 if(b.relation)append(detail,para('Relation: '+label(b.relation),'small'));
 arr(b.evidence_refs).forEach(id=>{if(E.has(id))detail.append(evidenceBlock(E.get(id)));else detail.append(para('Reference retained; evidence record not supplied: '+id,'small'));});n.append(detail);return n;}
function generationCard(g){const n=el('article','card generation');n.id='item-'+g.id;append(n,append(el('div','row'),el('span','entryid',g.id),el('span','tag plum','Generated')),el('div','formline',label(g.form)),el('h3','',g.title),el('div','genbody',g.text));
 const refs=arr(g.research_refs);if(refs.length){append(n,el('span','label','Read the connections'),refRow(refs));}
 if(g.interpretive_leap){const d=el('details');append(d,el('summary','', 'About this generation'),para(g.interpretive_leap,'small'));n.append(d);}return n;}
function routeCard(r){const n=el('article','card route');n.id='item-'+r.id;append(n,el('span','eyebrow','A route into the corpus'),el('h3','',r.title),chips(r.concepts),para(r.prompt,'prompt'),el('span','label','Follow these connections'),refRow(r.bridge_refs));return n;}
function tensionCard(t){const n=el('article','card');n.id='item-'+t.id;append(n,el('span','eyebrow','A question held open'),el('h3','',t.title),para(t.productive_question||t.question||t.text||''));if(arr(t.evidence_refs).length)append(n,el('span','label','Inspect the source anchors'),refRow(t.evidence_refs));return n;}
function sourceCard(s){const n=el('article','card source');n.id='item-'+s.id;const c=s.coverage||{};append(n,append(el('div','row'),el('span','entryid',s.id),el('span','tag', 'Source artifact')),el('h3','filename',s.title),el('div','small',label(c.mode||'Coverage not supplied')));
 const meta=el('div','meta');if(typeof s.size_bytes==='number')meta.append(el('span','',new Intl.NumberFormat().format(s.size_bytes)+' bytes'));if(arr(c.windows).length)meta.append(el('span','',arr(c.windows).length+' reading window'+(c.windows.length===1?'':'s')));n.append(meta);
 if(c.notes)append(n,para(Array.isArray(c.notes)?c.notes.join(' '):c.notes,'small'));
 const d=el('details');append(d,el('summary','','Provenance and reading windows'));if(s.sha256)append(d,el('span','label','SHA-256'),el('div','digest',s.sha256));
 if(arr(c.windows).length){const text=c.windows.map(w=>Array.isArray(w)?w[0]+'–'+w[1]:typeof w==='object'?str(w.start_line??w.start)+'–'+str(w.end_line??w.end):str(w)).join(', ');append(d,note('Physical LF lines',text));}
 if(!s.sha256&&!arr(c.windows).length)append(d,para('No additional provenance fields are included in this record.','small'));n.append(d);append(n,safeSourceLink(s));return n;}
function currentList(){return active==='overview'?arr(D.essay_blocks):arr(D[active]);}
function searchable(x){if(active==='bridges'){return [x.title,x.id,x.proposal,x.operation,x.counterreading,x.interpretive_leap,arr(x.concepts).join(' '),arr(x.evidence_refs).map(id=>{const e=E.get(id);return e?[e.quote,e.meaning,S.get(e.source_id)?.title].join(' '):id;}).join(' ')].map(str).join(' ');}return JSON.stringify(x);}
function matches(x){return (!query||searchable(x).toLocaleLowerCase().includes(query.toLocaleLowerCase()))&&(!filter||str(active==='bridges'?x.relation:x.form)===filter);}
function overviewBlocks(){const raw=arr(D.essay_blocks);return raw.filter(b=>!(b.kind==='heading'&&b.level===1)&&!(b.kind==='heading'&&b.level===2&&b.text==='An expansive, generative crosswalk through the available corpus'));}
function renderOverview(){const root=el('div','overview');const article=el('article','essay');const toc=el('nav','toc');toc.setAttribute('aria-label','Overview contents');toc.append(el('strong','','In this reading'));const blocks=overviewBlocks();let count=0;blocks.forEach((b,i)=>{if(query&&!b.text.toLocaleLowerCase().includes(query.toLocaleLowerCase()))return;count++;let n;if(b.kind==='heading'){n=rich(el(b.level<=2?'h2':'h3'),b.text);n.id='essay-section-'+i;if(b.level<=2){const a=el('a','',b.text.replace(/\*\*/g,''));a.href='#'+n.id;toc.append(a);}}else n=para(b.text,b.kind==='listitem'?'essayitem':'');article.append(n);});
 if(!count){renderEmpty();return;}append(root,article,toc);$('#panel').append(root);$('#results').textContent=query?count+' matching passage'+(count===1?'':'s'):'Essay · '+str(D.date||'');}
function renderEmpty(){const box=el('div','empty');append(box,el('h3','','No matching passages here'),para('Try a shorter phrase, clear the filter, or choose another section. Search is literal and case-insensitive.'));$('#panel').append(box);$('#results').textContent='0 results';}
function render(){
 $('#clear-search').hidden=!query;$('#section-title').textContent=names[active];$('#section-intro').textContent=explanations[active];$('#panel').replaceChildren();$('#panel').setAttribute('aria-labelledby','tab-'+active);
 document.querySelectorAll('.tab').forEach(t=>{const yes=t.dataset.tab===active;t.setAttribute('aria-selected',String(yes));t.tabIndex=yes?0:-1;});
 if(active==='overview'){renderOverview();return;}
 const list=currentList(), shown=list.filter(matches), tensions=active==='routes'?arr(D.tensions).filter(matches):[];$('#results').textContent=active==='routes'?shown.length+' routes · '+tensions.length+' open questions':shown.length+' of '+list.length;
 if(!shown.length&&!tensions.length){renderEmpty();return;}
 const container=el('div',active==='bridges'?'stack':'grid');const fn={routes:routeCard,bridges:bridgeCard,generations:generationCard,sources:sourceCard}[active];shown.forEach(x=>container.append(fn(x)));$('#panel').append(container);
 if(tensions.length){const heading=el('div','sectionbar');heading.append(el('h2','','Questions held open'));$('#panel').append(heading);const grid=el('div','grid');tensions.forEach(t=>grid.append(tensionCard(t)));$('#panel').append(grid);}
 if(focusId){const id=focusId;focusId=null;requestAnimationFrame(()=>{const n=document.getElementById('item-'+id);if(n){n.classList.add('flash');n.tabIndex=-1;n.focus({preventScroll:true});n.scrollIntoView({block:'start'});}});}
}
function setTab(key){active=key;filter='';const valid=key==='bridges'||key==='generations';$('#filterbox').hidden=!valid;$('#filter-label').textContent=key==='bridges'?'Relation':'Literary form';const sel=$('#filter');sel.replaceChildren();sel.append(new Option(key==='bridges'?'All relations':'All forms',''));if(valid){const values=[...new Set(currentList().map(x=>str(key==='bridges'?x.relation:x.form)).filter(Boolean))].sort();values.forEach(v=>sel.append(new Option(label(v),v)));}render();}
keys.forEach(key=>{const b=el('button','tab',names[key]);b.id='tab-'+key;b.type='button';b.dataset.tab=key;b.setAttribute('role','tab');b.setAttribute('aria-controls','panel');b.setAttribute('aria-selected',String(key==='overview'));b.tabIndex=key==='overview'?0:-1;if(key!=='overview')b.append(el('span','count',arr(D[key]).length));b.addEventListener('click',()=>setTab(key));b.addEventListener('keydown',event=>{let i=keys.indexOf(key);if(event.key==='ArrowRight')i=(i+1)%keys.length;else if(event.key==='ArrowLeft')i=(i+keys.length-1)%keys.length;else if(event.key==='Home')i=0;else if(event.key==='End')i=keys.length-1;else return;event.preventDefault();setTab(keys[i]);document.getElementById('tab-'+keys[i]).focus();});$('#tabs').append(b);});
$('#atlas-title').textContent=str(D.title||'AGNG — Rhizome of Living Relations');document.title=str(D.title||'AGNG')+' · Reading atlas';$('#lede').textContent=typeof D.summary==='string'?D.summary:'An expansive reading of the available corpus: source-linked connections, literary continuations, and several ways to begin again.';$('#bridge-stat').textContent=arr(D.bridges).length;$('#source-stat').textContent=arr(D.sources).length;
$('#search').addEventListener('input',e=>{query=e.target.value;render();});$('#clear-search').addEventListener('click',()=>{query='';$('#search').value='';render();$('#search').focus();});$('#filter').addEventListener('change',e=>{filter=e.target.value;render();});$('#top').addEventListener('click',()=>window.scrollTo({top:0,behavior:'smooth'}));$('#close-dialog').addEventListener('click',()=>$('#detail-dialog').close());$('#detail-dialog').addEventListener('click',e=>{if(e.target===$('#detail-dialog')){const r=e.target.getBoundingClientRect();if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)e.target.close();}});
setTab('overview');
