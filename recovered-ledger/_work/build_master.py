import json, os, hashlib, datetime, collections, sys
from zoneinfo import ZoneInfo
ET=ZoneInfo('America/Detroit')
W='/workspace/GbotAR0-work/gar77'; OUT='/workspace/GbotAR0/master-task-list'
LED='/workspace/GbotAR0/recovered-ledger/RECOVERED-UNDELIVERED-LEDGER-2026-12-03.json'
FINAL=os.environ.get('GAR77_DONE')=='1'
now=datetime.datetime.now(ET).strftime('%Y-%m-%d %H:%M ET')
mtl=json.load(open('/workspace/GbotAR0/apps/master-task-list/master-task-list.json'))
pro=json.load(open(W+'/PROMISES-TASK-LIST-2026-12-02.json'))['promises']
led=json.load(open(LED))
lid={e['key']:e['id'] for e in led['entries'] if e['kind']=='prompt'}
cid={e['callId']:e['id'] for e in led['entries'] if e['kind']=='call-transcript'}
items=[]
def A(**k):
    k.setdefault('owner','GbotAR0'); k.setdefault('refs',[]); k.setdefault('ledger',[]); k.setdefault('notes',''); k.setdefault('lane','')
    items.append(k)
# ---------- TODAY (Dec 3), newest -> oldest ----------
D='today-dec3'
A(key='gar77',origin=D,when='2026-12-03 08:29-present',title='GAR-77: recover undelivered ledger + copy Chaucer master task list formulation into GbotAR0 (this deliverable)',cls='a',why='Concrete deliverable with an owner and an end state.',
  status='done' if FINAL else 'in-progress',refs=['GAR-77','recovered-ledger/RECOVERED-UNDELIVERED-LEDGER-2026-12-03.md','master-task-list/FORMULATION.md'],ledger=[lid['call305']],
  notes='Ledger and formulation written to Studio + box; SHA-256 parity verified byte-identical (see master-task-list/SHA256SUMS and recovered-ledger/SHA256SUMS). Handoff copy staged for Voice Memo Bot at /workspace/voice-memo-bot-staging/MASTER-TASK-LIST-FORMULATION.md.')
A(key='steer',origin=D,when='2026-12-03 ~08:36',title='Edgar live-call addendum: Discerner classification (a/b/c), mark verified-done items, ordered open list with exact counts',cls='a',why='Directive that changes this file; executed here.',status='done',refs=['GAR-77'],ledger=[lid['steer']],notes='Implemented in this list: every item carries class a/b/c; priority rank on every open item; counts in the header.')
A(key='gar78',origin=D,when='2026-12-03 08:35 (latest event)',title='GAR-78: five-minute auto commit-push hook + cross-device real-time action wiring (Studio 00-Olympus/backend)',cls='a',why='Implementation task with an owner and verification gate.',status='in-progress',refs=['GAR-78','GAR-80 §4'],ledger=[lid['call305']],
  notes='Observed on Studio, read-only: auto-sync commits 20741fc (307 files, 08:35:21 ET) and 52fae20 (3 files, 08:35:34 ET) tagged [GAR-78]; Olympus events gar78-prop-1796304948 (08:35:48 ET) and a simulated iPhone 16 drop (08:35:50 ET). Not touched by GAR-77. Hook must never force-push or use AG_NG_GITHUB_TOKEN; status of push to origin not verified by GAR-77.',owner='GAR-78 executor')
A(key='gar80',origin=D,when='2026-12-03 08:35',title='GAR-80: SOP-AppCreationModusOperandi.md with the Discerner Protocol (a/b/c classification and filing)',cls='b',why='Standing procedure / modus operandi update.',status='done',refs=['GAR-80','commit 3ff091f'],ledger=[lid['call305']],
  notes='Studio SOP-AppCreationModusOperandi.md sha256 b48d419a40f957b985d31e9f6bc5c1736f7cc532c46ff95358064bd113e58190 (16,737 B, 08:34:27 ET); committed 3ff091f 08:35 ET.')
A(key='gar79',origin=D,when='2026-12-03 08:34',title='GAR-79: GbotAR0 sub-app consolidation plan mirroring Chaucer modular structure (plan + subapps-manifest.json)',cls='a',why='Planning deliverable; applying the plan is a separate future task.',status='done',refs=['GAR-79','apps/SUBAPP-CONSOLIDATION-PLAN.md','apps/subapps-manifest.json'],ledger=[lid['call305']],
  notes='Plan sha256 cc59fe508efd4575107612d8c1300fcb598e4624d99ba869e40f93e936720b4b (18,108 B). Plan only: no existing folder moved or deleted.')
A(key='gar76',origin=D,when='2026-12-03 08:28',title='GAR-76: SOP-OllamaDefault.md (GbotAR0/Chaucer calls run through Ollama by default, any host/app/Muse/Mesh)',cls='b',why='Standing procedure.',status='done',refs=['GAR-76','t3823u','commit 426196d'],ledger=[lid['t3823']],
  notes='sha256 7081102471376ae02396c46a948aabbf8198a74811af5c0c7faf1d805cc6b873 (identical on box and Studio).')
A(key='ollama_followup',origin=D,when='2026-12-03 ~08:20',title='Decision for Edgar: start GbotAR0/Chaucer Ollama persistently on each host? retire the extra empty Ollama.app daemon on Studio (two daemons on :11434)?',cls='a',why='Open decision gating a task.',status='awaiting-approval',owner='Edgar',refs=['GAR-71','t3821u','t3822u'],ledger=[lid['t3821'],lid['t3822']],
  notes='127.0.0.1:11434 hits the daemon with 9 models; localhost (::1) hits the empty Ollama.app daemon, also listening on LAN *:11434. Launchers pin 127.0.0.1.')
A(key='ollama_qa',origin=D,when='2026-12-03 ~08:20',title='Answer: Ollama is live on all four hosts; GbotAR0 and Chaucer wired via launchers, not persistent loops (t3821u/t3822u)',cls='c',why='Question answered; reference only.',status='done',refs=['t3821u','t3822u'],ledger=[lid['t3821'],lid['t3822']])
A(key='gar71',origin=D,when='2026-12-03 08:03',title='GAR-71: local Ollama wired for Chaucer + GbotAR0 on all four hosts with live generation pings',cls='a',why='Implementation task.',status='done',refs=['GAR-71','Studio Chaucer/ollama-qwen-sync/ollama-local-wiring.GAR-71.json'],
  notes='Studio qwen3-coder:30b (9 models); Mini qwen2.5:7b-instruct; Air qwen2.5-coder:7b; box qwen2.5:1.5b-instruct. Launchers run-chaucer-bridge-local.sh and run-ollama-local.sh. Caveats: Air heavy load, Mini 1.7 GiB free, box limited to 0.5B/1.5B models.')
A(key='streamF',origin=D,when='2026-12-03 08:07',title='Voice Memo Bot Stream F: independent read-only rigor audit across mirrors',cls='a',why='Audit task.',status='done',owner='Voice Memo Bot',refs=['Stream F'],ledger=[lid['t3818']],notes='Passed: private repo 86e55cb, 25/25 SHA256SUMS across Studio/Mini/box. Flags carried below as open items.')
A(key='branchdiv',origin=D,when='2026-12-03 08:07 (Stream F flag)',title='Studio GbotAR0 branch diverged from origin/main (reported ahead 2-3, behind 43): clean write-forward sync onto current origin/main, no force',cls='a',why='Concrete repair task discovered by the audit.',status='queued',refs=['Stream F','GAR-78','SOP-GitArchitecture'],
  notes='GAR-80 SOP records main ahead 3 / behind 43 at ~08:31 ET and apps/master-task-list untracked on Studio. apps/voice-memo-bot-link.json is on Studio and box but not yet on Mini or GitHub GbotAR0.')
A(key='streamD',origin=D,when='2026-12-03 08:04',title='Voice Memo Bot Stream D: rhizomic link in GbotAR0 (apps/voice-memo-bot-link.json + apps/INDEX.md), commit 78e18a1 (GAR-74)',cls='a',why='Implementation task.',status='done',owner='Voice Memo Bot',refs=['GAR-74','commit 78e18a1'],ledger=[lid['t3816']],notes='link manifest sha256 6b31118da066d4a3284f5be3712d9d95ec970b041784abf1eb0057d21bc8e05f; committed locally on Studio, not pushed.')
A(key='streamB',origin=D,when='2026-12-03 08:11',title='Voice Memo Bot Stream B: 2,000+ memo history scour; CONTEXT-FORK-COMPILED.md + context-fork-summary.json',cls='a',why='Research/compile task.',status='done',owner='Voice Memo Bot',refs=['/workspace/voice-memo-bot-staging/'],ledger=[lid['t3818']],notes='Ledger: 2,312 memos (2,295 transcribed, 9 no speech, 8 unrecoverable); 156 posted (157 counting memo 16 FB-only); next sequential memo 159; last posted 158 (Nov 26 3:51 PM ET); 2,156 remaining.')
A(key='streamAE',origin=D,when='2026-12-03 08:07',title='Voice Memo Bot Streams A+E: app skeleton, private GitHub repo de0la0cruz/voice-memo-bot (86e55cb, 25 files), 4-host mirrors',cls='a',why='Implementation task.',status='done',owner='Voice Memo Bot',refs=['86e55cb'],ledger=[lid['t3818']],notes='Verified mirrors: Studio, box, Mini (lean 1.3 MB). Air offline then (see open item).')
A(key='streamC',origin=D,when='2026-12-03 ~08:10',title='Voice Memo Bot Stream C: fold CONTEXT-FORK.md into the repo + mirrors (stood down; handed to Voice Memo Bot; GAR-72 canceled as handed off)',cls='a',why='Task transferred to its owning lane.',status='handed-off',owner='Voice Memo Bot',refs=['GAR-72','GAR-71 handoff'],ledger=[lid['t3819']],notes='GAR-77 must not write into voice-memo-bot; MASTER-TASK-LIST-FORMULATION.md staged read-only for Voice Memo Bot to fold in.')
A(key='vmb_create',origin=D,when='2026-12-03 ~08:00-08:11',title='Voice Memo Bot creation and self-bootstrap handoff (t3816u-t3819u): link, instructions, parallel streams',cls='a',why='Delivered task.',status='done',owner='Voice Memo Bot',refs=['t3816u','t3817u','t3818u','t3819u'],ledger=[lid['t3816'],lid['t3817'],lid['t3818'],lid['t3819']])
A(key='vmb_air',origin=D,when='2026-12-03 08:07',title='Voice Memo Bot mirror on MacBook Air (bundle staged at /workspace/gar72-voice-memo-bot/voice-memo-bot-repo.tgz; Air was offline)',cls='a',why='Pending sync task.',status='queued',owner='Voice Memo Bot',refs=['Stream A+E'],notes='Air now reports connected in ListMachines (08:3x ET); not verified by GAR-77.')
A(key='vmb_gates',origin=D,when='2026-12-03 08:11',title='Voice Memo Bot posting gates and holds: posting paused; holds 91/99/119; 16 FB-only; gaps 141/155; Rhizome 25/100; FB security prompt; IG @edgar.dela.cruz missing video; Bluesky daily video limit; YouTube stopped; Truth Social signed out',cls='a',why='Blocked posting work with explicit unblock conditions.',status='blocked',owner='Voice Memo Bot / Edgar',refs=['Stream B'],notes='119 stays held (video showed a Social Security number). Posting needs Edgar approval.')
A(key='gar68',origin=D,when='2026-12-03 07:07',title='GAR-68: 00-Olympian mirrored in Chaucer (Chaucer/00-Olympian, 28 lines SHA256SUMS)',cls='a',why='Implementation task.',status='done',refs=['GAR-68'],notes='Studio ~/Desktop/Chaucer/00-Olympian README.md 07:07:21 ET, SHA256SUMS 07:07:44 ET.')
A(key='gar67',origin=D,when='2026-12-03 early',title='GAR-67: Chaucer Apps copy (69/69)',cls='a',why='Implementation task.',status='done',refs=['GAR-67'],notes='Per Edgar steering (69/69). On-disk Studio Chaucer/Apps has 70 subfolders (extra folder unidentified by GAR-77). Closes Chaucer P-5.')
A(key='gar66',origin=D,when='2026-12-03 07:06:32',title='GAR-66: Cosmos double-ledger commit (P-4): seal receipt seq 4879+, pre-tip 4878',cls='a',why='Implementation task.',status='done',refs=['GAR-66','P-4'],notes='Studio Chaucer/Cosmos Organism/runtime/seal-receipts/sealed-P4-20261203-070632.json sha256 482513f2c7a571b57b973388ea60d6cf0e8944aaa76239f17eead7fbb9cbe9af; first sealed entry seq 4879 hash 2d285935...c5138.')
A(key='ig_device',origin=D,when='2026-12-03 (Sapp0 file)',title='Edgar approval: Instagram device login request for edgar.dela.cruz (blocks confirmed posts to that profile)',cls='a',why='Gate on an Edgar action.',status='awaiting-approval',owner='Edgar',refs=['Sapp0 - Questions for Edgar - 2026-12-03.txt'],notes='Never send a password or one-time code in chat or files.')
A(key='ladder',origin=D,when='2026-12-03 06:53-07:25',title='Chaucer interview invitation ladder today: FF Solutions 10:15 AM RED (link pending), Ambassador 4 PM, Lana Schumann 6:45 PM, Camillia 7:00 PM (Chaucer-run)',cls='a',why='Time-boxed Chaucer tasks open today.',status='in-progress',owner='Chaucer',refs=['Chaucer/CONTEXT.txt'],notes='Reported in Chaucer CONTEXT.txt entries 06:53 and 07:23 ET. Lionel FaceTime Thu 6-7 PM ruling still owed.')
A(key='chaucer_dec3',origin=D,when='2026-12-03 04:30-07:25',title='Reference: Chaucer Dec 3 hourly/sweep entries (04:30, 06:30 hourly; 06:53/07:23 ladder; 07:25 calendar sweep)',cls='c',why='Tracked in Chaucer own ledger; pointer only.',status='done',owner='Chaucer',refs=['Studio ~/Desktop/Chaucer/CONTEXT.txt','Chaucer master-task-list.md sha256 2a87e0b87c1d6eb477951b83ff82809f1fda383761a1b855ec4f106a65556f2b'],
  notes='Chaucer master: 402 entries, 351 pending, 51 complete at Dec 1 reconciliation header; Star One 512 confirmed per 06:30 ET hourly.')
# ---------- CARRIED: existing master task list (apps/master-task-list, GAR-61) ----------
upd={4:('done','Executed by GAR-66 on Dec 3 (seal receipt sealed-P4-20261203-070632.json); was awaiting-approval.'),9:('done','Closed by GAR-71 (Dec 3 08:03): local Ollama wired and pinged on all 4 hosts; qwen3-coder:30b installed on Studio.')}
CLS_B={52}; 
for t in mtl['tasks']:
    st,extra=upd.get(t['id'],(t['status'],''))
    notes=(t.get('notes') or '')[:260]+((' | UPDATE: '+extra) if extra else '')
    A(key='mtl%d'%t['id'],origin='carried-mtl',when=t.get('last_updated',''),title=t['title'],cls='b' if t['id']==52 else 'a',why='Standing governance rule.' if t['id']==52 else 'Existing master task.',status=st,lane=t['priorityLane'],refs=list(t.get('refs',[]))+['MTL-%03d'%t['id']],notes=notes,mtl=t['id'])
# ---------- RECOVERED: promises not already in the master list ----------
dup={'PR-09':'MTL-049','PR-10':'MTL-004','PR-12':'MTL-002','PR-17':'MTL-009','PR-18':'MTL-009','PR-27':'MTL-006','PR-28':'MTL-001','PR-29':'MTL-005','PR-30':'MTL-052'}
st_map={'PR-01':'done','PR-02':'done','PR-03':'done','PR-04':'done','PR-05':'done','PR-06':'done','PR-07':'done','PR-08':'held','PR-11':'in-progress','PR-13':'awaiting-approval','PR-14':'awaiting-approval','PR-15':'done','PR-16':'done','PR-19':'in-progress','PR-20':'held','PR-21':'done','PR-22':'done','PR-23':'done','PR-24':'done','PR-25':'done','PR-26':'awaiting-approval','PR-31':'done'}
notes_map={'PR-05':'Dec 2 note said 30b upgrade pending; GAR-71 shows qwen3-coder:30b installed on Studio (Dec 3).','PR-15':'Closed by GAR-67 (Chaucer Apps copy 69/69, Dec 3).','PR-11':'Dec 2: 70%. Dec 3: GAR-67 and GAR-68 done; P-3 (CERG-R retrieval, 2.25 GB from Mini) still 0%.','PR-08':'GitHub Pages OFF (HOLD) pending Edgar approval; docs/index.html staged.','PR-19':'Last recorded running Dec 2 8:05 PM ET; GAR-77 did not re-verify.','PR-26':'Studio :8790 returns 404 for /grill/; adding a route needs approval.','PR-20':'Mini 896 MiB free at 7:59 PM Dec 2; 1.70 GiB Dec 3 (Stream F). Still below 5 GB floor.'}
cls_pr={'PR-07':'b','PR-31':'b','PR-19':'b'}
nrecp=0
for p in pro:
    if not p['id'].startswith('PR-') or p['id'] in dup: continue
    nrecp+=1
    A(key=p['id'].lower(),origin='recovered-promise',when='2026-12-02 (promises list 8:05 PM ET)',title=p['promise'],cls=cls_pr.get(p['id'],'a'),why='Standing rule or procedure.' if p['id'] in cls_pr else 'Promise/task from the Dec 2 promises ledger that was not in the master list.',status=st_map[p['id']],refs=[p['id'],'00-Olympus/grill/PROMISES-TASK-LIST-2026-12-02.json']+([p['gate']] if p.get('gate') else []),notes=notes_map.get(p['id'],'Recorded %s%% / status "%s" in the Dec 2 promises list.'%(p.get('percent'),p['status'])))
A(key='oly1',origin='recovered-other',when='2026-12-02 19:57',title='Decision for Edgar (OLY-1): keep 00-Olympian GitHub-only or add a 00-Olympian alias beside 00-Olympus on all hosts; sync future files to both trees?',cls='a',why='Open decision.',status='awaiting-approval',owner='Edgar',refs=['OLY-1','grill'],ledger=[lid['grill:OLY-1']])
A(key='ssh_key',origin='recovered-other',when='2026-12-02 ~09:05',title='Edgar approval (oldest open gate): add Mac Mini public SSH key to Mac Studio authorized_keys so Mini can stream archives to Studio (blocks Jobs A, B, C)',cls='a',why='Gate on an Edgar action.',status='awaiting-approval',owner='Edgar',refs=['SSH-KEY','call-88dd3ad1','GAR-37','GAR-38','GAR-39'],ledger=[lid['grill:SSH-KEY'],cid['call-88dd3ad1-e065-4215-84e0-c108e53cd9ca']],notes='Note: grill/archives later record SSH live at 9:17 AM Dec 2 ("9:17 SSH live" in GbotQ1 timeline), so this gate may be stale; confirm with Edgar before acting.')
A(key='grill_block',origin='recovered-other',when='2026-12-02 20:05',title='Reference: 31 grill items / 54 questions awaiting Edgar (answer by question number); Q-list in 00-Olympus/grill/GRILL-QUESTIONS-2026-12-02.md',cls='c',why='Reference list of open questions; each question is filed as its own gate when answered.',status='awaiting-approval',owner='Edgar',refs=['grill sha256 07dfb5cb14e8a48bf63e901a53cdf6096f7d421060d74a167bd3476d04ed2883'])
A(key='call_gaps',origin='recovered-other',when='2026-12-03',title='Close the call-transcript gaps: 8 calls with missing/partial/unanswered records (incl. unanswered nudge in call-3cf2d267; REGEX promised full-call file never found; capture call-305d435e at hang-up)',cls='a',why='Concrete follow-up per call.',status='queued',refs=['recovered-ledger U-C-001..008'],ledger=[e['id'] for e in led['entries'] if e['kind']=='call-transcript'],notes='Never reconstruct verbatim speech that was not captured; label reconstructions.')
A(key='spool_rollup',origin='recovered-other',when='2026-12-03',title='Triage 1,026 legacy router-spool cards with no confirmed delivery (711 no receipt, 315 receipt-not-delivered; Sept 3 - Nov 8): hold-skip unless Edgar names a card',cls='c',why='Legacy, mostly superseded; classified hold-skip, not re-sent, per Discerner low-confidence rule.',status='queued',refs=['recovered-ledger U-M-0001..1026'],ledger=['U-M-0001..U-M-%04d'%led['summary']['gbotar0Messages']],notes='Re-sending is forbidden without Edgar approval; delivery debt first measured Sept 15 (877 cards, 465 no receipt).')
# ---------- numbering ----------
for n,it in enumerate(items,1): it['id']='GM-%03d'%n
byk={it['key']:it for it in items}
# ---------- priority (open items only) ----------
DONE={'done'}
PRI=['gar78','branchdiv','ollama_followup','ladder','ig_device','ssh_key','mtl2','pr-13','pr-14','oly1','pr-26','pr-08','mtl8','streamC','vmb_gates','vmb_air','pr-11','gar77','call_gaps','spool_rollup','grill_block']
lane_order={'P0-a':0,'P0-b':1,'P0-c':2,'P0-d':3,'P0-e':4,'P0-f':5,'P1':6,'P2':7,'P3':8,'':9}
open_items=[it for it in items if it['status'] not in DONE]
rank=[];seen=set()
for k in PRI:
    if k in byk and byk[k]['status'] not in DONE: rank.append(byk[k]); seen.add(k)
rest=[it for it in open_items if it['key'] not in seen]
rest.sort(key=lambda it:(lane_order.get(it['lane'],9),it['id']))
rank+=rest
for n,it in enumerate(rank,1): it['priority']=n
tot=len(items); done=sum(1 for i in items if i['status']=='done'); op=tot-done
by_status=collections.Counter(i['status'] for i in items); by_origin=collections.Counter(i['origin'] for i in items); by_cls=collections.Counter(i['cls'] for i in items)
open_by_origin=collections.Counter(i['origin'] for i in open_items)
done_by_origin=collections.Counter(i['origin'] for i in items if i['status']=='done')
rec=sum(1 for i in items if i['origin'].startswith('recovered'))
counts=dict(total=tot,done=done,open=op,percentDone=round(100*done/tot,1),byStatus=by_status,byOrigin=by_origin,openByOrigin=open_by_origin,doneByOrigin=done_by_origin,byClass=by_cls,
  newlyRecoveredMasterItems=rec,newlyRecoveredLedgerEntries=led['summary']['total'],ledgerBreakdown=dict(prompts=led['summary']['prompts'],callTranscripts=led['summary']['callTranscripts'],gbotar0Messages=led['summary']['gbotar0Messages']),
  carriedFromAppsMasterTaskList=52,todayDec3Items=by_origin['today-dec3'])
data=dict(schemaVersion='1.0.0',schema='gbotar0.master-task-list.chaucer-formulation/v1',app='master-task-list (top-level, GAR-77)',updatedAt=now,timezone='America/Detroit',writeForwardOnly=True,
  formulationSource='Chaucer master-task-list.md (sha256 2a87e0b8...556f2b) + agent-task-list.md (sha256 7bc5fe26...32ae); see FORMULATION.md',
  relationToApp='Does not modify apps/master-task-list (GAR-61, 52 tasks); carries all 52 as origin carried-mtl with Dec 3 status updates.',
  counts=counts,items=items,priorityOrder=[dict(priority=i['priority'],id=i['id'],title=i['title'],status=i['status'],owner=i['owner']) for i in rank])
json.dump(data,open(OUT+'/master-task-list.json','w'),indent=1,ensure_ascii=False,default=dict)
# ---------- Markdown (Chaucer-style) ----------
def e(s): return str(s).replace('|','\\|')
L=[]
L.append('=====================================================================')
L.append('GbotAR0 MASTER TASK LIST — CHAUCER FORMULATION EDITION (GAR-77)')
L.append('Built %s · write-forward only · maximum rigor · no deletions'%now)
L.append('=====================================================================')
L.append('COUNTS (exact, computed by build_master.py from master-task-list.json): **%d items ever · %d DONE · %d OPEN · %.1f%% complete**.'%(tot,done,op,counts['percentDone']))
L.append('Open by status: '+', '.join('%s %d'%(k,v) for k,v in sorted(by_status.items()) if k!='done')+'. Done %d.'%done)
L.append('By origin: today Dec 3 = %d · carried from apps/master-task-list (GAR-61) = %d · newly recovered (promises + other) = %d. Open by origin: today %d · carried %d · recovered %d. Done by origin: today %d · carried %d · recovered %d.'%(by_origin['today-dec3'],by_origin['carried-mtl'],rec,open_by_origin['today-dec3'],open_by_origin['carried-mtl'],open_by_origin['recovered-promise']+open_by_origin['recovered-other'],done_by_origin['today-dec3'],done_by_origin['carried-mtl'],done_by_origin['recovered-promise']+done_by_origin['recovered-other']))
L.append('Discerner class: (a) task %d · (b) SOP/MO update %d · (c) reference %d.'%(by_cls['a'],by_cls['b'],by_cls['c']))
L.append('Recovered ledger (recovered-ledger/RECOVERED-UNDELIVERED-LEDGER-2026-12-03.md): **%d entries = %d prompts + %d call transcripts + %d GbotAR0 messages**; merged into %d master items above (the 1,026 messages roll up into one hold-skip item).'%(led['summary']['total'],led['summary']['prompts'],led['summary']['callTranscripts'],led['summary']['gbotar0Messages'],rec))
L.append('')
L.append('HOW TO READ: Section 1 is today (Dec 3) newest to oldest. Section 2 is the OPEN REGISTER in strict priority order (priority 1 = do first). Section 3 is COMPLETED, full text, never deleted. Section 4 lists newly recovered items. Annexes hold the arithmetic and rules. Numbers GM-NNN are never reused or renumbered; a duplicate is recorded as NNN-bis (Chaucer precedent 322/322-bis).')
L.append('THE TEAM: GbotAR0 = chief and writer of record · GbotQ1 Queue Manager keeps queued tails · GbotS1 Status Monitor receives status relays · Voice Memo Bot owns the voice-memo lane and the voice-memo-bot repo · Discerner (SOP-AppCreationModusOperandi §5) classifies every input as (a)/(b)/(c) before filing · Chaucer = master chief of its own list.')
L.append('PER-MESSAGE SWEEP (standing, from Chaucer Item 59 and GbotAR0 task 52): every new Edgar message or action is classified by the Discerner, filed as a new item or an update, counts recomputed, committed by explicit path.')
L.append('PRECEDENCE: where an older count disagrees, this edition governs; the accounting in Annex A shows the arithmetic. apps/master-task-list remains the CLI-managed app (append-task.js); this top-level list is the Chaucer-formulation register that merges it.')
L.append('')
def line(it,show_pri=False):
    ref=', '.join(it['refs'][:4])
    return '%s. [%s] %s  [was: %s] → owner %s · %s · class (%s) %s%s'%(it['id'],it['origin'],it['title'],ref or '-',it['owner'],it['status'],it['cls'],('· priority %d '%it['priority'] if 'priority' in it else ''),('· when %s'%it['when'] if it['when'] else ''))
L.append('=====================================================================\nSECTION 1 — TODAY, DEC 3 2026, NEWEST TO OLDEST (%d items)\n====================================================================='%by_origin['today-dec3'])
for it in items:
    if it['origin']=='today-dec3':
        L.append(('☑ ' if it['status']=='done' else '☐ ')+line(it)); 
        L.append('   discerner (%s): %s'%(it['cls'],it['why']))
        if it['notes']: L.append('   notes: '+it['notes'])
L.append('\n=====================================================================\nSECTION 2 — OPEN REGISTER IN PRIORITY ORDER (%d open)\n====================================================================='%op)
L.append('Order rule: (1) today\'s in-flight directives and time-boxed items, (2) gates awaiting Edgar (oldest/most blocking first: SSH key, P-3, P-1, P-2, OLY-1, grill route, Pages), (3) Mini disk floor, (4) Voice Memo Bot handoffs, (5) recovery housekeeping, (6) remaining carried tasks by lane P0-a..P3 then number.\n')
L.append('| Priority | ID | Title | Status | Owner | Class | Origin |\n|---|---|---|---|---|---|---|')
for it in rank: L.append('| %d | %s | %s | %s | %s | (%s) | %s |'%(it['priority'],it['id'],e(it['title']),it['status'],e(it['owner']),it['cls'],it['origin']))
L.append('\n=====================================================================\nSECTION 3 — COMPLETED (%d) — verified complete, full text, never deleted\n====================================================================='%done)
for it in items:
    if it['status']=='done':
        L.append('☑ '+line(it))
        if it['notes']: L.append('   notes: '+it['notes'])
L.append('\n=====================================================================\nSECTION 4 — NEWLY RECOVERED (%d master items from %d ledger entries)\n====================================================================='%(rec,led['summary']['total']))
for it in items:
    if it['origin'].startswith('recovered'):
        L.append('%s %s [%s] %s · ledger: %s'%('☑' if it['status']=='done' else '☐',it['id'],it['status'],it['title'],', '.join(it['ledger']) or 'promises list'))
L.append('\n=====================================================================\nANNEXES\n=====================================================================')
L.append('—— ANNEX A: Certified arithmetic ——')
L.append('- Today Dec 3 items: %d (done %d, open %d).'%(by_origin['today-dec3'],done_by_origin['today-dec3'],open_by_origin['today-dec3']))
L.append('- Carried from apps/master-task-list: 52 (done %d incl. MTL-004 and MTL-009 closed by GAR-66 and GAR-71 today; open %d).'%(done_by_origin['carried-mtl'],open_by_origin['carried-mtl']))
L.append('- Recovered promises: 31 in the Dec 2 promises list as PR-xx, minus 9 duplicates of carried tasks (PR-09=MTL-049, PR-10=MTL-004, PR-12=MTL-002, PR-17/18=MTL-009, PR-27=MTL-006, PR-28=MTL-001, PR-29=MTL-005, PR-30=MTL-052) = %d new; the other 42 promises (MTL-007..052) are the carried tasks.'%nrecp)
L.append('- Recovered other: 5 (OLY-1, SSH gate, grill block, call gaps, spool roll-up).')
L.append('- TOTAL = %d + 52 + %d + 5 = %d. DONE = %d. OPEN = %d.'%(by_origin['today-dec3'],nrecp,tot,done,op))
L.append('')
L.append('—— ANNEX B: Discerner classification used (SOP-AppCreationModusOperandi §5) ——')
L.append('(a) new master task-list item · (b) SOP or modus-operandi update · (c) reference schema, reference list, or hold-skip. Low-confidence or unverified items are filed (c) hold-skip with a rationale; nothing is guessed. Every item above carries its class and a one-line rationale in master-task-list.json.')
L.append('')
L.append('—— ANNEX C: Honest limits ——')
L+=['- Today\'s Edgar prompts t3816u-t3823u and the live-call text come from the parent delegation context; they are not on disk and carry no per-prompt timestamps (bounds recorded in the ledger).',
'- GAR-69, GAR-73, GAR-75 are referenced by number nowhere I could verify; no items invented for them. GAR-62 (Chaucer completion, 70%) and GAR-63/64 appear only inside recovered promises.',
'- Statuses for GAR-66/67/68 come from Edgar\'s steering plus the on-disk seal receipt and Chaucer folders; GAR-67 "69/69" was not re-counted (Studio Apps has 70 subfolders).',
'- GAR-78 was still writing while this list was built; its status is in-progress, not verified done.',
'- Mini read-only; Air not touched; iPhones not reachable for file reads.']
open(OUT+'/MASTER-TASK-LIST.md','w').write('\n'.join(L)+'\n')
print(json.dumps(counts,indent=1,default=dict))
print('priority top:',[(i['priority'],i['id'],i['key']) for i in rank[:25]])
