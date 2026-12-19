import json, os, re, collections, sys
from concurrent.futures import ProcessPoolExecutor
W='/workspace/GbotAR0/subagents/20261217-gbotar0-consolidation'
d=json.load(open(W+'/select_b.json'))
files=[(c[0],c[1],c[2]) for c in d['cands']]
# bring back name-only matches that are plain docs/code, to be content-scanned
HARD=re.compile(r'(auth\.json|\.credentials\.json|chrome-cookie|^\.env|\.pem$|\.key$|cookie)', re.I)
back=[]
for s,p in d['excl'].get('credential_name',[]):
    b=os.path.basename(p)
    if HARD.search(b) and not '__' in b: continue
    if b in ('excluded_credentials_paths.txt','credentials_excluded_CONFIRMED.txt'): back.append((s,p,'review')); continue
    back.append((s,p,'namematch'))
files+=back
PATS={
 'private_key': rb'-----BEGIN [A-Z ]*PRIVATE KEY-----',
 'openai_sk': rb'\bsk-(?:proj-|ant-|svcacct-)?[A-Za-z0-9_\-]{20,}',
 'xai': rb'\bxai-[A-Za-z0-9]{20,}',
 'github': rb'\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{30,}|\bgithub_pat_[A-Za-z0-9_]{30,}',
 'aws': rb'\b(?:AKIA|ASIA)[0-9A-Z]{16}\b',
 'google': rb'\bAIza[0-9A-Za-z_\-]{35}\b',
 'slack': rb'\bxox[abprs]-[A-Za-z0-9\-]{10,}',
 'jwt': rb'\beyJ[A-Za-z0-9_\-]{10,}\.eyJ[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{10,}',
 'hf': rb'\bhf_[A-Za-z0-9]{30,}',
 'tailscale_authkey': rb'\btskey-[a-z]+-[A-Za-z0-9\-]{10,}',
 'grokbot_mail?': rb'\bsk_live_[A-Za-z0-9]{20,}|\b(?:sk|rk)_live_[A-Za-z0-9]{20,}',
 'bearer': rb'(?i)bearer\s+[A-Za-z0-9_\-\.=]{24,}',
 'assign': rb'(?i)(?:api[_\-]?key|secret|password|passwd|token|access[_\-]?key)["\']?\s*[:=]\s*["\']([^"\'\s]{12,})["\']',
}
CP={k:re.compile(v) for k,v in PATS.items()}
PLACEHOLDER=re.compile(rb'(?i)(\$|<|\{|\*|x{4,}|your|example|placeholder|redacted|dummy|changeme|\.\.\.|process\.env|os\.environ|none|null|token|secret|password|key)')
def scan(item):
    s,p,src=item
    hits=collections.Counter()
    try:
        with open(p,'rb') as f:
            data=f.read()
    except Exception as e:
        return (s,p,src,{'unreadable':1})
    for k,c in CP.items():
        for m in c.finditer(data):
            if k=='assign':
                v=m.group(1)
                if PLACEHOLDER.search(v): continue
                if not (re.search(rb'[0-9]',v) and re.search(rb'[A-Za-z]',v)): continue
            hits[k]+=1
    return (s,p,src,dict(hits))
if __name__=='__main__':
    res=[]
    with ProcessPoolExecutor(6) as ex:
        for r in ex.map(scan, files, chunksize=200):
            res.append(r)
    flagged=[r for r in res if r[3]]
    json.dump({'files':res,'back':back}, open(W+'/scan_b.json','w'))
    print('scanned',len(res),'flagged',len(flagged),'brought back name matches',len(back))
    c=collections.Counter()
    for r in flagged:
        for k,v in r[3].items(): c[k]+=1
    print(dict(c))
