import os,sys,hashlib,shutil,time,csv,json,stat
MODE=sys.argv[1]
B=os.path.expanduser('~/relay-work/gbotar0-pkg-20261217')
X=B+'/extract-t3'
T=os.path.expanduser('~/Desktop/Desktop - Edgar\u2019s Mac Studio/GbotAR0')
A=T+'/archive'
REV=['00-Olympus/backend/auto-commit-5m.log','00-Olympus/bridge/claude-actions.jsonl','state/claude-backend.studio.json']
def sha(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        for c in iter(lambda:f.read(1<<20),b''): h.update(c)
    return h.hexdigest()
def kind(p):
    try: s=os.lstat(p)
    except FileNotFoundError: return None
    if stat.S_ISLNK(s.st_mode): return 'symlink'
    if stat.S_ISDIR(s.st_mode): return 'dir'
    return 'file'
items=[]
with open(B+'/merge-items.tsv',encoding='utf-8') as f:
    r=csv.reader(f,delimiter='\t'); next(r)
    for a in r: items.append(dict(action=a[0],rel=a[1],src=a[2],bytes=int(a[3]),sha=a[4]))
revstate={r:(sha(T+'/'+r) if kind(T+'/'+r)=='file' else str(kind(T+'/'+r))) for r in REV}
log=[]
def L(*a): log.append([time.strftime('%H:%M:%S')]+[str(x) for x in a])
def free_arch(rel):
    d=A+'/'+rel+'.pre-20261217'
    if not os.path.lexists(d): return d
    return d+'.'+time.strftime('%Y%m%d-%H%M%S')
from collections import Counter
cnt=Counter(); byt=Counter()
# preflight extraction integrity
badx=[i['rel'] for i in items if kind(X+'/'+i['src'])!='file' or sha(X+'/'+i['src'])!=i['sha']]
print('extract bad',len(badx),badx[:5])
if badx: sys.exit(2)
# parent conflicts
pc=[]
for i in items:
    parts=i['rel'].split('/')
    for k in range(1,len(parts)):
        pp='/'.join(parts[:k])
        if kind(T+'/'+pp) in ('file','symlink'): pc.append(i['rel']);break
print('parent conflicts',pc)
pre=Counter()
for i in items:
    k=kind(T+'/'+i['rel'])
    if k is None: pre[i['action']+':absent']+=1
    elif k!='file': pre[i['action']+':'+k]+=1
    elif sha(T+'/'+i['rel'])==i['sha']: pre[i['action']+':exists-identical']+=1
    else: pre[i['action']+':exists-different']+=1
print('preflight',dict(pre),'archive exists',os.path.exists(A))
if MODE!='run': sys.exit(0)
assert not pc
archived=[]
for i in items:
    rel=i['rel']; dst=T+'/'+rel; src=X+'/'+i['src']; act=i['action']
    k=kind(dst)
    try:
        if act=='COPY-NEW':
            if k is None:
                os.makedirs(os.path.dirname(dst),exist_ok=True)
                shutil.copy2(src,dst); res='COPIED-NEW'
            elif k=='file' and sha(dst)==i['sha']:
                res='SKIP-ALREADY-IDENTICAL'
            elif k=='file':
                ap=free_arch(rel); os.makedirs(os.path.dirname(ap),exist_ok=True)
                os.rename(dst,ap); archived.append((rel,ap,sha(ap)))
                shutil.copy2(src,dst); res='UNEXPECTED-EXISTED-DIFFERENT-ARCHIVED-THEN-COPIED'
            else:
                res='ERROR-DEST-'+str(k).upper()
        else:
            if k=='file':
                old=sha(dst)
                ap=free_arch(rel); os.makedirs(os.path.dirname(ap),exist_ok=True)
                os.rename(dst,ap); archived.append((rel,ap,sha(ap)))
                shutil.copy2(src,dst); res='REPLACED-OLD-ARCHIVED'
                L(act,rel,res,i['bytes'],'archived_to='+os.path.relpath(ap,T),'old_sha='+old)
                cnt[res]+=1; byt[res]+=i['bytes']; continue
            elif k is None:
                os.makedirs(os.path.dirname(dst),exist_ok=True)
                shutil.copy2(src,dst); res='REPLACE-BUT-OLD-ABSENT-COPIED-AS-NEW'
            else: res='ERROR-DEST-'+str(k).upper()
    except Exception as e:
        res='ERROR '+repr(e)[:200]
    cnt[res]+=1; byt[res]+=i['bytes']
    L(act,rel,res,i['bytes'])
# verify
ver=Counter(); vbad=[]
for i in items:
    dst=T+'/'+i['rel']
    if kind(dst)=='file' and sha(dst)==i['sha']: ver['match']+=1
    else: ver['mismatch']+=1; vbad.append(i['rel'])
apres=Counter()
for rel,ap,h in archived:
    if kind(ap)=='file' and sha(ap)==h and not os.path.lexists(T+'/'+rel) is None: apres['present']+=1
    else: apres['missing']+=1
rev_after={r:(sha(T+'/'+r) if kind(T+'/'+r)=='file' else str(kind(T+'/'+r))) for r in REV}
with open(B+'/merge-log.tsv','w',encoding='utf-8') as f:
    f.write('time_et\tplan_action\trel\tresult\tbytes\tdetail1\tdetail2\n')
    for r in log: f.write('\t'.join(r)+'\n')
    for rel,ap,h in archived: f.write('\t'.join(['','ARCHIVE','',rel,os.path.relpath(ap,T),'old_sha='+h])+'\n')
out=dict(counts=dict(cnt),bytes=dict(byt),verify=dict(ver),verify_bad=vbad,archived=len(archived),archive_check=dict(apres),
  review_before=revstate,review_after=rev_after,review_changed=[r for r in REV if revstate[r]!=rev_after[r]],preflight=dict(pre))
json.dump(out,open(B+'/merge-result.json','w'),indent=1)
print(json.dumps(out,indent=1))
