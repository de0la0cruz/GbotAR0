sel=set(l.rstrip('\n').split('\t')[1] for l in open('selected.tsv'))
dup={}
for l in open('deduped.tsv'):
    s,p,h,k=l.rstrip('\n').split('\t'); dup[p]=k
re_=[l.rstrip('\n') for l in open('readd_fp.txt')]
print('readd selected', sum(p in sel for p in re_), 'readd deduped', sum(p in dup for p in re_), 'neither', sum(p not in sel and p not in dup for p in re_))
