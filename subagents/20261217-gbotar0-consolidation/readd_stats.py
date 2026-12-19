import os
size={}
for l in open('scan_hash.tsv'):
    r=l.rstrip('\n').split('\t')
    if len(r)==6: size[r[1]]=int(r[0])
re_=[l.rstrip('\n') for l in open('readd_fp.txt')]
print('readd', len(re_), round(sum(size[p] for p in re_)/2**30,3), 'GiB')
print('in GbotAR0 trees', sum(1 for p in re_ if p.startswith(('/workspace/GbotAR0/','/home/box/GbotAR0/'))))
for n in ['combined-memory-bundle-2026-12-16.md','MASTER-TASK-LIST.md','SHA256SUMS','MANIFEST.sha256','.git/index']:
    print(n, sum(1 for p in re_ if p.endswith(n)))
print('handover jsonl', sum(1 for p in re_ if 'handover-20261216' in p and p.endswith('.jsonl')))
print('missing', sum(1 for p in re_ if not os.path.exists(p)))
