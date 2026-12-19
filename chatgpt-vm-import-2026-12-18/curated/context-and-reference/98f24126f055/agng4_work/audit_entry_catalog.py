"""Bounded structural verification; not an independent A0 audit.
Usage: python3 audit_entry_catalog.py ARCHIVE.md [HANDOFF.md]
"""
from pathlib import Path
import sys,json,re,hashlib
base=Path(__file__).parent
index=json.loads((base/'entry_index.json').read_text())
source=Path(index['source']['path'])
archive=Path(sys.argv[1])
s=archive.read_text()
rows={}
for line in s.split('\n'):
    m=re.match(r'\| <a id="(E\d{2})"></a>\*\*\1\*\* \|',line)
    if m:
        rows.setdefault(m.group(1),[]).append(line)
issues=[]; results={}
expected_ids={e['entry_id'] for e in index['entries']}
if set(rows)!=expected_ids:issues.append({'entry_id_sets':{'missing':sorted(expected_ids-set(rows)),'extra':sorted(set(rows)-expected_ids)}})
edges=[]
for e in index['entries']:
    erows=rows.get(e['entry_id'],[])
    if len(erows)!=1:
        issues.append({'entry':e['entry_id'],'row_count':len(erows)});continue
    row=erows[0]
    for key in ('title','kind','declared_status'):
        if f"| {e[key]} |" not in row:issues.append({'entry':e['entry_id'],'field_mismatch':key})
    for v in (f"| {e['post']:02d}/27 |",f"| L{e['entry_range'][0]}–{e['entry_range'][1]} |"):
        if v not in row:issues.append({'entry':e['entry_id'],'missing_exact_field':v})
    target_ids=re.findall(r'\[E(\d{2})\]\(#E\1\)',row)
    actual=[int(x) for x in target_ids]
    if actual!=e['declared_connections']:issues.append({'entry':e['entry_id'],'edges_actual':actual,'edges_expected':e['declared_connections']})
    edges += [(e['entry'],t) for t in actual]
results['entry_rows']=len(rows)
results['edges']=len(edges)
results['source_unchanged']=hashlib.sha256(source.read_bytes()).hexdigest()==index['source']['sha256']
if not results['source_unchanged']:issues.append({'source_modified':str(source)})
results['catalog_checks_ok']=not issues
results['archive_bytes']=archive.stat().st_size
results['archive_sha256']=hashlib.sha256(archive.read_bytes()).hexdigest()
results['literal_attachment_included']=source.read_text().rstrip('\n') in s
if len(sys.argv)>2:
    h=Path(sys.argv[2]); hs=h.read_text()
    results['handoff_bytes']=h.stat().st_size
    results['handoff_mentions_archive_name']=archive.name in hs
    results['handoff_contains_current_archive_sha256']=results['archive_sha256'] in hs
    results['handoff_has_54_entry_count']=bool(re.search(r'54.{0,20}entr',hs,re.I))
results['issues']=issues
print(json.dumps(results,ensure_ascii=False,indent=2))
if issues:sys.exit(1)
