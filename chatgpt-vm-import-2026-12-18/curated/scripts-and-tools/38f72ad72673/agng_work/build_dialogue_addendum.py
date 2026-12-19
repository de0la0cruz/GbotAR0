#!/usr/bin/env python3
"""Package the bounded private dialogue interpretation without editing its parent atlas."""
from pathlib import Path
import hashlib
import json
import zipfile

ROOT = Path('/workspace/scratch/38f72ad72673')
WORK = ROOT / 'agng_work'
PARENT = ROOT / 'AGNG_RHIZOMIC_ATLAS_2026-11-20'
OUT = ROOT / 'AGNG_DIALOGUE_ADDENDUM_2026-11-22'
DATE = '2026-11-22'

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

draft = json.loads((WORK / 'analysis/dialogue_addendum_2026-11-22.json').read_text())
parent_path = PARENT / '03_RHIZOME.json'
parent = json.loads(parent_path.read_text())
parent_manifest = json.loads((PARENT / 'MANIFEST.json').read_text())
review = json.loads((WORK / 'analysis/addendum_dialogue_review_2026-11-22.json').read_text())
by_bridge = {b['id']: b for b in parent['bridges']}
prior_ids = sorted({r for b in draft['bridges'] for r in b['atlas_refs']})
excerpt_ids = {x['id'] for x in draft['excerpts']}
bridge_ids = {x['id'] for x in draft['bridges']}
generation_ids = {x['id'] for x in draft['generations']}

assert len(excerpt_ids) == len(draft['excerpts']) == 18
assert len(bridge_ids) == len(draft['bridges']) == 10
assert len(generation_ids) == len(draft['generations']) == 18
assert set(prior_ids) <= set(by_bridge)
assert all(set(b['evidence_refs']) <= excerpt_ids for b in draft['bridges'])
assert all(set(g['research_refs']) <= bridge_ids for g in draft['generations'])

parent_matches = []
for row in parent_manifest['files']:
    path = PARENT / row['path']
    parent_matches.append({
        'path': row['path'],
        'matches_parent_manifest': path.is_file() and sha(path) == row['sha256'],
    })
assert all(x['matches_parent_manifest'] for x in parent_matches), parent_matches

OUT.mkdir(exist_ok=True)
source_record = {
    'source_id': 'DIALOGUE-SUPPLIED-2026-11-22',
    'title': 'User-supplied conversation, beginning “self-conscious about you”',
    'author_or_responsible_body': 'Supplied by Owner; individual speakers unresolved',
    'source_type': 'Text-only conversational transcript',
    'date_version': 'Received in the current conversation; event date not established',
    'location': 'Current user message; selected passages reproduced under D-E identifiers',
    'access_date': DATE,
    'provenance_class': 'USER_SUPPLIED_MULTI_SPEAKER_TEXT',
    'classification': 'Owner-provided source text; not independently authenticated audio or event evidence',
    'scope_of_relevance': 'Recognition, memory, correction, agency, affection, responsibility, attention, AI reliance and closure',
    'exact_passages_used': sorted(excerpt_ids),
    'citation_locator': 'D-E01 through D-E18; contextual selectors, no audio timestamps',
    'verification_status': 'Manually inspected in supplied text; no audio, speaker diarization or event verification',
    'admission_status': 'ADMITTED',
    'admitted_by': 'OpenAI assistant, solely for this private editorial draft',
    'admission_evidence': 'Direct inspection of the supplied conversation and its selected wording',
    'admitted_scope': 'Evidence that these words occur in the supplied transcript, within the limits stated; local editorial admission only, not S13/S26 or canonical source admission',
    'disallowed_uses': ['Assigning every utterance to the Owner', 'Verifying remembered events', 'Diagnosing a participant', 'Inferring unspoken romantic agreement', 'Establishing medical, financial, political or group claims', 'Canonical promotion or public posting'],
    'notes': 'Whitespace across transcription paragraphs may be normalized in selectors. Punctuation and uncertain words are retained. No whole-transcript SHA-256 or byte-exact archival copy is claimed. Separate assault and consensual-choice discussions remain separate.',
}

resolutions = [
    {'finding': 'DR-F01', 'resolution': 'Added D-E18 from the supplied closing exchange to support the returned wish. DG08 remains generated literary composition, with this explicit source support.'},
    {'finding': 'DR-F02', 'resolution': 'Replaced the forgiveness wording in DG03 with a statement about a generous explanation leaving room for self-description of choices.'},
    {'finding': 'DR-F03', 'resolution': 'Added D-E17, the apartment-door exchange, to D-B02. DG15 remains an interpretive essay; DG17 is explicitly marked as an invented parable.'},
    {'finding': 'DR-F04', 'resolution': 'Replaced withholding with an explicit statement of not having an explanatory answer; revised the Research prose accordingly.'},
    {'finding': 'DR-F05', 'resolution': 'Retained the corrected lowercase D-E07 selector.'},
]
validation = {
    'unique_excerpt_ids': True,
    'unique_bridge_ids': True,
    'unique_generation_ids': True,
    'all_current_excerpt_references_resolve': True,
    'all_current_research_references_resolve': True,
    'all_13_prior_atlas_bridge_references_resolve': True,
    'parent_atlas_files_match_existing_manifest': parent_matches,
    'source_exactness_boundary': 'Short selectors inspected against supplied message; no automated whole-transcript comparison or audio certification',
    'formal_independent_audit': 'NOT_PERFORMED',
    'review_scope': 'Collaborative editorial review of 16 initial selectors, 10 bridges and 18 Generations; root then added and inspected two supporting selectors and resolved the findings',
}

data = {
    'title': 'Recognition and the Right to Correct',
    'system': '• AntiGod_:_NotGod •',
    'date_prepared': DATE,
    'version': '0.1',
    'status': 'PRIVATE_OWNER_REVIEW_DERIVATIVE',
    'central_proposal': 'Recognition becomes more useful when the recognized person can answer, correct, qualify, and end the exchange.',
    'counts': {'excerpts': 18, 'new_bridges': 10, 'prior_atlas_bridges': len(prior_ids), 'generations': 18},
    'source_admission': source_record,
    'parent_atlas': {
        'title': parent.get('title'),
        'date': parent.get('date'),
        'relative_location_from_output': '../AGNG_RHIZOMIC_ATLAS_2026-11-20/03_RHIZOME.json',
        'sha256': sha(parent_path),
        'byte_length': parent_path.stat().st_size,
        'classification': 'GENERATED_DERIVATIVE',
        'use_scope': 'Earlier proposed conceptual formulations, not independent evidence of the events or external claims in this dialogue',
        'modified': False,
    },
    'excerpts': draft['excerpts'],
    'bridges': draft['bridges'],
    'prior_atlas_bridges': [by_bridge[x] for x in prior_ids],
    'generations': draft['generations'],
    'review': {
        'kind': 'COLLABORATIVE_EDITORIAL_CROSS_CHECK_NOT_INDEPENDENT_S26_AUDIT',
        'initial_draft_sha256_at_review': review['root_draft_review']['sha256_at_review'],
        'reviewer_scope': review['root_draft_review']['scope'],
        'resolved_findings': resolutions,
        'limitations': review['root_draft_review']['limitations'],
    },
    'validation': validation,
    'authority_boundary': 'No runtime execution, canonical promotion, publication, iCloud transfer or third-party contact is claimed by this artifact.',
}

research = (WORK / 'analysis/dialogue_research_2026-11-22.txt').read_text()
research += '\nBOUNDED SOURCE ADMISSION\n\n'
research += ('The supplied wording is ADMITTED for this private draft as evidence of the text presented, '
             'not as independent authentication of speakers or events. This is a local editorial admission; '
             'it does not certify S13/S26 source admission. The source record in 03_DIALOGUE_MAP.json contains '
             'the exact scope, limitations and disallowed uses. The preceding atlas is a generated derivative '
             'used for conceptual continuity.\n')
research += '\nTEN PROPOSED CONNECTIONS\n\n'
for b in draft['bridges']:
    research += f"{b['id']} — {b['title']}\n"
    research += f"Textual evidence: {', '.join(b['evidence_refs'])}\n"
    research += f"Prior atlas: {', '.join(b['atlas_refs'])}\n"
    research += f"Evidence class: {b['status']}\n"
    research += f"Proposal: {b['proposal']}\n"
    research += f"Generative operation: {b['operation']}\n"
    research += f"Limitation / counterreading: {b['limitation']}\n\n"
research += '\nEIGHTEEN TEXTUAL SELECTORS\n\n'
research += ('These selectors preserve supplied wording; transcription whitespace may be normalized. '
             'Their contextual locators are not audio timestamps. Each speaker remains unassigned.\n\n')
for e in draft['excerpts']:
    research += f"{e['id']} — {e['locator']}\n“{e['quote']}”\nReading: {e['reading']}\n\n"
research += '\nPRIOR ATLAS CONNECTIONS\n\n'
for key in prior_ids:
    b = by_bridge[key]
    research += f"{key} — {b['title']}\n{b['proposal']}\n"
    research += f"Status: {b['status']}; earlier generated interpretation.\n\n"
research += '\nREVIEW DISPOSITION\n\n'
research += ('A separate collaborating agent reviewed the initial selected-text draft. This was an editorial '
             'cross-check, not an independent S26 audit. Two supporting selectors were then added by the author. '
             'The findings and their resolutions are recorded in 04_REVIEW_AND_LIMITS.txt.\n')
(OUT / '01_RESEARCH_Recognition_and_the_Right_to_Correct.txt').write_text(research)

generations = (
    'AGNG — RECOGNITION AND THE RIGHT TO CORRECT\n'
    'Generation layer · 18 new entries · 22 November 2026\n'
    '• AntiGod_:_NotGod •\n\n'
    'Private Owner-review derivative. These are new philosophical-literary compositions, not quotations '
    'from the conversation or findings about its participants. Research references resolve in the separately '
    'stored Research layer. No current relationship status, diagnosis, reconciliation or future intention '
    'is supplied by these entries. No canonical promotion or S13/S26 audit is claimed.\n\n'
)
for g in draft['generations']:
    generations += f"{g['id']} — {g['title']}\nForm: {g['form']}\n\n{g['text']}\n\n"
    generations += f"Research: {', '.join(g['research_refs'])}\nEvidence class: {g['evidence_class']}\n"
    generations += f"Interpretive leap: {g['interpretive_leap']}\n\n"
(OUT / '02_GENERATIONS_Recognition_and_the_Right_to_Correct.txt').write_text(generations)
(OUT / '03_DIALOGUE_MAP.json').write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')

review_text = (
    'AGNG — DIALOGUE ADDENDUM: REVIEW AND LIMITS\n22 November 2026\n\n'
    'REVIEW CONTRACT\n'
    'A collaborating agent inspected the initial 16 selectors, 10 bridges and 18 literary entries. '
    'It did not inspect the original audio or full user transcript. The root author inspected the '
    'supplied transcript and added two source selectors while resolving the review. This is a '
    'collaborative editorial cross-check. It is not an independent audit under S13 or S26.\n\n'
    'RESOLVED FINDINGS\n\n'
)
for r in resolutions:
    review_text += f"{r['finding']}: {r['resolution']}\n\n"
review_text += (
    'CHECKS PERFORMED\n'
    '18 unique excerpt IDs; 10 unique bridge IDs; 18 unique Generation IDs.\n'
    'Every new bridge resolves to selected passages; every Generation resolves to a new bridge.\n'
    'All 13 referenced prior bridge IDs exist in the parent atlas.\n'
    'All parent-atlas files listed in its existing manifest still match their recorded SHA-256 checksums.\n\n'
    'LIMITS\n'
    'The date of the recorded conversation remains unknown. “Today” inside it is not treated as a verified date.\n'
    'Exact voice boundaries remain unresolved. The source is not treated as one speaker’s monologue.\n'
    'No full-transcript byte identity, audio authenticity, diagnosis, or factual verification of external claims is asserted.\n'
    'Past affection, current conversation, interpretation and explicit future agreement remain distinct.\n'
    'The separate assault disclosure is not merged with the later discussion of intentional choices.\n'
    'Private third-party details unnecessary to this reading are omitted.\n'
    'The safety concern raised by the sedation passage was addressed conditionally in chat; no connected health data was read.\n'
    'The package is a private editorial derivative. It has not been canonically admitted, publicly posted or transferred to iCloud, Studio or Mini.\n'
)
(OUT / '04_REVIEW_AND_LIMITS.txt').write_text(review_text)
(OUT / 'START_HERE.txt').write_text(
    'AGNG — Recognition and the Right to Correct\n\n'
    'Read 01_RESEARCH_Recognition_and_the_Right_to_Correct.txt for the analysis, ten proposed bridges, '
    'eighteen source selectors and prior-atlas connections.\n\n'
    'Read 02_GENERATIONS_Recognition_and_the_Right_to_Correct.txt for eighteen new literary entries.\n\n'
    '03_DIALOGUE_MAP.json contains the structured source record, map, lineage and review.\n'
    '04_REVIEW_AND_LIMITS.txt states what was checked and what remains unresolved.\n'
    'MANIFEST.json records the packaged files’ sizes and SHA-256 hashes.\n\n'
    'The previous atlas is preserved unchanged. This package is a private Owner-review derivative.\n'
)

manifest = {
    'title': 'AGNG — Recognition and the Right to Correct',
    'date': DATE,
    'scope': 'All package files except MANIFEST.json itself',
    'files': [
        {'path': p.name, 'bytes': p.stat().st_size, 'sha256': sha(p)}
        for p in sorted(OUT.iterdir()) if p.is_file() and p.name != 'MANIFEST.json'
    ],
}
(OUT / 'MANIFEST.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n')
zip_path = ROOT / f'{OUT.name}.zip'
with zipfile.ZipFile(zip_path, 'w', compression=zipfile.ZIP_DEFLATED, compresslevel=9) as z:
    for p in sorted(OUT.iterdir()):
        if p.is_file():
            z.write(p, arcname=f'{OUT.name}/{p.name}')
with zipfile.ZipFile(zip_path) as z:
    assert z.testzip() is None
    for row in manifest['files']:
        content = z.read(f"{OUT.name}/{row['path']}")
        assert len(content) == row['bytes']
        assert hashlib.sha256(content).hexdigest() == row['sha256']
print(json.dumps({
    'output': str(OUT),
    'zip': str(zip_path),
    'zip_sha256': sha(zip_path),
    'counts': data['counts'],
    'parent_atlas_manifest_match': True,
    'zip_crc_and_manifest_match': True,
    'research_words': len(research.split()),
    'generation_words_including_metadata': len(generations.split()),
    'files': len(list(OUT.iterdir())),
}, indent=2))
