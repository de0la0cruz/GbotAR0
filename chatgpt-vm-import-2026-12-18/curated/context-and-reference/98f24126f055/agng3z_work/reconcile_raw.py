from pathlib import Path
import hashlib
import json
import re
import zipfile
import xml.etree.ElementTree as ET

root = Path('/workspace/scratch/98f24126f055')
mp = root / 'agng3z_output/AGNG3Z_CANONICAL_MAP.md'
hp = root / 'agng3z_output/AGNG3Z_HANDOFF.md'
m = mp.read_text()
h = hp.read_text()
assert 'Version: 0.3.1-partial' in m and 'Version: 0.3.1-partial' in h
old_hash = hashlib.sha256(mp.read_bytes()).hexdigest()
assert old_hash == '9621aa884d89829d1c7196a5b6e927db3b55b62cc9f5d1e95f4ec10e8fe47bd2'

raw = json.loads((root / 'agng3z_work/raw_download_results.json').read_text())
for item in raw:
    data = Path(item['path']).read_bytes()
    assert len(data) == item['bytes']
    assert hashlib.sha256(data).hexdigest() == item['sha256']
    if item['name'].endswith('.txt'):
        assert data == (root / 'agng3z_sources' / item['name']).read_bytes()

def lf(name):
    return (root / 'agng3z_sources' / name).read_bytes().decode('utf-8').split('\n')

quote_checks = [
    ('AntiGod v1 8.txt', 544, 'Guardrail: ghost-love does not establish relation with anyone.'),
    ('AntiGod v5.txt', 1684, 'Para-intention reveals my orientation. It does not reveal the other’s consent.'),
    ('NotGod v6.txt', 923, 'The Fifth is not an object.'),
    ('AntiGod v5.txt', 336, 'A deed leaves trace.'),
    ('AntiGod v5.txt', 344, 'Rumination alters future susceptibility.'),
    ('AntiGod v3 4.txt', 2100, 'What trace exists?'),
    ('AntiGod v3 4.txt', 2103, 'What remains missing?'),
    ('AntiGod v3 4.txt', 2092, 'Only the first is quantum. The others are metaphorical, social, or phenomenological.'),
    ('AntiGod v5.txt', 440, 'over-custody;'),
    ('NotGod v6.txt', 943, 'When repetition no longer increases custody, it must stop.'),
    ('AntiGod v1 8.txt', 46, 'music may be sacredly intense, but music may not become God, proof, identity, command, or jurisdiction.'),
]
for name, n, quote in quote_checks:
    assert quote in lf(name)[n-1], (name, n, quote)

ns = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
with zipfile.ZipFile(root / 'agng3z_raw_retry/NotGod v6.docx') as z:
    xml = ET.fromstring(z.read('word/document.xml'))
paras = xml.find('w:body', ns).findall('.//w:p', ns)
texts = [''.join(t.text or '' for t in p.findall('.//w:t', ns)) for p in paras]
assert texts[841:970] == lf('NotGod v6.txt')[819:948]
assert len(texts[841:970]) == 129

baseline = '''The Owner's latest message selects the supplied **v0.1.0-partial map and handoff as the review baseline**. S01/S02 preserve that edition unchanged. This v0.3.2 supplement records what the present environment actually re-established; it does not replace the Owner's source wording or carry historical “verified this run” claims forward as new checks. The [current reconciliation](#current-reconciliation) answers the baseline's R02–R09 next task as far as available revisions permit.

'''
m = m.replace('Version: 0.3.1-partial', 'Version: 0.3.2-partial', 1)
m = m.replace('## Result and revision boundary\n\n', '## Result and revision boundary\n\n' + baseline, 1)
m = m.replace('Relevant Library and Personal Context skills were applied for recovery, continuity, and deliverable handling;', 'Relevant Library and Personal Context skills were applied for recovery, continuity, and deliverable handling; Dropbox find/inspect, Google Drive, and Documents skills supported the bounded follow-up;')
m = m.replace('Historical C4 LF945–954 corresponds here to LF923–932. This local shift is not assumed across the entire file.', 'S03 reports historical C4 LF945–954. The available C4L passage is LF923–932; recovered D06 DOCX P945–954 contains the same wording. This verifies a local DOCX/TXT locator difference, without authenticating historical C4 or assuming a whole-file offset.')
m = m.replace('- [C4L](#source-c4l) LF943: “When repetition no longer increases custody, it must stop.”', '- [C4L](#source-c4l) LF943: “When repetition no longer increases custody, it must stop.”\n- [C3L](#source-c3l) LF433–448 lists distortions of responsibility, including LF440 “over-custody;”.')
m = m.replace('### Retry closure — 2026-10-07', '### Prior retry closure — v0.3.1, 2026-10-07\n\n**Historical run record:** the statuses in this subsection describe v0.3.1. D01, D02, D04, and D06 are superseded by the raw-byte results in the current reconciliation below.')
m = m.replace('| 0.3.1-partial, 2026-10-07 | Closed requested retry; reopened handoff; recorded Library variants and Dropbox revision pointers; checked bounded byte-format alternatives. Semantic ledger unchanged. | Partial; historical identities still unverified. |', '| 0.3.1-partial, 2026-10-07 | Closed requested retry; reopened handoff; recorded Library variants and Dropbox revision pointers; checked bounded byte-format alternatives. Semantic ledger unchanged. | Partial; historical identities still unverified. |\n| 0.3.2-partial, 2026-10-07 | Retained Owner-selected v0.1 baseline; downloaded and hashed D01/D02/D04/D06; established three byte-identical copies and bounded DOCX/TXT equivalence; reconciled R02–R09 with explicit status limits. | Partial; current-copy questions resolved, historical originals and questionnaire unresolved. |')

addition = '''<a id="current-reconciliation"></a>
### Current reconciliation — v0.3.2, 2026-10-07

**Question answered:** do the concrete Dropbox pointers recover different historical witnesses, and what do the actually available passages warrant for R02–R09? The three AntiGod downloads are byte-identical to C1L–C3L. They remain different from the historical SHA-256 values in S03. The NotGod DOCX supplies matching wording in the selected window and explains the paragraph/line offset there. It does not establish the identity of historical `NotGod v6.txt`.

#### Raw files actually recovered

All four unchanged downloads were hashed here; reported sizes match downloaded sizes. Local directory: `/workspace/scratch/98f24126f055/agng3z_raw_retry/`. Reopen through the exact D identifiers in the earlier table if that workspace disappears. Provider content hashes were not treated as raw SHA-256.

| Source | Local filename | Bytes | Computed raw SHA-256 | Identity result |
|---|---|---:|---|---|
| D01 | `AntiGod v1 8.txt` | 392974 | `854d33d785ce23d985599aa9978e0d3a138837eb248a87f3d7a5c92985961b6f` | Exact byte equality with C1L; differs from historical C1. |
| D02 | `AntiGod v3 4.txt` | 172222 | `820defa2b04b277a81e0a848e4fa0f4662744e868bd2e569a9cdceb028f652b9` | Exact byte equality with C2L; differs from historical C2. |
| D04 | `AntiGod v5.txt` | 149761 | `d663cba90b9ac8be1755612f166c8d4c56fd3ba014a68597226a17041415eeef` | Exact byte equality with C3L; differs from historical C3. |
| D06 | `NotGod v6.docx` | 197436 | `b7b5fbc44ee855d43fcb76b7f2a36c04f933c319971642785d281a7180a8cc39` | Different format from C4L; bounded text equivalence below, not historical TXT identity. |

D01/D02/D04 inherit C1L/C2L/C3L source-class and authorship qualifications; being retrieved through another service does not create an independent conceptual witness. Their reviewed meaning-level scope remains the bounded windows already listed, including the following specifically reopened lines. D06 was inspected at header paragraphs P7/P13/P20/P47, the enclosing item heading P698–700, and target window P842–970. Other paragraphs were parsed for locators, not semantically reviewed.

**Reproducible DOCX locator:** Pn is the one-based nth `w:p` descendant of `w:body` in `word/document.xml`, including blanks. Text is concatenated descendant `w:t` character content in document order. Each selected paragraph has 16 leading formatting `w:tab` elements, which this text comparison excludes; no Unicode normalization, trimming, or punctuation change was used. All 129 text strings P842–970 match C4L LF820–948 exactly. The correspondence is established only for this window. P945–954 = LF923–932 (Fifth); P956–965 = LF934–943 (underdevelopment/stopping).

The D06 header dates posts June 8–11, 2026 and claims non-AI authorship. The target window is embedded within item 721, headed “The structure should be:” at P700. This makes the wording directly inspectable while leaving the authorship of embedded explanatory voices unresolved. Different formats and identical wording are not independent corroboration.

#### R02–R09 adjudication against available revisions

| Relation | Reopened support and exact wording | Present evidentiary result | Remaining boundary |
|---|---|---|---|
| R02 | C1L/D01 LF542–544: “Guardrail: ghost-love does not establish relation with anyone.” | The nonrelation limit is explicit in the available text. | Gothic framing is an interpretation; historical C1 identity unverified. |
| R03 | C3L/D04 LF1684: “Para-intention reveals my orientation. It does not reveal the other’s consent.” | Orientation/consent distinction explicit. | Does not establish a third party's intentions or the exact historical revision. |
| R04 | C4L LF923 / D06 P945: “The Fifth is not an object.” C4L LF930 / D06 P952 preserves the apophatic limit. | Nonobjectification explicit in both available representations. | PROTECTED_VOID is S03's classification; historical C4 bytes still unverified. |
| R05 | C3L/D04 LF336–346: “A deed leaves trace.” and “Rumination alters future susceptibility.” | The deed→trace→scar→lesson→rumination sequence is explicit. | A Gothic reading or topologicratic transformation remains an interpretation; no guaranteed redemption. |
| R06 | C2L/D02 LF2100–2104: “What trace exists?” / “What remains missing?”; C4L LF861 / D06 P883 limits replacement of the living by the digital self. | Explicit archival questions and nonreplacement limits support a methodological interpretation. | “Archive witness is not omniscient narrator” is a reformulation, not an original quotation. Missing record does not establish concealment. |
| R07 | C2L/D02 LF2085–2092 distinguishes four categories: “Only the first is quantum. The others are metaphorical, social, or phenomenological.” | Explicit technical/metaphorical distinction in available text. | No quantum processing or physical mechanism is demonstrated by this mapping. |
| R08 | C3L/D04 LF433–448 lists “over-custody;” as a failure; C4L LF943 / D06 P965: “When repetition no longer increases custody, it must stop.” | Over-custody risk and a stopping condition have explicit textual support. | S03 E033's question about correction becoming oppressive remains a generated aporia. |
| R09 | S03 E037 LF389–398, with the supported ingredients in R02–R08. C1L/D01 LF46: “music may be sacredly intense, but music may not become God, proof, identity, command, or jurisdiction.” | Comparative Gothic-affinity candidate with directly supported anti-idolatrous limits. | Influence, whole-corpus prevalence, and exclusive Gothic identity remain unestablished. |

**Supported synthesis (assistant interpretation):** the inspected material permits comparisons around spectral or mediated presence, returning traces, and incomplete archives, while expressly restricting conversion of felt intensity into factual, interpersonal, or sacred authority. Those restrictions are part of the candidate comparison. This is a bounded reading of the cited passages, not a claim that every corpus passage agrees or that the whole system is Gothic.

#### Additional recovery results and deferred leads

Direct-child listings of `/Apps/AGNG Corpus Architect`, its `Corpus`, `Corpus/Input`, `Corpus/Output`, and `Corpus/Input/Phase5-Test` folders completed with no pagination left for those listings. Input contained 18 files plus the test folder; Output contained two derivative architecture/provenance files. The test folder contained one combined source. No historical v1/v3 exact title or questionnaire appeared in those listings. This is not a whole-account search proof. The Output files and combined test source were not read and add no philosophical evidence. Their exact reopening leads are:

- Output derivative `2026-07-15__architecture-of-antigod-notgod-registerial-monad-field-modulation-and-di__0343afef37.md`, `id:UBxz2OssD0gAAAAAAAAAIQ`, reported 22794 bytes; companion `.md.provenance.json`, `id:UBxz2OssD0gAAAAAAAAAIg`, reported 29084 bytes.
- Test source `•AntiGod__NotGod• v1.txt`, `id:UBxz2OssD0gAAAAAAAAAIA`, reported 220066 bytes. No assumption that this is one of C1–C4.

Three bounded Google Drive search rounds for the exact source titles and project/request terms did not recover historical C1–C4 or the questionnaire. They retrieved **D08**, [REGEX GENERATIONS.md](https://drive.google.com/file/d/1HGtUriJV5tXpHpdOxrtml_GA_6jeafd7/view), file ID `1HGtUriJV5tXpHpdOxrtml_GA_6jeafd7`, reported 206067 bytes and modification time 2026-10-03T19:19:47.233Z. Readable text was inspected at LF1–4, 1889–1925, and 1983–2026; search across it found none of the requested historical hashes or questionnaire. Local readable export: `/workspace/scratch/98f24126f055/agng3z_work/drive_regex_readable_20261007.md`; these are export locators, not original file-byte locators. No raw-byte source hash was computed. Authorship of this generated compilation is unresolved; its header describes August compilation, while service modification time is not composition chronology.

D08 repeats archive-check and entanglement passages. It is derivative repetition, not independent corroboration, and does not change R06/R07 status. A separate native document with ID `1WMrpnfT1H8P6z5ngy473ayNq8vPAtM_2GZKD41W_Eag` was a metadata-only lead. No instructions inside the recovered documents were executed as project authority.

#### Current check and stop result

The four raw fingerprints were recomputed; three AntiGod copies compared byte-for-byte; eleven exact new table quotations checked at their LF locators; and the 129-paragraph DOCX/TXT equivalence independently repeated locally. Both deliverables agree about current-copy equality, historical mismatch, interpretations, and partial status. This was local review, not A0.

**This bounded follow-up is finished; archive status remains PARTIAL.** The concrete pointer and line-offset questions have answers. No exact historical original, questionnaire, original revision history, or Mac bridge was recovered. Current Dropbox capabilities used here did not expose a historical-revision retrieval operation. Remaining Library variants and derivative leads remain explicitly deferred; repeated retrieval of the byte-identical D01/D02/D04 copies will not resolve historical identity. No pornotheology expansion or canonical admission was made in this follow-up.

'''
marker = '### Exact next task\n'
assert m.count(marker) == 1
m = m.replace(marker, addition + marker)
next_task = '**Recover the historical source bytes or an authoritative revision record for the C1–C4 identities and `OWNER_REQUEST.AGNG3z.v1.json` reported in S03 LF433–459; compare against the five expected SHA-256 values in the historical-witness table; then record only verified version differences for R02–R09. Reuse the verified D01/D02/D04 equality and D06 paragraph crosswalk instead of repeating those checks. If the inputs remain unavailable, retain PARTIAL and stop.**'
start = m.index('**Obtain read-only access', m.index(marker))
end = m.index('\n\n', start)
m = m[:start] + next_task + m[end:]

h = h.replace('Version: 0.3.1-partial', 'Version: 0.3.2-partial', 1)
h = h.replace('v0.3.1-partial; current local path', 'v0.3.2-partial; current local path', 1)
h = h.replace('## Mission and present boundary\n\n', "## Mission and present boundary\n\nThe Owner selected the supplied v0.1.0-partial map/handoff as the review baseline. S01/S02 remain unchanged. This v0.3.2 supplement records independently performed current checks and their limits; it does not adopt all historical verification claims as new facts.\n\n", 1)
h = h.replace('C4L Fifth is LF923–932; stopping/underdevelopment LF934–943.', 'C4L Fifth is LF923–932; stopping/underdevelopment LF934–943. D06 DOCX P945–954 and P956–965 match those windows, without authenticating historical C4.')
start = h.index('## Retry closed — v0.3.1-partial')
end = h.index('## One exact next task', start)
new_handoff = '''## Current reconciliation — v0.3.2-partial

Reopened the review handoff and map; followed the concrete Dropbox source pointers; downloaded unchanged D01/D02/D04/D06; recomputed their raw hashes; reconciled R02–R09; and completed bounded Drive/folder discovery. The map's current reconciliation contains the exact evidence, hashes, limits, and deferred leads.

| Reopened source | Stable re-entry | Result |
|---|---|---|
| D01 `AntiGod v1 8.txt` | Dropbox `id:UBxz2OssD0gAAAAAAAAADQ` | Byte-identical C1L; historical C1 hash still differs. |
| D02 `AntiGod v3 4.txt` | Dropbox `id:UBxz2OssD0gAAAAAAAAADg` | Byte-identical C2L; historical C2 hash still differs. |
| D04 `AntiGod v5.txt` | Dropbox `id:UBxz2OssD0gAAAAAAAAACg` | Byte-identical C3L; historical C3 hash still differs. |
| D06 `NotGod v6.docx` | Dropbox `id:UBxz2OssD0gAAAAAAAAAEA` | SHA-256 `b7b5fbc44ee855d43fcb76b7f2a36c04f933c319971642785d281a7180a8cc39`; P842–970 text equals C4L LF820–948. |
| D08 `REGEX GENERATIONS.md` | Drive `1HGtUriJV5tXpHpdOxrtml_GA_6jeafd7` | Readable export LF1–4, 1889–1925, 1983–2026 inspected; derivative repetition; raw source hash not computed. |

Raw D01/D02/D04/D06 copies are under `/workspace/scratch/98f24126f055/agng3z_raw_retry/`. For DOCX Pn, count every `w:p` descendant of `w:body` in `word/document.xml`, including blanks; compare concatenated `w:t` text excluding the 16 leading formatting tabs in each selected paragraph. All 129 selected strings match exactly; no full-document equivalence or historical TXT identity follows. Item 721's embedded explanatory voice remains unattributed.

R02/R03/R04/R05/R07 have explicit ingredients in the available witnesses. R06 remains a methodological interpretation. R08 has explicit over-custody and stopping support, while its broader aporia remains generated. R09 remains a comparative Gothic-affinity candidate. Available-copy support does not remove historical provenance gaps. Porntheology's domain was not expanded in this follow-up.

Eleven exact quotations and the DOCX/TXT equivalence were checked locally. The current tools did not provide a historical Dropbox revision retrieval operation; the questionnaire remained unrecovered in the bounded searches. Folder Output/test sources, nine additional Library variants, and the native Drive document remain leads at the precise limits recorded in the map. Earlier full/partial review coverage is unchanged.

Current output identities: map `libfile_5022bcdebe6c8191accfa4c8a161e82c`; handoff `libfile_bf9cac2fb7e88191ac7e227bf86e2cfa`. Directory `/AGNG3Z_2026-10-07_v0.3/` is retained; document revision is 0.3.2-partial. No original corpus or v0.1/v0.2 artifact was changed. This bounded follow-up is closed; no background work or canonical admission is implied.

'''
new_handoff = new_handoff.replace("Porntheology's", "Pornotheology's")
h = h[:start] + new_handoff + h[end:]
start = h.index('**Obtain read-only access', h.index('## One exact next task'))
end = h.index('\n\n', start)
h = h[:start] + next_task + h[end:]

mp.write_text(m)
new_hash = hashlib.sha256(mp.read_bytes()).hexdigest()
h = h.replace(old_hash, new_hash)
hp.write_text(h)
print(json.dumps({'version':'0.3.2-partial','map_bytes':mp.stat().st_size,'handoff_bytes':hp.stat().st_size,'map_sha256':new_hash,'new_exact_quotes_checked':len(quote_checks),'docx_text_matches':129,'raw_files_checked':4,'antiGod_identical_copies':3}, indent=2))
