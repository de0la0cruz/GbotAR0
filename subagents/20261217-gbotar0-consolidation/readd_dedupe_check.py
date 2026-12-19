a=set(l.rstrip('\n') for l in open('archive_listing.txt'))
dup={}
for l in open('deduped.tsv'):
    s,p,h,k=l.rstrip('\n').split('\t'); dup[p]=(h,k)
byhash={}
for l in open('manifest_body.tsv'):
    x,s,h,p,st=l.rstrip('\n').split('\t'); byhash.setdefault(h,x)
r=[l.rstrip('\n') for l in open('readd_fp.txt')]
direct=sum(('GbotAR0'+p) in a for p in r)
via=sum(1 for p in r if ('GbotAR0'+p) not in a and p in dup and dup[p][0] in byhash)
print('readd', len(r), 'stored directly', direct, 'stored as identical copy elsewhere', via, 'missing', len(r)-direct-via)
