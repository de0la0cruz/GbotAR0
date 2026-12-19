# C3L / C4L targeted witness audit

Audit date: 2026-10-07. Read-only source inspection. This is a bounded local audit, not independent A0, G0 admission, or whole-corpus review.

## Identity and line convention

All locators below use **one-based LF-delimited lines**, as displayed by `nl -ba`. Blank lines count. UTF-8 U+2028 separators within a line do not increment these locators.

| Candidate | Path | Bytes | LF lines | Computed SHA-256 | Historical hash in draft |
|---|---|---:|---:|---|---|
| C3L | `/workspace/scratch/98f24126f055/agng3z_sources/AntiGod v5.txt` | 149761 | 5155 | `d663cba90b9ac8be1755612f166c8d4c56fd3ba014a68597226a17041415eeef` | `ca3038e9a18fbaae13c87ce529cab707eccff7318bc48a0b135fc1d017ab34ec` |
| C4L | `/workspace/scratch/98f24126f055/agng3z_sources/NotGod v6.txt` | 451081 | 3120 | `1a8e130ff3e9e3961da0abe1bb9bbb365de18ae536bb9bb87fbcdb6b3d546832` | `24a2fbbf8a71b3f1fe4420eb3830057999ac5aefa75e72a555e08308c3d5de42` |

Both historical comparisons fail byte identity. These are **directly inspected current candidate files**, not reverified exact historical C3/C4 witnesses. A semantic match or matching line number does not repair a hash mismatch. The cause of the difference is unestablished.

C4L has 3,560 `str.splitlines()` lines because that Python operation also splits Unicode line separators. Using those indices would silently corrupt comparisons with the LF locators here. C3L has 5,155 lines under both conventions.

Draft inspected: `/workspace/scratch/98f24126f055/upload/AGNG3z — 40 Generations — Owner Review(2).txt`. Its appendix reports historical C3/C4 at L446–454. Its historical paths are reported provenance, not paths verified on the current host.

## Authorship and chronology observations

- C3L L1–4 identifies `AntiGod v5.`, subtitle `Or, Rhizombic Pronotheologic Topologicratics.`, and `Posts from June 29, 2026 from my NotGod (@pornotheologist) account. About: Written by myself.` This is the file's own authorship/date claim. Preserve the exact subtitle spelling `Pronotheologic`; do not silently turn it into `Pornotheologic`.
- C3L L6–9 begins `33. Continued.` / `Threefold Rhizomic Architecture`. The targeted L270–458 belongs to that numbered item. C3L L582–585 begins item `34.` / `Architectonic Manual of the Threefold Rhizome`; the extended counterpressure passages below belong to this later item. Their ordering is documentary order, not proof of composition dates or provenance.
- C4L L1 identifies `NotGod v 6`, claims posts June 08–11, 2026 and `Written by myself, in the sense of no AI works.` C4L L3 states `No dates. No chronology will be noted. No context even though in some instances, there are explicit responses to a text that will not be provided (5/22/2026).` The beginnings of L7 and L10 separately mention June 7; their long bodies were not fully reviewed. The header date range therefore does not justify an exact earliest date for every embedded item.
- C4L L24–27 begins item `713.` followed by `Recursively thoroughly in depth read a recent summary for expansion & depth vectors:`. This establishes an embedded **summary** context without identifying its author or supplying explicit user/assistant role labels. The file's blanket authorship declaration is not a verified role-by-role transcript.
- C4L L676–678 begins item `721.`, `NotGod: Admissibility, Demotion, and the Remainder,  Or: The Book of Field-Custody; Or: A Book of Tribunal Signs (book)`, then `The structure should be:`. The Fifth and practical-method passages below occur within this item. The inspected region gives no explicit assistant role marker. Its style alone cannot settle authorship. Attribute quotations to the **candidate document**, noting the header's claim; leave embedded role provenance unresolved.

## Consequential matches and limits

| Draft / prior relationship | Current candidate locator and exact wording | Local finding | Permitted status |
|---|---|---|---|
| E014 / R03, consent threshold; draft L148–155, historical C3 L382–405 | C3L L384: `The para-real fails when it claims factual authority too early.` L388–393 includes `wish as entitlement;`, `symbol as command;`, `para-intention as consent;`. L401–405 asks `What is actually known?` / `What is only felt?` / `What needs time?` | Same current LF window supports the reported examples. E014's broader “ethical threshold” remains interpretation of them. | Candidate-explicit examples; supported interpretive relationship; historical C3 identity unverified. |
| E014 / R03, stronger neighboring elaboration | C3L L1652–1660: `Para-intention reveals the self’s orientation before the self has fully owned it.` / `But it does not reveal the other’s consent.` / `It does not disclose another person’s intention.` L1684: `Para-intention reveals my orientation. It does not reveal the other’s consent.` | Corroborates a self-orientation / other-knowledge boundary in item 34, beyond draft's original window. This is a new local pointer, not a substituted historical locator. | Candidate-explicit distinction. |
| E018 / R05, recursive registers; historical C3 L272–364 | C3L L274–300: `The layers are distinct, but they are not sealed.`; `The para-real feeds the mixed.`; `The mixed ranks the para-real.`; `The real tests the mixed.`; `This is the recursive rhizome.` | Supports directional relations plus return; does not establish that the registers are independent substances or a one-way hierarchy. | Candidate-explicit relational model; no empirical mechanism inferred. |
| E018 / R05, trace/scar/lesson | C3L L336–348: `A deed leaves trace.` / `A trace becomes scar.` / `A scar becomes lesson.` / `A lesson becomes rumination.` / `Rumination alters future susceptibility.` / `The past cannot be undone, but it can be metabolized.` | The draft's trace sequence and revisability reading are supported in the current candidate at the same line numbers. Gothic inheritance comparison remains comparative interpretation. | Candidate-explicit sequence; literary comparison provisional. |
| E018 / R05, counterpressure | C3L L2307: `Overcommitting this transition turns every deed into endless self-analysis.` L2317: `Let the deed teach, but do not let the scar become God.` | Item 34 explicitly constrains excessive retrospective analysis. The sequence is a proposed model, not a promise that all injuries yield lessons or redemption. | Candidate-explicit corrective; no therapeutic efficacy claim. |
| E033 / R08, correction becoming over-custody; draft L347–356 | C3L L433–444: `The real fails when deed outruns virtue or responsibility becomes distorted.` Examples include `over-custody;`, `rigid facticity;`, `self-surveillance;`, `responsibility without delight;`, `duty carried without proportion.` L448: `Return to discernment, repair, and lesson.` | The reported failure modes are present at the historical line numbers in C3L. The castle analogy and whole-system self-application are generated analysis. | Candidate-explicit failure list; generated aporia remains generated. |
| E007 / R04, Fifth; draft L81–88; historical C4 L945–954 | **C4L L923–932**, especially L923: `The Fifth is not an object. It is not a being inside the field. It is not a hidden controller. It is not evidence. It is not confirmation.` L927: `That means the Fifth is not a higher clue. It is the refusal of clue-idolatry.` L932: `The Fifth withdraws so the living remains.` | Substantial semantic match at a **local −22 LF-line shift**. Current C4L L945–954 instead contains a practice list, so blindly retaining the old range would cite the wrong passage. | Candidate-explicit nonobjectification/withdrawal; “protected void” is draft's classification of this preservation, not a term found in these source lines. |
| E033 / R08, correction of the return | C4L L929–930: `The Fifth says: “Do not worship the return.”` / `This is why the Fifth must remain apophatic. It protects the system from turning its own best insight into a new idol.` | Supports the draft's appeal to a corrective that must itself remain limited. No concealed agent should be supplied to explain the wording. | Candidate-explicit self-limitation; system-wide inference labeled. |
| E033 / stopping rule; historical C4 L956–965 | **C4L L934–943**: `What still needs expansion — The system is coherent, but these areas remain underdeveloped and should be expanded deliberately:`; L942 `Eighth: rest and stopping.`; L943 `When repetition no longer increases custody, it must stop.` | Matches reported underdevelopment/stopping at the same local −22 shift. `The system is coherent` is a source assertion, not this audit's verdict. | Candidate-explicit admission of underdevelopment and stopping rule. |
| E035, source-preserved suspension; draft L367–376 | C3L L368–378: `Discernment sometimes returns something to rumination.` / `Not every desire is ready.` / `Not every want should be decided.` / `Not yet → let it ruminate.` C3L L409: `The mixed fails when discernment never resolves or resolves too quickly.` | Both protected postponement and its counterpressure are explicit. The source does not protect permanent avoidance as a general rule. | Candidate-explicit suspension plus limit; draft's protected-void classification remains attributed. |
| E035, elaborated corrective | C3L L2361: `Overcommitting this transition returns too much to rumination and avoids choice.` L2371: `Return to rumination only when delay serves discernment, not avoidance.` | Strong local support for preserving “not yet” without making it indefinite immunity. | Candidate-explicit corrective. |

## Related current pointers useful to the parent map

These were read to locate C4's authorship context and historical alignment. They are supporting pointers, not an instruction to expand the commission:

- C4L L679–691 identifies nonreplacement, admissibility, demotion, remainder, body-first facticity, context, sublimation, digital trace, and stopping rules inside item 721.
- C4L L685 says `Erotic sublimation: charge becomes reverence through non-possession.` C4L L820–838 elaborates charge, orientation, custody and action; L834 says `Reverence: beauty is acknowledged without possession.` This is candidate source material relevant to the requested domain boundary, but **does not by itself establish a complete definition of pornotheology**.
- C4L L842–861 distinguishes exposure, local knowledge, intimacy, value, and the living subject. Short anchors: L857 `Do not let circulation replace relation.`; L858 `Do not let exposure replace knowledge.`; L859 `Do not let recognizability replace intimacy.`
- C4L L865–876 limits centrality to situated responsibility; L870 says `Custodial centrality says: “I am responsible for the field I actually affect.”` Historical C4 L887–898 maps here by local −22. Do not convert the file's psychiatric vocabulary into a clinical assessment of the author.
- C4L **L879–891**, practical sequence, corresponds locally to historical C4 L901–913: body, task, context, charge, avowal, disavowal of evidence claim, proportionate modulation, remainder, release, deed. This correspondence is localized, not a tested uniform offset for the whole file.
- C4L **L893–920**, failure modes/correctives, corresponds locally to historical C4 L915–942. This includes L901 `Artifact replacement: song/voice/persona replaces living artist.` and L902 `Digital replacement: trace-network replaces living self.`
- C4L L31: `Do not let charge become knowledge; do not let token become context; do not let gesture become possession; do not let para-real orientation become factual claim.` This occurs in the summary introduced at L25 and should retain that provenance caveat.

## Coverage and exclusions

Directly read, complete bounded windows relevant to findings:

- C3L: L1–25; L270–458; L580–630; L1634–1686; L2285–2318; L2325–2374.
- C4L: L1–3; L24–70; L650–654; L676–724; L820–970.
- Draft: L74–93; L142–157; L184–202; L341–378; L430–461.

Searches (`rg`) were used for Fifth, withdrawal, consent, para-intention, trace, scar, rumination, over-custody, self-surveillance, headers, and role markers. Search output containing very long lines was truncated. C4L L7/L10/L13/L16/L19/L22 and nearby long journal entries were seen only in clipped previews or truncated output; **their full bodies are not counted as reviewed**. No claim is made to complete C3L/C4L review or complete absence of role markers elsewhere.

## Recommended map correction

1. Preserve historical C3/C4 identifiers and hashes as reported, unverified prior witnesses.
2. Introduce C3L/C4L as separate current candidate witnesses with newly computed hashes and this LF convention.
3. R03/R04/R05/R08 can now carry candidate-file textual support with exact current locators. They cannot be labeled verified against exact historical originals.
4. Keep source-explicit statements, manuscript interpretation, and this audit's corroboration distinct. Do not upgrade E033's generated aporia, E007/E035's classificatory judgment, or any Gothic influence claim merely because the quoted concepts were found.
5. Exact-original reconciliation remains blocked by byte mismatch and unresolved version lineage; the next evidence task is to obtain the exact historical hashes or an authoritative, reviewable version/difference account.

