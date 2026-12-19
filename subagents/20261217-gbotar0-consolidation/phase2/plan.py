
exec(open(W_:='/workspace/GbotAR0/subagents/20261217-gbotar0-consolidation/phase2/compare.py').read().replace("res={}\nfor n in names:","res={}\nfor n in []:").replace("print('done')",""))
import time
c,b,rows=classify('T3-studio-desktop',True)
cut=time.mktime((2026,12,17,0,0,0,0,0,-1))
d=trees['T3-studio-desktop'][0]
# dup rel conflicts
seen={}
for ap,rel,sz,sh in pkg_map: seen.setdefault(rel,set()).add(sh)
conf={r for r,s in seen.items() if len(s)>1}
out=open(W+'compare.tsv','w');out.write('archive_path\ttarget_rel\tbytes\tclass\tnote\n')
plan=open(W+'COPY-PLAN.tsv','w');plan.write('action\tsource_archive_path\tdest_under_T3\tbytes\tarchive_old_to\tnote\n')
tot=collections.Counter();tb=collections.Counter()
for ap,rel,sz,cl,note in rows:
  out.write('\t'.join(map(str,(ap,rel,sz,cl,note)))+'\n')
  if rel.startswith('_box-consolidated'): kind='extra'
  else: kind='mapped'
  flag=''
  if kind=='mapped' and rel in conf: flag='CONFLICT workspace-vs-home GbotAR0 differ; prefer workspace/GbotAR0'
  if kind=='mapped' and ap.startswith('GbotAR0/home/box/GbotAR0/') and rel in conf: act='SKIP-CONFLICT-LOSER'
  elif cl=='NEW': act='COPY-NEW' if kind=='mapped' else 'OPTIONAL-COPY-EXTRA'
  elif cl=='CHANGED':
    tm=d[rel][1] if rel in d else 0
    act='REVIEW-TREE-NEWER' if tm>=cut else 'REPLACE+ARCHIVE-OLD'
  else: continue
  arch='archive/'+rel+'.pre-20261217' if act=='REPLACE+ARCHIVE-OLD' else ''
  plan.write('\t'.join(map(str,(act,ap,rel,sz,arch,(flag+' '+note).strip())))+'\n')
  tot[act]+=1;tb[act]+=sz
out.close();plan.close()
json.dump(dict(t3=dict(c),t3b=dict(b),plan=dict(tot),planb=dict(tb),conflicts=len(conf)),open(W+'plan.json','w'),indent=1)
print(dict(tot),{k:round(v/1e6,1) for k,v in tb.items()},len(conf))
