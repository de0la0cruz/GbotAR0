
import os,json,collections,time,sys
W='/workspace/GbotAR0/subagents/20261217-gbotar0-consolidation/phase2/'
T=W+'trees/'
names=['T1-mini-desktop','T2-clouddocs-root','T3-studio-desktop','T4-workbench','T5-air-desktop','T6-air-aiapps','T7-relay-1211-update','L1-relay-work','L2-backups']
roots=json.load(open(T+'roots.json'))
trees={}
for n in names:
  d={};skipped=[];errs=0
  for l in open(T+n+'.tsv',encoding='utf-8',errors='replace'):
    p=l.rstrip('\n').split('\t')
    if p[0]=='F' and len(p)>=6: d[p[1]]=(int(p[2]),int(p[3]),int(p[4]),p[5])
    elif p[0]=='D': skipped.append(p[1])
    elif p[0]=='ERR': errs+=1
  trees[n]=(d,skipped,errs)
trunc={n:open(T+n+'.done').read().strip() if os.path.exists(T+n+'.done') else '' for n in names}
def ts(x): return time.strftime('%Y-%m-%d %H:%M',time.localtime(x))
# tree stats
stats={}
for n,(d,sk,er) in trees.items():
  if not d: stats[n]=dict(files=0);continue
  mt=max(v[1] for v in d.values()); nm=max(d,key=lambda k:d[k][1])
  stats[n]=dict(files=len(d),bytes=sum(v[0] for v in d.values()),dataless=sum(v[2] for v in d.values()),hashed=sum(1 for v in d.values() if v[3] and v[3]!='ERR'),newest=ts(mt),newest_ts=mt,newest_file=nm,
    n_after_1211=sum(1 for v in d.values() if v[1]>=time.mktime((2026,12,11,0,0,0,0,0,-1))),skipdirs=len(sk),errs=er,walk=trunc[n])
# pairwise overlap by (rel,size) and sha where both hashed
full=names[:7]
pair={}
for i,a in enumerate(full):
  for b in full[i+1:]:
    A,B=trees[a][0],trees[b][0]
    common=set(A)&set(B)
    same_sz=sum(1 for k in common if A[k][0]==B[k][0])
    both_h=[k for k in common if A[k][3] and B[k][3] and A[k][3]!='ERR' and B[k][3]!='ERR']
    same_h=sum(1 for k in both_h if A[k][3]==B[k][3])
    pair[(a,b)]=(len(common),same_sz,len(both_h),same_h,len(set(A)-set(B)),len(set(B)-set(A)))
# package
M='/workspace/GbotAR0-consolidated-20261217.MANIFEST.tsv'
pkg_map=[];pkg_extra=[]
for l in open(M,encoding='utf-8',errors='replace'):
  p=l.rstrip('\n').split('\t')
  if len(p)<5 or p[4]!='included': continue
  ap,sz,sh=p[0],int(p[1]),p[2]
  rel=None
  for pre in ('GbotAR0/workspace/GbotAR0/','GbotAR0/home/box/GbotAR0/'):
    if ap.startswith(pre): rel=ap[len(pre):];src=pre.split('/')[1]+'/'+pre.split('/')[2]
  if rel is not None: pkg_map.append((ap,rel,sz,sh))
  else: pkg_extra.append((ap,sz,sh))
def classify(n,write):
  d=trees[n][0]
  hashes={v[3] for v in d.values() if v[3] and v[3]!='ERR'}
  namesz={(os.path.basename(k),v[0]) for k,v in d.items() if v[2]}
  c=collections.Counter();b=collections.Counter()
  rows=[]
  for ap,rel,sz,sh in pkg_map:
    if rel.startswith('.git/') : cl='GIT-INTERNAL-NOT-COMPARED';note=''
    elif rel in d:
      tsz,tm,dl,th=d[rel]
      if th and th!='ERR': cl='IDENTICAL' if th==sh else 'CHANGED';note='sha'
      elif dl: cl='UNVERIFIED-CLOUD-ONLY' if tsz==sz else 'CHANGED';note='cloud-only size '+('match' if tsz==sz else 'differs %d->%d'%(tsz,sz))
      else: cl='UNVERIFIED';note='local not hashed'
      if cl=='CHANGED': note+=' tree_mtime='+ts(tm)
    elif sh in hashes: cl='IDENTICAL';note='same sha at another path'
    elif (os.path.basename(rel),sz) in namesz: cl='UNVERIFIED-CLOUD-ONLY';note='name+size match elsewhere (cloud-only)'
    else: cl='NEW';note=''
    c['mapped:'+cl]+=1;b['mapped:'+cl]+=sz
    if write: rows.append((ap,rel,sz,cl,note))
  for ap,sz,sh in pkg_extra:
    if sh in hashes: cl='IDENTICAL'
    elif (os.path.basename(ap),sz) in namesz: cl='UNVERIFIED-CLOUD-ONLY'
    else: cl='NEW'
    c['extra:'+cl]+=1;b['extra:'+cl]+=sz
    if write: rows.append((ap,'_box-consolidated-20261217/'+ap,sz,cl,'non-GbotAR0-tree package content'))
  return c,b,rows
res={}
for n in names:
  c,bb,_=classify(n,False); res[n]=(dict(c),dict(bb))
json.dump(dict(stats=stats,pair={a+'|'+b:v for (a,b),v in pair.items()},res=res,npkg_map=len(pkg_map),npkg_extra=len(pkg_extra),mapbytes=sum(x[2] for x in pkg_map),extrabytes=sum(x[1] for x in pkg_extra)),open(W+'analysis.json','w'),indent=1)
print('done')
