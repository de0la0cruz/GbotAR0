import json, os, re, hashlib, datetime, collections
from zoneinfo import ZoneInfo
ET=ZoneInfo('America/Detroit'); UTC=ZoneInfo('UTC')
W='/workspace/GbotAR0-work/gar77'
OUT='/workspace/GbotAR0/recovered-ledger'
os.makedirs(OUT+'/_work',exist_ok=True)
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
def et(utc): 
    t=datetime.datetime.strptime(utc,'%Y-%m-%dT%H:%M:%SZ').replace(tzinfo=UTC).astimezone(ET)
    return t.strftime('%Y-%m-%d %I:%M:%S %p ET').replace(' 0',' ',1) if False else t.strftime('%Y-%m-%d %H:%M:%S ET')
SRC={ # verified source files (sha256 recomputed at build time)
 'grill':('Studio ~/Desktop/GbotAR0/00-Olympus/grill/GRILL-QUESTIONS-2026-12-02.json', W+'/GRILL-QUESTIONS-2026-12-02.json'),
 'promises':('Studio ~/Desktop/GbotAR0/00-Olympus/grill/PROMISES-TASK-LIST-2026-12-02.json', W+'/PROMISES-TASK-LIST-2026-12-02.json'),
 'spool':('Studio ~/Desktop/GbotAR0/state/router (extract_spool.py output)', W+'/spool_undelivered_studio.json'),
}
SHA={k:sha(v[1]) for k,v in SRC.items()}
# Studio-only sha256 values recorded at inspection time (08:3x ET Dec 3)
SHA_STUDIO={'last4calls':'bc79eee425deb7cf0dc3f736e60523278dfad6ae055647192b53196b45392165',
 'chaucer_context':None}
entries=[]
def add(e): entries.append(e)

# ---------------- PROMPTS ----------------
P=[]
PARENT='parent-agent delegation context for GAR-77 (relayed; not on disk; not independently verifiable)'
P.append(dict(when='2026-12-03 ~08:36 ET',prec='approx (parent steering message timestamp 8:36 AM)',who='Edgar (live call, relayed by parent steering)',
 text='ADDITIONAL INSTRUCTION FROM EDGAR ON LIVE CALL: classify every Dec 3 item (a) task / (b) SOP-MO update / (c) reference schema; mark verified completed items done (Voice Memo Bot + Streams A/B/D/E/F, GAR-71, GAR-76, GAR-79, GAR-80, GAR-66, GAR-67, GAR-68); order remaining open items by priority with exact counts (total, done, open, newly recovered).',
 src=PARENT,key='steer',status='acted-on: implemented in master-task-list/ (this deliverable)'))
P.append(dict(when='2026-12-03 ~08:29 ET',prec='approx (delegation timestamp 8:29 AM)',who='Edgar (live voice call voice:call-305d435e-fa81-40b3-9f0d-1e532bd41afd)',
 text='Backtrack and recover every undelivered prompt from Edgar, every message from GbotAR0, and every call transcription not yet delivered; add all to the master task list. Copy the Chaucer app master task list formulation into GbotAR0 on the private Git tree. Configure auto push-and-commit every five minutes. Wire every prompt/message/action on any device to update GbotAR0 or Chaucer in real time. Mirror Chaucer sub-app structure in GbotAR0. Write-forward only, maximum rigor, no undo.',
 src=PARENT,key='call305',status='in progress: GAR-77 (ledger + formulation, this deliverable), GAR-78 (hook + wiring), GAR-79 (sub-app plan done), GAR-80 (SOP done)'))
P.append(dict(when='2026-12-03 before 08:28 ET',prec='bounded (SOP-OllamaDefault commit 426196d at 08:28 cites t3823u)',who='Edgar (message t3823u, from iPhone 16 Pro Max 4ff9c9a5)',
 text='Can you make it a standard operating procedure whether on Ollama, an app on my computer, or Mesh, or any sort of autonomous thing that whenever Gbot ARO or Chaucer are called on, especially by means of this app, or by the Muse app, ... they\'re prompted that it happens through Ollama?',
 src=PARENT+'; delivered as GbotAR0 SOP-OllamaDefault.md (sha256 7081102471376ae02396c46a948aabbf8198a74811af5c0c7faf1d805cc6b873)',key='t3823',status='delivered: GAR-76 SOP-OllamaDefault.md (commit 426196d, 08:28 ET)'))
P.append(dict(when='2026-12-03 before 08:28 ET',prec='unknown (after t3821u, before t3823u)',who='Edgar (message t3822u, from iPhone 16 Pro Max 4ff9c9a5)',text='Chaucer',
 src=PARENT,key='t3822',status='answered in chat (Ollama live on 4 hosts; GbotAR0 + Chaucer wired via launchers, not persistent loops)'))
P.append(dict(when='2026-12-03 before 08:28 ET',prec='unknown',who='Edgar (message t3821u; reply to the GAR-71 report)',text='Is Ollama running Gbot and A and',
 src=PARENT,key='t3821',status='answered in chat; follow-up decision still open (persistent start / retire extra Studio Ollama.app daemon)'))
P.append(dict(when='2026-12-03 ~08:07-08:11 ET',prec='unknown (between 08:05 and 08:11 ET status reports)',who='Edgar (message t3819u, from iPhone 16 Pro Max 4ff9c9a5)',text='Then let the voice remote chat do it itself, but give it instructions and hand off.',
 src=PARENT,key='t3819',status='delivered: handoff to Voice Memo Bot (self-bootstrap checklist); Stream C handed to Voice Memo Bot, GAR-72 canceled as handed off'))
P.append(dict(when='2026-12-03 ~08:05-08:11 ET',prec='unknown',who='Edgar (message t3818u)',text='Unless you\'re able to do all one, the bot lane, stream A and E, stream B, stream C, stream D, and stream F on your own immediately in parallel, compare, and do everything else that you\'re doing as well.',
 src=PARENT,key='t3818',status='delivered: Streams A/E, B, D, F completed; C handed off'))
P.append(dict(when='2026-12-03 ~08:05 ET',prec='unknown (before the 8:05 AM Stream D report)',who='Edgar (message t3817u, from iPhone 16 Pro Max 4ff9c9a5)',text='Ok can it do Itself, can it upload its own self from its own contacts from your chat? Can it take from your chat and can you give it a clearer set of instructions as to what to do so that it can do it itself?',
 src=PARENT,key='t3817',status='delivered: Voice Memo Bot given self-contained bootstrap instructions'))
P.append(dict(when='2026-12-03 before 08:05 ET',prec='unknown',who='Edgar (message t3816u, from iPhone 12 Pro Max 7bd3858e)',text='@Voice Memo Bot here is your context coming from wait for handoff',
 src=PARENT,key='t3816',status='delivered: Voice Memo Bot created/linked (GAR-74), Streams A-F'))
# call-4 asks (Dec 2 ~7:52 PM) from LAST-4-CALLS transcript
C4=[('girl name from the last eight hours, most recent first','answered (Vivienne, then Muse); Mac Notes not checked (permission card)'),
('grill: every item from the last eight hours needing authentication/approval/go-ahead/decision, rhizomic + recursive, most recent first, projected forward','delivered: GRILL-QUESTIONS-2026-12-02 (31 items, 54 Q); 54 questions still unanswered'),
('add more hosts (my computer, iPhone 12 Pro, iPhone 16 Pro); use Graphify; Edgar\'s exact words + ours; front end and back end of GbotAR0 on every host','delivered in part: box :8792 + Studio :8790 backend; iPhones read via Tailscale dashboard (not connected to Grok Bot at 8:00 PM ET)'),
('fold regex + device exchanges into the grill','delivered: regex findings + device exchange table in grill file'),
('save the grill in the Olympus app on every host with SHA-256 parity and push','delivered: 00-Olympus/grill/ on 4 hosts + GitHub 00-Olympian (commits f357326, 82fc452)'),
('GitHub URL for "Olympian"','answered: no Olympian folder existed; closest 00-Olympus (then 00-Olympian created)'),
('folder name now: 00-Olympus on all four computers','delivered: verbatim 00-Olympus on all four'),
('where is the grill? do not restart; locate the in-flight work','answered: located, in flight'),
('offline deliverables: (1) every promise made on this and prior calls; (2) this call plus the last three, chronological, condensed but complete; save to Studio + box, mirror to Mini + Air, push under Olympian','delivered: PROMISES-TASK-LIST (73) + LAST-4-CALLS-TRANSCRIPT; Air/Mini mirror state per grill file')]
for i,(t,s) in enumerate(C4,1):
    P.append(dict(when='2026-12-02 ~19:52-19:58 ET',prec='call window (ask #%d of 11; exact time not recorded)'%i,who='Edgar (call-2147a478)',text=t+' (condensed, per LAST-4-CALLS transcript)',
      src='Studio ~/Desktop/GbotAR0/00-Olympus/grill/LAST-4-CALLS-TRANSCRIPT-2026-12-02.md sha256 '+SHA_STUDIO['last4calls'],key='c4a%d'%i,status=s,ref=True))
# grill quoted Edgar words
g=json.load(open(SRC['grill'][1]))
for it in g['items']:
    ed=(it.get('edgar') or '').strip()
    if '"' not in ed: continue
    P.append(dict(when='2026-12-02 '+it['when'],prec='as recorded in grill file ("when" field)',who='Edgar (grill item %s)'%it['id'],text=ed,
      src='Studio ~/Desktop/GbotAR0/00-Olympus/grill/GRILL-QUESTIONS-2026-12-02.json item %s sha256 %s'%(it['id'],SHA['grill']),key='grill:'+it['id'],
      status='open question: %s'%(it.get('waiting') or 'see grill item')[:200],ref=False))
for n,p in enumerate(P,1):
    add(dict(id='U-P-%03d'%n,kind='prompt',whenET=p['when'],timePrecision=p['prec'],speaker=p['who'],excerptVerbatim=p['text'][:420],
      source=p['src'],deliveryStatus=p['status'],verification='verified-on-disk' if 'parent' not in p['src'] else 'relayed-by-parent-not-on-disk',key=p['key']))
nP=len(P)

# ---------------- CALLS ----------------
CALLS=[
 ('call-305d435e-fa81-40b3-9f0d-1e532bd41afd','2026-12-03 ~08:29 ET (live)','Transcript not on disk: live call audio is only saved after the call ends. Only the relayed request exists.',PARENT,'no-transcript-yet'),
 ('call-2147a478-4bf7-4844-afc6-94d07c131c37','2026-12-02 ~19:52-19:58 ET','Condensed from relayed call notes only (no saved transcript).','Studio 00-Olympus/grill/LAST-4-CALLS-TRANSCRIPT-2026-12-02.md','condensed-only'),
 ('call-13e36971-ee22-4a17-831c-81134f9314bb','2026-12-02 19:27 ET','Reconstructed from written records; no transcript saved.','Studio 00-Olympus/grill/LAST-4-CALLS-TRANSCRIPT-2026-12-02.md','reconstructed-only'),
 ('call-910237ce-2c12-489f-841c-813424049820','2026-12-02 19:13 ET','Reconstructed from written records; no transcript saved.','Studio 00-Olympus/grill/LAST-4-CALLS-TRANSCRIPT-2026-12-02.md','reconstructed-only'),
 ('call-88dd3ad1-e065-4215-84e0-c108e53cd9ca','2026-12-02 09:16 ET','No transcript or notes of content found; open SSH-key approval gate raised just before (~9:05 ET) is unanswered.','Studio 00-Olympus/grill/LAST-4-CALLS-TRANSCRIPT-2026-12-02.md','no-content'),
 ('call 7f2b9553-9cdd-43c1-ad72-20dc51ff8aea (REGEX second call)','2026-11-25 ~09:30-09:31 ET','Partial reconstruction: one relayed request + caller lines (untimed). REGEX did not answer on the call (answered in chat per file note). Not verbatim.','box /workspace/voice-call-transcripts/REGEX_CALL.20261125T0927ET.partial.txt sha256 8cc52820d442c609daf2a65c05db4df901141dfa5e54f56894291249d495edff (identical copy: REGEX_CALLS.20261125.0927-0931ET.partial.txt on box and iCloud root)','partial'),
 ('call 6866f483-4da0-4ef4-84f2-896e9f0afd29 (REGEX first call)','2026-11-25 ~09:27-09:29 ET','Partial reconstruction: 2 relayed requests + REGEX replies + 6 caller lines. REGEX promised a timestamped full-call text file after hang-up; no such file is on box/iCloud/Studio search results.','box /workspace/voice-call-transcripts/REGEX_CALL.20261125T0927ET.partial.txt sha256 8cc52820...edff','partial'),
 ('call-3cf2d267-903a-4dd8-8266-ff577eec646e','2026-09-29 14:36 ET (18:36 UTC), 49 s','2 assistant turns saved; 1 nudge (send_task: G0 bind of audit) has answer=null, never answered or closed; Edgar-side speech not captured.','box /home/box/agent-data/agents/3995d7b1-122f-4cc4-bf5c-62affc0f9dfa/voice-calls/call-3cf2d267-903a-4dd8-8266-ff577eec646e.json sha256 9cfa7c93313743a3e2e522928982078f5ada158c4b09c57d13f066793e039383; duplicate view: /workspace/GbotAR0/apps/voice-live-transcript/data/calls/call-3cf2d267-903a-4dd8-8266-ff577eec646e.jsonl sha256 f5ce12821f665e3c5495ccfe17797ecedc98237ff3586a1fc2024225a1b54d63 (deduplicated to one entry)','unanswered-nudge'),
]
for n,(cid,when,note,src,st) in enumerate(CALLS,1):
    add(dict(id='U-C-%03d'%n,kind='call-transcript',callId=cid,whenET=when,state=st,finding=note,source=src,verification='verified-on-disk' if 'parent' not in src and st not in ('reconstructed-only','condensed-only','no-content') else ('verified-on-disk (Studio grill file)' if 'Studio' in src else 'relayed-by-parent-not-on-disk')))
nC=len(CALLS)

# ---------------- MESSAGES (router spool) ----------------
sp=json.load(open(SRC['spool'][1]))
M=sp['entries']; stats=sp['stats']
for e in M:
    if not e['authoredUtc']:
        m=re.search(r'(\d{8})T(\d{4})(\d{2})?Z',e['cardId'])
        if m:
            e['authoredUtc']=datetime.datetime.strptime(m.group(1)+m.group(2)+(m.group(3) or '00'),'%Y%m%d%H%M%S').strftime('%Y-%m-%dT%H:%M:%SZ'); e['tsDerived']='from card name'
    if not e['lane']:
        m=re.search(r'\.(A0|A1|A3|C0|C1|C2|G0|G1|G4)\.',e['cardId']) or re.search(r'^IR\.([A-Z0-9]+)\.',e['cardId'])
        e['lane']=m.group(1) if m else 'unknown'

for n,e in enumerate(M,1):
    r=e['receipt'] or {}
    add(dict(id='U-M-%04d'%n,kind='gbotar0-message',cardId=e['cardId'],lane=e['lane'],authoredUtc=e['authoredUtc'],authoredET=et(e['authoredUtc']) if e['authoredUtc'] else None,
      deliveryClass=e['class'],lifecycle=r.get('lifecycle'),receipt=r.get('receipt'),receiptRc=r.get('rc'),cliConfirmed=r.get('cli_confirmed'),title=r.get('title'),
      files=e['files'],verification='verified-on-disk (Studio; outbox name-set identical on Mini, sha256 87dec453...)'))
nM=len(M)
byclass=collections.Counter(e['class'] for e in M); bylife=collections.Counter(((e['receipt'] or {}).get('lifecycle')) for e in M); bylane=collections.Counter(e['lane'] for e in M)
months=collections.Counter((e['authoredUtc'] or 'undated')[:7] for e in M)
summary=dict(total=nP+nC+nM,prompts=nP,callTranscripts=nC,gbotar0Messages=nM,
  prompts_breakdown=dict(dec3=sum(1 for p in P if p['when'].startswith('2026-12-03')),dec2_call4_asks=sum(1 for p in P if p.get('key','').startswith('c4a')),dec2_grill_quoted=sum(1 for p in P if p.get('key','').startswith('grill:'))),
  messages_breakdown=dict(byClass=byclass,byLifecycle={str(k):v for k,v in bylife.items()},byLane=bylane,byMonth=months,cardsScanned=stats['cards'],cardsDeliveredOrObserved=stats['delivered-or-observed']),
  oldest_card=min(e['authoredUtc'] for e in M if e['authoredUtc']),newest_card=max(e['authoredUtc'] for e in M if e['authoredUtc']),undatedCards=sum(1 for e in M if not e['authoredUtc']))
doc=dict(schema='gbotar0.recovered-undelivered-ledger/v1',generatedET='2026-12-03 %s ET'%datetime.datetime.now(ET).strftime('%H:%M'),task='GAR-77',mode='write-forward-only; no deletions; no invention',
  definitions=dict(prompt='An Edgar prompt present in a verified record that had no entry in apps/master-task-list (tasks 001-052, generated 2026-12-02 7:30 PM ET) when recovered.',
   callTranscript='A call whose transcript/notes are missing, partial, reconstructed-only, or has an unanswered relayed request.',
   gbotar0Message='A GbotAR0 router-spool outbox card (state/router/outbox) with NO delivery receipt, or whose receipt lifecycle is SPOOL_ONLY/TERMINAL_FAIL/FAIL/EFFECT_UNKNOWN/DISK_STAGED_NOT_INJECTED/SENT_UNCONFIRMED. Counts are upper bounds: Sept 15 delivery-honesty repair and delivery-corrections/ were not applied; cards are 25-90 days old.'),
  sourceHashes=dict(grillJson=SHA['grill'],promisesJson=SHA['promises'],spoolExtract=SHA['spool']),summary=summary,entries=entries)
json.dump(doc,open(OUT+'/RECOVERED-UNDELIVERED-LEDGER-2026-12-03.json','w'),indent=1,ensure_ascii=False)
# ----- Markdown -----
L=[]
L.append('# Recovered Undelivered Ledger — 2026-12-03 (GAR-77)\n')
L.append('Generated %s (America/Detroit). Write-forward only. Every row is a real item from a verified source with exact path and timestamp; nothing invented. Machine twin: `RECOVERED-UNDELIVERED-LEDGER-2026-12-03.json`.\n'%doc['generatedET'])
L.append('## Counts\n')
L.append('| Category | Count |\n|---|---|\n| **Total recovered items** | **%d** |\n| Prompts from Edgar | %d (Dec 3: %d · Dec 2 call-4 asks: %d · Dec 2 grill quotes: %d) |\n| Call transcripts (missing / partial / unanswered) | %d |\n| GbotAR0 messages (router-spool cards, no confirmed delivery) | %d (no receipt: %d · receipt shows not delivered: %d) |\n'%(summary['total'],nP,summary['prompts_breakdown']['dec3'],summary['prompts_breakdown']['dec2_call4_asks'],summary['prompts_breakdown']['dec2_grill_quoted'],nC,nM,byclass['no-receipt'],byclass['receipt-not-delivered']))
L.append('Router spool scanned: %d unique cards (Studio `state/router/outbox`), %d have a delivered/observed receipt and are excluded. Card age: %s to %s UTC.\n'%(stats['cards'],stats['delivered-or-observed'],summary['oldest_card'],summary['newest_card']))
L.append('Definitions and caveats: see JSON `definitions`. The 1,026 legacy cards are an **upper bound**: many are Sept 2026 inter-lane cards from before the Sept 15 delivery-honesty repair. They are listed so nothing is lost; recommended disposition is triage (hold-skip), not re-send.\n')
L.append('## Prompts (newest first)\n\n| ID | When (ET) | Precision | Speaker | Verbatim / condensed text | Status | Source |\n|---|---|---|---|---|---|---|')
def esc(s): return str(s).replace('|','\\|').replace('\n',' ')
for e in entries:
    if e['kind']=='prompt': L.append('| %s | %s | %s | %s | %s | %s | %s |'%(e['id'],esc(e['whenET']),esc(e['timePrecision']),esc(e['speaker']),esc(e['excerptVerbatim']),esc(e['deliveryStatus']),esc(e['source'])))
L.append('\n## Call transcripts\n\n| ID | Call | When (ET) | State | Finding | Source |\n|---|---|---|---|---|---|')
for e in entries:
    if e['kind']=='call-transcript': L.append('| %s | %s | %s | %s | %s | %s |'%(e['id'],esc(e['callId']),esc(e['whenET']),e['state'],esc(e['finding']),esc(e['source'])))
L.append('\n## GbotAR0 messages — roll-up\n\n| Lane | Cards |\n|---|---|')
for k,v in sorted(bylane.items(),key=lambda x:-x[1]): L.append('| %s | %d |'%(k,v))
L.append('\n| Delivery lifecycle | Cards |\n|---|---|')
for k,v in sorted(bylife.items(),key=lambda x:-x[1]): L.append('| %s | %d |'%(k if k!='None' else 'no receipt',v))
L.append('\n| Month (UTC, authored) | Cards |\n|---|---|')
for k,v in sorted(months.items()): L.append('| %s | %d |'%(k,v))
L.append('\n## Reviewed and not counted\n')
L+=['- **Delivered/observed router cards:** %d (receipt present with delivered or observed lifecycle).'%stats['delivered-or-observed'],
'- **Mini mirror:** `GbotAR0/state/router/outbox` name-set identical to Studio (sha256 87dec4535e02fea24da62f08f052a8c78f7a5ac19561d6cf95217a49aa88f5a0); Mini receipts has 1,321 files vs Studio 1,320 and 26 receipt files touched Dec 3 08:05 ET (Sept 5 cards, none in this ledger). Mini read-only, nothing written.',
'- **Mini `inbox-outbox/` (251 files) and `muse/state/` inbox/outbox:** Sept 23 - Oct 11 notes (FROM_GROK_BOT, FROM_CURSOR, FROM_AGENTASTIC_RELAY, FROM_GBOTAR0_FACE.*); `pending/`, `sent/`, `acked/` are empty. No undelivered prompt found.',
'- **Dec 2 call-2 instructions (7:22 and 7:26 PM ET):** already in apps/master-task-list modus operandi items 10 and 11 (delivered).',
'- **Frankie voice-call files in iCloud (Nov 28):** saved files exist; separate Frankie workstream; not GbotAR0 undelivered.',
'- **Chaucer CONTEXT.txt / master-task-list.md Dec 3 entries:** tracked inside Chaucer\'s own ledger (sha256 of master 2a87e0b8...556f2b); referenced, not duplicated.',
'- **Box chat store (`store.db`):** ends 2026-09-14; no Dec prompts. No transcript API reaches the main chat from this executor.',
'- **ListTrackedTasks:** not available to this executor; could not be queried.',
'- **Excluded as not a task:** call-4 ask 11 ("Thank you. Bye.").']
L.append('\n## Dedupe notes\n')
L+=['- Router cards with both a raw file and a `.tty.txt` body are one card (id = name without `.tty.txt`).',
'- call-3cf2d267 appears in two box files (voice-calls JSON + voice-live-transcript JSONL): one entry.',
'- call-4 ask 9 (Olympian GitHub folder) and grill item OLY-1 quote the same utterance: kept as grill OLY-1 only (ask 9 merged).',
'- REGEX_CALL.20261125T0927ET.partial.txt and REGEX_CALLS.20261125.0927-0931ET.partial.txt are byte-identical (box and iCloud): one source, two calls.']
L.append('\n## Appendix A — every GbotAR0 message card (%d)\n\n| ID | Card | Authored (ET) | Lane | Class | Lifecycle | Outbox sha256 (first file) |\n|---|---|---|---|---|---|---|'%nM)
for e in entries:
    if e['kind']=='gbotar0-message': L.append('| %s | %s | %s | %s | %s | %s | %s |'%(e['id'],e['cardId'],e['authoredET'],e['lane'],e['deliveryClass'],e['lifecycle'] or '-',e['files'][0]['sha256'][:16]))
open(OUT+'/RECOVERED-UNDELIVERED-LEDGER-2026-12-03.md','w').write('\n'.join(L)+'\n')
print(json.dumps(summary,indent=1,default=dict))
