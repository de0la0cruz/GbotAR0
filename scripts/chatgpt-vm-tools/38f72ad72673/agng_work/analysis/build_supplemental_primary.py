from pathlib import Path
import json
import hashlib

BASE = Path('/workspace/scratch/38f72ad72673/agng_work')
OUT = BASE / 'analysis'
P = BASE / 'supplemental' / 'N O T G O D 2.sauce.txt'
text = P.read_text()
lines = text.split('\n')
read_windows = [[1,42],[48,62],[137,137],[168,173],[224,230],[248,248],[253,253],[264,264],[317,334],[394,394],[398,398],[418,420],[426,426],[438,438],[451,455],[476,476],[479,479],[488,582]]
read_lines = sorted({n for a,b in read_windows for n in range(a,b+1)})
foundation = json.loads((OUT/'foundation_map.json').read_text())
fanchors = {x['anchor_id']:x for x in foundation['anchors']}

def anchor(i,a,b,q,meaning,status,ambiguity):
    span='\n'.join(lines[a-1:b])
    assert q in span, (i,a,b,q)
    return dict(anchor_id=i,source_id='S083',filename=P.name,line_start=a,line_end=b,
                locator_unit='physical_LF_1_based_inclusive',short_exact_quote=q,
                meaning=meaning,status=status,ambiguity=ambiguity,exact_match=True)

A=[
anchor('SP01',8,8,'I know not who they are, what they are, and to what extent and degree any form of engagement has occurred',
       'The preface separates publication from known reception. It also says the writing is for the self while distinguishing a public post from private buckets of writing.',
       'SOURCE_EXPLICIT_SELF_COMMENTARY','The unseen audience is described rhetorically as ghosts. The passage does not identify actual readers or demonstrate their responses.'),
anchor('SP02',20,20,'the baroque nature of the syntax, the recursive hesitation to start, to end, to terminate, to other than finish, essentially just deviate.',
       'The author describes a mode of writing whose starts, hesitations and deviations become part of its form.',
       'SOURCE_EXPLICIT_SELF_COMMENTARY','The same line says this is not intentional but effectively a mode; it should not be rewritten as a uniformly deliberate composition technique.'),
anchor('SP03',22,22,'the density is meant to create a pause, a stillness',
       'A stated aspiration for density is to interrupt rapid consumption and make a pause available.',
       'SOURCE_EXPLICIT_STATED_AIM','Reader transformation and physiological effects claimed elsewhere in this line are not demonstrated. This aim coexists in tension with SP02’s description of an unplanned mode.'),
anchor('SP04',58,58,'individual creation that isn’t procreation',
       'The text distinguishes individual cultural making from biological procreation and places creation under a satirically named fog of market.',
       'SOURCE_EXPLICIT_PHILOSOPHICAL_SATIRE','The named mock attribution in the rest of the sentence is not historical evidence. No economic law or theory of biological reproduction is established.'),
anchor('SP05',172,172,'no Al is free of conditionality',
       'A numbered post advocates use and comparison of multiple AI models because models are conditioned.',
       'SOURCE_EXPLICIT_ADVOCACY','The full line also says “No, Al is epistemologically perfect,” with a comma. That syntax is ambiguous or internally conflicting. The exact “Al” spelling is retained. Plural use does not prove independence or eliminate echo chambers.'),
anchor('SP06',227,227,'Prepositions are poetic.',
       'A very short statement invites attention to relation-bearing words as literary material.',
       'SOURCE_EXPLICIT_APHORISM','No specific grammar or ontology is supplied in this sentence. Extending it into a method of typed relations is generated interpretation.'),
anchor('SP07',228,228,'Often what appears as magic is nothing but a simple, hidden gest.',
       'The passage moves between the appearance of magic, something hidden, and what remains unknown or discoverable.',
       'SOURCE_EXPLICIT_AMBIGUOUS_APHORISM','“gest” is not silently corrected to gesture, jest or a mechanism. The discovery-oriented reading remains a reading; the sentence does not establish a supernatural cause.'),
anchor('SP08',418,418,'not as something that happens, but as something that holds, merely as possibility',
       'The long meditation treats anticipation as a way of inhabiting possibilities in the present while an event has yet to arrive.',
       'SOURCE_EXPLICIT_PHILOSOPHICAL_MEDITATION','Elsewhere it imagines events as already happened or received in advance. These are rhetorical tensions in a meditation on readiness, not evidence of prediction or guaranteed emotional preparedness.'),
anchor('SP09',420,420,'Such spaces are not inherently holy or good. They are places of question.',
       'A reflection on parks, order and heterotopic spaces makes an opening for inquiry without granting unregulated space automatic goodness.',
       'SOURCE_EXPLICIT_PHILOSOPHICAL_PROPOSAL','The broader historical, sociological and economic claims have not been externally verified. This is a locally explicit qualification, not a complete account of any specific place.'),
anchor('SP10',426,426,'use technology for fun.',
       'An imagined gathering of writers proposes convivial composition and technological play as aims alongside, or in tension with, productive utility.',
       'SOURCE_EXPLICIT_LITERARY_PROJECT','The imaginary gathering is not an actual encounter or a list of independently admitted authorities. Names do not establish influence; fictional remarks are not biographical or clinical evidence.'),
anchor('SP11',455,455,'hoping in their spontaneous self-acknowledged correction',
       'A late edit explains a local change and relates textual exactness to a hope that authors can correct their own wording.',
       'SOURCE_EXPLICIT_EDIT_COMMENTARY','This is a visible self-described edit, not proof that every source claim has been verified. The invented “originalsuch” and surrounding phonetic forms retain their local ambiguity.'),
anchor('SP12',495,499,'context would have helped, provided that these are effectively fragments of what attempted to be discourse.',
       'The postface identifies the selection as fragments of attempted discourse and acknowledges missing conversational context.',
       'SOURCE_EXPLICIT_COVERAGE_STATEMENT','Unavailable replies and original social-media context remain unavailable. Fragmentary address must not be turned into a complete reconstructed conversation.'),
anchor('SP13',504,508,'You will go back to things that stood out.',
       'The postface invites return to creative and generative passages rather than treating the first traversal as exhaustive.',
       'SOURCE_EXPLICIT_READING_INVITATION','The surrounding distinction between deduction and synthetic a priori creativity is the author’s proposal; no historical exegesis of those terms or cognitive efficacy is established.'),
anchor('SP14',523,524,'our role is to generate degrees of freedom, dimensions, areas, nodes.',
       'The author proposes freedom as something generated through additional capacities or places of movement.',
       'SOURCE_EXPLICIT_PHILOSOPHICAL_PROPOSAL','The sentence calls freedom asymptotic, but no formal metric or asymptotic model is supplied. A new node is not automatically a new practical freedom.'),
anchor('SP15',530,537,'It is a habitat.\nIt is an ecosystem.',
       'The postface moves from impermanence and stasis to habitat, ecosystem, manuscript and timeline. The work is imagined as a place of continuing activity.',
       'SOURCE_EXPLICIT_LITERARY_SELF_DESCRIPTION','“It” has a shifting antecedent; the text does not supply a single stable definition. Its infinite scroll is also said to have begun and ended sometime, so infinity is a literary horizon here.')
]

B=[]
def bridge(i,title,s,fs,relation,proposal,method,leap,pressure,seed):
    for k in s: assert k in {a['anchor_id']for a in A}
    for k in fs: assert k in fanchors
    B.append(dict(bridge_id=i,title=title,primary_anchors=s,architecture_anchors=fs,
                  relation=relation,status='GENERATED_SUPPORTED_INTERPRETATION',
                  proposal=proposal,usable_operation=method,interpretive_leap=leap,
                  counterreading=pressure,new_generation_seed=seed,
                  causally_demonstrated_genealogy=False))

bridge('SP-B01','Hesitation can become an inhabitable threshold',['SP02','SP03','SP13'],['F017','F022','F042'],
       'FORM_MAKES_TIME_AVAILABLE',
       'The raw writing does something with time before it says something about time: starting again, turning aside and postponing its arrival. The later distinction between kinds of latency supplies a way to read this movement. A pause may be expressive latency, an invitation to reread, an obstacle to access, or several of these together. The constructive question is what kind of attention the interval makes possible.',
       'Give a reader two routes: a short orientation and the unshortened source passage. Ask what each route reveals or conceals. Preserve the passage’s difficulty while letting return be voluntary. Record any actual reader response separately from the author’s hoped-for effect.',
       'Connecting literary tempo to the later latency categories is a new crosswalk, not proof the earlier author was applying those categories.',
       'Density can exhaust attention as well as concentrate it. SP02’s account of an unplanned mode and SP03’s stated aim should remain in productive tension.',
       'A sentence may delay its arrival long enough for the reader to discover what they were waiting for.')

bridge('SP-B02','Address creates a place for someone not yet known',['SP01','SP12','SP13'],['F014','F021','F027','F050'],
       'OPENS_A_FUTURE_ENCOUNTER',
       'Writing for oneself and addressing an unknown public need not cancel each other. The post occupies a situation in which the writer, the artifact, the interface and a possible reader have different roles. The unknown audience gives the work a future without making that future the writer’s possession. The later account of tokens and situations makes the preface’s unsettled address useful: a text can be completed while its reception remains open.',
       'For an archive entry, distinguish intended address, available route, documented response and unobserved reception. Offer a question with the work rather than assigning the future reader a response. Let later readings attach as new events, each with its own date and standpoint.',
       'The distinction among these four fields is a generated design derived from the text and the handoff, not an existing implemented feature.',
       'A public post can remain unread. A metric or impression is not the other person’s interpretation, assent or relationship.',
       'The unknown reader is a possibility of the work, never a character the work has earned the right to write.')

bridge('SP-B03','Making can sustain a practice as well as produce an object',['SP04','SP10','SP14'],['F003','F007','F028','F047'],
       'EXTENDS_THE_CAPACITIES_OF_MAKING',
       'The distinction between creation and procreation lets the present request use generativity as conceptual production. The imagined convivial gathering adds pleasure and play to the question of what work is for. The later account of positive good and maintenance enlarges the result: a tool, repaired route, usable distinction or preserved occasion for another’s agency can be a productive outcome. Creation can make an activity continuable, not merely add an item.',
       'For each proposed Generation, name the capacity it adds: a better question, a comparison, an accessible artifact, a repair, an invitation or a way to enjoy the work. Then say what maintaining that capacity would require. Keep economic support, pleasure and semantic novelty as different evaluative dimensions.',
       'Maintenance and future agency are supplied by the mature architecture. They are not secretly present as fully developed doctrines in the short satirical sentence.',
       'A pleasurable work need not justify itself solely by utility. Likewise, claiming a work is generative does not demonstrate that anybody can use it.',
       'Some works bear fruit by leaving a table at which something else can be made.')

bridge('SP-B04','Prepositions provide a workshop for relations',['SP06','SP12'],['F004','F013','F036','F040'],
       'DIFFERENTIATES_RELATIONAL_OFFICES',
       '“Prepositions are poetic” gives a compact entry to the system’s relational ambition. A work can be by one writer, for one audience, with another participant, from several sources and about a life none of those parties owns. Keeping those relation words distinct makes an expansive map more expressive. The cross-links become richer because composition, address, provenance and care no longer have to use the same edge.',
       'Take one sentence and vary only its relation word: writing about, for, with and from. State what changes in responsibility, authorship, evidence or invitation. Preserve the changes as typed relations rather than merging them into a generic “connected to.”',
       'The exercise and its relational types are newly generated. The aphorism itself does not establish a complete formal grammar.',
       'A preposition may be figurative, idiomatic or context-dependent. Grammar alone does not prove the relation it names exists.',
       'The smallest word in the sentence may carry the greatest difference between meeting and taking.')

bridge('SP-B05','Plural instruments can make a question differently answerable',['SP05','SP11'],['F005','F024','F026'],
       'COMPARES_CONDITIONS_OF_READING',
       'The primary post advocates multiple models; the later architecture supplies a more discriminating use for the plurality. Comparison can reveal which premise, source window or argumentative move made two readings diverge. Its generativity is the additional question made askable by disagreement. This gives provider rotation an intellectual purpose beyond changing the voice of the output.',
       'Ask each reader of the same frozen passage for a source-local meaning, a strongest counterreading and the first unsupported inference they would decline. Compare these structures. Retain disagreement that is informative; identify shared dependencies rather than counting outputs as independent confirmations.',
       'The protocol is a new proposal. The primary sentence’s recommendation is not evidence that such a comparison has been performed or that the models are independent.',
       'The “No, Al is epistemologically perfect” wording remains unresolved. No punctuation repair should be used to manufacture an unequivocal source doctrine.',
       'The second reader is most useful where the first reader’s question stops being enough.')

bridge('SP-B06','Wonder can give the unknown a precise question',['SP07','SP06'],['F030','F037','F025'],
       'CONVERTS_ASTONISHMENT_INTO_INQUIRY',
       'The magic passage can be read as a movement from effect to question. Something is striking; something about its production is unknown. The later account of unaskable relations suggests a productive next step: bring the meanings together that allow the unknown to be specified. Wonder need not vanish when an inquiry becomes precise. It can survive as interest in how an effect occurs and what the effect permits.',
       'Keep four fields: what was encountered, what is still unknown, what candidate account is proposed, and what comparison could discriminate among accounts. A literary Generation may explore the experience of astonishment while a separate research entry handles the proposed mechanism.',
       'The four-field method is generated. “gest” and the aphorism’s final syntax remain ambiguous; the text is not retrospectively converted into a technical method.',
       'An explanation can be absent for many reasons. Aesthetic force does not choose among causal accounts, and a new question does not require a supernatural answer.',
       'What seemed like a miracle may become a question precise enough to remain wonderful.')

bridge('SP-B07','The present can house possibilities and places of question',['SP08','SP09'],['F009','F010','F016','F019','F033','F038'],
       'CONNECTS_ANTICIPATION_WITH_AVAILABLE_RELATIONS',
       'The anticipatory meditation explicitly distinguishes what happens from what holds as possibility. The reflection on heterotopic space likewise leaves a place open as a question instead of making openness automatically good. Together they make a fruitful bridge between temporal readiness and spatial availability. A current arrangement can give room to possible actions; preparing for one does not turn it into an accomplished event. The present is already real while carrying what may still change.',
       'Map a situated activity in three simultaneous columns: current conditions, possible routes and what would alter those routes. Add who can enter, who maintains the opening and what would count as a changed relation. Use the source’s parks and anticipation as questions, not as measured physical models.',
       'The combined temporal-spatial map is a new proposal. It does not establish formal topological equivalence, predictive ability or the historical sociology suggested by the primary passage.',
       'Preparation may help but cannot pre-live another event. An unregulated space may permit care or harm. Availability must be assessed by its actual participants and conditions.',
       'An open place is not yet a promise; it is where a promise might become possible.')

bridge('SP-B08','A revisable archive can become a habitat of freedom',['SP11','SP12','SP13','SP14','SP15'],['F006','F018','F020','F044','F048','F050'],
       'MAKES_RETURN_TRANSFORMATIVE',
       'The postface asks for rereading and describes freedom through dimensions, areas and nodes before turning toward habitat and ecosystem. The late edit supplies a small material instance of return: a sentence is revisited and a distinction tightened. The mature architecture helps specify what such an environment could do. It retains a past wording, gives a later correction a place, lets consequences be reconsidered and allows another reader to disagree. Freedom here can mean more available ways to respond, not endless obligation to continue.',
       'Keep a versioned passage, a later reading, a changed question and the dependent conclusions affected by a correction. Offer multiple routes through the archive and a clear stopping point. Evaluate a proposed node by what new navigation or response it actually affords.',
       'The archive design is generated. The source’s shifting “it,” “stasis,” “habitat” and “ecosystem” are not harmonized into a single settled definition or a proven theory of freedom.',
       'More branches can overwhelm rather than liberate. Correction should identify what it changes; a retained history alone does not make a practical route accessible.',
       'A living archive keeps enough of yesterday for tomorrow to answer differently.')

provenance = [
 {'location':'LF3–5','kind':'SELF_DECLARED_SOURCE_METADATA','statement':'The header identifies social-media posts and claims self-authorship without AI works. This declaration is preserved as a source assertion; actual composition history has not been independently authenticated.'},
 {'location':'LF173','kind':'EXPLICIT_ADAPTATION_NOTICE','statement':'One entry explicitly labels a Spanish passage a paraphrase with liberties of Gabriela Mistral. It is an attributed adaptation, not automatically an exact quotation or a verified edition.'},
 {'location':'LF419','kind':'RECOGNIZABLE_REWORKED_LITERARY_SPEECH','statement':'The funeral speech closely reworks the Antony/Caesar/Brutus scene. It is treated as literary reuse; no exact Shakespeare edition or quotation identity was verified in this task.'},
 {'location':'LF476','kind':'EXPLICIT_LEXICAL_ATTRIBUTION','statement':'The entry labels its lexical collection as from Wiktionary, with a misspelled site name in the source. The indicated webpage was not retrieved here; the attribution does not certify its individual definitions.'},
 {'location':'LF574','kind':'AMBIGUOUS_DEICTIC_ATTRIBUTION','statement':'A late fragment says “The below itself was obv. written by AI.” The referent of “below” is not established. This does not license attributing every preceding or following item to a model, and it prevents an unqualified whole-file human-only certification.'},
 {'location':'LF58; LF172; LF228; LF455','kind':'SATIRE_AND_TRANSCRIPTION_UNCERTAINTY','statement':'Mock attribution, ambiguous punctuation, “Al,” “gest,” invented words and self-described edits remain locally visible. Interpretive normalization is not substituted for exact source text.'}
]

result={
 'artifact':'Supplemental primary-witness rhizomic map',
 'date':'2026-11-20',
 'status':'GENERATED_PRIVATE_OWNER_REVIEW',
 'source':{'source_id':'S083','filename':P.name,'path':str(P),'sha256':hashlib.sha256(P.read_bytes()).hexdigest(),'size_bytes':P.stat().st_size,'physical_lf_lines':len(lines),'classification':'PRIMARY_UPLOADED_WITNESS_WITH_MIXED_LOCAL_VOICES','scope':'Evidence for what this uploaded witness says; not blanket certification of its factual assertions, original platform state or sole authorship.'},
 'coverage':{'mode':'SUBSTANTIVE_SELECTED_WINDOWS_NOT_FULL_READING','read_windows_physical_lf':read_windows,'unique_physical_lines_in_windows':len(read_lines),'bytes_in_selected_lines_excluding_separators':sum(len(lines[n-1].encode())for n in read_lines),'unread_physical_lines':[n for n in range(1,len(lines)+1)if n not in read_lines],'navigation_only':'A thematic search and first-fragment inventory were used to locate sections. These are not counted as full semantic reading. Truncated tool output was not counted until the relevant source lines were reread in full.','limits':'No original social-media thread, external primary editions, hidden replies, or independent composition history was inspected. Some reviewed material is omitted from the public-facing synthesis because it is unrelated or private.'},
 'provenance_notes':provenance,
 'central_thesis':'The raw witness makes address, hesitation, associative wording, imagined company and revisitable fragments into materials of thought. The mature system can turn these materials into useful relations without replacing their unsettled literary life.',
 'central_thesis_status':'GENERATED_SYNTHESIS',
 'anchors':A,'bridges':B,
 'architecture_anchor_details':[fanchors[k]for k in sorted({k for b in B for k in b['architecture_anchors']})],
 'validation':{'exact_primary_anchors_verified':len(A),'bridge_reference_integrity':'VERIFIED','source_file_mutated':False,'whole_file_read':False,'independent_audit':False,'canonical_admission':False,'runtime_execution':False}
}
(OUT/'supplemental_primary.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')

md=['# Supplemental primary witness: the living uses of a fragment','',
    '**Status:** Generated private Owner-review crosswalk. No canonical admission or runtime execution is claimed.','',
    result['central_thesis'],'',
    'The eight bridges below connect exact local passages with the later architectural distinctions already recorded in `foundation_map.json`. They propose usable relationships. They do not claim to have demonstrated a causal genealogy in which each later doctrine was already contained in the March text. The raw witness has its own counterpressures: an unplanned mode beside a declared aim; writing for oneself beside public address; finite entries beside an infinite scroll; a habitat beside a stasis. These crossings are resources for generation.','',
    '## Coverage and voice','',
    f'Read in full within the listed windows: **{len(read_lines)} of {len(lines)} physical LF lines**, comprising {result["coverage"]["bytes_in_selected_lines_excluding_separators"]:,} bytes of line content. The file is {P.stat().st_size:,} bytes. The line percentage is not a word percentage: many entries occupy a single long physical line. This is a substantial selected reading, not a whole-file reading.','',
    'Windows: '+', '.join(str(a)if a==b else f'{a}–{b}'for a,b in read_windows)+'.','',
    'The source’s header asserts authorship; later items include declared adaptation, recognizable literary reuse, a lexical attribution and an ambiguous statement about AI authorship. These local voices remain distinct. An exact quotation supports the words and location; the bridge is our interpretive work.','',
    '## Source anchors','',
    '| Anchor | Physical LF | Short exact passage | Local use |','|---|---:|---|---|']
for a in A:
 q=a['short_exact_quote'].replace('\n',' / ').replace('|','\\|')
 md.append(f'| {a["anchor_id"]} | {a["line_start"]}–{a["line_end"]} | {q} | {a["meaning"]} |')
md.extend(['','The slash in SP15’s displayed table quotation stands for one physical newline; the JSON preserves the exact newline.','', '## Productive bridges',''])
for b in B:
 md.extend([f'### {b["title"]}','',b['proposal'],'',f'**Try this:** {b["usable_operation"]}','',f'**Source relation:** {", ".join(b["primary_anchors"])} → {", ".join(b["architecture_anchors"])}. {b["interpretive_leap"]}','',f'**Counterreading:** {b["counterreading"]}','',f'**New generated aphorism:** {b["new_generation_seed"]}',''])
md.extend(['## Attribution and unresolved context',''])
for p in provenance: md.extend([f'**{p["location"]} — {p["kind"]}.** {p["statement"]}',''])
md.extend(['## What this contributes','',
           'The primary witness is useful for more than supplying words to a lexicon. It offers temporal form, a problem of address, a practice of revision, an appetite for play and an explicit question about what generativity makes possible. The mature distinctions give those materials ways to travel: a pause can become an alternative reading route; an unknown audience can become a properly bounded invitation; a model disagreement can become a better question; an open place can become an inquiry into access; an edit can become a traceable change of thought. None of these relations requires the literary passage to become a scientific report or a system instruction.','',
           'The resulting rhizome grows through different uses of the same material. It allows making, keeping, questioning, rereading, enjoying and ending to coexist as productive acts. Its next useful test is a selected passage read through two of these routes, with the difference in the resulting question recorded.',''])
(OUT/'supplemental_primary.md').write_text('\n'.join(md))

inventory={x['source_id']:x for x in json.loads((BASE/'source_inventory.json').read_text())}
root=json.loads((OUT/'root_analysis.json').read_text())
checks=[]
for e in root['evidence']:
 s=inventory[e['source_id']]
 raw=Path(s['workspace_path']).read_text().split('\n')
 span='\n'.join(raw[e['line_start']-1:e['line_end']])
 checks.append({'evidence_id':e['id'],'source_id':e['source_id'],'filename':s['file_name'],'line_start':e['line_start'],'line_end':e['line_end'],'exact_match':e['quote']in span,'normalized_whitespace_match':' '.join(e['quote'].split())in' '.join(span.split()),'note':'Preserve source newline or label normalized quotation.'if e['quote']not in span else 'Exact quote occurs in declared physical LF span.'})
notes=[
 {'id':'RR01','severity':'RESOLVED_BEFORE_FINAL_REVIEW','target':'R-E10','finding':'The earlier draft joined a physical newline between “Browser” and “memory.” After notification, the parent changed the quote to the exact substring “memory does not persist without encrypted export.” at LF37. The final reviewed snapshot matches exactly.','suggestion':'Retain the exact substring and its application-specific scope.'},
 {'id':'RR02','severity':'SCOPE_CLARIFICATION','target':'R-E06; R-B10','finding':'The local website excerpt makes a technical-design distinction between mechanism and need. The ecological/water examples belong to broader conversation context, not this exact website span.','suggestion':'Describe R-E06 as technical/design speculation and identify ecological cases as generated applications from the conversation. R-B10 is already marked interpretive and may remain.'},
 {'id':'RR03','severity':'LOCAL_AMBIGUITY_TO_RETAIN','target':'R-E13; R-B09','finding':'The full primary sentence includes “No, Al is epistemologically perfect,” before the exact conditionality excerpt. The quote is exact, but its surrounding punctuation is unresolved.','suggestion':'Retain a local note on that ambiguity. Do not normalize it into a clean universal doctrine. The proposed comparison protocol is well grounded as a new proposal.'},
 {'id':'RR04','severity':'WORDING_CLARIFICATION','target':'R-B07','finding':'“Immutable historical identity” might be read as a security property, while the underlying Holocoin design says a local operator can rewrite a chain and recompute hashes.','suggestion':'Prefer “retained historical identity” or “a record preserving an earlier artifact’s identified bytes.” The existing counterpressure correctly rejects automatic trust.'},
 {'id':'RR05','severity':'CONFIRMED_DISTINCTION','target':'R-B08; R-E20','finding':'The code visibly accepts both sharing and requesting help in the picnic activity. The interpretation is grounded in the local rules without claiming clinical or educational efficacy.','suggestion':'Retain the current bounded form.'},
 {'id':'RR06','severity':'CONFIRMED_DISTINCTION','target':'R-B01–R-B18','finding':'The bridge set consistently labels proposed/generated relations and supplies counterpressure. It does not present a generated cross-link as runtime admission or as independent primary corroboration.','suggestion':'Retain these statuses in any rendered graph, and keep source classes visible when quotations are reused.'}
]
review={'artifact':'Root-analysis quotation and semantic-scope review','status':'PEER_REVIEW_NOTE_NOT_PROJECT_AUDIT','reviewer':'foundation_map subagent','date':'2026-11-20','target_path':str(OUT/'root_analysis.json'),'target_sha256':hashlib.sha256((OUT/'root_analysis.json').read_bytes()).hexdigest(),'scope':'All 23 root evidence quote/span pairs mechanically checked. All 18 generated bridge records read. Relevant local source windows inspected; this does not certify whole referenced files or software behavior.','quote_checks':checks,'exact_matches':sum(c['exact_match']for c in checks),'total_quotes':len(checks),'findings':notes,'semantic_conclusion':'No major unsupported promotion was found in the proposed bridge statuses. All 23 final quotation spans match exactly; an earlier whitespace issue was corrected by the parent. Several local scope details should remain explicit.','target_edited':False,'independent_project_audit_claimed':False}
(OUT/'root_analysis_review.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
rmd=['# Root analysis review','',review['scope'],'',f'**Exact matches:** {review["exact_matches"]}/{review["total_quotes"]}. **Status:** Peer review note, not an S13/S26 or independent project audit. Root file unchanged.','',review['semantic_conclusion'],'']
for n in notes:rmd.extend([f'## {n["id"]}: {n["target"]}','',n['finding'],'',f'**Suggested treatment:** {n["suggestion"]}',''])
(OUT/'root_analysis_review.md').write_text('\n'.join(rmd))
print(json.dumps({'anchors':len(A),'bridges':len(B),'lines_reviewed':len(read_lines),'bytes_of_line_content_reviewed':result['coverage']['bytes_in_selected_lines_excluding_separators'],'root_exact_matches':review['exact_matches'],'root_total':len(checks),'output_files':['supplemental_primary.json','supplemental_primary.md','root_analysis_review.json','root_analysis_review.md']},indent=2))
