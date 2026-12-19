import json, collections
d=json.load(open('select_b.json'))
rows=['archive_path\tbytes\tsha256\toriginal_box_path\tstatus\tnote']
byhash={}
for l in open('manifest_body.tsv'):
    a,s,h,p,st=l.rstrip('\n').split('\t'); byhash.setdefault(h,a)
    rows.append(l.rstrip('\n'))
for l in open('deduped.tsv'):
    s,p,h,k=l.rstrip('\n').split('\t')
    tgt=byhash.get(h) or ('GbotAR0'+k)
    note='identical to '+tgt
    rows.append('\t'.join(['', s, h, p, 'deduped_not_archived', note]))
size={}; sha={}
for l in open('scan_hash.tsv'):
    r=l.rstrip('\n').split('\t')
    if len(r)==6: size[r[1]]=r[0]; sha[r[1]]=r[3]
which={}
for l in open('rg_which.tsv'):
    k,p=l.rstrip('\n').split('\t'); which[p]=k
for p in open('kept_out_tokens.txt').read().splitlines():
    rows.append('\t'.join(['', size.get(p,''), sha.get(p,'') if sha.get(p)!='ERROR' else '', p, 'excluded', 'held back: ripgrep live-token pattern match ('+which.get(p,'')+')']))
for l in open('scan_hash.tsv'):
    r=l.rstrip('\n').split('\t')
    if len(r)==6 and r[3]=='ERROR':
        rows.append('\t'.join(['', r[0], '', r[1], 'excluded', 'unreadable (permission) / secrets-type file']))
held=set(l.rstrip('\n') for l in open('namematch_heldback_by_name.txt'))
for reason,lst in d['excl'].items():
    for s,p in lst:
        if reason=='credential_name' and p not in held: continue
        rows.append('\t'.join(['', str(s), '', p, 'excluded', reason]))
rows.append('\t'.join(['', '113', '', '/home/box/.config/Grok Bot/sand-secrets.json', 'excluded', 'credential_name (secrets-named file)']))
open('/workspace/GbotAR0-consolidated-20261217.MANIFEST.tsv','w').write('\n'.join(rows)+'\n')
print(collections.Counter(r.split('\t')[4] for r in rows[1:]))
