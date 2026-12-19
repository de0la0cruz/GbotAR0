import json,re,hashlib
from pathlib import Path
B=Path('/workspace/scratch/4e6b8f10535a')
p=B/'AGNG_Situationship_Generations.txt'
s=p.read_text();main,trace=s.split('\nTRACE MAP\n')
forms={'APH':'aphorism','APO':'aporia','META':'meta','CLM':'claim','PV':'protected_void_candidate','GV':'generated_void','ESS':'bounded_short_essay'}
rows={}
for line in trace.splitlines():
 if re.match(r'^(APH|APO|META|CLM|PV|GV|ESS)\d+ \|',line):
  eid,basis,leap=[v.strip() for v in line.split('|',2)]
  rrefs=[]
  for a,b in re.findall(r'R(\d{2})[–-]R(\d{2})',basis):
   rrefs.extend('R%02d'%n for n in range(int(a),int(b)+1))
  rrefs.extend(re.findall(r'R\d{2}',basis))
  rows[eid]={'research_references':sorted(set(rrefs)),'commission_references':re.findall(r'C\d{2}',basis),'interpretive_leap':leap}
records=[]
for m in re.finditer(r'^((APH|APO|META|CLM|PV|GV|ESS)\d+) — ([^\n]+)\n',main,re.M):
 eid,prefix,title=m.groups()
 rest=main[m.end():].lstrip('\n')
 paras=rest.split('\n\n')
 body='\n\n'.join(paras[:2] if prefix=='ESS' else paras[:1]).strip()
 records.append({'entry_id':eid,'form':forms[prefix],'title':title,'body':body,
  'evidence_class':'GENERATED','status':'DIRECT_OWNER_REVIEW_CANDIDATE / NON_CANONICAL',
  **rows[eid],
  'relation_status':'PROPOSED_INTERPRETATION; never retroactive evidence for Research'})
assert len(records)==len(rows) and {r['entry_id'] for r in records}==set(rows)
ledger=json.loads((B/'AGNG_Situationship_Claim_Ledger.json').read_text())
claims={x['claim_id'] for x in ledger['claims']}
for r in records:
 assert set(r['research_references'])<=claims
 assert r['body']
data={'owner_scope_version':'1.0','composition':'Codex; new literary work',
 'source_text_file':p.name,'source_text_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),
 'record_count':len(records),'entries':records,
 'boundary':'The readable TXT and these complete per-entry records represent the same generated layer. Literary text is not source evidence; Research acceptance is separately reviewed.'}
(B/'AGNG_Situationship_Generation_Records.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
print('Complete generation records:',len(records))
