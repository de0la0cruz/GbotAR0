import re, collections
rows=[l.rstrip('\n').split('\t') for l in open('rg_which.tsv')]
p=re.compile(rb'(.{0,12})sk-[A-Za-z0-9_\-]{20,}')
res=collections.Counter(); per=[]
for kinds,f in rows:
    if 'sk' not in kinds.split(','): continue
    try: d=open(f,'rb').read()
    except Exception as e: print('err',f); continue
    b=0; u=0; pre=collections.Counter()
    for m in p.finditer(d):
        pre_ch = m.group(1)[-1:]
        if pre_ch and re.match(rb'[A-Za-z0-9_]', pre_ch): b+=1
        else: u+=1
        w=re.search(rb'[A-Za-z_\-]*$', m.group(1)).group(0).decode('latin1').lower()
        pre[w[-10:]]+=1
    cat = 'no_match_py' if b+u==0 else ('only_embedded' if u==0 else ('mixed' if b else 'standalone'))
    res[cat]+=1
    per.append((cat,f,pre.most_common(3)))
print(res)
wc=collections.Counter()
for cat,f,pre in per:
    if cat=='only_embedded':
        for w,n in pre: wc[w]+=1
print(wc.most_common(15))
with open('rg_sk_embedded_only.txt','w') as o:
    for cat,f,pre in per:
        if cat=='only_embedded': o.write(f+'\n')
print('embedded-only in GbotAR0 trees:', sum(1 for c,f,_ in per if c=='only_embedded' and (f.startswith('/workspace/GbotAR0/') or f.startswith('/home/box/GbotAR0/'))))
