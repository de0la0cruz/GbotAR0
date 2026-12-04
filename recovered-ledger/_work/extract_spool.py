import os,json,hashlib,re,datetime,collections,sys
R=os.path.expanduser('~/Desktop/GbotAR0/state/router')
ob=sorted(os.listdir(R+'/outbox')); rc=sorted(os.listdir(R+'/receipts'))
def sha(p):
    h=hashlib.sha256(); h.update(open(p,'rb').read()); return h.hexdigest()
cards={}
for f in ob:
    if f.endswith('.sha256'): continue
    cid=f[:-len('.tty.txt')] if f.endswith('.tty.txt') else f
    cards.setdefault(cid,[]).append(f)
rec={}
for f in rc:
    if f.endswith('.delivery.json'):
        p=R+'/receipts/'+f
        try: d=json.load(open(p))
        except Exception: d={}
        mid=d.get('message_id') or f[:-len('.delivery.json')]
        rec.setdefault(mid,[]).append((f,d))
        rec.setdefault(f[:-len('.delivery.json')],[]).append((f,d)) if f[:-len('.delivery.json')]!=mid else None
ND={'SPOOL_ONLY','TERMINAL_FAIL','FAIL','DELIVERY_UNRECORDED','DISK_STAGED_NOT_INJECTED','SENT_UNCONFIRMED','EFFECT_UNKNOWN'}
out=[];stats=collections.Counter()
for cid in sorted(cards):
    m=re.match(r'IR\.([A-Z0-9]+)\.(\d{8}T\d{6}Z)',cid)
    lane=m.group(1) if m else None
    ts=None
    if m:
        t=datetime.datetime.strptime(m.group(2),'%Y%m%dT%H%M%SZ'); ts=t.strftime('%Y-%m-%dT%H:%M:%SZ')
    files=[{'path':'GbotAR0/state/router/outbox/'+f,'bytes':os.path.getsize(R+'/outbox/'+f),'sha256':sha(R+'/outbox/'+f)} for f in cards[cid]]
    rs=rec.get(cid)
    if not rs:
        cls='no-receipt'; r=None
    else:
        f,d=rs[0]; lc=d.get('lifecycle')
        if lc in ND: cls='receipt-not-delivered'
        else: cls=None
        r={'receipt':'GbotAR0/state/router/receipts/'+f,'lifecycle':lc,'rc':d.get('rc'),'cli_confirmed':d.get('cli_confirmed'),'receipt_at':d.get('at'),'to_lane':d.get('to_lane'),'title':(d.get('title') or '')[:120] if d.get('title') else None}
        for k in ('note',):
            if d.get(k): r[k]=str(d[k])[:120]
    stats['cards']+=1
    if cls is None: stats['delivered-or-observed']+=1; continue
    stats[cls]+=1
    out.append({'cardId':cid,'lane':lane,'authoredUtc':ts,'class':cls,'files':files,'receipt':r})
json.dump({'generatedFrom':'Studio ~/Desktop/GbotAR0/state/router','stats':stats,'entries':out},open('/tmp/gar77/spool_undelivered_studio.json','w'),indent=1)
print(stats, len(out), len(cards))
print(collections.Counter(e['class'] for e in out))
print(collections.Counter((e['receipt'] or {}).get('lifecycle') for e in out))
print(min(e['authoredUtc'] for e in out if e['authoredUtc']), max(e['authoredUtc'] for e in out if e['authoredUtc']))
