from pathlib import Path
import json, hashlib, re, shutil, collections, zipfile, sys

BASE=Path('/workspace/scratch/38f72ad72673/agng_work')
OUT=Path('/workspace/scratch/38f72ad72673/AGNG_RHIZOMIC_ATLAS_2026-11-20')
OUT.mkdir(exist_ok=True)
def load(name): return json.loads((BASE/name).read_text())
def dump(path,value): path.write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n')
def sha(data): return hashlib.sha256(data).hexdigest()
inventory=load('source_inventory.json')
by_id={s['source_id']:s for s in inventory}
by_name={s['file_name']:s for s in inventory}
foundation=load('analysis/foundation_map.json')
lived=load('analysis/lived_topology.json')
late=load('analysis/generation_families.json')
root=load('analysis/root_analysis.json')
primary=load('analysis/supplemental_primary.json')
sources=[]
for s in inventory:
    sources.append({'id':s['source_id'],'title':s['file_name'],'sha256':s['sha256'],'size_bytes':s['size_bytes'],
      'physical_lf_lines':s.get('lf_lines'),'role':s['role'],'file_id':s.get('file_id'),
      'library_file_id':s.get('library_file_id'),
      'library_url':('https://chatgpt.com/library?file_id='+s['library_file_id']+'&account_id=personal') if s.get('library_file_id') else None,
      'parent_source_id':s.get('parent_source_id'),'member_path':s.get('member_path'),
      'byte_identical_source_ids':s.get('byte_identical_source_ids',[]),
      'coverage':{'mode':'INVENTORY_OR_STRUCTURAL_INSPECTION','windows':[],'notes':['Recovered and hashed. No full semantic reading claimed.']},
      'admitted_scope':'Documentary evidence for the inspected wording of this supplied artifact in this private interpretive atlas. No project S13/S26 source admission or independent corroboration of underlying claims.'})
source_map={s['id']:s for s in sources}
def set_coverage(source_id,mode,windows=None,notes=None):
    c=source_map[source_id]['coverage']
    c['mode']=mode
    c['windows']=(windows or [])
    c['notes']=notes if isinstance(notes,list) else [notes or 'Only this stated reading scope is claimed.']
for v in foundation['sources'].values():
    c=v['coverage'];set_coverage(by_name[v['filename']]['source_id'],c['mode'],c.get('ranges'),c.get('notes'))
for v in lived['sources']:
    set_coverage(by_name[v['filename']]['source_id'],v['coverage'],v['inspected_windows'],[v['authority'],'Conceptual-body endpoint: '+str(v.get('conceptual_body_end'))])
for v in late['coverage']:
    set_coverage(by_name[v['filename']]['source_id'],v['coverage'],v['read_windows'],v['note'])
pc=primary['coverage']
set_coverage('S083',pc['mode'],pc.get('read_windows_physical_lf',[]),pc.get('limits'))
for s in sources:
    if not by_id[s['id']].get('text_indexable'):
        set_coverage(s['id'],'PACKAGE_MEMBER_INVENTORY',[], 'ZIP inventory inspected; selected member records are separately identified. No blanket reading of packaged data.')
for sid in ['S084','S086','S088','S090']:
    set_coverage(sid,'FULL_SELECTED_MEMBER_READING',[[1,by_id[sid]['lf_lines']]],'This selected member was read; package-wide contents and earlier verification claims are not newly audited.')
for sid in ['S085','S087','S089','S091','S092']:
    set_coverage(sid,'SELECTED_MEMBER_STRUCTURAL_INSPECTION',[],'Metadata, structure or selected portions inspected. No complete semantic read claimed.')
set_coverage('S081','SELECTED_SUBSTANTIVE_WINDOWS',[[1,85],[6181,6196]],'Header, declared assembly method, selected early entries and an access/threshold passage inspected; not all 1,001 draft bodies read.')
set_coverage('S082','STRUCTURAL_AND_SELECTED_TEXT_INSPECTION',[[1,90]],'Historical vocabulary inventory and category structure inspected. Not treated as a current executable registry or semantic authority.')
set_coverage('S014','BYTE_IDENTICAL_DUPLICATE_OF_S013',[],'Byte equality checked. This is not a second independent witness or a second semantic reading.')
evidence=[]
def add_e(id,sid,start,end,quote,meaning,klass):
    text=Path(by_id[sid]['workspace_path']).read_text()
    lines=text.split('\n')
    span='\n'.join(lines[start-1:end])
    evidence.append({'id':id,'source_id':sid,'start_line':start,'end_line':end,'quote':quote,'meaning':meaning,'evidence_class':klass,
      'locator':f'{sid}:L{start}–{end}','source_sha256':by_id[sid]['sha256'],'span_sha256':sha(span.encode()),
      'quote_exact_in_span':quote in span,
      'warrant':'The located wording supports a bounded textual reading. Its conjunction with other passages remains an interpretation.'})
for e in foundation['anchors']:
    add_e(e['anchor_id'],by_name[e['filename']]['source_id'],e['line_start'],e['line_end'],e['short_exact_quote'],e['meaning'],e['status'])
for e in lived['evidence']:
    add_e(e['evidence_id'],by_name[e['file_name']]['source_id'],e['line_start'],e['line_end'],e['exact_quote'],e['source_local_meaning'],e['evidence_class'])
for e in late['evidence']:
    add_e(e['evidence_id'],by_name[e['filename']]['source_id'],e['line_start'],e['line_end'],e['short_exact_quote'],e['textual_claim'],e['evidence_class'])
for e in root['evidence']:
    add_e(e['id'],e['source_id'],e['line_start'],e['line_end'],e['quote'],e['reading'],e['class'])
for e in primary['anchors']:
    add_e(e['anchor_id'],e['source_id'],e['line_start'],e['line_end'],e['short_exact_quote'],e['meaning'],e['status'])
e_map={e['id']:e for e in evidence}
for sid in {e['source_id'] for e in evidence}:
    c=source_map[sid]['coverage']
    c['anchor_windows']=[[e['start_line'],e['end_line']] for e in evidence if e['source_id']==sid]
    if c['mode']=='INVENTORY_OR_STRUCTURAL_INSPECTION':
        c['mode']='SELECTED_SOURCE_WINDOWS'
        c['windows']=c['anchor_windows']
        c['notes']=['Exact windows used for the source anchors inspected; full artifact reading not claimed.']
bridges=[]
def bridge(id,title,refs,concepts,relation,proposal,operation,counter,leap,family):
    bridges.append({'id':id,'title':title,'evidence_refs':refs,'concepts':concepts,'relation':relation,
      'proposal':proposal,'operation':operation,'counterreading':counter,'interpretive_leap':leap,
      'family':family,'status':'GENERATED_INTERPRETIVE_PROPOSAL',
      'source_ids':sorted({e_map[x]['source_id'] for x in refs if x in e_map}),
      'topology_kind':'EVIDENCE_LINKED_HYPEREDGE','independent_corroboration_claimed':False})
for b in foundation['bridges']:
    bridge(b['bridge_id'],b['title'],b['source_anchor_ids'],b['from_concepts']+b['to_concepts'],b['relation_type'],b['new_contribution'],b['usable_operation'],b['counterreading_or_limit'],b['interpretive_leap'],'System architecture')
for b in lived['bridges']:
    bridge(b['bridge_id'],b['title'],b['evidence_refs'],b['concepts'],'CONSTRUCTIVE_CROSS_READING',b['constructive_extension'],b['new_generation_seed'],b['counterreading_or_limit'],b['interpretive_leap'],'Lived topology')
for b in late['bridges']:
    bridge(b['bridge_id'],b['title'],b['evidence_refs'],[],b['relation_type'],b['proposal'],b['generative_return'],b['counterreading_or_limit'],'The relation is a newly proposed conjunction of distinct source passages; exact quotations do not by themselves establish it.','Generation families')
for b in root['bridges']:
    bridge(b['id'],b['title'],b['evidence'],[b['from'],b['to']],b['relation'],b['contribution'],b['contribution'],b['counterpressure'],'New cross-family interpretation; no demonstrated causal genealogy or empirical result claimed.','Archive, applications and conversation')
for b in primary['bridges']:
    bridge(b['bridge_id'],b['title'],b['primary_anchors']+b['architecture_anchors'],[],b['relation'],b['proposal'],b['usable_operation'],b['counterreading'],b['interpretive_leap'],'Early witness and later architecture')
b_map={b['id']:b for b in bridges}
generations=[]
for g in load('analysis/new_generations.json')+late['generations']:
    v=dict(g);v['id']=v.pop('entry_id');generations.append(v)
for i,b in enumerate(primary['bridges'],1):
    generations.append({'id':f'SP-G{i:03}','form':'APHORISM','title':b['title'],'text':b['new_generation_seed'],
       'research_refs':[b['bridge_id']],'evidence_class':'GENERATED','interpretive_leap':'Original literary condensation of this proposed bridge; not a quotation from the early witness.'})
for g in generations:
    if g['id']=='NEW-G039': g['additional_source_locator']='S006:L153–159; inherited grounding void, not a newly filled answer.'
routes=[
 ('ROUTE-MAKING','Making and changed instruments',['wish','discernment','artifact','reception','revised possibility'],['LATE-B001','LT-ARTIFACT','R-B01','FB04'],'What useful concern survives the correction of its first instrument?'),
 ('ROUTE-RELATION','Cooperation and the third result',['living context','encounter','contribution','response','freedom to differ'],['LT-CLARITY','FB17','SP-B02'],'What becomes possible together while the participants retain their own standing?'),
 ('ROUTE-TRACE','Traces and consequential corrections',['event','wording','version','interpretation','later use'],['FB05','FB14','LT-ANCESTRY','R-B07'],'Which later readings should change when a source or inference is corrected?'),
 ('ROUTE-RELEASE','Release and a memory’s changed use',['attachment','memory','changed use','present room','possible return'],['R-B14','LATE-B004','LT-OPENNESS'],'How can a retained trace become available for another use without prescribing return?'),
 ('ROUTE-PLACE','Places and conditions of entry',['horizon','participation','description','access','provision'],['LT-PARTICIPANT','LT-ACCESS','SP-B07','LATE-B002'],'What route is imaginable, permitted, supported or actually usable?'),
 ('ROUTE-ATHEOLOGY','Language after sovereignty',['name','office','challenge','specific negation','remainder'],['LT-THEOLOGY','FB18','LATE-B013'],'Which object of negation changed, and does the remainder acquire a new unquestionable authority?'),
 ('ROUTE-CARE','Care and continued provision',['vulnerability','attention','discernment','proportionate act','maintenance'],['LT-CARE','LT-REPAIR','FB07','LT-MAINTAIN'],'What supports a future use, whose effort sustains it, and who can revise the arrangement?'),
 ('ROUTE-SCALE','Scale and specified comparisons',['image','defined object','chosen relation','comparison','new question'],['FB20','LATE-B001','SP-B06'],'What can this analogy help distinguish before it is asked to unify domains?'),
 ('ROUTE-PUBLIC','Public form and reception',['private inquiry','selected claim','genre','reader','reply'],['SP-B02','LATE-B011','LATE-B028','LATE-B029'],'What makes this one encounter intelligible without exposing an entire private archive?'),
 ('ROUTE-UNEXPECTED','Words that revise a vocabulary',['occurrence','contextual difference','counterexample','new relation','revised vocabulary'],['FB15','SP-B04','LATE-B027'],'What does this passage do that a familiar keyword classification would miss?'),
 ('ROUTE-CONTINUING','Finishing and beginning again',['support','recoverability','finite completion','release','later beginning'],['LT-CLOSURE','LT-OPENNESS','FB22','SP-B08'],'What can be finished now so a later beginning requires less avoidable effort?')
]
routes=[{'id':a,'title':b,'concepts':c,'bridge_refs':d,'prompt':e,'status':'GENERATED_EDITORIAL_TRAVERSAL'} for a,b,c,d,e in routes]
unknown_route=[(r['id'],b) for r in routes for b in r['bridge_refs'] if b not in b_map]
if unknown_route: raise ValueError(unknown_route)
inherited=load('corpus/AGNG2_Whole_System_Crosswalk_All_30_2026-09-21.json')
tensions=[dict(t, id=f'TENSION-{i:02}') for i,t in enumerate(late['tensions'],1)]
stats={'retrieved_artifacts':83,'selected_package_members':9,'source_records':len(sources),'exact_source_anchors':len(evidence),'proposed_bridges':len(bridges),'new_literary_entries':len(generations),'traversal_routes':len(routes),'inherited_agng2_entries':30,'inherited_agng2_edges':9,'sources_with_exact_anchors':len({e['source_id'] for e in evidence})}
data={'title':'AGNG — Rhizome of Living Relations','date':'2026-11-20','system':'• AntiGod_:_NotGod •','status':'PRIVATE_GENERATED_OWNER_REVIEW_DERIVATIVE',
  'summary':'An expansive source-linked atlas of cooperation, formation, reception and further possibility across the available AGNG corpus.',
  'central_proposal':'To generate well is to make a further encounter possible without having to dictate its outcome.',
  'scope':'83 retrieved artifacts plus nine selected package members. Extensive cross-family mapping; not every existing SOURCE archive or every recovered line was read. Reading depth is recorded per artifact.',
  'stats':stats,'sources':sources,'evidence':evidence,'bridges':bridges,'generations':generations,'routes':routes,'tensions':tensions,
  'conversation_motifs':root['conversation_motifs'],'families':load('analysis/system_families.json'),'primary_reading_findings':primary.get('extended_reading_findings',[]),
  'inherited_agng2':{'source':'S002','entries':inherited['entries'],'edges':inherited['source_topology_edges'],'routes':inherited['source_principal_routes'],'crosscutting_roles':inherited['generated_crosscutting_roles']},
  'topology':{'kind':'Typed evidence-linked hypergraph with editorial traversal routes','bridge_rule':'A bridge connects its exact evidence spans and inspected source artifacts as a proposed interpretation. It does not manufacture all pairwise relations among its members.','concept_labels':'Navigation vocabulary, not automatic assertions of source-local identity.','cycles':'Interpretive routes may loop. Current-generation evidence ancestry runs from sources through proposed bridges to literary entries; Generations are not evidence for Research.','no_claims':['metric distance','causal graph','mathematical homeomorphism','physical quantum entanglement','exhaustive corpus ontology']},
  'duplication_checks':late['duplication_checks']+[{'claim':'S013 and S014 have identical bytes','sha256':by_id['S013']['sha256'],'verified_this_run':by_id['S013']['sha256']==by_id['S014']['sha256']}],
  'boundaries':{'canonical_admission':False,'s13_s26_execution':False,'independent_project_audit':False,'external_research_newly_verified':False,'originals_changed':False,'remote_device_or_icloud_write':False,'external_provider_rotation_applied':False},
  'source_admission':'Inspected artifacts are used only within their stated documentary scope for this derivative. No claim of project runtime ADMITTED state.',
  'review_kind':'Author consistency checks plus separate-agent editorial cross-checks; not independent S13/S26 audit.'}
errors=[]
if len(e_map)!=len(evidence): errors.append('Duplicate evidence IDs')
if len(b_map)!=len(bridges): errors.append('Duplicate bridge IDs')
if len({g['id'] for g in generations})!=len(generations): errors.append('Duplicate generation IDs')
errors.extend('Inexact quote '+e['id'] for e in evidence if not e['quote_exact_in_span'])
for b in bridges:
    errors.extend(b['id']+' unresolved evidence '+r for r in b['evidence_refs'] if r not in e_map)
for g in generations:
    errors.extend(g['id']+' unresolved research '+r for r in g['research_refs'] if r not in b_map)
for f in data['families']:
    errors.extend(f['id']+' unresolved bridge '+r for r in f['bridge_refs'] if r not in b_map)
    errors.extend(f['id']+' unresolved source '+r for r in f['source_ids'] if r not in source_map)
for s in inventory:
    if sha(Path(s['workspace_path']).read_bytes())!=s['sha256']:errors.append('Input hash changed '+s['source_id'])
if inherited['total_entries']!=30 or len(inherited['entries'])!=30:errors.append('Inherited entry count mismatch')
if len(inherited['source_topology_edges'])!=9:errors.append('Inherited edge count mismatch')
all_text=json.dumps(data,ensure_ascii=False)
for forbidden in ['6410-82-2620','AGNG_HoloArchive_RECOVERY_KEY.txt']:
    if forbidden in all_text:errors.append('Excluded personal or credential material present')
coverage_counts=collections.Counter(s['coverage']['mode'] for s in sources)
validation={'date':'2026-11-20','kind':'MECHANICAL_INTEGRITY_AND_BOUNDED_COLLABORATIVE_REVIEW','stats':stats,
 'exact_quote_checks':{'checked':len(evidence),'matching':sum(e['quote_exact_in_span'] for e in evidence)},
 'all_input_hashes_unchanged':not any('Input hash' in e for e in errors),'reference_integrity':not any('unresolved' in e for e in errors),
 'original_agng2_map':'Preserved verbatim as 07_AGNG2_INHERITED_MAP.json; prior statuses not promoted',
 'duplicate_format_caution':True,'coverage_counts':dict(coverage_counts),'errors':errors,'reader_test':'PENDING_LOCAL_TEST',
 'not_performed':['independent S13/S26 audit','full end-to-end semantic reading of all artifacts','original remote SOURCE tree inventory','underlying historical citation re-verification','iCloud or Studio/Mini delivery','canonical promotion','provider runtime mutation']}
if errors:
    dump(OUT/'08_VALIDATION.json',validation)
    print(json.dumps({'errors':errors},ensure_ascii=False,indent=2));sys.exit(1)
dump(OUT/'03_RHIZOME.json',data)
dump(OUT/'04_SOURCE_COVERAGE.json',{'date':'2026-11-20','scope':data['scope'],'counts':dict(coverage_counts),'sources':sources})
dump(OUT/'08_VALIDATION.json',validation)
shutil.copyfile(BASE/'ATLAS_ESSAY.md',OUT/'01_RESEARCH_AND_SYSTEM_MAP.md')
shutil.copyfile(BASE/'ATLAS_ESSAY.md',OUT/'01_RESEARCH_AND_SYSTEM_MAP.txt')
shutil.copyfile(by_id['S002']['workspace_path'],OUT/'07_AGNG2_INHERITED_MAP.json')

def refs_for(b): return '; '.join(f"{r} ({e_map[r]['locator']})" for r in b['evidence_refs'])
catalog=['AGNG — PROPOSED RHIZOMIC BRIDGES','20 November 2026','New interpretations for Owner review. Every connection remains a proposed reading; the exact located words alone do not establish it.','']
for b in bridges:
    catalog += [b['title'],f"{b['id']} · {b['family']} · {b['relation']}",b['proposal'],'','Generative operation: '+b['operation'],'Counterreading: '+b['counterreading'],'Interpretive leap: '+b['interpretive_leap'],'Evidence: '+refs_for(b),'','—','']
(OUT/'09_COMPLETE_BRIDGE_CATALOG.txt').write_text('\n'.join(catalog))
ledger=['AGNG — EXACT EVIDENCE AND SOURCE LEDGER','1-based physical LF lines, inclusive. Quotes are excerpts from user-supplied artifacts. Earlier generated interpretations retain their derivative status.','']
for e in evidence:
    ledger += [e['id']+' · '+e['locator'],source_map[e['source_id']]['title'],'“'+e['quote']+'”','Textual reading: '+e['meaning'],'Class: '+e['evidence_class'],'Source SHA-256: '+e['source_sha256'],'Span SHA-256: '+e['span_sha256'],'','—','']
(OUT/'05_EVIDENCE_LEDGER.txt').write_text('\n'.join(ledger))
gens=['AGNG — FURTHER ENCOUNTERS','A generative literary archive · 20 November 2026','Private Owner-review derivative. All entries below are newly generated philosophical-literary compositions. Their Research references identify proposed crossings rather than empirical proof. Titles are unnumbered; entry IDs preserve reconstructible lineage.','']
for g in generations:
    gens += [g['title'],g['text'],'',f"{g['id']} · {g['form']} · GENERATED",'Research: '+'; '.join(g['research_refs']),'Interpretive leap: '+g['interpretive_leap']]
    if g.get('additional_source_locator'):gens+=['Additional source: '+g['additional_source_locator']]
    gens+=['','—','']
(OUT/'02_GENERATIONS.txt').write_text('\n'.join(gens))
dump(OUT/'02_GENERATIONS.json',generations)
routes_text=['AGNG — ROUTES AND PRODUCTIVE TENSIONS','The routes are proposed editorial itineraries, not new runtime sectors or source-certified causal sequences.','']
for r in routes:
    routes_text += [r['title'],' → '.join(r['concepts']),r['prompt'],'Bridges: '+'; '.join(r['bridge_refs']),'','—','']
routes_text += ['Tensions kept in play','']
for t in tensions:
    routes_text += [t['title'],t['productive_question'],'Evidence: '+'; '.join(t['evidence_refs']),'','—','']
(OUT/'06_TENSIONS_AND_ROUTES.txt').write_text('\n'.join(routes_text))
scope=['AGNG — SOURCE COVERAGE AND ACCESS','This ledger distinguishes recovered bytes, reading depth and interpretive use. Counts include formatting variants and package containers; they are not counts of independent works.','']
for s in sources:
    scope += [s['id']+' · '+s['title'],s['coverage']['mode'],f"{s['size_bytes']:,} bytes · SHA-256 {s['sha256']}",'Windows: '+str(s['coverage']['windows'])]+s['coverage']['notes']+['Link: '+(s['library_url'] or 'No separate Library record'),'']
(OUT/'04_SOURCE_COVERAGE.txt').write_text('\n'.join(scope))
family_text=['AGNG — SYSTEM FAMILY CROSSWALK','Family placement is navigational. Evidence and reading depth remain available in the source and bridge ledgers.','']
for f in data['families']:
    family_text += [f['title'],f['contribution'],'Procreative operation: '+f['operation'],'Source family: '+'; '.join(f['source_ids']),'Bridges: '+'; '.join(f['bridge_refs']),'','—','']
(OUT/'10_SYSTEM_FAMILY_CROSSWALK.txt').write_text('\n'.join(family_text))
appendices=OUT/'appendices';appendices.mkdir(exist_ok=True)
for f in ['foundation_map.md','lived_topology.md','generation_families.md','supplemental_primary.md','quality_review.json','root_analysis_review.json','generation_review.json']:
    p=BASE/'analysis'/f
    if p.exists(): shutil.copyfile(p,appendices/f)
readme=f'''AGNG — RHIZOME OF LIVING RELATIONS
20 November 2026
• AntiGod_:_NotGod •

PURPOSE
An expansive, generative reading of the available corpus. The atlas asks what further questions, capacities, forms and encounters its connections make possible.

CONTENTS
01_RESEARCH_AND_SYSTEM_MAP.txt / .md — main synthesis and interpretation.
02_GENERATIONS.txt / .json — {len(generations)} new aphorisms, aporias, metas, claims, void records, essays and parables, separately identified as generated.
03_RHIZOME.json — machine-readable proposed bridges, evidence, sources, routes and Generations.
04_SOURCE_COVERAGE.txt / .json — reading depth for every recovered artifact and selected package member.
05_EVIDENCE_LEDGER.txt — {len(evidence)} exact quote/location capsules.
06_TENSIONS_AND_ROUTES.txt — eleven traversals plus unresolved disagreements.
07_AGNG2_INHERITED_MAP.json — exact prior thirty-entry AGNG2 map, retained as its own historical derivative.
08_VALIDATION.json — mechanical verification results and actual review boundary.
09_COMPLETE_BRIDGE_CATALOG.txt — all {len(bridges)} proposed connections, operations and counterreadings.
10_SYSTEM_FAMILY_CROSSWALK.txt — seventeen navigational families, their contributions and productive operations.
AGNG_Rhizome_Reader.html — offline searchable reader. Open after extracting the ZIP. No server, API key, account login or network is required to read the embedded atlas. Source links open the corresponding existing Library artifact only when selected.
appendices/ — detailed research memoranda and bounded collaborative cross-checks.
MANIFEST.json — output byte lengths and SHA-256 hashes, excluding the manifest itself.

STATUS
This is a private generated Owner-review derivative. It is not a canonical promotion, an S13/S26 execution, an independently audited result, a cloud deployment or an iCloud/Studio/Mini transfer.

COVERAGE
83 retrieved artifacts and nine selected package members. The atlas maps the available families extensively. Reading depth varies and is recorded; several large witnesses and the 1,001-entry draft collection were inspected through selected windows. The full remote SOURCE trees and encrypted vault were not accessed.

HOW TO READ
Start with the Research essay or a route. Open a bridge, read its contribution and counterreading, then consult its exact evidence. Literary Generations continue those proposed relations; they do not retroactively prove them. A source's quote establishes wording, not automatically a causal, theological or empirical connection.

PRIVACY
This package contains selected source excerpts and private interpretive work. It is not encrypted and should be handled as private. It contains no copied encrypted vault, recovery key, full device backup, credentials or unrelated personal files. It does not upload anything automatically.

REPRODUCTION
Each quote uses a source ID, SHA-256 and 1-based physical LF line range. Source records retain artifact identity and package-member ancestry. SHA-256 verifies byte identity, not philosophical truth. Existing source bytes were unchanged. Date labels inside historical artifacts remain their own source claims.
'''
(OUT/'START_HERE.txt').write_text(readme)
print(json.dumps({'out':str(OUT),'stats':stats,'generation_forms':dict(collections.Counter(g['form'] for g in generations)),'coverage_counts':dict(coverage_counts),'errors':errors},ensure_ascii=False,indent=2))
