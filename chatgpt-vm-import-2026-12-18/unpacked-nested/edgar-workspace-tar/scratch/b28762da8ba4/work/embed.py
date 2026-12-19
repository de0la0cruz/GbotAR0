import json, urllib.request as u, itertools, math, os
from pathlib import Path
p=json.load(open('work/pars.json'))
p.extend([dict(key='V9.153',body=Path('work/texts/S66.txt').read_text().split('\n')[8].split('we were saying something about happiness.')[-1][:880]),dict(key='V9.155',body=Path('work/texts/S66.txt').read_text().split('155.\n')[1][:800]),dict(key='V9.157',body=Path('work/texts/S66.txt').read_text().split('157.\n')[1][:800])])
def emb(batch):
 data=json.dumps({"model":"all-minilm","input":batch}).encode()
 return json.loads(u.urlopen('http://127.0.0.1:11712/api/embed',data=data,timeout=120).read())['embeddings']
vec=sum([emb([d['body'] for d in p[n:n+6]]) for n in range(0,len(p),6)],[])
r={}
for m,a in enumerate(p):
 if a['key'][0]=='R':continue
 r[a['key']]=sorted([(round(sum(x*y for x,y in zip(vec[m],vec[n])),5),b['key']) for n,b in enumerate(p) if b['key'][0]=='R'],reverse=True)[:4]
print(len(vec),len(vec[0]))
Path('work/nearest.json').write_text(json.dumps(r,indent=1))
