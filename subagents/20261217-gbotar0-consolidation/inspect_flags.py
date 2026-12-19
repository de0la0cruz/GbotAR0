import re, collections, json
pats=[l.rstrip('\n') for l in open('secret_pats.txt') if l.strip()]
names=['private_key','openai_sk','xai','github1','github_pat','aws','google','slack','jwt','hf','tskey','live','bearer','assign']
comb=re.compile('|'.join('(?P<%s>%s)'%(n,p) for n,p in zip(names,pats)).encode())
PLACEHOLDER=re.compile(rb'(?i)(\$|<|\{|\*|x{4,}|your|example|placeholder|redacted|dummy|changeme|\.\.\.|process\.env|os\.environ|environ|getenv|none|null)')
fl=[]
for l in open('scan_hash.tsv'):
    r=l.rstrip('\n').split('\t')
    if len(r)==6 and r[4] not in ('0',''): fl.append(r)
agg=collections.defaultdict(lambda: collections.Counter())
vals=collections.defaultdict(set)
for s,p,src,h,hits,k in fl:
    data=open(p,'rb').read()
    for m in comb.finditer(data):
        kind=m.lastgroup; g=m.group(0)
        if kind=='assign':
            v=re.search(rb'["\']([^"\'\s]{12,})["\']$', g)
            v=v.group(1) if v else g
            if PLACEHOLDER.search(v): continue
            if not (re.search(rb'[0-9]',v) and re.search(rb'[A-Za-z]',v)): continue
        else: v=g
        agg[p][kind]+=1
        sig=''.join('a' if chr(c).islower() else 'A' if chr(c).isupper() else '9' if chr(c).isdigit() else chr(c) for c in v[:80])
        vals[p].add((kind,len(v),sig[:14]))
out=[(p, dict(agg[p]), sorted(vals[p])) for p in agg]
json.dump(out, open('flag_details.json','w'), indent=0)
kc=collections.Counter()
for p,a,v in out:
    for k in a: kc[k]+=1
print(len(out), kc)
sc=collections.Counter()
for p,a,v in out:
    for kind,L,sig in v: sc[(kind,sig)]+=1
for (kind,sig),n in sc.most_common(80): print(n, kind, sig)
