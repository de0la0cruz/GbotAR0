import collections
hits=set(l.rstrip('\n') for l in open('rg_hits.txt') if l.strip())
readd=set(l.rstrip('\n') for l in open('readd_fp.txt'))
rows=[]
for l in open('scan_hash.tsv'):
    r=l.rstrip('\n').split('\t')
    if len(r)!=6 or r[3]=='ERROR': continue
    if r[1] in hits and r[1] not in readd: continue
    if r[1]=='/home/box/.config/Grok Bot/sand-secrets.json': continue
    rows.append(r)
def prot(p):
    return p.startswith(('/workspace/GbotAR0/','/home/box/GbotAR0/','/home/box/sand-data/workflows/')) or p in ('/home/box/sand-data/agents/3995d7b1-122f-4cc4-bf5c-62affc0f9dfa/profile.json','/home/box/sand-data/agents/3995d7b1-122f-4cc4-bf5c-62affc0f9dfa/settings.json')
def rank(p):
    if p.startswith('/workspace/GbotAR0/'): return (0,len(p),p)
    if p.startswith('/home/box/GbotAR0/'): return (1,len(p),p)
    if 'mirror' in p: return (4,len(p),p)
    return (2,len(p),p)
g=collections.defaultdict(list)
for r in rows: g[r[3]].append(r)
sel=[];dups=[]
for h,grp in g.items():
    grp.sort(key=lambda r: rank(r[1]))
    keeper=grp[0]; sel.append(keeper)
    for r in grp[1:]:
        if prot(r[1]): sel.append(r)
        else: dups.append((r,keeper))
sel.sort(key=lambda r:r[1])
with open('selected.tsv','w') as o:
    for r in sel: o.write('\t'.join(r[:4])+'\n')
with open('deduped.tsv','w') as o:
    for r,k in dups: o.write('\t'.join([r[0],r[1],r[3],k[1]])+'\n')
selp=set(r[1] for r in sel); dupp=set(r[0][1] for r in dups)
print('pool',len(rows),'selected',len(sel), round(sum(int(r[0]) for r in sel)/2**30,3),'GiB; deduped',len(dups), round(sum(int(r[0]) for r,_ in dups)/2**30,3),'GiB')
print('readd in selected', len(readd & selp), 'readd deduped', len(readd & dupp), 'readd missing', len(readd - selp - dupp))
print('sand-secrets in selected', '/home/box/.config/Grok Bot/sand-secrets.json' in selp)
