import json,hashlib,zipfile
from pathlib import Path
B=Path('/workspace/scratch/4e6b8f10535a')
names_roles=[
 ('AGNG_Situationship_Owner_Scope_v1_0.txt','scope capture: verbatim seed and labeled operational digest'),
 ('AGNG_Situationship_Research.txt','Research layer, readable'),
 ('AGNG_Situationship_Source_Register.json','bounded source admission and unresolved identities'),
 ('AGNG_Situationship_Evidence_Witnesses.json','captured excerpt text and exact excerpt digests'),
 ('AGNG_Situationship_Claim_Ledger.json','explicit research lineage, counterreadings, limits'),
 ('AGNG_Situationship_Generations.txt','Generation layer, readable'),
 ('AGNG_Situationship_Generation_Records.json','complete per-entry text and metadata'),
 ('AGNG_Situationship_Coverage_Log.txt','performed coverage and exclusion log'),
 ('AGNG_Situationship_Independent_Research_Review.txt','independent documentary Research contract and findings'),
 ('AGNG_Situationship_Independent_Generation_Review.txt','independent documentary Generation contract and findings'),
 ('AGNG_Situationship_Run_and_Review_Record.txt','current authority, actual route, blockers and completion posture')
]
for name in ['AGNG_Situationship_Independent_Research_Review.txt','AGNG_Situationship_Independent_Generation_Review.txt']:
 s=(B/name).read_text()
 assert 'ACCEPTABLE_WITH_RECORDED_LIMITS' in s,name
assert 'PENDING_FINAL_REVIEW_RECORD' not in (B/'AGNG_Situationship_Run_and_Review_Record.txt').read_text()
artifacts=[]
for name,role in names_roles:
 data=(B/name).read_bytes()
 artifacts.append({'filename':name,'role':role,'byte_length':len(data),'sha256':hashlib.sha256(data).hexdigest()})
manifest={'run_slug':'agng-situationship','scope_version':'1.0','date':'2026-10-11',
 'status':'DIRECT_OWNER_REVIEW_DRAFT / NON_CANONICAL / NOT_EXECUTED_THROUGH_S13_S26',
 'owner_acceptance':'PENDING','generation_entries':66,
 'scope_capture_limit':'The scope TXT is a labeled digest plus verbatim seed, not the full original message.',
 'source_custody_limit':'Excerpt hashes identify captured excerpts only; original whole-source revisions and five frozen TXT identities are not authenticated.',
 'review_boundary':'Two separate documentary model-agent review contracts; neither is an S13/S26 audit certificate or Owner acceptance.',
 'artifacts':artifacts,
 'integrity_note':'This manifest does not hash itself. File and transport integrity do not establish semantic acceptance.'}
mp=B/'AGNG_Situationship_Manifest.json'
mp.write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
zp=B/'AGNG_Situationship_v1_0_Owner_Review_Packet.zip'
with zipfile.ZipFile(zp,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
 for name,role in names_roles:z.write(B/name,arcname=name)
 z.write(mp,arcname=mp.name)
with zipfile.ZipFile(zp) as z:
 assert z.testzip() is None
 assert len(z.namelist())==12
 for a in artifacts:assert hashlib.sha256(z.read(a['filename'])).hexdigest()==a['sha256']
uploads=[{'local_path':str(B/name),'purpose':'create_library_file','library_artifact_type':kind} for name,kind in [
 ('AGNG_Situationship_Generations.txt','report'),
 ('AGNG_Situationship_Research.txt','report'),
 ('AGNG_Situationship_Run_and_Review_Record.txt','report'),
 (zp.name,'other')]]
(B/'situations-upload-request.json').write_text(json.dumps({'uploads':uploads}))
print(json.dumps({'packet':zp.name,'members':12,'size_bytes':zp.stat().st_size,'upload_count':len(uploads)}))
