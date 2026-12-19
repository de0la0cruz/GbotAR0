from pathlib import Path
import hashlib, json, re, shutil

root = Path('/workspace/scratch/98f24126f055')
work = root / 'phenomenology_work'
out = root / 'phenomenology_output'
out.mkdir(exist_ok=True)
(out / 'sources').mkdir(exist_ok=True)

specs = [
    ('S1', '• AntiGod__NotGod •.txt', 'S1_AntiGod_NotGod.txt', 'libfile_1f47084e46b8819194a2480bc79f2ace'),
    ('S2', 'AGNG(2).txt', 'S2_AGNG_Composite.txt', 'libfile_5a3dd4030a2c81918f2f483a15909aaf'),
    ('S3', 'AGNG_TOPOLOGY(1).svg', 'S3_Attached_Topology.svg', 'libfile_2189d0f017b8819191bbfac2e8a16ba3'),
    ('A', 'AGNG4 — Toward a Positive Theory of the Good — 27 Posts.txt', 'A_AGNG4_27_Posts.txt', None),
]
sources = []
for key, name, dest, libid in specs:
    src = root / 'upload' / name
    data = src.read_bytes()
    dst = out / 'sources' / dest
    shutil.copyfile(src, dst)
    assert data == dst.read_bytes()
    sources.append(dict(id=key, supplied_name=name, original_local_path=str(src),
                        preserved_relative_path='sources/' + dest, source_library_id=libid,
                        bytes=len(data), physical_lf_lines=len(data.split(b'\n')) - int(data.endswith(b'\n')),
                        sha256=hashlib.sha256(data).hexdigest(),
                        status='Supplied composite; full collective reading' if key in ('S1','S2') else 'Supplied visual; full text and visual reading' if key=='S3' else 'Standalone local edition; bounded collation'))

body = (work / 'synthesis_body.md').read_text()
extension = (work / 'generative_explanation.md').read_text()
extension = re.sub(r'^(#+) ', r'\1# ', extension, flags=re.M)
closure = (work / 'synthesis_closure.md').read_text()
report = body.rstrip() + '\n\n' + extension.rstrip() + '\n\n' + closure.rstrip() + '\n'
(out / 'AGNG_PHENOMENOLOGICAL_SYNTHESIS.md').write_text(report)

s2 = (root / 'upload' / 'AGNG(2).txt').read_text().split('\n')
prefix = '''# AGNG — Full Mapping Registers

**Version:** 1.0.0-review · 9 October 2026 · generated companion, not new canonical admission.

Read with [the full synthesis](AGNG_PHENOMENOLOGICAL_SYNTHESIS.md), [atlas](AGNG_PROJECT_ATLAS.svg), and [handoff](AGNG_PHENOMENOLOGY_HANDOFF.md).

S1 and S2 denote the current preserved attachments. `LF` refers to literal physical lines, including blanks. Earlier witness identifiers remain document-local. **AGNG3Z R01 is not AGNG4 R01; AGNG3Z E001 is not AGNG4 E01.** All inherited verification language remains attributed to its supplied carrier. Current checks are identified in the synthesis and evidence record.

Contents: all 54 AGNG4 entries and 27 paired readings; AGNG3Z R01–R16/N01–N09 and reserve status; all 40 Gothic index entries; all 26 earlier AGNG4 semantic relations; all 22 later AGNG4 crossings; and the historical comparative landscape. Navigational references, conceptual interpretations, and historical influence are not interchangeable.

'''

reg = (work / 'agng4_full_register.md').read_text()
reg = reg.replace('the JSON expands every target and supplies every directed edge.', 'ranges expand to the 199 directed references checked in this pass; this is a documentary index, not an operational graph export.')
reg = re.sub(r'^(#+) ', r'\1# ', reg, flags=re.M)
rels = re.sub(r'^(#+) ', r'\1# ', (work / 'relation_registers.md').read_text(), flags=re.M)
gothic = '''\n\n## The complete supplied Gothic index: AGNG3Z E001–E040

This is the **index present in S2**, not the complete forty-entry manuscript. Current S2 line numbers reopen the index; the manuscript line ranges remain inherited references to another carrier. Selected underlying quotations appear elsewhere in the reconciliation, but full manuscript bodies and historical witness identities are not recovered by listing them. Titles, kinds, statuses, and evidence leads below are transcribed from S2; historical websites are source-provided links, not fresh external checks.

| Entry and inherited manuscript locator | Kind and exact subject | Inherited status | Inherited evidence lead | Current S2 LF |
|---|---|---|---|---:|
'''
gcount = 0
for n, line in enumerate(s2, 1):
    if 3860 <= n <= 3906 and re.match(r'\|<a id="e\d{3}"></a>E\d{3}', line):
        line = re.sub(r'<a id="e\d{3}"></a>', '', line)
        cells = [x.strip() for x in line.strip('|').split('|')]
        assert len(cells) == 4
        gothic += '| ' + ' | '.join(cells + [str(n)]) + ' |\n'
        gcount += 1
assert gcount == 40

r26 = '''\n## AGNG4's earlier semantic register: R01–R26

The following paragraphs are **verbatim inherited relation records from S2 LF1978–2028**, each with its present locator added. Their phrases about available revisions, source inspection, and an Owner act refer to that archive's reported circumstances. They are not newly performed original-witness checks. Each record supplies an anchor, interpretation/status, and limit. These R identifiers are local to this AGNG4 archive.
'''
rcount = 0
for n in range(1978, 2029):
    line = s2[n-1]
    if re.match(r'R\d\d — ', line):
        r26 += f'\n### AGNG4 {line[:3]} · S2 LF{n}\n\n> {line}\n'
        rcount += 1
assert rcount == 26

x22 = '''\n## AGNG4's later crossings: X01–X22

This is the complete generated crossing table reproduced from S2 LF4456–4479. These X labels are another analytical layer, not renamings of R01–R26 or the 199 navigational references. References to C witnesses and their paragraphs remain inherited support pointers; this pass did not reopen those originals. Each row's present S2 LF is added for reliable re-entry.

'''
xcount = 0
for n in range(4456, 4480):
    line = s2[n-1]
    if n == 4456:
        x22 += line.rstrip('|') + '|Current S2 LF|\n'
    elif n == 4457:
        x22 += line.rstrip('|') + '|---:|\n'
    elif re.match(r'\|X\d\d\s*\|', line):
        x22 += line.rstrip('|') + '|' + str(n) + '|\n'
        xcount += 1
assert xcount == 22

comparative = (work / 'comparative_genealogy.md').read_text()
(out / 'AGNG_MAPPING_REGISTERS.md').write_text(prefix + reg + '\n\n' + rels + gothic + r26 + x22 + '\n\n' + comparative)

verification = json.loads((work / 'reading_register_verified.json').read_text())
entries = json.loads((work / 'agng4_full_register.json').read_text())

# Extraction endpoints are declared explicitly; byte hashes require those endpoints.
data = (root / 'upload' / 'AGNG(2).txt').read_bytes()
start = re.search(rb'^AGNG4_SOURCE_BYTES_BEGIN\n', data, re.M).end()
end = re.search(rb'^AGNG4_SOURCE_BYTES_END$', data, re.M).start()
between = data[start:end]
a = (out / 'sources' / 'A_AGNG4_27_Posts.txt').read_bytes()
al = [x for x in a.split(b'\n') if x.strip()]
bl = [x for x in between.split(b'\n') if x.strip()]
assert al == bl and len(al) == 754
evidence = {
    'version':'1.0.0-review','date':'2026-10-09',
    'scope':'Current attachment reading and documentary checks; not independent A0 audit, G0 admission, operational graph export, or original-ancestor authentication.',
    'sources':sources,
    'reading_partition':{'S1':[[1,2396],[2397,4880],[4881,7340]],'S2':[[1,1832],[1833,4249],[4250,5998]],'S3':[[1,128]]},
    'reading_method':'Collective full reading in bounded windows; truncated windows reread. Root synthesizes source-linked memos and conducts current mechanical checks.',
    'reading_register':verification,
    'embedded_agng4_collation':{'nonblank_lines_equal':True,'nonblank_lines_each':754,
       'between_marker_bytes':len(between),'between_marker_sha256':hashlib.sha256(between).hexdigest(),
       'exact_standalone_bytes_equal':a==between,'preserves_standalone_physical_line_numbers':False,
       'endpoint_rule':'Strict bytes after LF ending AGNG4_SOURCE_BYTES_BEGIN marker through byte before AGNG4_SOURCE_BYTES_END marker.'},
    'diagram_windows_verified_in_s2':[[154,170],[1802,1817],[2524,2533],[2580,2599],[2667,2709],[2832,2852],[2920,2951],[5052,5054]],
    'mapping_counts':{'agng4_entries':54,'agng4_posts':27,'printed_connections_lines':48,'unique_directed_navigational_references':199,
      'agng3z_gothic_index_entries':gcount,'agng3z_inherited_R_relations':16,'agng3z_N_relations':9,
      'agng4_earlier_R_relations':rcount,'agng4_later_X_relations':xcount},
    'historical_sources':'Mapped as supplied comparisons and correction records; no new external verification this pass.',
    'unresolved':['October 5 full original/invariant criterion','Historical C pins and missing C8/v2','Unmerged continuation IDs','Pronotheologic/pornotheology equivalence','Completed ground argument'],
}
(out / 'AGNG_EVIDENCE_RECORD.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'report_words':len(report.split()),'register_words':len((prefix+reg+rels+gothic+r26+x22+comparative).split()),'source_records':sources,'embedded_bytes':len(between)},ensure_ascii=False,indent=2))
