#!/usr/bin/env python3
"""Build a private, standalone HTML reading atlas. Python standard library only."""
import argparse
import json
import re
from pathlib import Path


def blocks_from_markdown(text):
    blocks, para = [], []
    def flush():
        if para:
            blocks.append({'kind': 'paragraph', 'text': ' '.join(para)})
            para.clear()
    for line in text.split('\n'):
        if not line.strip():
            flush()
            continue
        match = re.match(r'^(#{1,6})\s+(.+)$', line)
        if match:
            flush()
            blocks.append({'kind': 'heading', 'level': len(match[1]), 'text': match[2]})
        elif re.match(r'^\s*[-*]\s+', line):
            flush()
            blocks.append({'kind': 'listitem', 'text': re.sub(r'^\s*[-*]\s+', '', line)})
        else:
            para.append(line.strip())
    flush()
    return blocks


TEMPLATE = r'''<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="color-scheme" content="light">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; img-src data:; connect-src 'none'; font-src 'none'; object-src 'none'; base-uri 'none'; form-action 'none'">
<title>AGNG · Reading atlas</title>
<style>
:root{--paper:#f7f5ee;--white:#fffef9;--ink:#242923;--muted:#59635b;--line:#dcded3;--plum:#68536c;--plumwash:#eee7ef;--teal:#286c62;--tealwash:#e5efea;--ochre:#87682f;--radius:14px}
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:var(--paper);color:var(--ink);font:16px/1.6 system-ui,-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif}button,input,select{font:inherit}button,a,input,select{touch-action:manipulation}button{cursor:pointer}a{color:var(--teal);text-underline-offset:3px}button:focus-visible,a:focus-visible,input:focus-visible,select:focus-visible,summary:focus-visible{outline:3px solid var(--plum);outline-offset:3px}button:disabled{cursor:default;opacity:.55}.skip{position:absolute;top:-100px;left:14px;padding:10px;background:var(--white);z-index:10}.skip:focus{top:8px}
.wrap{max-width:1180px;margin:auto;padding:0 36px}.mast{display:flex;justify-content:space-between;gap:20px;align-items:center;padding-top:25px;padding-bottom:21px;border-bottom:1px solid var(--line)}.wordmark{font-weight:750;letter-spacing:.22em;font-size:15px}.mastnote{color:var(--muted);font-size:12px;letter-spacing:.04em}.mastnote::before{content:'';display:inline-block;width:7px;height:7px;background:var(--teal);border-radius:50%;margin-right:8px}.hero{padding:50px 0 32px;display:grid;grid-template-columns:minmax(0,1fr) 190px;gap:38px}.eyebrow{color:var(--plum);font-size:12px;font-weight:750;letter-spacing:.13em;text-transform:uppercase;margin:0 0 15px}.hero h1{font:normal clamp(36px,4.9vw,62px)/1.08 Georgia,'Times New Roman',serif;letter-spacing:-.035em;max-width:880px;margin:0 0 22px}.lede{color:var(--muted);font-size:17px;line-height:1.7;max-width:730px;margin:0}.heroaside{border-left:1px solid var(--line);padding-left:27px;align-self:center}.heroaside strong{display:block;font:normal 35px/1.15 Georgia,serif;letter-spacing:-.02em}.heroaside span{display:block;color:var(--muted);font-size:12px;margin:3px 0 17px}.status{display:inline-block;border:1px solid #d8cddb;border-radius:5px;padding:4px 8px;color:var(--plum);font-size:11px;font-weight:650;line-height:1.4;margin-top:10px}
.controls{position:sticky;top:0;z-index:3;background:rgba(247,245,238,.98);padding:12px 0 0;border-bottom:1px solid var(--line)}.toolbar{display:flex;gap:12px;align-items:center;padding-bottom:14px}.searchbox{position:relative;flex:1}.searchbox label{display:block;font-size:12px;font-weight:650;margin-bottom:5px;color:var(--muted)}.searchbox input{width:100%;padding:11px 42px 11px 14px;border:1px solid #bfc8bd;background:var(--white);border-radius:8px;color:var(--ink)}.clear{position:absolute;right:9px;bottom:8px;width:29px;height:29px;border:0;background:transparent;color:var(--muted);font-size:23px;line-height:1}.filterbox{min-width:175px}.filterbox label{display:block;font-size:12px;font-weight:650;margin-bottom:5px;color:var(--muted)}select{width:100%;max-width:270px;padding:11px 30px 11px 12px;border:1px solid #bfc8bd;border-radius:8px;background:var(--white);color:var(--ink)}.tabs{display:flex;gap:5px;overflow-x:auto;scrollbar-width:thin}.tab{border:0;border-bottom:3px solid transparent;border-radius:6px 6px 0 0;padding:12px 17px;background:transparent;color:var(--muted);white-space:nowrap;font-weight:600;font-size:14px}.tab[aria-selected=true]{border-bottom-color:var(--plum);color:var(--plum);background:var(--plumwash)}.tab .count{font-size:11px;opacity:.75;margin-left:6px;font-weight:500}.sectionbar{display:flex;align-items:baseline;justify-content:space-between;gap:20px;padding:27px 0 18px}.sectionbar h2{font:normal 25px/1.3 Georgia,serif;margin:0}.results{font-size:12px;color:var(--muted)}.intro{margin:0 0 22px;color:var(--muted);max-width:800px}.grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px}.stack{display:grid;gap:18px}.card{background:var(--white);border:1px solid var(--line);border-radius:var(--radius);padding:25px 27px;min-width:0;position:relative}.card.bridge{border-top:3px solid var(--teal)}.card.generation{border-top:3px solid var(--plum)}.card.route{background:linear-gradient(120deg,var(--white),#f0f2e9);display:flex;flex-direction:column}.card .eyebrow{margin-bottom:12px;font-size:10px;letter-spacing:.1em}.card h3{font:normal 27px/1.22 Georgia,serif;margin:0 0 15px;letter-spacing:-.015em;overflow-wrap:anywhere}.card p{margin:0 0 15px}.card p:last-child{margin-bottom:0}.entryid{color:#626b62;font:11px/1.5 ui-monospace,SFMono-Regular,Consolas,monospace;letter-spacing:.02em}.row{display:flex;justify-content:space-between;align-items:center;gap:12px;margin-bottom:14px}.tag{display:inline-block;font-size:11px;line-height:1.45;padding:3px 8px;border-radius:4px;background:var(--tealwash);color:#28564d;font-weight:600}.tag.plum{background:var(--plumwash);color:#654b67}.small{font-size:13px;line-height:1.55;color:var(--muted)}.label{font-size:11px;font-weight:750;letter-spacing:.08em;text-transform:uppercase;color:var(--teal);margin-bottom:6px;display:block}.note{border-left:2px solid #cbd6cb;padding:0 0 0 13px;margin:18px 0}.note p{font-size:14px}.concepts{display:flex;gap:7px;flex-wrap:wrap;margin:13px 0 18px}.concept{font-size:12px;border:1px solid var(--line);padding:3px 8px;border-radius:30px;color:var(--muted)}details{border-top:1px solid var(--line);margin-top:20px;padding-top:13px}summary{font-size:13px;font-weight:650;color:var(--teal);cursor:pointer;list-style-position:outside;margin-left:15px;padding:3px 0}details[open]>summary{margin-bottom:14px}.evidence{padding:17px 0;border-top:1px dashed var(--line)}.evidence:first-of-type{border-top:0}.evidence h4{font-size:13px;line-height:1.45;margin:7px 0;color:var(--ink);overflow-wrap:anywhere}.evidence blockquote{font:normal 17px/1.55 Georgia,serif;margin:9px 0 10px;padding-left:14px;border-left:2px solid var(--plum);white-space:pre-wrap}.locator{font:11px/1.5 ui-monospace,SFMono-Regular,Consolas,monospace;color:var(--muted)}.refbutton{background:transparent;border:1px solid #bdcec4;color:var(--teal);border-radius:5px;font-size:12px;padding:5px 9px;margin:4px 5px 0 0;line-height:1.4;text-align:left}.refbutton:hover{background:var(--tealwash)}.refbutton.inline{border:0;padding:0 2px;margin:0;font-size:inherit;text-decoration:underline;text-underline-offset:3px}.genbody{font:normal 21px/1.65 Georgia,serif;white-space:pre-wrap;margin:20px 0}.formline{font-size:11px;color:var(--plum);font-weight:700;letter-spacing:.06em;text-transform:uppercase}.route .prompt{font:normal 20px/1.55 Georgia,serif;margin-top:8px}.route .refrow{margin-top:auto;padding-top:12px}.source h3{font-size:21px}.source .filename{overflow-wrap:anywhere}.source .digest{font:11px/1.5 ui-monospace,SFMono-Regular,Consolas,monospace;overflow-wrap:anywhere;color:var(--muted)}.source .meta{display:flex;flex-wrap:wrap;gap:8px 18px;margin:15px 0}.source .meta span{font-size:12px;color:var(--muted)}.source .openlink{display:inline-block;font-size:13px;margin-top:12px}.empty{padding:48px 25px;border:1px dashed #bac5b7;border-radius:12px;text-align:center;max-width:780px;margin:auto}.empty h3{font:normal 26px/1.2 Georgia,serif;margin:0 0 12px}.empty p{color:var(--muted);margin:0}.overview{display:grid;grid-template-columns:minmax(0,760px) minmax(170px,1fr);gap:48px}.essay{background:var(--white);border:1px solid var(--line);border-radius:var(--radius);padding:35px 40px}.essay h2{font:normal 31px/1.25 Georgia,serif;margin:35px 0 19px;letter-spacing:-.02em}.essay h3{font:normal 24px/1.3 Georgia,serif;margin:29px 0 14px}.essay p{margin:0 0 18px;font-size:16px;line-height:1.85}.essay .essayitem{padding-left:15px;border-left:2px solid var(--line)}.essay h2:first-child,.essay h3:first-child{margin-top:0}.toc{font-size:13px;align-self:start;position:sticky;top:172px;max-height:calc(100vh - 205px);overflow-y:auto;padding-bottom:10px}.toc strong{display:block;font-size:11px;letter-spacing:.1em;text-transform:uppercase;color:var(--plum);margin-bottom:12px}.toc a{display:block;text-decoration:none;color:var(--muted);padding:7px 0 7px 12px;border-left:1px solid var(--line);line-height:1.5}.toc a:hover{color:var(--plum);border-left-color:var(--plum)}.flash{animation:highlight 1.8s ease-out}article[id],.essay [id]{scroll-margin-top:190px}@keyframes highlight{0%,45%{box-shadow:0 0 0 4px #d1dfd5}100%{box-shadow:none}}.foot{border-top:1px solid var(--line);margin-top:45px;padding:22px 0 33px;display:flex;gap:25px;justify-content:space-between;font-size:12px;color:var(--muted)}.foot p{margin:0;max-width:760px}.foot button{border:0;background:transparent;text-decoration:underline;color:var(--teal);white-space:nowrap;padding:0;align-self:start}dialog{border:1px solid var(--line);border-radius:16px;background:var(--white);color:var(--ink);width:min(760px,calc(100% - 32px));max-height:85vh;padding:0;box-shadow:0 20px 80px #20282033}dialog::backdrop{background:#24292366}.dialoghead{display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid var(--line);padding:18px 24px;position:sticky;top:0;background:var(--white)}.dialoghead h2{font:normal 24px/1.2 Georgia,serif;margin:0}.dialoghead button{background:transparent;border:1px solid var(--line);border-radius:6px;padding:4px 10px;font-size:14px}.dialogbody{padding:20px 27px 28px}.sr-only{position:absolute;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap;border:0}[hidden]{display:none!important}
@media(max-width:850px){.wrap{padding:0 23px}.hero{grid-template-columns:1fr;gap:20px;padding-top:36px}.heroaside{display:flex;gap:30px;border-left:0;border-top:1px solid var(--line);padding:18px 0 0}.heroaside strong{font-size:27px}.heroaside span{margin-bottom:0}.overview{grid-template-columns:1fr}.toc{display:none}.essay{padding:28px}.grid{grid-template-columns:1fr}.card{padding:23px}.hero h1{max-width:710px}.tab{padding:11px 13px}.status{margin-top:0;align-self:center}.mastnote{max-width:170px;text-align:right}}
@media(max-width:520px){.wrap{padding:0 17px}.mast{padding-top:18px}.hero h1{font-size:36px}.lede{font-size:15px}.heroaside{gap:22px;flex-wrap:wrap}.heroaside strong{font-size:25px}.heroaside .status{max-width:145px}.toolbar{flex-direction:column;align-items:stretch;gap:8px}.filterbox{min-width:0}.filterbox label{display:inline-block;margin-right:8px}.filterbox select{max-width:100%;padding:7px 10px;width:auto;font-size:13px}.tabs{margin:0 -5px}.tab{font-size:12px;padding:11px 10px}.tab .count{display:none}.essay{padding:21px}.essay p{font-size:15px}.essay h2{font-size:27px}.essay h3{font-size:22px}.sectionbar{padding-top:22px}.sectionbar h2{font-size:23px}.card h3{font-size:24px}.genbody{font-size:20px}.foot{display:block}.foot button{margin-top:15px}.dialogbody{padding:18px}.dialoghead{padding:15px 18px}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}.flash{animation:none;outline:3px solid #d1dfd5}}
@media print{.controls,.heroaside,.toc,.foot button,.refbutton,dialog{display:none!important}.wrap{max-width:none;padding:0}.hero{padding:20px 0}.overview{display:block}.essay,.card{border:0;padding:10px 0;break-inside:avoid}.grid{display:block}.card{margin-bottom:20px}.mastnote::before{display:none}.foot{margin-top:20px}.tag{border:1px solid #ccc}}
</style></head><body>
<a class="skip" href="#content">Skip to the reading</a>
<div class="wrap"><header class="mast"><div class="wordmark">AGNG</div><div class="mastnote">Offline reading atlas</div></header>
<section class="hero" aria-labelledby="atlas-title"><div><p class="eyebrow">Relations · Returns · Possibilities</p><h1 id="atlas-title">Rhizome of Living Relations</h1><p class="lede" id="lede"></p></div><aside class="heroaside" aria-label="Atlas at a glance"><div><strong id="bridge-stat">—</strong><span>generative connections</span></div><div><strong id="source-stat">—</strong><span>source artifacts</span></div><span class="status">Generated for Owner review</span></aside></section>
<div class="controls"><div class="toolbar"><div class="searchbox"><label for="search">Search the current section</label><input id="search" type="search" placeholder="A word, phrase, concept, or source…" autocomplete="off" spellcheck="false"><button class="clear" id="clear-search" type="button" aria-label="Clear search" hidden>×</button></div><div class="filterbox" id="filterbox" hidden><label id="filter-label" for="filter">Filter</label><select id="filter" aria-labelledby="filter-label"></select></div></div><nav class="tabs" aria-label="Atlas sections" role="tablist" id="tabs"></nav></div>
<main id="content" tabindex="-1"><div class="sectionbar"><h2 id="section-title">Overview</h2><div class="results" id="results" role="status" aria-live="polite"></div></div><p class="intro" id="section-intro"></p><div id="panel" role="tabpanel"></div></main>
<footer class="foot"><p id="footnote">This report runs in your browser without sending archive content anywhere. Source links open only when selected. Connections are generated interpretations; source inclusion is not canonical admission.</p><button type="button" id="top">Back to top ↑</button></footer></div>
<dialog id="detail-dialog" aria-labelledby="detail-title"><div class="dialoghead"><h2 id="detail-title">Source evidence</h2><button id="close-dialog" type="button">Close</button></div><div class="dialogbody" id="detail-body"></div></dialog>
<script id="atlas-data" type="application/json">__ATLAS_DATA__</script>
<script>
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
</script></body></html>'''


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--data', required=True, type=Path)
    parser.add_argument('--essay', required=True, type=Path)
    parser.add_argument('--out', required=True, type=Path)
    args = parser.parse_args()
    data = json.loads(args.data.read_text(encoding='utf-8'))
    if not isinstance(data, dict):
        raise ValueError('Atlas data must be a JSON object.')
    data['essay_blocks'] = blocks_from_markdown(args.essay.read_text(encoding='utf-8'))
    payload = json.dumps(data, ensure_ascii=False, allow_nan=False).replace('<', '\\u003c')
    result = TEMPLATE.replace('__ATLAS_DATA__', payload)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(result, encoding='utf-8')
    print(json.dumps({'path': str(args.out.resolve()), 'bytes': args.out.stat().st_size,
                      'offline': True, 'sources': len(data.get('sources', [])),
                      'bridges': len(data.get('bridges', [])),
                      'generations': len(data.get('generations', []))}))


if __name__ == '__main__':
    main()
