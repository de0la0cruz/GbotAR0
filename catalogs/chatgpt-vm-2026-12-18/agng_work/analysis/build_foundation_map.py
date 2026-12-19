from pathlib import Path
import json, hashlib

BASE=Path('/workspace/scratch/38f72ad72673/agng_work')
CORPUS=BASE/'corpus'
OUT=BASE/'analysis'
OUT.mkdir(parents=True,exist_ok=True)
names={
 'H':'AGNG_AI_Handoff_2026-09-14_Complete_Combined(1).txt',
 'P':'AGNG2 Para-real, Mixed, and Real — All Accepted Postable Material 2.txt',
 'T':'AGNG1 Topologicratics.txt',
 'R':'AGNG_Structural_Review_and_Blind_Spot_Expansion_2026-09-20.md',
 'M':'AGNG2_Whole_System_Mapping_All_30_2026-09-21.md',
 'J':'AGNG2_Whole_System_Crosswalk_All_30_2026-09-21.json',
 'C':'• AntiGod__NotGod.txt',
 'A':'AGNG.txt',
}
coverage={
 'H':{'mode':'TARGETED_SUBSTANTIVE_READING','ranges':[[260,355],[448,477],[511,574],[574,726],[726,825],[919,1187],[1214,1454],[1610,1763],[2200,2235]],'notes':'Structural inventory of all fourteen SOURCE FILE sections inspected; only specified substantive windows read. Full 494104-byte compilation not reread end to end.'},
 'P':{'mode':'FULL_TEXT_READING','ranges':[[1,491]],'notes':'All thirty entry bodies, topology, index, historical provenance and limitations read. Underlying pinned originals/lens evidence not retrieved or re-audited.'},
 'T':{'mode':'FULL_TEXT_READING','ranges':[[1,229]],'notes':'All supplied packet text read. Historical audit labels reported by packet, not independently verified.'},
 'R':{'mode':'FULL_TEXT_READING','ranges':[[1,307]],'notes':'Complete generated review, including reference notes, read. External literature mentioned by that review is not newly admitted here.'},
 'M':{'mode':'FULL_TEXT_READING','ranges':[[1,484]],'notes':'Complete thirty-entry generated crosswalk read; its historical whole-source claim is not adopted as current evidence of rereading underlying originals.'},
 'J':{'mode':'PROGRAMMATIC_STRUCTURE_INSPECTION','ranges':[],'notes':'Top-level schema, counts, status fields and thirty-entry inventory inspected; not independently reread every duplicated prose field.'},
 'C':{'mode':'TARGETED_SUBSTANTIVE_READING','ranges':[[1,138],[139,158],[159,256],[296,361],[460,505],[517,549],[7510,7569]],'notes':'Generated composite/synthesis, not an original primary manuscript. Long body not fully reread. File heading and documentary genealogy show source/derivative layers.'},
 'A':{'mode':'TARGETED_STRUCTURAL_INSPECTION','ranges':[],'notes':'Opening map and selected morning passage inspected, with heading/term navigation and composite genealogy through C. Large 702722-byte artifact not fully reread. Initial navigation used Unicode splitlines; its windows are not claimed as LF evidence anchors here. All final anchors in other sources use physical LF and are checked. Exact duplicate AGNG(3).txt is not counted as an independent witness.'},
}

# All source spans below use one-based physical LF delimiters, not Unicode splitlines.
specs=[
 ('F001','H',330,341,'What appears must not replace what lives.','Non-replacement and demotion are distinct disciplines, and each applies reflexively to the system itself.'),
 ('F002','H',464,475,'Rhizomic: discover nontrivial cross-links, multiple routes, feedback, and historical dependencies.','Rhizomic breadth requires specified relations, not indiscriminate equivalence.'),
 ('F003','H',464,475,'Procreative/generative: produce a new usable distinction, bridge, model, test, action grammar, counterexample, or completed artifact.','Generativity is measured by changed usable capacity, not volume alone.'),
 ('F004','H',611,624,'An inequality such as X ≠ Y identifies a boundary; the next task is often to explain how X and Y can legitimately interact.','The affirmative task is qualified interaction across retained differences.'),
 ('F005','H',681,699,'A generated relation can be well-supported even when the answers to 2 and 3 are no.','Interpretive support, source intent, and permission to mutate a registry are different questions.'),
 ('F006','H',701,706,'Derived analyses can be read, compared, criticized, and developed.','Derivative works can be productive objects of inquiry without becoming independent corroboration of their ancestors.'),
 ('F007','H',708,722,'Before calling something a delta, ask what is different in the reader’s future capacity after this work:','A conceptual advance can be a clarified question, criterion, correction, or released obligation.'),
 ('F008','H',925,931,'A substitute can carry an acknowledged function without becoming the living original.','Non-replacement permits functional help and representation under a specified office.'),
 ('F009','H',975,983,'They can be co-inhabited in parallel.','Para-real, mixed and real are differentiated operations within a situation rather than serial containers.'),
 ('F010','H',985,992,'Indeterminacy belongs to the real.','Unresolved occurrence or unknown interior is not automatically para-real.'),
 ('F011','H',1027,1043,'§7.4 Real → Mixed: “What happened? → how should I carry it?”; responsibility becomes virtue again.','The return to discernment concerns interpretation and responsibility after an event, distinct from deferring an unacted possibility.'),
 ('F012','H',1054,1073,'A proposal to treat virtual/virial as cross-cutting aspects may be useful but must remain generated unless explicitly adopted.','A four-term glossary and a three-register account must retain source-local differences; an axes model is a proposal.'),
 ('F013','H',1091,1105,'The monad is a singular living context, not a sealed Leibnizian atom imposed upon the user’s vocabulary.','Singular situated life is relational but not dissolved into a graph of its roles.'),
 ('F014','H',1116,1135,'A token exteriorizes some trace of a register-state, deed, voice, relation, or situation.','A trace carries selected aspects without containing an entire life or guaranteeing interpretation.'),
 ('F015','H',1151,1170,'The field of current attention and the field of responsibility overlap without identity.','Salience and obligation can diverge; responsibility can persist outside focal attention.'),
 ('F016','H',1217,1231,'My present is not my care and concern, even though my care and concern are housed in my present.','Occurrence-time, reference-time and incumbency are distinct coordinates.'),
 ('F017','H',1249,1260,'Some latency asks for work. Some asks for time.','Latency comprises attentional, practical, expressive, recognitional and operational forms with different dispositions.'),
 ('F018','H',1262,1289,'A future use is a new event.','Finishing an entrusted artifact and its future reception are different events; a contribution can influence without owning its receiver.'),
 ('F019','H',1296,1321,'configurational: present arrangements distribute access and constraints;','Topologicratics distinguishes configurational, transformative and archival powers; state, sensitivity and reachability changes need separate variables.'),
 ('F020','H',1323,1330,'Repair is a later deed, not subtraction of the earlier event.','Repair can change current possibilities without rewriting the event or obligating forgiveness.'),
 ('F021','H',1363,1388,'No participant or interface exhausts the situation.','Two participants, their interface, and the wider situation are distinct offices; shared access does not produce one interior.'),
 ('F022','H',1391,1403,'Attunement is the capacity to meet a situation sufficiently to respond.','Consonance, dissonance, refusal and revision can all contribute to attunement.'),
 ('F023','H',1411,1420,'Spark: generative candidate synthesis/catalysis.','RASe offices differentiate lexical occurrence, operational projection, structure, semantic neighborhoods and synthesis; the label does not prove an active runtime.'),
 ('F024','H',1427,1454,'Disagreement between methods is evidence, not automatically noise to average away.','Instrument disagreement can generate questions about binding, context and projection without deciding the source by vote.'),
 ('F025','H',1660,1662,'It became a laboratory for turning semantic distinctions into executable boundaries:','Technical archives are philosophical test cases for identity, authority, effect, stopping and history.'),
 ('F026','H',1745,1760,'CERG’s seven offices: Witness, Sense, Argument, Context, Evaluation, Resource Governance, Lifecycle.','Seven reported design offices offer a comparative architecture, not a claim of deployment or a model of a person.'),
 ('F027','H',2202,2229,'The future person remains free to become different from the maker’s imagined beneficiary.','A gift can enable a future without prescribing its receiver’s identity or continued gratitude.'),
 ('F028','H',2222,2227,'The generated extension adds maintenance, repair, and tools for another’s future agency as forms of generation.','Generativity includes sustaining usable conditions and successor agency, not only originating more artifacts.'),
 ('F029','P',40,63,'token → archive · RETURNS_AS_MEMORY · GENERATED_HYPOTHESIS','This packet retains a source-local hypothesis status for return-as-memory even where related older transitions appear.'),
 ('F030','P',89,97,'If para-real charge becomes evidence-sensitive, has it matured into discernment, or can orientation learn from evidence while remaining para-real?','Learning in orientation is an unresolved register-boundary aporia.'),
 ('F031','P',111,117,'We do not yet know whether these functions form one faculty, a coalition, or a conflict disguised by one register-name.','The mixed has an internal constitutional question, not just an intermediate position.'),
 ('F032','P',187,205,'what survives translation into the token that carries it.','Feedback fidelity is a substantive problem; carrying a trace and learning from it need not coincide.'),
 ('F033','P',251,257,'Preparation is a small but complete cooperation among the registers.','Preparation gives a practical scene for possibility, ranking, action and subsequent revision.'),
 ('F034','P',271,291,'If the criteria by which something is judged real can move with lived presence, what prevents para-real charge from moving the tribunal in its own favor?','Criteria must remain revisable without simply favoring the strongest desire; no final resolution is supplied.'),
 ('F035','P',307,313,'The map remains many-centered, but not ethically weightless.','The candidate ethical orientation of a rhizome is directional without establishing one sovereign center.'),
 ('F036','P',327,345,'separate without isolating, connect without merging.','A sign’s discriminating and directing offices offer a constructive model for a bridge.'),
 ('F037','P',361,379,'It is a relation that has not become askable because the meanings needed to form the question have not yet met.','A generative encounter can create askability while leaving the answer open and protecting unforced remainder.'),
 ('F038','T',49,89,'A topologicratic event occurs when the relational structure changes under the declared class of admissible transformations.','Relational change is defined relative to an object and transformation class; the physical-time rupture disagreement remains unresolved.'),
 ('F039','T',95,147,'Shared event-form does not imply equal significance','Formal analogy requires a further account of stakes; the packet declines a repository-rhizome analogy as source evidence.'),
 ('F040','R',32,50,'Predication must be separated from composition.','Part, role, representation, support and participant are different kinds of belonging.'),
 ('F041','R',54,62,'a representation can preserve much of a structure while dropping a distinction necessary to its use','A narrative/checkpoint difference motivates a projection contract for action-relevant distinctions.'),
 ('F042','R',90,100,'distinguish a representation’s descriptive fidelity from its formative effects.','A map can influence future attention and wording without thereby replacing the person.'),
 ('F043','R',102,122,'distinguish **adoption status** from **operative use**.','Practical authority can grow without formal adoption; concept recursion and evidentiary ancestry require different relations.'),
 ('F044','R',124,146,'record consequential inference-dependencies, not just citations.','Effective correction must reach dependent conclusions; combined burdens need assessment at the level where they accumulate.'),
 ('F045','R',148,182,'historical existence, present accessibility, permitted reuse, and current authority.','Preservation, privacy, retrieval and permission are separable; adequate retrieval is not all-at-once activation.'),
 ('F046','R',184,214,'The system is strongest at preventing an illegitimate transfer of identity, evidence, or authority. Its next development is a more explicit theory of legitimate constitution and interaction.','A constructive next architecture explains how differences participate in working wholes without totalization.'),
 ('F047','C',296,310,'Its answer is not merely abstention.','The positive Good adds nourishment, friendship, creation, delight, dependable support, and a future not dictated to the recipient.'),
 ('F048','C',334,344,'The strongest practical development combines dependable availability with revisability.','Automatic goodness is fruitfully explored through distributed support with correction, not infallible impulse.'),
 ('F049','C',346,360,'the Good is “not necessarily the condition of possibility for being.”','Practical, normative and cosmological Good remain different burdens; the modal qualification must survive interpretation.'),
 ('F050','C',517,535,'A durable archive should preserve the right of its future reader to disagree.','Source fidelity can support successor dissent; an archive can be a gift without becoming a mandate.'),
 ('F051','C',543,549,'Every C-key is local to its document.','Version-qualified names are essential: identical source keys in different compilations do not identify the same witness.'),
 ('F052','M',366,382,'Their memberships cover **26 distinct entries**.','The six source routes omit four entries from route membership; the earlier map proposes cross-cutting roles rather than silently revising the source list.'),
 ('F053','M',384,404,'content revision versus criterion revision','The return can change a conclusion, susceptibility or criteria; these have different effects and warrant.'),
 ('F054','M',406,418,'All **five aporias—03, 08, 13, 20, 26—remain unresolved**.','Thirty-entry mapping preserves five aporias, three protected voids and four generated voids; historical audit and export state is not independently reconciled.'),
]

source_records={}
for key,name in names.items():
 b=(CORPUS/name).read_bytes(); t=b.decode('utf-8'); c=coverage[key]
 source_records[key]={'source_key':key,'filename':name,'sha256':hashlib.sha256(b).hexdigest(),'byte_length':len(b),'physical_lf_line_count':len(t.split('\n'))-(1 if t.endswith('\n') else 0),'unicode_line_separator_count':t.count('\u2028'),'provenance_class':'SUPPLIED_GENERATED_OR_COMPOSITE_CORPUS_WITNESS','coverage':c,'scope':'Evidence of this supplied witness’s formulations and interpretive history; not independent proof of all underlying originals, external claims, runtime states or source admission.'}

anchors=[]
for aid,key,lo,hi,quote,meaning in specs:
 span='\n'.join((CORPUS/names[key]).read_text().split('\n')[lo-1:hi])
 assert quote in span,(aid,names[key],lo,hi,quote)
 anchors.append({'anchor_id':aid,'source_key':key,'filename':names[key],'line_start':lo,'line_end':hi,'locator_unit':'physical_LF_1_based_inclusive','short_exact_quote':quote,'meaning':meaning,'status':'SOURCE_EXPLICIT_IN_SUPPLIED_DERIVATIVE','underlying_primary_reverified':False})

bridges=[]
def bridge(bid,title,a,fr,to,operation,contribution,counter,test,leap):
 bridges.append({'bridge_id':bid,'title':title,'source_anchor_ids':a.split(),'from_concepts':fr.split('|'),'to_concepts':to.split('|'),'relation_type':operation,'status':'GENERATED_SUPPORTED_INTERPRETATION','new_contribution':contribution,'counterreading_or_limit':counter,'usable_operation':test,'interpretive_leap':leap,'independent_corroboration_claimed':False})

bridge('FB01','Generativity as a changed capacity','F003 F007 F028 F037','qualified passage|askability','future agency|usable artifact','ENABLES_A_NEW_OPERATION',
 'Treat each candidate connection as productive when it changes what can responsibly be distinguished, asked, made, received, declined, or repaired. This gives expansive mapping a positive criterion: a reader should finish with a new operation available, even where no new doctrine is adopted. A precise counterexample or a finished task can be as productive as a new essay.',
 'Changed capacity is neither demonstrated human benefit nor a universal measure of value. Delight may matter without instrumental output; an attractive new operation may still be harmful.',
 'For each bridge record one before/after sentence: before the connection we could do X; afterward Y is additionally available or an unnecessary demand is removed.',
 'Combines the handoff’s novelty test with future-agency and askability proposals; the evaluation criterion is a present synthesis, not an empirical score.')
bridge('FB02','The constitution of passage','F004 F008 F040 F046','differentiation|non-replacement','composition|cooperation','SPECIFIES_LEGITIMATE_INTERACTION',
 'Develop a relation grammar in which a source can describe, a tool can support, a person can participate, and a record can transmit without all these offices becoming one generic connection. The positive object is a working whole that preserves how each contributor belongs. A philosophical app can thereby be specified as archive plus interpretive workspace plus reader agency without being named an uploaded person.',
 'Typed edges are descriptions and design choices, not proof that the represented whole has been built or that every participant consents.',
 'Take one proposed whole and annotate each member as part, role, support, representation, independent participant or derivative; state what joint capacity their arrangement enables.',
 'Extends the prior constitution-and-use proposal from a classificatory record to a constructive design test.')
bridge('FB03','Askability needs a meeting place','F031 F036 F037','mixed constitution|common signs','generated void|question design','MAKES_A_QUESTION_FORMULABLE',
 'The archive can be arranged so that two incompatible or incomplete operations meet: tokenization beside memory, acceptance beside burden, visibility beside custody. A generated void then names the precise relation that neither source supplies separately. The new question is already a completed intellectual object when its parties, pressure, and possible forms of answer are stated.',
 'A question’s novelty in this map does not establish global originality, the existence of its presupposed entity, or a need to investigate forever.',
 'Pair two supported passages and write a question that cannot be asked with equal precision from either passage alone; state what new evidence or argument could answer it.',
 'Develops AGNG2-28 into a repeatable editorial construction while keeping the generated question separate from evidence.')
bridge('FB04','Return has several objects','F011 F019 F032 F053','consequence|trace','content|susceptibility|criteria|feasible structure','DIFFERENTIATES_WHAT_FEEDBACK_CHANGES',
 'A return may correct what happened, change what becomes salient next, revise a criterion, or alter available relations. The map should represent these as distinct possible outcomes. This makes recursion more discriminating: two passages can revisit the same subject while changing different parts of the practice.',
 'A trace does not guarantee any learning. A changed threshold or description is not automatically a topologicratic event.',
 'Label a revision with the object changed: account, attention/disposition, judgment criterion, relation, or feasible structure; preserve uncertainty where the evidence does not discriminate.',
 'Brings the system’s separate discussions of feedback, susceptibility and transformation into one comparative record, not a formal dynamical law.')
bridge('FB05','A revision can have a route of consequences','F043 F044 F053','source correction|derivative ancestry','operative interpretation|responsibility','PROPAGATES_A_QUALIFIED_CORRECTION',
 'A corrected sentence becomes effective through the conclusions and practices that depended on it. An archive can preserve the predecessor while marking descendants whose warrant needs review. The constructive goal is selective repair: trace the inferential dependency that matters instead of treating every citation as contamination or leaving the old conclusion untouched.',
 'A changed source does not automatically invalidate every descendant; a quoted old error may be accurately preserved as historical evidence.',
 'Record whether each descendant depends on, compares with, disputes, or merely mentions its parent. Re-examine the depends-on routes when a premise is corrected.',
 'The dependency distinction operationalizes an earlier review proposal; it does not claim a deployed correction engine.')
bridge('FB06','The gift and the archive share a future they do not own','F018 F027 F050','artifact|gift','future reader|dissent|reuse','ENABLES_RECEIPT_WITHOUT_PRESCRIBING_IT',
 'A durable archive can carry exact wording, provenance and readable routes while leaving the recipient free to disagree, repurpose or decline. The gift analogy is productive because both preservation and release matter: a future reader needs an identifiable object, yet that object need not prewrite the reader’s future.',
 'A human relationship is not a data pipeline. Openness does not permit misattribution, removal of source qualifications or public redistribution of private material.',
 'Give each generated work a clear ancestry, readable entry point and statement of what remains open to interpretation; separate fidelity to wording from agreement with its conclusions.',
 'Connects nonpossessive giving to archival reception under a specified shared relation, not identity between a person and an artifact.')
bridge('FB07','Maintenance can generate possibility','F028 F047 F048','repair|maintenance','lived possibility|ordinary provision','SUSTAINS_A_CAPACITY_TO_CONTINUE',
 'The new thing produced by maintenance may be continued availability rather than another object. Repairing an index, clarifying a source link, simplifying a reading route or sustaining a material condition can make a future action possible. Generativity therefore includes preservation that alters usability, not only novelty that increases inventory.',
 'Maintenance can preserve an unjust arrangement; usefulness to one person can hide another person’s burden.',
 'Describe what would become unavailable without the maintenance and whose possibilities it restores; assess its burdens and reversibility.',
 'Makes the handoff’s generative-maintenance insight concrete for corpus organization and practical care.')
bridge('FB08','Attention can release what custody preserves','F015 F017 F045 F048','attention|latency','custody|recoverability','SUPPORTS_RESPONSIBILITY_WITHOUT_CONTINUOUS_FOCUS',
 'A viable archive or practice can keep an obligation recoverable without demanding permanent attention to it. Search, reminders, source pointers and finite checkpoints are possible supports for this separation. This enables a conceptual account of background competence: what recedes from focus may remain available when its task becomes incumbent.',
 'Recoverability is not guaranteed by storage; forgetting a duty does not discharge it. This is not a claim about neurological memory mechanisms.',
 'For a background item specify its return condition, source pointer and required next action; let nonincumbent material remain inactive rather than constantly reinterpreting it.',
 'Develops attention/custody and differentiated latency into an archive-design pattern; the adequacy of particular implementations requires testing.')
bridge('FB09','The rhythm of an entrusted task','F016 F018 F033','occurrence|reference|incumbency','preparation|completion|release','COORDINATES_DIFFERENT_TEMPORAL_OFFICES',
 'A future-oriented concern can commission a finite present artifact without requiring the entire future to be resolved now. Preparation becomes generative when it makes an actual next possibility available and then returns time to its beneficiary. Completion is a change in the practical field: a bounded burden has been carried, even though inquiry remains open.',
 'A finite endpoint is not proof of benefit or full completion of external tasks; urgency can require reopening a plan.',
 'Name the future referent, the present due action and the delivery condition separately. Stop the current work once that delivery condition is met and relevant limits are visible.',
 'Connects the three temporal coordinates with the miniature circuit and finite return principle.')
bridge('FB10','The mixed can host disagreement internally','F031 F034 F026','conscience|ranking|interpretation|translation','mixed register|reviewable judgment','COMPOSES_DISTINCT_OFFICES_WITH_VISIBLE_DISPUTE',
 'Treat the mixed as a site whose cooperating operations can disagree rather than as an unexplained perfect arbiter. A proposed comparison separates what the source says, what it may mean, which inference follows, which situation matters and what the result permits. This makes disagreement productive by exposing where a decision could change.',
 'The source does not settle whether these operations are one faculty, a coalition or an ordered process; CERG modules do not reproduce a human mind.',
 'Use one bounded case to compare at least two organizational models and note where disagreement survives; no winner is presumed.',
 'A technical comparison helps articulate the constitution question without resolving its protected uncertainty.')
bridge('FB11','Refusal is information about a relation','F021 F022 F047','interface|attunement','recipient agency|revised possibility','CHANGES_WHAT_CONTINUATION_IS_JUSTIFIED',
 'An interface is generative when it can receive an answer that modifies the proposal. Refusal, dissonance or an obstacle can reveal a limit and make a different continuation thinkable. The success of relation is therefore not identical with uninterrupted resonance or the completion of the initiating desire.',
 'No particular silence or absence proves refusal, assent or motive. A relevant refusal is not an unlimited veto over unrelated actions.',
 'Include an explicit route for revision, refusal and later re-entry beside any acceptance route; show which action changes and which remains available.',
 'Extends attunement into a design criterion for reciprocal interpretation while preserving interpersonal boundaries.')
bridge('FB12','Meaning can travel while its authority changes','F005 F014 F018 F051','token|source-local name','meaning|authority|new context','TRANSMITS_WITH_DIFFERENTIATED_CONTINUITY',
 'Copying a sentence preserves some marks while changing its audience, purpose and possible authority. A map can therefore follow distinct continuities: wording, attribution, meaning, function and permission. This permits legitimate reuse without pretending that one unbroken chain carries every property intact.',
 'A changed context does not license arbitrary reading; exact source identity remains necessary when claims depend on wording.',
 'For a reused passage identify what stays fixed and what changes. Namespace reused IDs by document and version; do not join records on an unqualified C-number or title.',
 'Joins the archive’s multiple futures to its concrete source-key collision problem.')
bridge('FB13','A boundary has productive work','F004 F036 F047 F048','boundary|friction','proportion|action|care','ENABLES_OR_OBSTRUCTS_A_SPECIFIED_PASSAGE',
 'Evaluate boundaries by their work: a limit can preserve room to refuse, focus inquiry, prevent equivocation or permit a considered act. The productive map traces what becomes possible because a boundary is present, as well as what it excludes. Some friction protects; some educates; some merely obstructs.',
 'No universal optimum friction follows. Streamlining can erase protections; additional review can immobilize legitimate work.',
 'Ask what a specific boundary protects, what it costs, who may revise it and which warranted next act it allows.',
 'Uses the affirmative Good and source distinctions to extend a barrier into a reasoned condition of passage.')
bridge('FB14','The unrepeated source can remain fertile','F006 F024 F043','shared ancestry|multiple lenses','contrast|new interpretation','GENERATES_DIFFERENCE_WITHOUT_MULTIPLYING_WITNESSES',
 'Several readings of one source can produce genuinely different distinctions even though they provide only one ancestry for an external assertion. Rhizomic abundance can therefore be measured in interpretive alternatives, changed questions and useful contrasts rather than the number of apparently agreeing documents.',
 'Many variants can repeat the same mistake; lexical or structural differences do not by themselves make a contribution substantive.',
 'Group derivatives by common ancestor, then state each derivative’s delta and disagreement. Preserve the group as a family of readings rather than an evidentiary vote.',
 'Connects derivative reuse, instrument disagreement and practical authority into a positive alternative to both redundancy and source purism.')
bridge('FB15','The map itself changes the field it maps','F042 F007 F013','representation|repeated vocabulary','attention|formative effect','PARTICIPATES_IN_FUTURE_INTERPRETATION',
 'A map can help a reader notice an overlooked distinction and can also make familiar categories too easy to repeat. Its formative effects should be part of its philosophical evaluation. An expansive map earns its breadth by permitting unanticipated routes, counterreadings and source language that does not fit the favored vocabulary.',
 'The presence of a recurring phrase does not prove a measured psychological effect; the bearer is not reducible to the interface.',
 'Read one passage twice: once through established terms and once using only its local language. Compare the differences that become visible, without presuming either route superior.',
 'Develops a proposed formative-fidelity comparison into a concrete source-reading exercise; no empirical outcome is claimed.')
bridge('FB16','Collective capacity needs collective accounting','F040 F044 F047','local authorization|distributed contribution','shared burden|whole-level capacity','COMPOSES_EFFECTS_AT_THE_RELEVANT_SCALE',
 'Several individually sound actions can jointly exceed a recipient’s time or a project’s capacity. Conversely, coordinated small contributions can make care or inquiry possible where no single participant could sustain it. The constructive question is how responsibilities compose, not only whether each isolated action is permitted.',
 'A person is not a resource quota; collective accounting cannot make participants mere organs of one will.',
 'State the combined burden and benefit, identify the affected parties and recourse, and preserve the right of participants to differ about the arrangement.',
 'Extends the prior collective-burden problem into positive coordination without a single collective consciousness.')
bridge('FB17','Singularity can organize many entrances','F013 F014 F021 F040','monad|role|place','multiple routes|non-exhaustive description','SUPPORTS_PLURAL_ACCESS_TO_ONE_CONTEXT',
 'One living context can be approached through voice, work, place, kinship, artifact and responsibility without being divided into several people or exhausted by one portrait. A corpus interface can mirror this modestly through multiple reading routes into the same source, each with its own question and limits.',
 'An interface model is not an ontology of the person; plural access does not entitle the reader to private interiors.',
 'Attach more than one thematic route to a document, but retain one source identity and let each route state what it foregrounds and what it leaves out.',
 'Connects typed belonging and situated singularity to editorial navigation, not literal person-model equivalence.')
bridge('FB18','A possible Good need not wait for cosmology','F047 F048 F049','finite goods|practical reasons','metaphysical inquiry|apophatic reserve','PERMITS_LOCAL_ACTION_WITH_OPEN_GROUND',
 'Practical care, creation and delight can be reasoned about while the ultimate relation between God, Good and being remains contested. The generative result is a two-way conversation: actual goods motivate philosophical questions, and metaphysical proposals can be tested for how they alter practical interpretation, without either completing the other’s argument.',
 'This does not prove that ethics is wholly independent of metaphysics, or that every desired action is good.',
 'For an act, give the concrete good, affected standing and revision conditions first; separately state any stronger grounding argument and what additional premises it requires.',
 'Develops the separation of evidentiary burdens into a cooperative rather than sealed relationship.')
bridge('FB19','Protected remainder can shape a positive form','F037 F049 F050','protected void|reserve','reception|partial understanding|nonpossessive form','CONSTRAINS_A_FORM_WITHOUT_FILLING_ITS_REMAINDER',
 'A protected remainder can determine how a work is composed: a parable can leave an addressee unnamed, a map can distinguish a reported experience from inferred motive, and an archive can preserve a question without inventing its answer. The resulting form is productive precisely in what it lets the reader approach without possession.',
 'A source-protected void must not be filled by a metaphor that secretly reinstates the same hidden agent. Access gaps still require retrieval where appropriate.',
 'Write an entry that shows what the protected limit makes possible in interpretation, then name one proposition the entry deliberately does not assert.',
 'Treats the constraint as a formal resource while retaining the source-specific absence.')
bridge('FB20','A structure must earn its name through comparison','F019 F038 F039 F053','state change|susceptibility','topologicratic transformation|identity','TESTS_WHAT_RELATIONS_CHANGE',
 'A useful topologicratic example identifies before and after arrangements, admissible transformations, newly available or lost relations, and the identity tracked across the change. This makes the strongest structural claim discriminating rather than merely intense. A redescription can then be valuable on its own terms without being promoted to a cosmic rupture.',
 'No mathematical topology, persistent identity criterion or resolution of the source’s time-rupture aporia is supplied by this comparison alone.',
 'Compare a state adjustment, a new interpretation, a changed permission and a changed relation-structure in one domain. State the criterion that separates them or preserve the undecided boundary.',
 'Provides an investigative pattern grounded in the corpus’s distinctions; it does not formalize the entire theory.')
bridge('FB21','A productive rhizome has selective routes','F002 F007 F035 F052','many-centered connection|source routes','reading purpose|ethical orientation','ORGANIZES_EXTENSIVENESS_WITHOUT_TOTAL_ACTIVATION',
 'Extensive mapping can preserve a broad network while giving a reader a finite path appropriate to the current question. The six AGNG2 routes and four cross-cutting roles supply a concrete precedent. A map can invite later branching without requiring every source to become active in every reading.',
 'Route selection may hide a decisive exception; density or completeness of a graph is not semantic sufficiency.',
 'Offer entry routes by task—orientation, consequence, feedback, value, relation, transformation—plus visible counterlinks and a source index for re-entry.',
 'Extends existing route coverage into a design principle for a larger corpus atlas, not a new total taxonomy.')
bridge('FB22','Procreation of concepts includes their release','F003 F018 F028 F050','generated distinction|completed work','successor agency|independent use','RETURNS_WORK_WITHOUT_COMMISSIONING_ENDLESS_WORK',
 'A concept becomes generative through the uses it makes possible for another reader, including revision and abandonment. The producer’s task is to make a sound, usable contribution and release it at its proper boundary. A completed archive can thus be open-ended in interpretation while finished as an entrusted artifact.',
 'Release does not erase authorship, continuing obligations, or unresolved external effects. This is a philosophical account of generativity, not biological procreation.',
 'Conclude each substantial unit with the exact new capacity, remaining tension and sufficient handoff; avoid treating every new question as an automatically commissioned next run.',
 'Develops the archive/gift and bounded-task connections into a positive completion criterion.')

topology=json.loads((CORPUS/names['J']).read_text())
result={
 'artifact':'AGNG foundation crosswalk for the expansive rhizomic atlas',
 'date':'2026-11-20',
 'status':'GENERATED_PRIVATE_OWNER_REVIEW_DERIVATIVE',
 'system':'• AntiGod_:_NotGod •',
 'central_thesis':'The productive unit is a qualified passage that changes a situated reader’s or actor’s available operations while preserving the distinct standing of what it connects.',
 'central_thesis_status':'PRESENT_GENERATED_SYNTHESIS',
 'sources':source_records,
 'anchors':anchors,
 'bridges':bridges,
 'original_agng2_topology_edges':topology['source_topology_edges'],
 'original_agng2_principal_routes':topology['source_principal_routes'],
 'original_agng2_count':topology['total_entries'],
 'original_agng2_counts':topology['counts'],
 'source_status_notes':[
  'All-30 means thirty AGNG2 entries, not thirty runtime sectors.',
  '• AntiGod__NotGod.txt is an explicitly generated synthesis/composite; it is not a pristine original manuscript merely because it bears the system title.',
  'AGNG.txt and AGNG(3).txt are byte-identical in the retrieved material; duplicate identity is not independent support.',
  'Source-explicit means explicit in the supplied witness. It does not prove external truth, primary authorship, canonical admission, current runtime or independent corroboration.',
  'No S13/S26/RASe execution or independent project audit is claimed. These outputs are a collaborative interpretive contribution.',
  'The original packet’s nine edge statuses are retained; related older passages do not silently upgrade its GENERATED_HYPOTHESIS edges.',
  'No new external historical, linguistic, empirical or technical facts are being offered; external claims quoted in documents are historical source claims only.'
 ],
 'validation':{'anchor_quotes_checked_against_physical_LF_spans':True,'source_hashes_computed':True,'originals_changed':False,'all_sources_fully_read':False,'bridge_count':len(bridges),'anchor_count':len(anchors)}
}
(OUT/'foundation_map.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
lines=['# AGNG — Qualified Passage and Generative Constitution','','*Private generated contribution for the expansive rhizomic corpus atlas · 20 November 2026*','','## The positive development','','The foundation of the map is a proposal: **a connection becomes productive when it changes what a situated reader or actor can responsibly distinguish, ask, make, receive, decline, or repair.** This is a present synthesis of the corpus’s novelty test, its account of future agency, and its demand for qualified passage. It is neither an empirical score nor an additional canonical axiom.','',
'The source architecture has already distinguished representation from life, charge from warrant, meaning from authority, permission from effect, and historical retention from current use. Those differences now support constructive work. A source can inform a model; a model can guide an inquiry; an inquiry can enable an act; an act can produce a trace; and a trace can reopen the interpretation. Each passage has its own conditions and each return may change a different object. The model remains usable precisely because these connections neither isolate every term nor make all terms equivalent. [F001, F004–F014]','',
'The rhizome is expansive through routes rather than omnipresence. It can connect phenomenology, ethics, archives, technical design, poetics and metaphysical inquiry while retaining the source-local operations of each. A connected concept is not thereby a physical mechanism, a verified relationship, or a runtime permit. More importantly, the restraint makes a positive future available: legitimate collaboration, intelligible revision, durable care, useful artifacts and delight that does not need to produce another artifact. [F002–F008, F025–F028, F047–F050]','',
'## Established architecture in the supplied witnesses','',
'| Region | Positive office | Important relation |',
'|---|---|---|',
'| NotGod | Keep representation useful without replacing the living referent | Supports acknowledged functional help; applies to its own map |',
'| AntiGod | Demote improperly acquired sovereignty | Intensity can orient while reasons and authority remain separate |',
'| Para-real | Make possibilities and significance available | Can solicit discernment without predeciding consequence |',
'| Mixed | Compare, interpret, rank, translate and judge within involvement | Its own operations and criteria can disagree and require revision |',
'| Real | Bodies, conditions, actions, inscriptions and consequences that answer back | Includes indeterminacy and can correct orientation and discernment |',
'| Monad / node / mode / mood / token | Distinguish situated bearer, role, stance, qualitative inflection and carried trace | Multiple offices do not multiply the person or exhaust that person |',
'| Topologicratics | Inquire into configurations, structural change and historically altered possibility | State, susceptibility, criterion and relation-structure changes differ |',
'| Archive | Preserve traces for future interpretation and use | Future use is another event, not the original event repeating |',
'| The Good | Name finite goods, affected standing, proportion, repair and nonpossessive enabling | Practical goodness does not settle cosmological grounding |',
'| RASe / CERG | Offer differentiated technical offices for occurrence, structure, meaning, argument and custody | A design analogy does not verify implementation or model a person |','',
'Anchors: F001, F008–F026, F047–F049. These names are source-local architectural distinctions, not a newly asserted universal taxonomy.','',
'## Twenty-two constructive cross-connections','']
for b in bridges:
 lines += ['### '+b['title'],'',b['new_contribution'],'','**Source route:** '+', '.join(b['source_anchor_ids'])+'. **Status:** generated supported interpretation.','', '**Usable operation:** '+b['usable_operation'],'','**Counterreading:** '+b['counterreading_or_limit'],'','**What this adds:** '+b['interpretive_leap'],'']
lines+=['## Candidate literary condensations','','These are new generated aphorisms, not source quotations or admitted claims.','','A source can lend a path without surrendering its place.','','The difference that lets two things meet is sometimes the thing the meeting makes.','','A map grows when it gives a question somewhere precise to begin.','','A correction has arrived when the next use has changed.','','The future of a gift begins where its maker’s instructions cease to be its destiny.','','What remains available need not remain continually in view.','','Maintenance can be the invention of another possible day.','','A trace returns enough to teach; it need not return everything that lived.','','To connect is to give a passage its conditions. To generate is to make the passage useful.','','A completed work can release its reader into an unfinished world.','','## Coverage and disposition','','This foundation contribution fully reads the supplied AGNG1 packet, AGNG2 thirty-entry packet, thirty-entry explanatory map, and structural review. It structurally inspects the companion crosswalk JSON. It uses specified bounded windows from the large system handoff and the large generated composite; it does not claim a complete rereading of either, or of AGNG.txt. The JSON contains exact coverage windows, file hashes, checked quotations, original AGNG2 edge statuses and all twenty-two bridge records.','','The source source-key namespaces must remain local: AGNG3Z:C1 is not automatically AGNG4:C1. Physical LF coordinates are preserved, including the known six U+2028 separators in AGNG.txt. Historical claims that previous authors read every word, performed an audit, or executed a device action are not repeated as acts of this run.','','This is an interpretive contribution for Owner review, not source mutation, canonical promotion, S13/S26 execution or an independent project audit. Original retrieved files remain unchanged.','','## Exact source anchors','']
for a in anchors:
 lines += ['### '+a['anchor_id']+' — '+a['meaning'],'',f"Source: `{a['filename']}`, physical LF {a['line_start']}–{a['line_end']}.",'', '> '+a['short_exact_quote'],'', 'Status: explicit in the supplied derivative witness; underlying primary material not independently reverified here.','']
(OUT/'foundation_map.md').write_text('\n'.join(lines)+'\n')
print(json.dumps({'anchors':len(anchors),'bridges':len(bridges),'json':str(OUT/'foundation_map.json'),'memo':str(OUT/'foundation_map.md'),'memo_words':len(' '.join(lines).split())},ensure_ascii=False))
