from pathlib import Path
import hashlib,re

root=Path('/workspace/scratch/98f24126f055')
mp=root/'agng3z_output/AGNG3Z_CANONICAL_MAP.md'
hp=root/'agng3z_output/AGNG3Z_HANDOFF.md'
m=mp.read_text();h=hp.read_text()
old=hashlib.sha256(mp.read_bytes()).hexdigest()
assert old=='7d8d01d4925090af57265344365ae13e74b6db813a83b03886870ddb929c4281'
assert old in h
m=m.replace('**Version: 0.3.0-partial','**Version: 0.3.1-partial',1)
h=h.replace('**Version: 0.3.0-partial','**Version: 0.3.1-partial',1)
h=h.replace('v0.3.0-partial; current local path','v0.3.1-partial; current local path',1)

addition='''### Retry closure — 2026-10-07

The Owner requested a retry and then completion. The latest v0.3 handoff was reopened in full, its local map fingerprint was checked, and a bounded search for the five historical file identities was repeated. This patch records new access leads and closes that retry; it does not add a new philosophical relationship or claim to recover an original revision.

**Library retry:** exact-title queries for `AntiGod v1.txt`, `AntiGod v3.txt`, `AntiGod v5.txt`, `NotGod v6.txt`, and `OWNER_REQUEST.AGNG3z.v1.json` returned the already inspected v5/v6 candidates plus filename variants. Separate v1/v3 prefix searches returned further variants. A questionnaire-content search returned derivative maps, handoffs, and manuscripts, not the questionnaire itself. These are results of the stated searches, not proof of global absence.

Additional uninspected file leads from those results:

| Name | Exact persistent identity | Reported bytes; status |
|---|---|---|
| `AntiGod v1 2.txt` | `libfile_9d8eb50b4bc881918e8122808dcdc77d` | 335232; metadata only in this retry. |
| `AntiGod v1 6.txt` | `libfile_1daacaf776b08191838cca10ef5f5064` | 459035; metadata only in this retry. |
| `AntiGod v1 5.txt` | `libfile_91a4fc56a6c4819180b7797391d99bb7` | 459035; metadata only in this retry. |
| `AntiGod v1 8(1).txt` | `libfile_346f229d14f88191b6611feba90b0cad` | 392974; metadata only, not proved identical to C1L. |
| `AntiGod v1 8(2).txt` | `libfile_1504ae6792cc8191b73afbcda73950ea` | 392974; metadata only, not proved identical to C1L. |
| `AntiGod v3 3.txt` | `libfile_097590459614819180414188f6f18751` | 172222; metadata only. |
| `AntiGod v3 4(1).txt` | `libfile_a228176b4a8c8191a09c731ab80a9d5d` | 172222; metadata only. |
| `AntiGod v5(1).txt` | `libfile_a03e33c790488191bc5b5778e81c0932` | 149761; metadata only. |
| `AntiGod v5(2).txt` | `libfile_9dd1d36b1c6081919fd0aa9115f6643c` | 149761; metadata only. |

**Dropbox retry:** the connector was available. The Dropbox find/inspect skills governed a narrow, read-only search. Title-only queries used `include_folders:true`, `max_results:100`; every response reported `has_more:false`. Queries were the five historical filenames above, `CERG-R(ASe)LDLOMLAN`, `AGNG3z`, then bounded variants `OWNER_REQUEST`, `CERG`, `NotGod`, and `AGNG`. No result was returned for the exact questionnaire, `NotGod v6.txt`, or the CERG/AGNG3z terms. The broader searches exposed `/Apps/AGNG Corpus Architect` and the candidates below. No exhaustive folder traversal is claimed.

| Lead | Dropbox path and ID | Metadata / inspected extent |
|---|---|---|
| D01 | `/Apps/AGNG Corpus Architect/Corpus/Input/AntiGod v1 8.txt` — `id:UBxz2OssD0gAAAAAAAAADQ` | 392974 bytes reported; revision `016569bb7396597000000036a1d3ee3`; server modified 2026-07-15T00:50:54Z. Metadata inspected and extracted text fetched; only header semantically reviewed. |
| D02 | `/Apps/AGNG Corpus Architect/Corpus/Input/AntiGod v3 4.txt` — `id:UBxz2OssD0gAAAAAAAAADg` | 172222 bytes reported; revision `016569bb7405216000000036a1d3ee3`; server modified 2026-07-15T00:50:54Z. Same review extent as D01. |
| D03 | `/Apps/AGNG Corpus Architect/Corpus/Input/AntiGod v3 3.txt` — `id:UBxz2OssD0gAAAAAAAAAIw` | 172222 bytes reported; revision `01656b83fdfb65f000000036a1d3ee3`; server modified 2026-07-16T10:53:25Z. Same review extent as D01. |
| D04 | `/Apps/AGNG Corpus Architect/Corpus/Input/AntiGod v5.txt` — `id:UBxz2OssD0gAAAAAAAAACg` | 149761 bytes reported; revision `016569bb72228b5000000036a1d3ee3`; server modified 2026-07-15T00:50:52Z. Same review extent as D01. |
| D05 | `/AG_NG/AntiGod v3 3.txt` — `id:qFZDzywdqVAAAAAAAAAJMw` | 172222 bytes reported; revision `656937501c0a84c9e8bcf`; server modified 2026-07-14T14:59:43Z. Metadata only. |
| D06 | `/Apps/AGNG Corpus Architect/Corpus/Input/NotGod v6.docx` — `id:UBxz2OssD0gAAAAAAAAAEA` | 197436 bytes reported; modified 2026-07-15T00:50:55Z. Search lead; unopened. |
| D07 | `/AG_NG/NotGod v6.docx` — `id:qFZDzywdqVAAAAAAAAAJMQ` | 197436 bytes reported; modified 2026-07-14T14:58:16Z. Search lead; unopened. |

D02 and D03 yielded equal **extracted text** in the retrieval. No raw-byte download or raw SHA-256 verification was performed for D01–D07; equality of extracted text or reported size does not establish historical witness identity. Candidate author attribution and embedded voices were not re-audited. These are access records and deferred source leads, not additional philosophical evidence. The read-only parallel search was local assistance, not A0 audit.

**Byte-format check:** the four existing local CnL files were compared with their respective historical hash using five bounded forms: unchanged bytes, UTF-8 BOM added, LF changed to CRLF, one terminal LF removed when present, and one LF appended. None matched. This rules out only those tested byte representations; it does not explain the mismatch or rule out every encoding/revision difference. No source file was changed and no reconstructed original is claimed.

**Closure:** the 25 earlier relationships and forty-entry manuscript index remain unchanged. The retry added concrete source pointers but did not establish any of the five historical identities. Exact-source reconciliation is therefore still partial and stopped under the Owner's stated rule. Preserve all prior source texts and review boundaries. Use D01–D07 as additional read-only leads during the next exact task; do not treat their unverified bytes as substitutes for C1–C4.

'''
m=m.replace('### Exact next task\n',addition+'### Exact next task\n',1)
row='| 0.3.1-partial, 2026-10-07 | Closed requested retry; reopened handoff; recorded Library variants and Dropbox revision pointers; checked bounded byte-format alternatives. Semantic ledger unchanged. | Partial; historical identities still unverified. |\n'
needle='| 0.3.0-partial, 2026-10-07 | Re-established four earlier content fingerprints; recovered four hash-distinct corpus candidates; corrected locators and attribution; retained R01–R16 and added N01–N09; expanded exact evidence and bounded external checks. | Owner-review candidate; no canonical promotion. |\n'
assert needle in m
m=m.replace(needle,needle+row)
mp.write_text(m)
new=hashlib.sha256(mp.read_bytes()).hexdigest()
h=h.replace(old,new)
h=h.replace('## One exact next task\n','''## Retry closed — v0.3.1-partial

The Owner's retry and finish requests were executed as a bounded recovery pass. Reopened this handoff; repeated exact/prefix filename and questionnaire searches; checked a connected Dropbox corpus folder; tested unchanged/BOM/CRLF/terminal-LF variants of the four local candidate byte streams. No tested representation matched its expected historical hash. No new original revision was verified and no philosophical relationship changed.

The map's **Retry closure** section records nine additional Library filename variants and Dropbox D01–D07 with exact IDs, paths, revision metadata, and review limits. D01–D04 text was fetched and only headers semantically reviewed; D05 was metadata-only; D06/D07 are unopened DOCX leads. Raw Dropbox bytes were not hashed. In particular, `/Apps/AGNG Corpus Architect/Corpus/Input/AntiGod v5.txt` (`id:UBxz2OssD0gAAAAAAAAACg`, reported revision `016569bb72228b5000000036a1d3ee3`) remains a concrete, unverified source lead. Re-enter through the map's exact pointer table rather than reconstructing paths from memory.

Current output identities: map `libfile_5022bcdebe6c8191accfa4c8a161e82c`; handoff `libfile_bf9cac2fb7e88191ac7e227bf86e2cfa`. They retain the existing `/AGNG3Z_2026-10-07_v0.3/` directory; document version is now 0.3.1-partial. Prior corpus sources and v0.1/v0.2 artifacts remain unchanged. This retry is closed, with no background continuation or canonical admission.

## One exact next task
''',1)
hp.write_text(h)
assert new in h
assert '0.3.1-partial' in m and '0.3.1-partial' in h
assert len(re.findall(r'^#### [RN]\d{2} —',m,re.M))==25
assert len(re.findall(r'^\| <a id="e\d{3}"></a>E\d{3},',m,re.M))==40
print('Retry closed; version 0.3.1-partial; 25 relations and 40 entries retained; map SHA-256 '+new)
