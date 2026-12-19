import json, os, re, collections, hashlib
from concurrent.futures import ProcessPoolExecutor
W='/workspace/GbotAR0/subagents/20261217-gbotar0-consolidation'
d=json.load(open(W+'/select_b.json'))
files=[(c[0],c[1],c[2]) for c in d['cands']]
HARD=re.compile(r'(auth\.json|\.credentials\.json|chrome-cookie|^\.env|\.pem$|\.key$|cookie)', re.I)
back=[]
for s,p in d['excl'].get('credential_name',[]):
    b=os.path.basename(p)
    if HARD.search(b) and '__' not in b: continue
    back.append((s,p,'namematch'))
files+=back
pats=[l.rstrip('\n') for l in open(W+'/secret_pats.txt') if l.strip()]
comb=re.compile('|'.join('(?:'+p+')' for p in pats).encode())
lits=re.compile(rb'BEGIN|sk-|xai-|gh[pousr]_|github_pat_|AKIA|ASIA|AIza|xox|eyJ|hf_|tskey-|_live_|earer|(?i:key|secret|password|passwd|token)')
PLACEHOLDER=re.compile(rb'(?i)(\$|<|\{|\*|x{4,}|your|example|placeholder|redacted|dummy|changeme|\.\.\.|process\.env|os\.environ|environ|getenv|none|null)')
ASSIGN=re.compile(rb'(?i)(?:api[_\-]?key|secret|password|passwd|token|access[_\-]?key)["\']?\s*[:=]\s*["\']([^"\'\s]{12,})["\']')
def chunks(data, n=1<<20):
    if len(data)<=n:
        yield data; return
    i=0
    while i < len(data):
        j=min(len(data), i+n)
        if j < len(data):
            k=data.rfind(b'\n', i, j)
            if k>i: j=k+1
        yield data[i:j]; i=j
def work(item):
    s,p,src=item
    h=hashlib.sha256(); hits=0; kinds=set()
    try:
        with open(p,'rb') as f:
            while True:
                b=f.read(8<<20)
                if not b: break
                h.update(b)
                for ch in chunks(b):
                    if not lits.search(ch): continue
                    for m in comb.finditer(ch):
                        g=m.group(0)
                        a=ASSIGN.fullmatch(g)
                        if a:
                            v=a.group(1)
                            if PLACEHOLDER.search(v): continue
                            if not (re.search(rb'[0-9]',v) and re.search(rb'[A-Za-z]',v)): continue
                            kinds.add('assign')
                        else:
                            kinds.add('pattern')
                        hits+=1
    except Exception as e:
        return (s,p,src,'ERROR',0,'unreadable')
    try: size=os.path.getsize(p)
    except: size=s
    return (size,p,src,h.hexdigest(),hits,','.join(sorted(kinds)))
if __name__=='__main__':
    out=open(W+'/scan_hash.tsv','w')
    n=0
    with ProcessPoolExecutor(5) as ex:
        for r in ex.map(work, files, chunksize=100):
            out.write('\t'.join(str(x) for x in r)+'\n'); n+=1
    out.close()
    print('done',n,'brought back',len(back))
