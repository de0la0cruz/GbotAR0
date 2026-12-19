import json, hashlib, re
from pathlib import Path

B=Path('/workspace/scratch/4e6b8f10535a')
def digest(text):
    data=text.encode('utf-8')
    return {'sha256':hashlib.sha256(data).hexdigest(),'byte_length':len(data),'encoding':'UTF-8'}
def save(name,obj): (B/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
register=json.loads((B/'AGNG_Situationship_Source_Register.json').read_text())
records=register['records']; byid={x['source_id']:x for x in records}
c=byid['C04']
c.update({
 'title':'A.G. N.G. — Situationship Owner Survey, Version 1.0',
 'date_or_version':'Version 1.0; prepared and received 2026-10-11',
 'supersedes':'C04 pre-v1.0 survey record from the preceding message; same run, revised scope',
 'citation_or_locator':'Latest Owner message; sections 2–4, 6–8, 10–14',
 'exact_passages_used':[
  {'excerpt':'The task is not to preserve the attachment merely because it once existed.','locator':'Section 2, seed, seventh line'},
  {'excerpt':'The task is to investigate what remains when attachment withdraws, when memory persists without obligation, and when forgetting becomes not erasure but transformation.','locator':'Section 2, seed, eighth line'},
  {'excerpt':'An encounter with not loving anyone, yet being placed in a necessary, forceful, and terrible situation of forgetting.','locator':'Section 2, seed, second line'},
  {'excerpt':'An encounter with forgetfulness, which is in itself always already divine.','locator':'Section 2, seed, third line'},
  {'excerpt':'fuck God into non-being','locator':'Section 4, retained phrase'},
  {'excerpt':'The phrase “preceded the name” must not become an unmarked factual claim about cosmic chronology.','locator':'Section 4, operator distinctions'},
  {'excerpt':'Generation must never retroactively become evidence for Research.','locator':'Section 8, final relation between layers'},
  {'excerpt':'Author self-checks are not independent audits.','locator':'Section 12, audit distinction'},
  {'excerpt':'Any direct fallback draft must remain clearly marked as a direct Owner-review draft rather than an audited S26 result.','locator':'Section 11, fallback boundary'},
  {'excerpt':'Its presence establishes what the narrator says.','locator':'Not used: placeholder removed below'}
 ]
})
c['exact_passages_used']=c['exact_passages_used'][:-1]
c['verification_status']='Owner text directly available; selected wording captured. Scope file is a labeled digest plus verbatim seed, not original-message bytes.'
c['scope_of_relevance']='Governing scope; Owner narration; required conceptual distinctions and review boundaries.'
byid['T05']['exact_passages_used']['excerpt']='a being beyond Being'

witnesses=[]
for s in records:
    sid=s['source_id']
    s['admitted_by']='Root documentary-research compiler' if s['admission_status']=='ADMITTED' else None
    s['admission_evidence']='Recorded direct passage inspection and bounded classification; review contracts are separate.' if s['admission_status']=='ADMITTED' else 'Unavailable exact identity or failed access; no evidentiary admission.'
    s['admitted_scope']=s.get('admission_scope',s['scope_of_relevance']) if s['admission_status']=='ADMITTED' else None
    s['sha256']=None
    s['byte_length']=None
    s['original_digest_status']='Original whole-source bytes not frozen or hash-authenticated in this run. Any supplied historical digest is reported separately.'
    s['edition_translation']=s.get('date_or_version')
    s['rights_access_limits']='Selected excerpts and locators only; no full-work redistribution or access beyond the inspected representation.'
    s['disallowed_uses']=['runtime or canonical admission','claims outside admitted scope','another person’s intentions or diagnosis','quotation treated as automatic proof of an interpretive relation']
    if 'supersedes' not in s: s['supersedes']=None
    if s['admission_status']!='ADMITTED':
        s['selected_witness_ids']=[]
        continue
    raw=s['exact_passages_used']
    if isinstance(raw,list): selected=raw
    else: selected=[{'excerpt':raw.get('excerpt'), 'locator':s['citation_or_locator'], 'inspected_selection':raw.get('inspected_selection')}]
    ids=[]
    for n,x in enumerate(selected,1):
        if not x.get('excerpt'): continue
        wid=f'{sid}-W{n:02}'
        ids.append(wid)
        text=x['excerpt']
        witnesses.append({
          'span_id':wid,'source_id':sid,'source_version':s['date_or_version'],
          'source_class':s['evidence_class'],'excerpt_text':text,
          'citation_locator':x.get('locator',s['citation_or_locator']),
          'inspected_window':x.get('inspected_selection',s['citation_or_locator']),
          'normalization':'UTF-8; displayed quotation transcription; source-specific line-wrap normalization disclosed in register where applicable.',
          **digest(text),
          'hash_scope':'EXCERPT_TEXT_ONLY; not a hash of the inspected window or original whole source',
          'relation_status':'EXACT_EXCERPT_ANCHOR; conceptual relations remain proposed interpretations',
          'source_record_admission_status':s['admission_status']
        })
    s['selected_witness_ids']=ids
register['owner_scope_version']='1.0'
register['scope']='Bounded documentary admission for the direct draft only. Original whole-source digests remain unavailable. Excerpt-witness hashes identify captured text, not source authority.'
save('AGNG_Situationship_Source_Register.json',register)
save('AGNG_Situationship_Evidence_Witnesses.json',{
 'status':'FROZEN_SELECTED_EXCERPT_WITNESSES / NON_CANONICAL',
 'scope_version':'1.0','frozen_before_final_research_acceptance':True,
 'critical_limit':'This is selected quotation custody. Whole-source revision identity is not authenticated. The five historical frozen TXT identities remain unresolved. These witnesses cannot satisfy unspecified exact-byte S13/S26 gates.',
 'owner_scope_capture':{'file':'AGNG_Situationship_Owner_Scope_v1_0.txt',**digest((B/'AGNG_Situationship_Owner_Scope_v1_0.txt').read_text()),'scope':'Generated operational digest and verbatim seed; not entire original message'},
 'witnesses':witnesses
})

refs={
 'R01':['C04-W03','C02-W02'],
 'R02':['C04-W02','P02-W01','C01-W03'],
 'R03':['C04-W01','C02-W08'],
 'R04':['C04-W03','P01-W01','M05-W01'],
 'R05':['C04-W02','M02-W01','M03-W01','M04-W01'],
 'R06':['C04-W03','C02-W07'],
 'R07':['C04-W05','T01-W01','T05-W01'],
 'R08':['C04-W05','P01-W01','T04-W01'],
 'R09':['C04-W05','T03-W01','T04-W01','T05-W01'],
 'R10':['C04-W04','T01-W01','T06-W01'],
 'R11':['C04-W05','T01-W01','T02-W01','T03-W01','T04-W01','T05-W01','T06-W01'],
 'R12':['C04-W02','T06-W01','C02-W08'],
 'R13':['C01-W01','C02-W02','C03-W01','C04-W02'],
 'R14':['C04-W07','C04-W08'],
 'R15':['C04-W03','P02-W01'],
 'R16':['C04-W02'],
 'R17':['C04-W04','T01-W01'],
 'R18':['C04-W02','C02-W07']
}
counter={
 'R01':'Narrated compulsion does not prove an external agent or objective necessity.',
 'R02':'Representations may concern real interactions; distinguishing an image does not prove the relation imaginary.',
 'R03':'Independent promises or obligations may persist even if emotion diminishes.',
 'R04':'A later self-description might differ; none is imposed here.',
 'R05':'Measured accessibility, affect, and life meaning need not change together; M03 and M04 disagree on the tested effect.',
 'R06':'A genuine later benefit is possible; it still does not by itself establish prior necessity.',
 'R07':'Some theologies retain divinity beyond failed descriptions; refusal of authority can nevertheless have real consequences.',
 'R08':'Intensity can expose vulnerability as well as express mastery; no single account of eros is assumed.',
 'R09':'A real decrease in authority can occur despite continued naming; repetition does not universally imply dependence.',
 'R10':'A proposed normative remainder may be argued for; the warning does not refute every ultimate.',
 'R11':'The candidate remainders conflict; rhetorical satisfaction cannot select among them.',
 'R12':'Specific obligations can constrain conduct irrespective of the proposed stance on feeling.',
 'R13':'Agency and appropriation remain possible; unpossessed presence is not the only demonstrated account.',
 'R14':'Stopping leaves real research gaps; incompleteness cannot be relabeled as performed work.',
 'R15':'Grief and persistent narrowing may overlap; no diagnostic exclusion is established.',
 'R16':'Avoidance can protect, harm, or do neither depending on context.',
 'R17':'Failure to observe is method-relative and need not establish nonexistence; apophasis is not an empirical detection method.',
 'R18':'A cessation may genuinely open freedom; the distinction prevents presuming that result.'
}
limits={
 'R01':'One narrative only; interpersonal conditions independently unknown.',
 'R02':'Analytical categories, not a reconstruction of actual events.',
 'R03':'Normative argument; no experiment establishes the duty or its absence.',
 'R04':'Semantic possibilities; not hidden-love detection.',
 'R05':'No autobiographical-erasure protocol, causal personal inference, or clinical recommendation.',
 'R06':'Value argument; no necessary outcome of loss established.',
 'R07':'No test of a deity’s existence performed.',
 'R08':'Generated interpretation of the operator; no claim that a historical author formulated this project.',
 'R09':'Conceptual possibility, not general psychological law.',
 'R10':'Metaphysical hypotheses remain provisional.',
 'R11':'Unresolved alternatives; no universal ontology inferred.',
 'R12':'Normative proposal; no adjudication of unprovided commitments.',
 'R13':'Corpus commentary remains derivative and the primary passage remains a counterpart.',
 'R14':'Direct-draft completion only; inaccessible runtime remains unexecuted.',
 'R15':'Working vocabulary only, not diagnostic categories or a clinical assessment.',
 'R16':'No detailed conduct or outcomes supplied; cannot classify this narrator’s action.',
 'R17':'Comparison of registers; not proof for or against a divinity.',
 'R18':'No measured before/after action-space in this narrated case.'
}
wmap={w['span_id']:w for w in witnesses}
rtext=(B/'AGNG_Situationship_Research.txt').read_text()
ledger=[]
for sid,s in byid.items():
    if s['admission_status']!='ADMITTED':continue
    para=re.search(r'^'+sid+r' — (.+?)(?=\n\n)',rtext,re.M|re.S)
    ledger.append({
      'claim_id':'SRC-'+sid,
      'claim_location':'Research Output, SOURCE INVENTORY AND BOUNDED FINDINGS, '+sid,
      'claim_text_location_only':True,
      'exact_admitted_source_spans':[
       {'source_id':sid,'span_id':w,'locator':wmap[w]['citation_locator'],'excerpt_sha256':wmap[w]['sha256']} for w in s['selected_witness_ids']],
      'evidence_class':s['evidence_class'],
      'warranted_inference':'Report the inspected source at the limits stated in its inventory paragraph; no endorsement beyond scope.',
      'counterevidence':counter.get('R05') if sid in ['M03','M04'] else 'Source-specific limits and competing readings remain in the Research inventory and register.',
      'limitation':s['notes_on_ambiguity_conflict_incompleteness'],
      'relation_status':'BOUNDED_SOURCE_REPORT; excerpt anchor is not full argumentative proof'
    })
for rid,ids in refs.items():
    m=re.search(r'^'+rid+r' — (.+?)\nBasis: (.+?)\n(.+?)(?=\n\n)',rtext,re.M|re.S)
    assert m,rid
    for wid in ids: assert wid in wmap,wid
    cl='GENERATED_NORMATIVE_ARGUMENT' if rid in ['R03','R06','R12','R16','R18'] else 'GENERATED_PHILOSOPHICAL_INTERPRETATION'
    ledger.append({
      'claim_id':rid,'title':m.group(1),'claim_location':'Research Output, '+rid,
      'exact_admitted_source_spans':[{'source_id':wmap[w]['source_id'],'span_id':w,'locator':wmap[w]['citation_locator'],'excerpt_sha256':wmap[w]['sha256'],'source_evidence_class':wmap[w]['source_class']} for w in ids],
      'evidence_class':cl,
      'warranted_inference':m.group(3),
      'counterevidence':counter[rid],
      'limitation':limits[rid],
      'relation_status':'PROPOSED_INTERPRETIVE_RELATION; not source-explicit, graph-admitted, or runtime-admitted',
      'exact_quote_does_not_prove_relation':True
    })
save('AGNG_Situationship_Claim_Ledger.json',{
 'scope':'Owner Survey v1.0; direct research draft; source reports and generated arguments distinguished.',
 'claim_count':len(ledger),'claims':ledger,
 'coverage_note':'SRC records cover each admitted-source inventory claim; R01–R18 cover generated analyses. Operational observations are documented in the Run and Review Record. Exact locators identify inspected windows; short witness hashes authenticate captured excerpts only.'
})
print('Updated register:',len(records),'records; frozen witnesses:',len(witnesses),'; ledger claims:',len(ledger))
