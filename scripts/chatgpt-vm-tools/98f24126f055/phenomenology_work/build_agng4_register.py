from pathlib import Path
import hashlib
import json
import re

ROOT = Path('/workspace/scratch/98f24126f055')
source = ROOT / 'upload/AGNG(2).txt'
raw = source.read_bytes()
lines = raw.decode('utf-8').split('\n')
headers = []
for index in range(4886, 5641):
    match = re.match(r'^(\d{2}) — (.+)$', lines[index])
    if match:
        headers.append((index + 1, int(match[1]), match[2]))

entries = []
for position, (start, number, title) in enumerate(headers):
    next_header = headers[position + 1][0] if position + 1 < len(headers) else 5580
    end = next_header - 1
    for line_number in range(start + 1, next_header):
        if lines[line_number - 1].startswith('Series provenance:'):
            end = line_number - 1
            break
    while not lines[end - 1].strip():
        end -= 1
    kind, status = lines[start].split(' · ', 1)
    printed = None
    locator = None
    targets = []
    for line_number in range(start, end + 1):
        if lines[line_number - 1].startswith('Connections:'):
            printed = lines[line_number - 1]
            locator = line_number
            for first, last in re.findall(r'(\d{2})(?:[–-](\d{2}))?', printed):
                targets.extend(range(int(first), int(last) + 1) if last else [int(first)])
    entries.append({
        'id': f'E{number:02d}', 'number': number, 'post': (number + 1) // 2,
        'title': title, 'kind': kind, 'status': status,
        's2_lf_start': start, 's2_lf_end': end, 'status_lf': start + 1,
        'connections_lf': locator, 'connections_printed': printed,
        'connection_targets': [f'E{target:02d}' for target in targets]
    })

assert [entry['number'] for entry in entries] == list(range(1, 55))
ids = {entry['id'] for entry in entries}
edges = [
    {'source': entry['id'], 'target': target, 'source_connections_lf': entry['connections_lf']}
    for entry in entries for target in entry['connection_targets']
]
assert all(edge['target'] in ids for edge in edges)
assert len(edges) == len({(edge['source'], edge['target']) for edge in edges}) == 199
assert [entry['id'] for entry in entries if entry['connections_printed'] is None] == ['E02', 'E08', 'E20', 'E30', 'E38', 'E48']
assert [entry['id'] for entry in entries if entry['kind'] == 'PROTECTED VOID'] == ['E04', 'E26']
assert [entry['id'] for entry in entries if entry['kind'] == 'GENERATED VOID'] == ['E24', 'E42']

annotations = [
    "The opening proposes goodness as enlarging possibilities of living, understanding, creation, and delight while remaining answerable to affected beings; the door image makes the recipient's freedom part of the good offered. Because domination can also enlarge someone's capacities, the proposal needs non-reduction, proportion, and correction, and it leaves refusal significant without making every refusal decisive. [S2 LF5011–5018]",
    "The Plato comparison separates conditions of intelligibility from ownership: believing oneself illuminated gives no automatic authority over another life. Its paired protected void preserves the source's ‘not necessarily’ about Good as the condition of being, so neither a cosmic proof nor a categorical ban on cosmology can be inserted retroactively. [S2 LF5029–5040]",
    "The third post separates experienced goodness, defensible normative goodness, and a cosmological Good, with different burdens of support and no identity with the three registers. Its objection then exposes the circularity of calling enabling good merely because it expresses Good, requiring substantive commitments to affected standing and corrigible reasons rather than a supposedly neutral deduction. [S2 LF5051–5063]",
    "Numenius and Plotinus supply different accounts of source and production, allowing the question of a source that exceeds its products without merging their metaphysics. The illumination aphorism converts that comparison into a limit on credentials: receiving or doing good does not confer possession of the Good, and One–Intellect–Soul cannot simply be relabelled para-real–mixed–real. [S2 LF5074–5082]",
    "Aristotle and Stoic comparison prevents a good life from being reduced either to a pleasant mood or to material comfort alone, while AGNG4 retains the value of bodily provision and rest. The second entry turns goodness into a possible quality of reciprocal circulation among imagination, discernment, deed, and learning; refusal and return are legitimate movements, so neither character nor actuality automatically certifies an outcome. [S2 LF5093–5104]",
    "The methodological entry distinguishes retrieval from warrant: a graph brings passages together but cannot decide whether their connection is dependency, contrast, analogy, or a generated bridge. The Mencius comparison applies a parallel distinction to ethical beginnings, where being moved by a need can initiate attention but requires cultivation and correction before it becomes adequate help. [S2 LF5115–5125]",
    "Intuition can disclose salience before an argument exists, while discernment takes responsibility for what is known, what belongs to another, and what a mistaken action would cost. The Murdoch comparison deepens the limit by distinguishing accurate perception from just or loving attention: more information can improve domination unless the person perceived can correct the account. [S2 LF5136–5146]",
    "Awareness opens a field without itself supplying judgment or moral acquittal, and the entry permits attention to relax when constant mapping would replace living. Vulnerability then gives care its stakes while conferring neither virtue nor unlimited jurisdiction, leaving support to be distributed through actual relations, capacities, needs, and alternatives. [S2 LF5157–5167]",
    "The Levinas comparison keeps another person's significance beyond one's inventory while distinguishing that excess from an obligation to perform every conceivable response. Acceptability adds a practical test by separating welcome, applause, pressured toleration, permission, and defensibility; refusal weighs heavily in voluntary relations, while urgent duties increase the burden of justification rather than cancelling it. [S2 LF5178–5188]",
    "Kantian respect is used to oppose turning a recipient into the material for the giver's virtuous self-image, while AGNG4 explicitly extends concern beyond articulate rational agency. The gift aphorism gives this extension a future: the receiver may develop otherwise than the giver imagined, although needs that cannot be voiced still require care without becoming a pretext for domination. [S2 LF5199–5206]",
    "Aquinas's convertibility of being and goodness is presented as a substantive alternative to the source's qualification, not a vocabulary that can be adopted by changing what ‘equivalent’ means. Augustine and Avicenna then make privation and order philosophically discussable while preserving the difference between explaining harm and answering the person harmed; metaphysical intelligibility does not settle bedside responsibility. [S2 LF5217–5229]",
    "The suffering aporia prevents a good-ground hypothesis from treating every wound as a necessary contribution to perfection, and practical care can proceed without a completed theodicy. The generated void asks whether orienting possibility toward good covertly predetermines it, distinguishing receptivity to another's correction from merely keeping one's own options open. [S2 LF5240–5250]",
    "Dionysian and Maimonidean comparisons show how affirmative language and limits on predication may coexist without independently establishing God–Good identity. The protected Fifth makes the restraint specific: withdrawal cannot be filled with a hidden controller or cosmic substance, and non-exhaustion never removes accountability for acts or consequential claims. [S2 LF5261–5272]",
    "The Śaṅkara comparison treats negation as more than sheer nonexistence while refusing to equate Advaita's standpoints with AGNG4's registers. Buddhist comparisons then challenge the need to turn cultivated compassion into a substantial Good-object: non-possession can sustain practical responsiveness, but shared resistance to objectification does not establish a shared referent or ontology. [S2 LF5283–5293]",
    "Daoist comparison asks whether explicitly administering the Good can become compulsive interference, without prescribing universal passivity in response. ‘No universal solvent’ applies the same restraint to interpretation: source, emptiness, One, Brahman, way, and Good require local arguments, and a later glossary cannot silently settle an earlier utterance's uncertainty. [S2 LF5304–5314]",
    "Cusa's learned ignorance supplies a way to identify the kind of limit encountered instead of using mystery to conceal incomplete work. The cosmological hypothesis then distinguishes physical substratum, phenomenal conditions, and ultimate ground, leaving the transition from experienced answerability to cosmogenesis open and refusing to infer singularity, personality, or God-identity from the initial experience. [S2 LF5325–5335]",
    "The Spinoza comparison asks what explanatory work ‘the universe is good’ adds beyond amplified gratitude while retaining ethical value in friendship, knowledge, and care. Nietzsche provides a further adversarial test of restraint and generosity for hidden resentment, life-denial, and acquisition; his disagreement must remain real rather than being converted into an endorsement of universal compassionate care. [S2 LF5346–5358]",
    "The first entry allows critique of inherited moral classifications and ultimate binaries while rejecting the inference that their critic is exempt from responsibility for wounds. The Hegel comparison moves this answerability into institutions, where durable support must be possible without making individuals compensate indefinitely for structural failure or distributing responsibility until nobody can answer. [S2 LF5369–5380]",
    "A good arrangement makes ordinary adequate care feasible through provision, fair burdens, accessible knowledge, and revisable procedures instead of continually requiring heroic exhaustion. Timing becomes internal to this judgment: premature realization may impose a possibility, but delayed restraint may abandon a need, so sustainable structure still requires situated decisions. [S2 LF5391–5399]",
    "The friction gradient distinguishes resistance that educates, resistance that obstructs, and resistance that protects consent or commitments, replacing maximum smoothness with questions about what is preserved and at whose cost. Incompatible goods then prevent that discernment from promising a costless resolution: a comparatively justified act may leave genuine loss without making all options equal or every painful consequence culpable. [S2 LF5410–5421]",
    "The failure tests expose the theory to foreseeable harm, coerced gratitude, private conviction overriding contrary evidence, blocked repair, and inability to recognize any positive good. The generated cost-visibility question extends testing beyond the beneficiary's ease while withholding unsupported allegations of exploitation, requiring proportionate inquiry between omniscient guilt and deliberate incuriosity. [S2 LF5432–5443]",
    "Three hypothetical scenes test rejected gifts, uncertain distress, and a caregiver's need for rest, giving refusal, epistemic restraint, and shared support concrete roles in the theory. Delight then resists reduction to prevention or productivity while remaining open to contextual criticism, so ethical responsiveness can improve a life without converting every pleasant moment into a supervised project. [S2 LF5454–5465]",
    "The epistemic ethic separates non-exhaustion from nondisclosure: no finite concept replaces its referent, but withholding evidence still requires justification. The six commitments consolidate positive goods, affected standing, non-possession, corrective registers, proportion/timing/repair, and accountable reserve, explicitly leaving the cosmological extension optional and unproved by this practical synthesis. [S2 LF5476–5492]",
    "The knowable Good consists of situated judgments with real content rather than extracted pieces of a hidden object; the apophatic Good limits the pretension that these judgments exhaust value. Each corrects the other asymmetrically, preventing both idolatrous certainty and an elegant refusal of responsibility, while the closing aphorism returns the account to living responses it cannot control. [S2 LF5503–5512]",
    "The common-good comparison makes constitutive dependence visible: nourishment, language, recognition, and practical possibilities already arise through shared conditions, yet community must leave room for members' dissent. The flame-and-lamp counterpressure then refuses to let brilliance or devotion excuse their own costs, retaining a tension between intense creative expenditure and an inhabitable, sustainable life. [S2 LF5523–5533]",
    "Good procedure must both block a specified unjustified transition and enable a justified next step, distinguishing missing evidence from an accomplished effect and protection from indefinite consumption of life. Nonhuman vulnerability then defeats the inference that life-generating conditions are benevolent to every being, separating an actionable ethical demand from an unproved cosmic hypothesis. [S2 LF5544–5555]",
    "The final argument makes its ascent inspectable by adding disputed premises from preference-correcting need to reality-based value and then to an internal relation between value and existence. Its conclusion earns the name Good only if it explains more than generativity without excusing suffering, and the release aphorism leaves another voice free to challenge the account rather than demanding universal assent. [S2 LF5566–5576]"
]
assert len(annotations) == 27

posts = []
for number in range(1, 28):
    start_marker = f'POST {number:02d}/27 — COPY START'
    end_marker = f'POST {number:02d}/27 — COPY END'
    starts = [index + 1 for index in range(4886, 5641) if lines[index] == start_marker]
    ends = [index + 1 for index in range(4886, 5641) if lines[index] == end_marker]
    assert len(starts) == len(ends) == 1
    start, end = starts[0], ends[0]
    members = entries[(number - 1) * 2:number * 2]
    assert all(start < member['s2_lf_start'] <= member['s2_lf_end'] < end for member in members)
    posts.append({
        'post': number, 'title': lines[start + 1],
        'entry_ids': [member['id'] for member in members],
        'copy_start_marker_lf': start, 'copy_end_marker_lf': end,
        'content_s2_lf_start': start + 1, 'content_s2_lf_end': end - 1,
        'analysis_status': 'New generated interpretive annotation',
        'analysis': annotations[number - 1]
    })

data = {
    'title': 'AGNG4 full embedded-source register and paired reading',
    'source': {'label': 'S2', 'filename': 'AGNG(2).txt', 'sha256': hashlib.sha256(raw).hexdigest(),
               'bytes': len(raw), 'lf_line_count': len(lines),
               'locator_convention': '1-based physical U+000A-delimited lines of S2; not A:L standalone source coordinates',
               'embedded_source_content_start_lf': 4887, 'embedded_source_content_end_lf': 5641},
    'method': 'Exact entry titles, kinds, statuses, post titles, and printed Connections parsed only from the embedded source. Entry ranges include heading, status, body, and Connections when present; exclude trailing blanks and repeated provenance wrappers. Paired analyses are new interpretation.',
    'verification': {'entry_count': 54, 'post_count': 27, 'printed_connections_line_count': 48,
                     'expanded_directed_edges': 199, 'unique_directed_edges': 199,
                     'invalid_targets': [], 'duplicate_edges': [],
                     'no_printed_connections': ['E02', 'E08', 'E20', 'E30', 'E38', 'E48'],
                     'protected_voids': ['E04', 'E26'], 'generated_voids': ['E24', 'E42'],
                     'meaning_of_edge': 'Source-declared navigational reference, not entailment, causation, influence, or independent support. Prose references are not added to this edge count.'},
    'entries': entries, 'posts': posts, 'edges': edges
}
output = ROOT / 'phenomenology_work'
(output / 'agng4_full_register.json').write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')

md = [
    '# AGNG4: all 54 entries and 27 paired movements', '',
    'This appendix indexes the AGNG4 edition embedded in **S2, `AGNG(2).txt`, physical LF4887–5641**. Every locator below refers to that composite’s current literal newline-delimited lines. These are **not** the standalone edition’s `A:L` coordinates. Entry titles, kinds, statuses, and printed Connections are transcribed from the embedded source; the paired readings are new generated interpretation.', '',
    'Entry ranges include heading, status, body, and any Connections line. They exclude trailing blank lines and the repeated series-provenance wrapper. The flattened embedded text preserves the standalone edition’s 754 nonblank lines but not its original blank-line layout or hash, so source locators cannot be transferred by adding a constant offset.', '',
    '**Checked:** 54 ordered entries in 27 two-entry posts; 48 printed Connections lines expand to **199 directed edges, all unique and all targeting existing entries**. E02, E08, E20, E30, E38, and E48 omit a printed Connections line. Prose links are excluded from the 199 count, and absence of a printed link does not mean semantic isolation. These edges are navigational references, not proven arguments, causal links, intellectual descent, or independent corroboration.', '',
    '## Complete entry and adjacency register', '',
    '“None printed” records an absent Connections line. Range notation in that column is exactly the source’s notation; the JSON expands every target and supplies every directed edge.', '',
    '| Entry / post | Exact title | Exact kind · status | Current S2 physical LF | Printed Connections |',
    '|---|---|---|---|---|'
]
for entry in entries:
    connections = entry['connections_printed'].removeprefix('Connections: ') if entry['connections_printed'] else 'None printed'
    md.append(f"| {entry['id']} · {entry['post']:02d}/27 | {entry['title']} | {entry['kind']} · {entry['status']} | {entry['s2_lf_start']}–{entry['s2_lf_end']} | {connections} |")
md.extend(['', 'Only **E04 and E26** carry the exact kind `PROTECTED VOID`; only **E24 and E42** carry `GENERATED VOID`. Thematically related apophatic passages retain their own printed kinds and statuses.', '', '## The 27 paired movements', '', 'These annotations describe each pair’s particular contribution and tension. Historical comparisons are attributed to what the edition argues; their inclusion here does not independently verify the cited traditions or establish influence on the original utterances.', ''])
for post in posts:
    md.extend([f"### {post['post']:02d}/27 — {post['title']}", '',
               f"**{' + '.join(post['entry_ids'])} · S2 LF{post['content_s2_lf_start']}–{post['content_s2_lf_end']}**", '',
               post['analysis'], ''])
(output / 'agng4_full_register.md').write_text('\n'.join(md))
print(json.dumps({'entries': len(entries), 'posts': len(posts), 'directed_edges': len(edges),
                  'markdown': str(output / 'agng4_full_register.md'),
                  'json': str(output / 'agng4_full_register.json')}, ensure_ascii=False))
