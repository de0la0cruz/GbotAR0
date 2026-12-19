import json
from pathlib import Path

ROOT = Path('/workspace/scratch/4e6b8f10535a')
read = lambda name: json.loads((ROOT / name).read_text())
corpus = read('situations_corpus_research.json')['records']
memory = read('situations_memory_research.json')['sources']
memory.append(read('situations_relationship_research.json'))
theology = read('situations_theology_research.json')['source_records']

records = list(corpus)
for s in memory + theology:
    sid = s['source_id']
    excerpt = s.get('short_excerpt', s.get('short_quote'))
    if sid == 'T02': excerpt = 'detached from it'
    if sid == 'T04': excerpt = 'in maintaining the prohibition'
    if sid == 'T05': excerpt = None  # Paraphrase only: avoid treating OCR typography as a verified quotation.
    # Substantive findings occur once, in the separate Research output.
    records.append({
        'source_id': sid,
        'title': s['title'],
        'author_or_responsible_body': s.get('author_or_responsible_body', s.get('author_or_body')),
        'source_type': s['source_type'],
        'date_or_version': s['date_or_version'],
        'location': s['location'],
        'doi': s.get('doi'),
        'access_date': s['access_date'],
        'provenance_class': s['provenance_class'],
        'evidence_class': s.get('evidence_class', s.get('primary_secondary_corpus_native_generated')),
        'scope_of_relevance': s['scope_of_relevance'],
        'exact_passages_used': {'inspected_selection': s['exact_passages_used'], 'excerpt': excerpt},
        'citation_or_locator': s.get('citation_or_locator', s.get('citation_locator')),
        'verification_status': s['verification_status'],
        'admission_status': s['admission_status'],
        'admission_scope': 'Bounded research-draft evidence only. See the source-specific paragraph in AGNG_Situationship_Research.txt. No runtime or canonical admission.',
        'notes_on_ambiguity_conflict_incompleteness': (
            'Abstract only; full methods not inspected.' if sid == 'M05' else
            'Original result must remain paired with M04; no current efficacy claim.' if sid == 'M03' else
            'Public third-party OCR; qualitative paraphrase only, not critical-edition verification.' if sid == 'T05' else
            'Secondary interpretation; Vattimo books not independently read.' if sid == 'T06' else
            'See the bounded finding and limits in the Research output; no personal or metaphysical verification.'
        )
    })

records += [
    {
        'source_id':'P01', 'title':'Symposium',
        'author_or_responsible_body':'Plato; translated by Benjamin Jowett; MIT Internet Classics Archive',
        'source_type':'Philosophical primary text in translation',
        'date_or_version':'Ancient Greek work; Jowett English translation, web transcription',
        'location':'https://classics.mit.edu/Plato/symposium.html',
        'access_date':'2026-10-11', 'provenance_class':'EXTERNAL_PRIMARY_TRANSLATION', 'evidence_class':'primary',
        'scope_of_relevance':'Desire, lack, future continuance.',
        'exact_passages_used':{'excerpt':'want to have what you now have in the future', 'inspected_selection':'Socrates questioning Agathon, especially the exchange about health, wealth, and their future continuance.'},
        'citation_or_locator':'Web rendering lines 240–258; paragraph beginning “And yet, added Socrates”.',
        'verification_status':'PASSAGE_READ; translation inspected, not a Greek critical edition.',
        'admission_status':'ADMITTED', 'admission_scope':'Specified argument only; research-draft evidence, not runtime admission.',
        'notes_on_ambiguity_conflict_incompleteness':'Dramatic speech; not an empirical law of attachment or a reading of every speech in the dialogue.'
    },
    {
        'source_id':'P02','title':'Mourning and Melancholia',
        'author_or_responsible_body':'Sigmund Freud; Standard Edition English translation reproduced in hosted PDF',
        'source_type':'Historical psychoanalytic primary essay in translation',
        'date_or_version':'1917; reproduced Standard Edition text, printed pp. 243–245 selected',
        'location':'https://cidadeinseguranca.files.wordpress.com/2012/02/freud_-_mourning_and_melancholia.pdf',
        'access_date':'2026-10-11','provenance_class':'EXTERNAL_PRIMARY_TRANSLATION_REPOST','evidence_class':'primary historical theory',
        'scope_of_relevance':'Loss of a person or ideal; temporality of relinquishment.',
        'exact_passages_used':{'excerpt':'the loss of some abstraction', 'inspected_selection':'Opening definition of mourning and paragraphs on its work, including memories and expectations.'},
        'citation_or_locator':'Printed pp. 243–245; PDF pages 1–2; parsed lines 14–68.',
        'verification_status':'PASSAGES_READ in reproduced translation; German source fetch failed.',
        'admission_status':'ADMITTED','admission_scope':'History of the proposed account only; not clinical evidence or runtime admission.',
        'notes_on_ambiguity_conflict_incompleteness':'Third-party hosting; no diagnosis, current clinical validity claim, or prescribed completion timetable.'
    },
    {
        'source_id':'X01','title':'Philosophy.pdf — Gianni Vattimo lead',
        'author_or_responsible_body':'Gianni Vattimo according to search index; exact publication identity unresolved',
        'source_type':'Candidate primary PDF','date_or_version':None,
        'location':'https://iris.uniupo.it/retrieve/handle/11579/24018/47860/Philosophy.pdf',
        'access_date':'2026-10-11','provenance_class':'EXTERNAL_DISCOVERY_LEAD','evidence_class':'proposed primary',
        'scope_of_relevance':'Potential primary comparison for weakening and kenosis.',
        'exact_passages_used':None,'citation_or_locator':None,
        'verification_status':'Open failed: HTTP 403. Search snippet is not admitted text.',
        'admission_status':'UNRESOLVED','admission_scope':None,
        'notes_on_ambiguity_conflict_incompleteness':'No claims depend on this lead. T06 remains explicitly secondary.'
    },
    {
        'source_id':'X02','title':'Acts of Religion — alternative Derrida PDF',
        'author_or_responsible_body':'Jacques Derrida, collection; edition not inspected',
        'source_type':'Candidate primary-text collection','date_or_version':None,
        'location':'https://web.english.upenn.edu/~cavitch/pdf-library/Derrida_Acts_of_Religion.pdf',
        'access_date':'2026-10-11','provenance_class':'EXTERNAL_DISCOVERY_LEAD','evidence_class':'proposed primary',
        'scope_of_relevance':'Potential alternative to T05 repost.',
        'exact_passages_used':None,'citation_or_locator':None,
        'verification_status':'Open timed out; no text from this PDF admitted.',
        'admission_status':'UNRESOLVED','admission_scope':None,
        'notes_on_ambiguity_conflict_incompleteness':'T05 has its own restricted public-OCR provenance; this PDF does not authenticate it.'
    }
]

required = ['source_id','title','author_or_responsible_body','source_type','date_or_version','location','access_date','provenance_class','evidence_class','scope_of_relevance','exact_passages_used','citation_or_locator','verification_status','admission_status','notes_on_ambiguity_conflict_incompleteness']
for r in records:
    if 'citation_or_locator' not in r:
        r['citation_or_locator'] = r.get('citation_locator', r.get('locator'))
    if 'notes_on_ambiguity_conflict_incompleteness' not in r:
        r['notes_on_ambiguity_conflict_incompleteness'] = r.get('notes', r.get('limitations', 'See recorded scope and verification; unresolved fields remain unknown.'))
    missing = [k for k in required if k not in r]
    if missing: raise ValueError((r['source_id'], missing))
    r['research_admission_is_not_runtime_admission'] = True
assert len({r['source_id'] for r in records}) == len(records)
out = {'title':'A.G. N.G. Situationship — Bounded Source Register','date':'2026-10-11',
       'status':'DIRECT_OWNER_REVIEW_DRAFT / NON_CANONICAL / NOT_EXECUTED_THROUGH_S13_S26',
       'scope':'Only ADMITTED records support research claims, and only within their stated scope. Generated material never becomes primary evidence of its subject.',
       'records': records,
       'counts': {state:sum(r['admission_status']==state for r in records) for state in ['PROPOSED','REVIEWED','ADMITTED','REJECTED','UNRESOLVED']}}
(ROOT/'AGNG_Situationship_Source_Register.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(out['counts']))
