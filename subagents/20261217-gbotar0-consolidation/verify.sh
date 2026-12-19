#!/bin/bash
W=/workspace/GbotAR0/subagents/20261217-gbotar0-consolidation
A=/workspace/GbotAR0-consolidated-20261217.tar.gz
cd /workspace
sha256sum GbotAR0-consolidated-20261217.tar.gz > $W/archive.sha256
gzip -t $A && echo gzip_ok
tar -tzf $A > $W/archive_listing.txt && echo tar_list_ok
wc -l < $W/archive_listing.txt
# hash every member as stored in the archive and compare with manifest
python3 - <<'PY'
import tarfile, hashlib
W='/workspace/GbotAR0/subagents/20261217-gbotar0-consolidation'
man={}
for l in open(W+'/manifest_body.tsv'):
    a,s,h,p,st=l.rstrip('\n').split('\t'); man[a]=(int(s),h)
n=0; bad=0; extra=0
with tarfile.open('/workspace/GbotAR0-consolidated-20261217.tar.gz','r:gz') as tf:
    for m in tf:
        if not m.isfile(): continue
        n+=1
        d=tf.extractfile(m).read()
        e=man.get(m.name)
        if e is None: extra+=1; continue
        if e[0]!=len(d) or e[1]!=hashlib.sha256(d).hexdigest(): bad+=1
print('members',n,'manifest',len(man),'mismatch',bad,'not_in_manifest',extra)
PY
echo VERIFY_DONE
