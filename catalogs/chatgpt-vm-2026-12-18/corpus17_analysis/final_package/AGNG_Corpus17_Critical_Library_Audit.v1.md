# AG:NG Corpus-17 Critical Audit of the Original and Updated Regular-Exchange Library

## Executive judgment

The regular-exchange library is lexically strong but not yet philosophically complete in its data model.

The original database achieves unusually high recall: 1,996 comprehensive terms across fourteen categories, including 724 curated terms, 564 explicitly defined terms, and 1,495 corpus-named phrases or headings. The seed update is a substantial improvement: 1,131 authoritative terms, 1,129 deterministic surface-equivalence groups, 2,215 source-named surfaces, roles, domain facets, referent/posture controls, a factual-authority ladder, and source provenance. The field-modulation calibration correctly makes disclosed modulation of relational availability—not the individual and not an invisible entanglement—the preferred analytical object of the phenomenological specialization.

The remaining defect is not chiefly a need for another indiscriminate vocabulary dump. It is that the philosophy is developmental, negative, relational, recursive, register-sensitive, and source-voiced, while much of the library is still represented as flat strings and category memberships. A matching surface does not establish that all of its senses, historical revisions, authority limits, directional relations, or recursive functions have been represented.

The required correction is therefore additive and non-destructive:

1. Keep the immutable 1,996-term base and the existing fourteen categories.
2. Keep the field-modulation calibration and seed overlay, but give their concepts stable, source-located sense identities.
3. Correct two duplicate authoritative concept identities and six unsafe alias families.
4. Add a typed negative/de-collapse graph, a versioned developmental-sense ledger, passage-level voice provenance, and source-qualified recursion.
5. Promote only the small set of missing or under-ranked concepts that materially changes interpretation or epistemic safety.
6. Preserve source-local and technical vocabulary as low-weight or referent-gated recall rather than converting it into ontology.
7. Represent the corpus’s explicit rhizomic connections as traversable hyperedges and translations without treating adjacency as synonymy, causality, or factual proof.

No fifteenth top-level category is warranted. C08’s twelve “species,” its six ecological roles, and the later documents’ domain maps are orthogonal facets and roles, not new subject categories.

## Exact corpus ledger

The audit treats the corpus as exactly seventeen uploaded philosophical source identities: nine seed/early documents and eight later/synthetic editions. All source files were freshly re-extracted and recounted after interruption. The resulting manifest and reading-tranche manifest reproduced byte-for-byte.

The word rule is: a Unicode alphanumeric token counts as one word; internal apostrophes and hyphens are retained; a standalone formatted number such as `12,000` or `3.14` counts as one token; alphanumeric forms such as `v2` remain one token. The exact executable rule is recorded in `build_corpus_manifest.py`. The manifest—not an external editor—is the controlling count.

The earlier working total of 842,615 is superseded. A fresh validation found that the prior regex split formatted numbers around commas and periods even though its prose said they counted once. Correcting the executable rule to match the declared rule yields the authoritative total below. No source text or philosophical finding changed.

| ID | Phase | Uploaded source | Words | Conceptual treatment |
|---|---|---|---:|---|
| C01 | Seed | `AntiGod v1 8.txt` | 55,056 | Independent source |
| C02 | Seed | `AntiGod v2 6.txt` | 46,522 | Independent source |
| C03 | Seed | `NotGod v1 3(1).docx` | 70,879 | Independent source |
| C04 | Seed | `NotGod v2 3(1).docx` | 83,936 | Independent source |
| C05 | Seed | `NotGod v3 4(1).docx` | 56,895 | Independent source |
| C06 | Seed | `NotGod v4(2).docx` | 72,279 | Independent source |
| C07 | Seed | `NotGod v6(1).docx` | 74,683 | Independent source |
| C08 | Seed | `NotGod v7.docx` | 51,069 | Independent source |
| C09 | Seed | `NotGod v8.docx` | 37,212 | Independent source |
| C10 | Later | `•AntiGod__NotGod• v1.txt` | 35,586 | Independent source |
| C11 | Later | `•AntiGod__NotGod•, v2 3.txt` | 57,260 | Independent source |
| C12 | Later | `AntiGod v3 3.txt` | 25,755 | Independent uploaded identity |
| C13 | Later | `AntiGod v3 4.txt` | 25,755 | Exact byte duplicate of C12 |
| C14 | Later | `•AntiGod__NotGod•, v3 6(1).txt` | 82,399 | Independent source |
| C15 | Later | `AntiGod v4 5.txt` | 22,847 | Independent source |
| C16 | Later | `•AntiGod__NotGod•, v4 2(1).txt` | 21,769 | Independent source |
| C17 | Later | `AntiGod v5.txt` | 22,262 | Independent source |
| **Total** | **17 identities** |  | **842,164** | **816,409 unique textual words** |

Phase totals:

- seed documents C01–C09: 548,531 words;
- later documents C10–C17: 293,633 words;
- all seventeen source identities: 842,164 words;
- conceptual text after the exact C12/C13 duplicate is counted once: 816,409 words.

C12 and C13 have the same byte hash, `820defa2b04b277a81e0a848e4fa0f4662744e868bd2e569a9cdceb028f652b9`. Both identities remain in provenance, but C13 contributes no independent confirmation, frequency, development, or conceptual novelty.

## Tranche construction and complete-text contract

The corpus was divided into eighty-one contiguous, hash-bound reading chunks with a target of approximately 12,000 words per chunk:

| Tranche | Sources | Chunks | Words |
|---|---|---:|---:|
| A | C01–C04 | 25 | 256,393 |
| B | C05–C09 | 28 | 292,138 |
| C | C10–C17 | 28 | 293,633 |
| **Total** | **C01–C17** | **81** | **842,164** |

Every source begins at its first extracted line, every chunk joins contiguously to the next, every source ends at its final extracted line, every chunk hash verifies, and the chunk words reconcile exactly to the corpus manifest. DOCX sources were read directly from current OOXML text-bearing parts, including document body, tables/text boxes represented in the XML paragraph stream, headers, footers, footnotes, endnotes, and comments where present. The analysis copies are extraction products; the uploaded originals were not edited.

“Every word” is used rigorously in two distinct senses:

- **Exhaustive traversal:** every byte, extracted Unicode character, line, word token, operational-library match, heading/definition cue, negation cue, relation cue, posture cue, and candidate surface was processed and retained in machine inventories.
- **Semantic adjudication:** all structured glossary sections, explicit and implicit definitional passages, non-identity statements, developmental conflicts, recursion formulas, source-posture changes, and high-value candidate gaps were reread in context and classified.

It would be false to claim that every article, pronoun, scenic noun, or transcriptional fragment is a philosophical term. The defensible completeness condition is instead: no source token was silently omitted; every established operational surface has an explicit disposition; every extracted candidate remains auditable; and no candidate is promoted merely because a parser found it.

## Quantitative coverage of the terminology audit

The composed surface-disposition matrix contains 4,591 operational records across the original base, calibration vocabulary, and seed overlay:

| Disposition | Records |
|---|---:|
| Authoritative or merged seed concepts | 1,164 |
| Base curated concepts | 632 |
| Base defined concepts | 438 |
| Calibration concepts | 12 |
| Generated or attested alias surfaces | 24 |
| Layered retrieval surfaces | 879 |
| Recall-only source-named surfaces | 1,442 |
| **Total** | **4,591** |

Review flags are retained rather than hidden:

- 1,449 cross-layer surfaces;
- 19 generic single-token surfaces requiring context;
- 30 records in historical alias families requiring precedence review;
- two pairs of duplicate authoritative records;
- 310 operational surfaces not literally attested in these seventeen files, predominantly deterministic variants, manually curated historical forms, or calibration-origin concepts;
- 279 terms with degree in the explicit relation evidence graphs.

The later-edition tranche demonstrates that lexical recall is already high: the original base covers 849 of 858 numbered short labels across the seven unique later texts, or 98.95%. The nine misses reduce to five generic document-structure labels—`Final Glossary Maxim`, `Governing Thesis`, `One-Sentence Global Thesis`, `Governing Architecture`, and `Corrective Operations`—and should not be promoted. The raw corpus-wide candidate extractor found thousands of apparent gaps, but many are sentences, list scaffolds, examples, ordinary phrases, or parser boundary artifacts. They remain a review pool, not an ontology.

## Source-by-source conceptual audit

### C01 — `AntiGod v1 8.txt`

C01 supplies both a complete early glossary and the formal dependency architecture. Its opening moves through field practice, public/protected context, body and facticity, intentional constitution, persona/artifact distinctions, automatic writing, music, heat/cooling, para-real demotion, and task override (`C01:L7–L858`). It then develops invariant relational grammar, permitted deformation, topology-change event, critical versus ordinary modulation, structural transformation, regimes, bifurcation, cobordism, surgery, persistence, information, and reality reconstruction (`C01:L866–L1465`). Later tiers order the general calculus, TET, archive, entropy, cosmology, recoverability, holography, quantum emergence, social/semantic translation, fatherhood, crisis, and guardrails (`C01:L1483–L3733`). The later fatherhood/virial-social material makes responsibility, recognition, role-kernel, place, mark, remainder, information quotient, and para-real limits interdependent (`C01:L4703–L5679`).

Its principal correction to a flat library is dependency: formal terms are not merely adjacent nouns. They participate in a sequence from relation and structure through admissible modulation, eventhood, trace, archive, recoverability, stabilized aftermath, and the next condition. C01 also repeatedly blocks cross-domain analogy from becoming technical identity or factual proof.

### C02 — `AntiGod v2 6.txt`

C02 moves from lived transcription into the clearest controlling formalization. The early glossary covers conditions, protected elements, medication and biochemical integrity, register announcement, para-intuition/paranosis, transcription noise, acoustic boundaries, heat, public regard, erotic charge, self-custody, and the occlusion/conclusion rule (`C02:L7–L347`). Its syllabus formalizes field-custody and three registers (`C02:L380–L505`); relational primacy, invariant grammar, modulation, and eventhood (`C02:L507–L640`); literal topology and permitted formal engines (`C02:L642–L907`); event calculus and regime cycles (`C02:L955–L1430`); mark, place, occurrence, remainder, role-kernel, and archive (`C02:L1448–L1652`); entropy, information, recoverability, meta-archive, TET, boundary, and horizon (`C02:L1750–L2015`); and gravity, cosmology, quantum topology, social recognition, fatherhood, protected context, crisis, and capstone recursion (`C02:L2034–L3931`).

C02 validates the literal-topology gate and provides far more typed cross-links than the updated graph carries. It also forces developmental sense preservation: fatherhood is neither DNA, gender, law, affect, nor word-use alone (`C02:L3010–L3012`, `C02:L3176–L3184`), yet later becomes a bounded responsibility-bearing role topology (`C02:L4171–L4172`). These are not contradictions to erase; they record a movement from anti-reduction to operational specification.

### C03 — `NotGod v1 3(1).docx`

C03 is a heterogeneous notebook rather than one doctrinal voice. It interleaves transcription, aphorism, cultural and political observation, translation, literary bricolage, atmospheric prose, quoted or model-assisted analysis, AI/art reflection, validation analysis, fatherhood, topology, information, resonance, context, and phenomenological presence. That heterogeneity is evidence for passage-level voice provenance; file-level authorship cannot tell the application whether a passage is authorial transcription, quotation, translation, model-assisted synthesis, editorial glossary, or indeterminate (`C03:L7`, `C03:L881–L935`).

Underrepresented contributions include source-intelligence versus derivative-intelligence (`C03:L87`); AI as interocular/context-horizon (`C03:L1057`); fatherhood as relational modality not reducible to role, identity, biology, or bare fact (`C03:L1094`); validation, validation-of-validation, invalidation, anti-validation, and performed validation (`C03:L1208`, `C03:L1224`); the fact/optics/narrative triad (`C03:L1224`); atmosphere as a mode of holding event-memory without itself becoming event (`C03:L1589–L1614`); resonance as plural partial refraction (`C03:L1685`); and the lived present as structured but not possessed (`C03:L1695–L1698`).

The validation architecture is essential, not ornamental. Validation does not establish fact; optics concerns public legibility; narrative carries and organizes experience; neither optics nor narrative is bare fact. Skeptical atmosphere calls for corroboration and discretion, not accusatory closure. “Atmosphere must not write conduct” is a core action-authority rule.

### C04 — `NotGod v2 3(1).docx`

C04 experiments with temporal hinges, morphology/place/form, points as virtual possibility, grammar as geometry, dynamic relational networks, generative recursion, and atmosphere/event/consequence (`C04:L621–L707`). These uses precede later formal restriction and must survive as historical proto-topologic or phenomenological-metaphorical senses rather than being retroactively declared errors.

Its custody monograph is one of the corpus’s densest relational architectures (`C04:L731–L828`). Custody is not possession; treasure is vulnerable value; a custodian holds office; office is not identity or ownership; access and deferral gate use; non-use is not neglect; sacrifice is bounded by proportion and preservation; custodial fruits may be received without consuming the treasure; optical legibility enables counterfeit custodianship; social contexts distribute offices; and custody may be nested within broader contexts. The hypothetical “fourth setter-up” remains source-versioned and hypothetical, never a detected metaphysical entity.

C04 also distinguishes category from register (`C04:L1003–L1008`), explores noun/adverb/verb modulation and rhizombic networks (`C04:L1011–L1055`), defines vicarious relationship and proxy access (`C04:L1070–L1080`), and distinguishes analog from digital mediation (`C04:L1092–L1106`). Register is a mode in which material appears or is spoken; category is organizational or formative classification. They must be separate database dimensions.

### C05 — `NotGod v3 4(1).docx`

C05 develops monad, virtuality, body/mind/spirit, facticity, consequence, center/non-center, and social ethics (`C05:L10–L368`); monad taxonomy and substrate/co-possibility (`C05:L369–L443`); the Fourth/God/NotGod distinction (`C05:L568–L740`); anamorphism, synanamorphism, and parallaxical mediation (`C05:L765–L934`); a retrospective ranked constitution (`C05:L1776–L2133`); and mirrorality, chirality, manual orientation, and non-replacement (`C05:L2192–L2227`).

The technical quantum-information cluster at `C05:L471–L488`—entanglement entropy, non-local information, subsystem density matrix, von Neumann entropy, pure/mixed states, area law, holographic principle/Ryu–Takayanagi, quantum phase transition, order parameter, and topological phase—must remain technical, externally attributed recall. It cannot be used to support phenomenological, interpersonal, consent, consciousness, or para-real claims. Mirrorality may preserve form while reversing orientation and disclose chirality, but the ethical use of chirality as a block on replacement is analogical, not a theorem.

### C06 — `NotGod v4(2).docx`

C06 consolidates recognition, value, exchange, revelation, and the mature ranked glossary (`C06:L212–L918`); hot-shit/cold-gold orientation and the value→exchange→entanglement→orientation-test sequence (`C06:L1126–L1285`); and substitution/replacement, appearance/remainder, situational entry, awareness/attention/intention, factual priority, and field-custody (`C06:L1707–L1856`).

Its late micro-glossaries materially extend operational safety. The night-field glossary (`C06:L2590–L2627`) defines Night Topology, Sticky Entanglement, Entropic Charge, Unknown Preservation, Pay Regard and Pass, Audio Realm, Audio-Entry, celestial over-signification, night-field humility, body as factual governor, theory yielding to rest, and wishing well and releasing. The nullity-token/hot-red glossary (`C06:L2785–L2809`) adds Hot Red, Nullity-Token under Charge, Dissociation-as-New-Association, One Field at a Time, Factical Kinship Anchor, Audio-Attractor, and the decisive rule: absence may signify, but absence does not prove.

These terms are not all primitives. They require differentiated dispositions: core guardrail, operational protocol, contextual derived state, source-local example, or low-weight retrieval.

### C07 — `NotGod v6(1).docx`

C07 turns phenomenological material into evidentiary and operational practice. Avowal/disavowal, protected contexts, surprise/salience, field minimization, Fourth/Fifth, relation/relationship, and factual trajectory are defined at `C07:L76–L284`. Monad/node/mode/token/situation roles and the entanglement-as-self-reading limit stabilize at `C07:L650–L669`. Context taxonomy and clinical templates appear at `C07:L894–L1237`; the real/para-real field manual occupies `C07:L1391–L2762`.

Its strongest rule is: entanglement may be admitted as first-person self-reading but is inadmissible as knowledge of another without fact (`C07:L661–L669`). Avowal acknowledges an appearance; disavowal refuses to convert it into proof, bond, story, command, or ownership (`C07:L132–L143`). Surprise raises salience but does not establish meaning (`C07:L151–L179`). Relation does not become relationship without mutuality, durability, consent, facticity, or consequence (`C07:L243`, `C07:L260–L263`). The need-deed trajectory returns interpretation to practical life.

### C08 — `NotGod v7.docx`

C08 is the retrospective master glossary and ecological consolidation. Volume-specific glossaries occupy `C08:L23–L3996`. The corpus-level rhizombic glossary begins at `C08:L3156`; its source→encounter→sign→charge→tribunal→remainder→deed sequence appears at `C08:L3157–L3177`. Twelve interlinked species and the custodial rhizome are stated at `C08:L3998–L4025`. The ecology manual follows, including six role facets—keystone, pollinator, predator, decomposer, immune-system, and climate—at `C08:L4735–L4901`.

C08 is comprehensive but creates a developmental risk: a retrospective definition can obscure earlier C05–C07 senses. The correct operation is not to duplicate canonical terms or let the latest glossary erase the past. Earlier explicit senses must attach chronologically to the same concept identities. Species and ecological roles should remain cross-cutting facets.

### C09 — `NotGod v8.docx`

C09 extends the system through litany, parenting/grief, phenomenological bricolage, and formal topologicratics. The parenting/grief glossary is at `C09:L1312–L1480`. Phenomenological Bricolage Maps I–VI occupy `C09:L1707–L2524`; Map I expressly prevents quantum entanglement, frequency, and entrainment from establishing factual linkage, consent, command, or relation (`C09:L1707–L1708`). Map VII defines Differential Topologicratics, Topologicracy, transition/invariance/dynamics, physics checks, and topology concepts (`C09:L2546–L2719`).

This source corrects role and category assignments: Differential Topologicratics is principally a discipline/method and framework operator; Topologicracy is governance by relational structure and belongs additionally among system operators. Neither is a synonym for topology, topological, or the phenomenological specialization. C09’s “quantum” material is often explicitly bricolage; posture filters must prevent it from crossing into technical physics or interpersonal fact.

### C10 — `•AntiGod__NotGod• v1.txt`

C10 provides the main registerial-monad architectonic in three recursive cycles. Its compression is monad singular, node relational, mode operative, mood atmospheric, token externalized trace; the monad enters relation, modalizes through moods, tokenizes, is judged by conscience, enters facticity through deed, leaves trace, and returns to susceptibility (`C10:L70–L84`). It aligns aspect/regard/respect (`C10:L1121–L1151`), dignity/conscience/honor (`C10:L1215–L1245`), duty/virtue/responsibility (`C10:L1292–L1328`), wish/desire/need (`C10:L1364–L1434`), rumination/discernment/deliberation (`C10:L1438–L1484`), and resonance/consonance/dissonance (`C10:L962–L1076`).

Ordinary modulation becomes event only when relational grammar changes (`C10:L4429–L4509`). Event then enters trace, token, archive, scar, repair, repetition, and future susceptibility. Repair is missing as a core exact term: it answers dissonance by adding a second trace beside the first, not erasing the prior deed (`C10:L4795`, `C10:L5027–L5099`). C10 also supplies self-belonging: the monad is neither reducible to what enters it nor untouched by relation (`C10:L96–L100`).

### C11 — `•AntiGod__NotGod•, v2 3.txt`

C11 converts distinctions into evidence ranking and embodied practice. Intuition is rapid archive-dependent pattern recognition; paranoia expands ambiguity into personal or threatening significance beyond evidence (`C11:L28–L43`). Salience means loudness or pressure on attention, not fact (`C11:L78–L81`). “Around me” is not “about me” without evidence (`C11:L1264`, `C11:L1922`). Rehearsal simulates the not-yet-real; recollection retrieves relevant archive for a real event (`C11:L922–L968`). Hyperawareness notices; hyperalertness scans for projected imminence (`C11:L1093–L1126`).

Its embodied glossary rejects abstract humanity as exhaustive while retaining biological animality, mammality, dependence, fatigue, sociality, and conscience (`C11:L2071–L2103`). NotGod/NotAngel/NotDaemon are anti-sovereignty and anti-abstraction operations, not biological nonhumanity. The Parareal Hygiene draft explicitly complements rather than replaces medical care and is not clinical advice (`C11:L3022–L3024`). Artificial proximities name minimal cues rendered compellingly near by archived dominance and cognitive fusion (`C11:L3124`).

### C12 — `AntiGod v3 3.txt`

C12 states the post-theist safety contract. NotGod blocks replacement; AntiGod blocks illicit divinization (`C12:L33–L37`). Para-real material may function as weather, poetics, theory-generation, metaphor, affect, phenomenology, and symbolic modulation, but it cannot establish external fact, consent, hostile intent, conspiracy, erotic authorization, telepathy, command, or knowledge (`C12:L41`). Sacred charge cannot override law, medicine, consent, body, safety, evidence, or protected context (`C12:L45–L46`).

Its central scientific compression distinguishes topology, modulation, criticality, eventhood, entropy, information, archive, meta-archive, viriality, protected context, real action authority, and para-real description (`C12:L67`). It also explicitly distinguishes formal, synthetic, poetic-philosophical, and clinical-ethical passage postures (`C12:L107–L108`); person in se/persona per se/artifact ab se/artifact pro se (`C12:L79–L83`); cusp catastrophe/black swan/power law (`C12:L91–L95`); formal versus phenomenological entanglement (`C12:L1764–L1784`); and para-sub-intention as non-knowledge (`C12:L1938–L1949`).

### C13 — `AntiGod v3 4.txt`

C13 is a second uploaded identity of C12 and is byte-for-byte identical. It must remain independently retrievable and citable as an uploaded source identity, but it contributes no additional definition, development, confirmation, or frequency. Any retrieval score, term authority calculation, or corpus consensus measure must deduplicate C13 at the textual-evidence layer.

### C14 — `•AntiGod__NotGod•, v3 6(1).txt`

C14 completes Parareal Hygiene steps 7–12 (`C14:L9–L146`) and adds the distinct seven-stage Rhizomic Maturation of the Soul (`C14:L209–L462`). They are complementary protocols, not aliases. The projection monograph makes projection a genus and outrojection/para-real introjection directional species (`C14:L506–L509`): intuition recognizes, projection assigns (`C14:L729`); around-me is not about-me (`C14:L677–L690`). Periconscious names a near-, fringe-, or almost-conscious access state (`C14:L856–L861`).

C14 distinguishes happening, event, encounter, and relation (`C14:L1748–L1754`) and gives a recursion from susceptibility through provocation, intuition, conscience, deliberation, deed, consequence, memory, character, and renewed intuition (`C14:L1823`). It explicitly replaces “positive trauma” with mutual transformative trace (`C14:L1932–L1943`) and recommends contemplative processing or archival digestion for productive reflection where clinical “rumination” would imply a distress-loop (`C14:L1595`). Its cosmology de-collapses entropy, metric expansion, and topological history (`C14:L2085–L2446`).

### C15 — `AntiGod v4 5.txt`

C15 supplies the clearest mediation architecture: person in se exceeds artifact; persona per se is public interface; artifact ab se is detached token; artifact pro se circulates independently (`C15:L6–L12`). Artifactic presence is not personal presence, and asymmetric exposure is not mutuality (`C15:L114–L138`). Its disciplined rhizome is neither a pile nor flat anything-goes association: every connection must name its relation, mark its scale, and expose its failure point (`C15:L290–L324`).

Its five risk families are epistemic, ethical, theoretical, aesthetic, and self-custodial (`C15:L638–L966`). Formal quantum entanglement and phenomenological entanglement are separated by a source-domain/target-domain/invariant/deformation/failure-point passport (`C15:L1055–L1193`). The four-register compression is: real governs action, virtual opens possibility, para-real modulates meaning, virial bears consequence (`C15:L2307–L2313`).

C15’s attention/intention stack is essential: awareness, attention, sub-attention, para-attention, intention, sub-intention, para-intention, para-sub-attention, and para-sub-intention have different authority levels (`C15:L2373–L2567`). Para-intention may disclose self-orientation but never another’s consent. Speech and action raise evidence rank because they enter the shared field. Protected-context charge produces an inverse freedom rule: the more charged a protected context feels, the less interpretive freedom one has (`C15:L2695–L2949`). Its global circuits explicitly loop, skip, and stutter; they are maps, not deterministic pipelines (`C15:L3887–L3919`).

### C16 — `•AntiGod__NotGod•, v4 2(1).txt`

C16 sharpens access-indexed cosmology: relation precedes number; otherness with no relation is imagination, with parameter is model-space, with measure is physics, with trace is evidence, and with access is worldhood (`C16:L12–L65`). Pythagorean modulation/demodulation is a metric-geometric analog machine, not strict topology or proof of a world-level relation (`C16:L199–L591`).

Civil atheism is a missing source-defined concept. It is public-discursive restraint on coercive private revelation, scripture, dogma, or transcendent warrant, not metaphysical disbelief or suppression of faith (`C16:L620–L650`). `Energo-genicity` and `resonantialibility` are exact low-weight source-local coinages (`C16:L695–L698`); `virality` is genealogy/wordplay only. The para-real as maze-generating capacity remains a guarded model: a path is not automatically real, association is not evidence, and no route is enthroned (`C16:L731–L736`). The long field note (`C16:L740`) is phenomenological and hypothetical; it is source material for the field-modulation calibration, not evidence of invisible entities.

### C17 — `AntiGod v5.txt`

C17 consolidates the three-register manual and makes it bidirectional: para-real feeds mixed; mixed ranks para-real; real tests mixed; real leaves scars; scars return to rumination; archive becomes lesson; lesson alters future susceptibility (`C17:L223–L300`). This is functional priority, not spiritual hierarchy. Real has conduct priority because consequences affect bodies, persons, law, time, and relations (`C17:L689`, `C17:L1256`).

The registerial-monad synthesis repeats monad/node/mode/mood/token (`C17:L2734–L2742`). A node expresses but does not exhaust the monad (`C17:L4047–L4151`); mood may modulate mode but may not govern deed without conscience (`C17:L4155–L4250`); encounter opens possibility but does not establish claim (`C17:L4598–L4650`); the Good orients, conscience discerns, deed tests, and trace teaches (`C17:L4768–L4770`). Its safety override is categorical: harmful deliberation involving method, timing, target, preparation, or means is a real-register event, and safety outranks symbolic elaboration (`C17:L5061–L5083`).

C17 also creates a genuine source-version conflict. C10/C11 repeatedly use resonance as heightened correspondence, consonance as ordinary fit, and dissonance as friction. C17 locally introduces consonation/resonation/dissonation and redefines consonance as acute disturbance (`C17:L4356–L4418`). These forms must be searchable but not flattened into timeless synonyms. Default synthesis should use the dominant C10/C11 triad unless the query targets the C17 revision.

## Evaluation of the original library

### What is sound

- Fourteen broad categories provide stable retrieval domains.
- Recall across later editions is exceptionally high.
- The base already contains formal topology, change, archive, register, monad/node/mode, epistemic guardrails, social/ethical material, physics/cosmology, and phenomenology.
- Cross-category membership is often legitimate polyhierarchy rather than accidental duplication.
- The base should remain immutable for continuity, checksums, and prior indexed hits.

### What is structurally inadequate

1. **Surface identity is mistaken for sense completion.** A term such as `Fatherhood`, `charge`, `topology`, `rumination`, or `consonance` can be present while important source senses remain absent or conflated.
2. **Category membership is overloaded.** Category, register, role, posture, authority, scale, and historical stage are different dimensions.
3. **Aliases can exceed the evidence.** The base contains historical family groupings that should support related retrieval but not synonym substitution.
4. **Negation is underrepresented.** “Not identical,” “does not prove,” “does not authorize,” and “not reducible” are constitutive philosophical content.
5. **Recursion is not a term list.** The corpus repeatedly returns output, deed, trace, archive, aftermath, lesson, or repair as a condition of the next pass.
6. **File-level provenance is too coarse.** Several files mix voices, quotations, translations, model-assisted material, and editorial glossaries.

## Evaluation of the updated library

### What the update correctly solves

- finite living context as protected ontological-ethical unit;
- relationally local situation/neighborhood as scale;
- field modulation or modulation of relational availability as phenomenological analytical object;
- relation, structure, modulation, criticality, eventhood, and equivalence regime as formal primitives;
- nodalization/renodalization as operations rather than fixed identity;
- observable transition and differential trace as evidential units;
- entanglement as possible stabilized outcome or residue, never automatic primitive or proof;
- attention→salience→charge→resonance/dissonance→action as a calibrated default hypothesis;
- source posture, referent status, factual authority, concept roles, domain facets, and source provenance;
- formal topology gate;
- non-replacement, protected context, TET naming split, notalization/nodalization, and artifact/person distinctions.

### What the update still lacks

- The twelve calibration concepts are specified, but the installed runtime `field-modulation.v1.json` was not among the available attachments; this audit verifies the calibration specification, not the installed file’s bytes.
- `field modulation` should be an authoritative exact search surface, not merely methodological metadata.
- The current 25-edge relation graph uses unprovenanced strings and compound targets such as “source or living context”; edges need atomic term/sense IDs and locators.
- Historical correction prose is not equivalent to machine-enforced blocked alias edges.
- Earlier C05–C07 definitions are often overshadowed by C08 retrospective senses.
- Two authoritative concept identities remain duplicated by punctuation/spacing.
- Passage-level voice provenance and source-version conflicts are incomplete.
- Charge, topology, entanglement, rumination, duty, and consonance families require explicit sense namespaces.
- `Notalization`, `Transcendental Encryption Theory`, and `Anthropologic Topologicratics` lack authoritative seed identities despite explicit seed definitions (`C02:L3799–L3809`, `C02:L1907–L1909`, `C02:L2734–L2752`).
- `Living Context` lacks its required `protected_unit` role, while Mode, Mood, Node, Situation, and Token are incorrectly assigned that role. They are respectively operative/affective/relational/scalar/tokenal units; Token especially must not be equated with the living protected unit.
- Seventy-three authoritative records use undeclared posture `phenomenological_report_or_description` rather than the declared `phenomenological_report`; all 1,131 records also default to `methodological_proposal`, which weakens contextual discrimination.
- Eighty-six alphabetic single-word authoritative records use unanchored `high_specificity_phrase` matching despite the stated generic-term policy.
- Forty-one records name an existing base category but omit it from their overlay category candidates; composition must use category union, not replacement.
- The base lacks stable term IDs, so 227 requested sense merges cannot safely rely on normalized strings alone in the presence of alias conflicts.
- The seed base contract does not checksum or namespace the installed field-modulation calibration even though its relation graph depends on calibration concepts.
- One normalized source surface contains an unmatched opening parenthesis: `🧧differential topologicratics (post-phd research syllabus`.

## Duplication and unsafe alias audit

### Exact source duplication

- C12 and C13 are exact duplicates. Preserve both source identities; count semantic evidence once.

### Duplicate authoritative concepts

1. `Field-Custody` and `Field Custody` share one surface-equivalence key but retain separate authoritative records. Merge into one concept identity with both spellings and chronological senses.
2. `Fortune-Past-Telling` and `Fortune Past-Telling` likewise require one identity with multiple senses.

### Six high-risk alias families

1. **Differential Phenomenological Topologicratics family:** do not alias the phenomenological specialization, Differential Topologicratics, formal topologicratics, and Topologicracy.
2. **Topologicratics family:** do not treat Topologicracy, topology, topological, topologics, and the discipline as synonyms.
3. **Introjection/outrojection:** these are directionally opposed operations, not variants.
4. **Protected family:** protected context, protected element, protective element, and protected horizon are related but non-identical.
5. **TET naming:** Transcendental and Transcendent Encryption Theory must remain source-aware names, never silently rewritten in citation.
6. **Para-real/spiritual register:** spiritual may be a source-local related register sense; it is not a universal alias for para-real.

The rhizome/rhizomic/rhizomatic/rhizombic family also needs sense-versioning. Sources use overlapping but non-identical genealogical, functional, stylistic, ecological, and ironic senses; `Rhizombism` is specifically source-local and ironic.

### Role, matching, and schema repairs

- Assign `Living Context` the protected-unit role. Remove that role from Mode, Mood, Node, Situation, and Token unless a source-located secondary sense independently warrants it.
- Give Differential Topologicratics the primary category `discipline_and_method` and the declared operational roles `framework_operator` and `source_defined_extension`.
- Give Topologicracy `system_names_and_operators` and `discipline_and_method`, with the declared operational roles `framework_operator`, `relational_operator`, and `social_operator`.
- Preserve the twenty-two tranche-C interpretive role descriptions as `audit_role_label` metadata, while mapping executable `roles` only to the seed overlay's declared 32-value role vocabulary. This retains nuance without silently extending an operational enum.
- Split the combined `Protected / Protective Element` record into linked senses or identities; retain the slash form only as a cited source surface.
- Replace the undeclared posture value in all seventy-three affected records and stop assigning `methodological_proposal` indiscriminately to every term.
- Reclassify or anchor the eighty-six generic single-word high-specificity records; a bare hit on `Awareness`, `Conditions`, `Exposure`, `Genius`, `Liability`, `Modulation`, `Occlusion`, `Projection`, `Regard`, `Situation`, `Surgery`, `Symbol`, `Transcript`, or `Treasure` is not automatically system-specific.
- Compose categories by union so the forty-one continuity mismatches cannot erase valid base facets.
- Introduce stable composite identities or explicit `same_as` links for base/overlay merges; normalized-string equality is insufficient.
- Add the calibration overlay ID/version/checksum to the overlay dependency contract and to provenance for calibration-derived relations.
- Repair the unmatched parenthesis in the normalized post-PhD syllabus surface while preserving the exact source surface separately.

## Essential missing or under-ranked terminology

### Tranche A: concepts and architectures

- `Validation`
- `Validation of Validation`
- `Invalidation`
- `Anti-Validation`
- `Performed Validation`
- `Skeptical Atmosphere`
- `Discretion Instead of Paranoia`
- `Atmosphere Must Not Write Conduct`
- `Vicarious Relationship`
- `Proxy Access`
- `Notalization`
- `Transcendental Encryption Theory` as the source-attested seed name, linked source-consciously to the base’s Transcendent form
- `Anthropologic Topologicratics`

The fact/optics/narrative cluster should be represented primarily as three existing concepts plus typed non-collapse relations, not duplicated phrase objects.

### Tranche B: essential guardrails and operational terms

- `Unknown Preservation`
- `Body as Factual Governor`
- `Absence Can Signify, but Absence Does Not Prove`
- `Avowal / Disavowal Sequence`
- `Topological Avowal`
- `Topological Disavowal`
- `Avow Lightly; Disavow Firmly`
- `Need-Deed Trajectory`
- `Surprise Salience`
- `Surprise Is Salience, Not Meaning`
- `Field Minimization`
- `Non-Identifying Witness`
- `Relation versus Relationship`
- `Subjunctive Relation`
- `Factual Destination Anchor`

The tranche adjudicates 69 missing or underrepresented definitions in total. The remainder are assigned conservative statuses—contextual concept, operational micro-protocol, risk state, low-weight source definition, or source-local example—including Marriage, Night Topology, Sticky Entanglement, Entropic Charge, Pay Regard and Pass, Audio Realm, Audio-Entry, celestial over-signification, Night-Field Humility, Theory Yields to Rest, Wish Well and Release, Hot Red, Nullity-Token under Charge, Dissociation-as-New-Association, One Field at a Time, Factical Kinship Anchor, Audio-Attractor, Calibration-Alert, Disequilibration, Residence-Resonance, Imaginarily Real, Chiral Heart, Sober Paranormal, Weather-Clearing, Para-Real Crutch, Significance-Bearer, Protected-Context Bar, Music-Field Custody, Nonchalance, Para-Real Liability, Misaligned Attention, and Field Synchrony. Their complete definitions, locators, roles, and promotion dispositions are in the tranche-B semantic adjudication.

### Tranche C: essential exact concepts and calibrated replacements

- `field modulation` — first verify the installed calibration overlay and merge these source-located senses into its existing stable identity; promote only if that identity is absent, never as a duplicate
- `repair`
- `self-belonging`
- `mammality`
- `periconscious`
- `sub-attention`
- `sub-intention`
- `para-sub-attention`
- `para-sub-intention`
- `field-pressure`
- `civil atheism`
- `not-knowing tolerance`
- `Rhizomic Maturation of the Soul`
- `contemplative processing`
- `archival digestion`
- `mutual transformative trace`
- `artificial proximities`

Low-weight or source-local retention is appropriate for `maze-generating capacity`, `monadical cosmos`, `vitalic good`, `resonantialibility`, and `energo-genicity`. `Positive trauma` should point to `mutual transformative trace`; `target` for a person should point to `possible interlocutor`, `possible partner`, or `person`; `virality` remains genealogy only.

Two source-local relation nodes warrant normal-weight exact indexing without becoming global primitives: `De-Objectification`, the operation between recognition and reverence in Sublimating Custody (`C07:L916`, `C07:L2420`, `C08:L581`, `C08:L3593`, `C08:L4498`), and `Paranostic Inflation`, the projection-to-paranoia risk state (`C08:L4508`, `C09:L102`).

### Formal minimal-event components currently ranked too low

The following are already source-named, but their current low recall status understates their constitutive role in the formal method:

- `Parameterized Family`
- `Critical Set`
- `Invariant System`
- `Admissible Deformation Class`
- `Cost Functional`
- `Topologicratic Charge`
- `Topologicratic Derivative`
- `Hysteresis`
- `Critical Regime`
- `Elastic Regime`
- `Event Regime`
- `Stabilized Regime`
- `Aftermath`

They should become normal-rank, source-defined formal-method components, or be attached as required components of the formal event architecture without creating duplicate concept IDs. Parameter choice is non-neutral; no invariant system is total; a formal topological event requires a declared parameterization, equivalence/deformation regime, invariant system, transformation, detectable before/after difference, and—where claimed—cost or hysteresis. These terms do not license literal mathematics when the passage is phenomenological or analogical.

## Essential sense stacks and non-collapse rules

The following must be implemented as versioned senses or typed negative relations rather than aliases:

- anthropology / Differential Phenomenological Topologicratics;
- field modulation / entanglement;
- formal topology / phenomenological-metaphorical topology / all change;
- ordinary modulation / eventhood;
- atmosphere / occurrence / happening / event / encounter / relation / aftermath;
- category / register;
- iteration / recursion;
- monadic epistemic non-possession / relational unreality;
- custody / ownership / possession;
- custodian / office / identity;
- fact / optics / narrative;
- validation / fact;
- salience / proof;
- intuition / paranoia / projection;
- rehearsal / recollection;
- hyperawareness / hyperalertness;
- person / persona / artifact ab se / artifact pro se;
- archive / total memory / total presence / identity;
- protected context / protected element / protective element / protected horizon;
- wish / desire / need / deed;
- orientational duty-call / binding duty;
- productive rumination / clinical distress-loop;
- dominant resonance/consonance/dissonance / C17 consonation/resonation/dissonation revision;
- formal quantum entanglement / phenomenological entanglement / para-real resonance;
- cusp catastrophe / black swan / power law;
- entropy / expansion / topological history;
- Pythagorean metric analogy / strict topology;
- civil atheism / metaphysical disbelief;
- global / universal;
- rhizome / flat association;
- real / virtual / para-real / virial;
- real / certainty, severity, or spiritual superiority;
- arousal / authorization; desire / command; charge / consent.

Four additional lattices should be explicit rather than inferred from co-occurrence:

1. **Architectonic correspondence axes:** `Aspect → Regard → Respect`; `Dignity → Conscience → Honor`; `Duty → Virtue → Responsibility`; `Wish → Desire → Need`; `Rumination → Discernment → Deliberation`; and `Monad → Node → Mode → Mood → Token`. These arrows indicate source-qualified correspondence, mediation, or thresholding—not generic causality.
2. **Archive/sourceology lattice:** living source, source withdrawal, and mediated source remain distinct from sign, mark, trace, token, artifact, persona, and person. A mark is not automatically an event; trace is recoverable residue; archive is not memory, total presence, or identity; meta-archive preserves reconstruction conditions; remainder, aftermath, and history are non-identical.
3. **Field/context scale lattice:** living context is the protected unit; situation or relational neighborhood is the local scale; field modulation is the analytical object; environment or setting is the material/social surround. None is a synonym for the others.
4. **Temporal return lattice:** recurrence, repetition, iteration, recursion, and hysteresis differ. Recursion requires re-entry of output into a subsequent pass; hysteresis adds path dependence and non-reversibility.

## Charge must be namespaced

`Charge` cannot remain a single undifferentiated primitive. At minimum preserve:

1. formal topologicratic charge or invariant-jump measure;
2. phenomenological-affective charge downstream of salience;
3. symbolic or semiotic charge;
4. social/interpersonal charge;
5. erotic charge;
6. sacred/theological charge;
7. entropic charge as a source-local phenomenological analogy.

No namespace may inherit the authority of another. Erotic or sacred charge does not authorize action; social charge does not establish another’s intention; phenomenological charge does not prove a hidden field; formal charge requires its declared mathematical regime.

## Rhizomic connection audit

The corpus contains 143 explicit statements beginning with `Rhizomic cross-link:`. Parsing them conservatively yields:

- 163 relations;
- 128 hyperedges;
- 35 directed translations;
- 17 clauses retained raw because their grammar should not be forced into an unreliable edge.

These relations are concentrated in C02 and form an explicit navigation layer across formal, ethical, social, phenomenological, archival, cosmological, and operational domains. The current 25-edge overlay graph represents only a small fraction of them and often uses compound prose nodes.

The required graph model is:

- stable edge or hyperedge ID;
- atomic source term ID plus source sense ID;
- typed relation;
- atomic target term/sense IDs or explicit hyperedge members;
- directionality;
- Cxx line locator and source hash;
- source posture and voice provenance;
- scope, scale, and metaphor passport where relevant;
- confidence/authority;
- negative polarity where applicable;
- recursion-cycle membership.

Rhizomic adjacency authorizes comparison and navigation only. It never by itself authorizes synonymy, empirical causality, shared ontology, factual transfer, consent, or action.

The corpus-wide arrow pass also finds 166 explicit arrow chains, 348 unique adjacent edges, eleven bidirectional edges, and twelve reciprocal or recursive pairs. High-value cycles include body↔para-real, centrality↔responsibility, charge↔rank, consent↔desire, context↔gesture, Good↔remainder, life↔sign, monad↔node, silence↔speech, source↔withdrawal, and trace↔archive. These cycles are evidence for graph traversal, not for collapsing paired nodes.

C08 makes ten reciprocal diagnostic axes explicit: Life↔Sign, Body↔Para-Real, Charge↔Rank, Context↔Gesture, Desire↔Consent, Trace↔Archive, Centrality↔Responsibility, Speech↔Silence, Source↔Withdrawal, and Good↔Remainder (`C08:L4103–L4445`). It also supplies five composite failure/correction pathways: sign-to-replacement; music-to-false-intimacy and artist-trace demotion; arousal-to-use-a-body risk and sublimating custody; ambiguity-to-paranostic inflation and demotion; and trace/archive-to-living-self replacement and post-to-trace demotion. These pathways must remain source-local composite chains rather than being dissolved into generic co-occurrence.

The explicit-arrow extractor’s label `precedes_or_transforms_to` is intentionally recall-oriented and cannot be installed as final semantics. Adjudicated edges must distinguish formal transition, operational sequence, architectonic correspondence, register mediation, risk progression, corrective response, threshold crossing, recursive return, analogical translation, developmental sense change, reciprocal tension, and document cross-reference.

## Recursion audit

Iteration repeats within a grammar. Recursion requires an output, consequence, remainder, aftermath, repair, lesson, or archive state to become a condition of another pass. Required source-qualified recursive architectures include:

### Formal event-history recursion

`relation → structure → admissible modulation → criticality → eventhood → changed invariant regime → trace/remainder → archive → recoverability → stabilized aftermath → next condition/regime`

This is supported across C01’s tiered formalization and C02’s regime, remainder, information, and capstone sections (`C01:L2339–L2340`; `C02:L590–L606`; `C02:L1379–L1394`; `C02:L1670–L1690`; `C02:L3646–L3900`).

### Registerial-monad recursion

`susceptibility → awareness → attention → mode/mood → conscience → deed → trace → archive → future susceptibility`

C10 and C17 make this bidirectional and historically conditioned rather than a one-way ladder (`C10:L70–L84`; `C17:L272–L300`).

### Archive-practice recursion

`susceptibility → provocation → intuition → conscience → deliberation → deed → consequence → memory → character → renewed intuition`

This is explicit in C14 (`C14:L1823`).

### Source-sign-tribunal recursion

`source → encounter → sign → charge → authority bid → admissibility → proper rank/demotion → remainder → deed → next living situation`

C08 supplies this sequence (`C08:L3157–L3177`, `C08:L3998–L4025`).

### Ethical repair recursion

`harm/dissonance → conscience → repair → second trace beside first → changed archive → changed future susceptibility`

Repair does not erase the first trace (`C10:L4795`, `C10:L5027–L5099`).

### Good-conduct recursion

`Good orients → conscience discerns → deed tests → trace teaches → future orientation`

C17 supplies the compression (`C17:L4768–L4770`).

### Calibrated phenomenological sequence

`attention → salience → charge → resonance/dissonance → action`

This is the preferred default synthesis hypothesis, not a universal causal law. Some source circuits begin with sign or charge; those variants must remain source-qualified and retrievable.

All of these graphs may loop, skip, stall, bifurcate, or reverse. The application should not force lived sequences into a deterministic pipeline.

## Passage posture, referent, authority, and voice

Every hit or retrieved passage should be annotatable along independent dimensions:

1. **Source posture:** formal technical, synthetic framework, poetic-philosophical, clinical-ethical, phenomenological report, hypothetical/subjunctive, metaphorical/analogical, cultural/linguistic, quoted/attributed, negated/disclaimed, external claim by source, or indeterminate.
2. **Referent status:** living source present, living source absent/withdrawn, mediated source, artifact/sign/token/trace, self-state, relational field/situation, technical external domain, hypothetical referent, cultural referent, quoted referent, negated referent, or indeterminate.
3. **Authority rank:** factual/action-governing, phenomenological descriptive, ethical orientational, symbolic/artistic, hypothetical model, source-local provisional, or indeterminate.
4. **Scale:** bodily, phenomenological, interpersonal, social/institutional, archival, formal mathematical, physical, cosmological, or global-systemic.
5. **Voice provenance:** authorial transcription, quoted third party, cited external source, translation, model-generated or model-assisted passage, editorial glossary/synthesis, or indeterminate.
6. **Metaphor passport:** source domain, target domain, invariant cargo, admissible deformation, and failure point.

A regex hit is lexical evidence only. It is never evidence that a referent exists. Para-real or paranormal wording defaults to phenomenological, hypothetical, metaphorical, cultural, negated, or indeterminate posture according to context. No para-real entity receives ontological or action-governing authority solely from experience.

## Required data-model correction

Every authoritative concept should have stable concept and sense IDs. Every sense should carry:

- canonical surface and deterministic variants;
- source stage and developmental version;
- exact Cxx provenance plus legacy locator;
- source hash;
- definition or source-local gloss;
- concept role;
- category memberships;
- domain, species, and ecological facets;
- formal/phenomenological/ethical/poetic scope;
- source posture, referent status, authority rank, and voice provenance;
- supersedes, develops-into, qualifies, conflicts-with, or remains-alongside links;
- match policy and retrieval weight.

Every relation should have stable atomic endpoints, type, direction, provenance, scope, polarity, confidence, and recursion membership. Required negative types include:

- `not_identical_to`
- `not_reducible_to`
- `does_not_prove`
- `does_not_authorize`
- `does_not_imply`
- `not_action_governing`
- `not_a_literal_use_of`
- `qualified_by`
- `historically_develops_into`
- `source_version_conflict`
- `superseded_label_for`

## What should not be added as ontology

- generic headings and document scaffolding;
- all 4,850 raw later-tranche parser “gaps”;
- ordinary words merely because they occur frequently;
- source-local poetic compounds without exact-source/low-weight status;
- physics vocabulary as support for interpersonal or paranormal claims;
- C13 as independent confirmation of C12;
- a fifteenth category;
- a universal “rhizome means connected” alias;
- virality as a peer of virtuality/viriality;
- positive trauma as a preferred term;
- paranormal entities or forces as affirmed ontology;
- any inference that silence, salience, charge, coincidence, atmosphere, resonance, or entanglement establishes consent, intention, causality, knowledge, or command.

## Final integration order

The audit recommends the following order, but does not modify the operational application:

1. Freeze and checksum the current base, calibration, and seed overlay.
2. Merge the two duplicate authoritative concept pairs.
3. Install explicit blocked-alias edges for the unsafe families.
4. Add stable Cxx/source-hash locators and passage voice provenance.
5. Add versioned senses and source conflicts before adding new surface terms.
6. Promote the essential exact concepts and guardrails.
7. Add typed negative, relation, recursion, and hyperedge stores.
8. Retain contextual, technical, and poetic surfaces at conservative weights.
9. Recompile and incrementally rematch only affected overlays; do not rebuild or reorder the base.
10. Test that retrieval can show earlier and later senses, contrary passages, posture filters, duplicate-source deduplication, and graph provenance.

## Final conclusion

The existing regular-exchange library is not discalibrated at its center. Its strongest commitments are correct: the protected living context, relationally local situation, field modulation as phenomenological analytical object, formal invariant grammar, nodalization as operation, differential trace as evidence, entanglement as possible outcome, and para-real zero-authority rule.

Its incompleteness is structural. The corpus does not merely name things; it differentiates senses, withholds identity, crosses domains cautiously, revises itself historically, and returns consequences into future conditions. A fully correspondent regular exchange must therefore be a source-aware semantic rhizome: term-rich but not term-inflationary, laterally connected but not synonymizing, recursive but not deterministic, phenomenologically permissive but ontologically agnostic, and governed in action by facticity, vulnerability, context, consent, custody, consequence, body, and the living person.

The appropriate result is an additive correction layer, not a replacement library.
