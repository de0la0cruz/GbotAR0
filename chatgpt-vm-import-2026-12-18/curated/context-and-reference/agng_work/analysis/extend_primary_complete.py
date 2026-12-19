from pathlib import Path
import json
import hashlib

BASE=Path('/workspace/scratch/38f72ad72673/agng_work')
OUT=BASE/'analysis'
source=BASE/'supplemental'/'N O T G O D 2.sauce.txt'
ls=source.read_text().split('\n')
p=OUT/'supplemental_primary.json'
j=json.loads(p.read_text())
initial=j['coverage']
old_anchor_ids=[a['anchor_id']for a in j['anchors']]
old_bridge_ids=[b['bridge_id']for b in j['bridges']]
assert len(ls)==582
assert hashlib.sha256(source.read_bytes()).hexdigest()==j['source']['sha256']
chunks=json.loads((OUT/'primary_unread_batches.json').read_text())
assert len(chunks)==10
assert set(n for c in chunks for n in c)==set(initial['unread_physical_lines'])
assert len(set(n for c in chunks for n in c))==381

def span(a,b,q):
    assert q in '\n'.join(ls[a-1:b]),(a,b,q)
    return {'filename':source.name,'line_start':a,'line_end':b,'short_exact_quote':q,'exact_match':True}

findings=[
 {'title':'A practical need can end while the telling remains worthwhile',
  'source_spans':[span(244,244,'the need for a towel evaporates, the loss is justified, the entire story negated its need, except for its recounting;'),span(245,245,'At the literal level, the story concerns:'),span(270,270,'Third day in a row, so wish me luck.')],
  'finding':'The long walk narrates preparation, an improvised purchase, loss, a bounded search and changed weather. The following entry compresses it into four ordinary acts. This gives the corpus both an expansive aesthetic account and a compact practical account of one narrated event. Their coexistence is useful: a task can stop demanding action while its telling keeps disclosing color, contingency, attention and proportion. The later repeated towel episode makes recurrence available as variation rather than requiring every return to become a new grand theory.',
  'counterreading':'The source calls its recounting unnecessary and defends it anyway. Do not force aesthetic value to prove practical utility, or convert a narrated walk into independently verified biography.',
  'status':'GENERATED_INTERPRETATION_OF_SOURCE_LOCAL_FORM'},
 {'title':'The raw witness already asks for discriminations',
  'source_spans':[span(83,83,'Belief, possibility, and certitude'),span(118,118,'Neither does repetition cause truth.'),span(199,199,'Discipline is generative (in both the hard and expansive senses), not genetic.'),span(289,289,'Subjectivism, Narcissism, Egocentrism, & Solipsism — are not the same thing.')],
  'finding':'The mature architecture is not merely an external corrective imposed on an indifferent source. Several raw entries themselves object to collapsing distinct modalities or concepts, reject truth by repetition and call discipline generative. A constructive crosswalk can develop these local acts of distinction into usable questions: what kind of claim is being made, what differs between neighboring terms, and what new capacity a disciplined comparison creates.',
  'counterreading':'These local distinctions do not make the whole witness consistent or validate its unrelated assertions. The prose also makes sweeping claims and ironic exaggerations. Preserve both the precision it seeks and the friction it generates.',
  'status':'GENERATED_SUPPORTED_INTERPRETATION'},
 {'title':'Atmosphere supplies a positive task for syntax',
  'source_spans':[span(399,399,'Ideally, the syntax affects the truth it purveys.'),span(404,404,'Silence is crafted not spoken.'),span(461,461,'Words for me are a pretense, pretext for an ambience.')],
  'finding':'The writing explicitly gives atmosphere a purpose. Syntax is meant to help constitute an occasion of reading, not only deliver a detachable proposition. The short claims about syntax and silence connect to the long passage’s ambition to make an ambience. This supports a useful two-route reading: one route follows propositions and argumentative commitments; another follows pause, texture, sound, address and the occasion they form. The differences between those readings can themselves generate a new work.',
  'counterreading':'Atmosphere does not verify a factual claim. Conversely, a literary passage need not be reduced to a failed proof because its principal achievement is experiential form. The source’s calls for factual rigor and its refusal of proof remain a live tension.',
  'status':'GENERATED_INTERPRETATION_OF_SOURCE_LOCAL_POETICS'},
 {'title':'The archive is polyphonic through repetition, translation and borrowed voices',
  'source_spans':[span(98,98,'Pulled from Derrida'),span(103,103,'paraphrase of Nietzsche'),span(145,145,'Eine freie Nachdichtung nach Friedrich Hölderlins'),span(174,174,'Eine freie Nachdichtung nach Friedrich Hölderlins'),span(482,482,'cf. Shakespeare:'),span(487,487,'Pino Cacucci donne la parole à Frida Kahlo.')],
  'finding':'The complete body makes the mixed-voice structure more explicit. It includes declared paraphrases, translated or reworked passages, recurring posts and a large collage with a named source list. LF461 and LF471 present closely related long English and Spanish passages. LF487 explicitly attributes its first-person monologue to another writer giving voice to a historical figure. These are rich sites for a generative comparison of what changes in language, framing or juxtaposition, while retaining who is speaking at each level.',
  'counterreading':'A borrowed first person is not Owner biography. A source list does not authenticate every quotation, and parallel language versions are not independent corroboration. The exact editions and fidelity of external passages remain unverified here.',
  'status':'SOURCE_LOCAL_VOICE_AND_REUSE_FINDING_WITH_GENERATED_APPLICATION'},
 {'title':'Self-custody and dependence remain a productive disagreement',
  'source_spans':[span(309,309,'My name is the world’s. I am mine.'),span(137,137,'turns ownership into Rentorship'),span(461,461,'This epiphenomenal thing that results in me sort of possessing it by rent.')],
  'finding':'The witness asserts a self that is its own while elsewhere imagining ownership through temporary use, dependence and rent. This should not be flattened into either absolute possession or complete dispossession. It makes a sharper question available: what can a person govern or answer for within conditions they did not create and cannot wholly own? The later field-of-custody and relational-situation distinctions can develop that question without erasing the primary text’s competing emphases.',
  'counterreading':'The passages are philosophical and rhetorical proposals. They establish no legal conclusion about ownership and no scientific derivation of personal identity. Their tension may remain unresolved rather than being repaired by a new master definition.',
  'status':'GENERATED_COUNTERREADING_PRESERVING_SOURCE_TENSION'}
]

j['coverage']={
 'mode':'FULL_PHYSICAL_TEXT_READ_WITH_BOUNDED_SEMANTIC_SYNTHESIS',
 'read_windows_physical_lf':[[1,582]],
 'unique_physical_lines_in_windows':582,
 'bytes_in_selected_lines_excluding_separators':sum(len(s.encode())for s in ls),
 'unread_physical_lines':[],
 'initial_selected_reading':{'windows':initial['read_windows_physical_lf'],'lines':201,'bytes_of_line_content':initial['bytes_in_selected_lines_excluding_separators']},
 'extended_reading':{'additional_physical_lines':381,'bounded_batches':10,'batch_line_lists':chunks,'all_batches_presented_untruncated':True},
 'navigation_only':'The initial thematic inventory and search were navigation only. The remaining text was subsequently read in ten bounded, untruncated batches. Full physical reading does not mean every external allusion or factual assertion was verified.',
 'limits':'The full uploaded witness was read privately. Its original social-media contexts, omitted replies, original recordings, external editions and composition history were not independently inspected. The synthesis stays selective, and unrelated private material is not reproduced.'
}
j['validation']['whole_file_read']=True
j['validation']['additional_textual_findings']=len(findings)
j['extended_reading_findings']=findings
j['coverage_update_date']='2026-11-20'
assert old_anchor_ids==[a['anchor_id']for a in j['anchors']]
assert old_bridge_ids==[b['bridge_id']for b in j['bridges']]
p.write_text(json.dumps(j,ensure_ascii=False,indent=2)+'\n')

mdp=OUT/'supplemental_primary.md'
md=mdp.read_text()
start=md.index('Read in full within the listed windows:')
end=md.index('The source’s header asserts authorship;',start)
md=md[:start]+(
 '**All 582 physical LF lines of the 219,575-byte uploaded witness have now been read.** The first pass closely read 201 selected lines; a second pass read all 381 remaining lines in ten bounded, untruncated batches. The JSON retains the initial windows and exact additional batch membership. Full reading means the text was inspected, not that every factual assertion, external allusion or claimed attribution was independently verified.\n\n'
 'The synthesis remains bounded and selective. Original social-media contexts, omitted replies, original recordings, external editions and composition history were not independently inspected. Private or unrelated material is not reproduced in this memo. Existing anchor and bridge IDs are unchanged.\n\n'
)+md[end:]
md+='\n## Additional findings from the complete primary-witness reading\n\n'
for f in findings:
 md+=f'### {f["title"]}\n\n{f["finding"]}\n\n**Counterreading:** {f["counterreading"]}\n\n'
 md+='**Source windows:** '+', '.join('LF'+str(s['line_start'])if s['line_start']==s['line_end'] else f'LF{s["line_start"]}–{s["line_end"]}'for s in f['source_spans'])+'.\n\n'
mdp.write_text(md)
print(json.dumps({'whole_file_read':True,'physical_lf_lines':582,'additional_lines':381,'findings':len(findings),'existing_anchors_preserved':len(old_anchor_ids),'existing_bridges_preserved':len(old_bridge_ids),'source_unchanged':True},indent=2))
