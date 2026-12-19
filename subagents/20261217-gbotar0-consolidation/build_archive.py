import os, io, hashlib, tarfile, shutil, time, sys
W='/workspace/GbotAR0/subagents/20261217-gbotar0-consolidation'
OUT='/workspace/GbotAR0-consolidated-20261217.tar.gz'
LOG=W+'/build.log'
def log(m):
    with open(LOG,'a') as f: f.write(time.strftime('%H:%M:%S ')+m+'\n')
sel=[l.rstrip('\n').split('\t') for l in open(W+'/selected.tsv')]
man=open(W+'/manifest_body.tsv','w')
arch=open(W+'/archived_hashes.tsv','w')
n=0; raw=0; changed=0; skipped=[]
log('start %d files'%len(sel))
with tarfile.open(OUT,'w:gz', compresslevel=9, format=tarfile.PAX_FORMAT) as tf:
    for size,p,src,h in sel:
        try:
            with open(p,'rb') as f: data=f.read()
            st=os.stat(p)
        except Exception as e:
            skipped.append(p); continue
        hh=hashlib.sha256(data).hexdigest()
        if hh!=h: changed+=1
        ti=tarfile.TarInfo('GbotAR0'+p)
        ti.size=len(data); ti.mtime=int(st.st_mtime); ti.mode=st.st_mode & 0o7777; ti.uid=st.st_uid; ti.gid=st.st_gid
        tf.addfile(ti, io.BytesIO(data))
        man.write('\t'.join(['GbotAR0'+p, str(len(data)), hh, p, 'included'])+'\n')
        arch.write(hh+'\t'+p+'\n')
        n+=1; raw+=len(data)
        if n%20000==0:
            free=shutil.disk_usage('/workspace').free; asz=os.path.getsize(OUT)
            log('progress %d files raw %.2f GiB archive %.2f GiB free %.2f GiB'%(n, raw/2**30, asz/2**30, free/2**30))
            if free < 3*2**30 or asz > 8*2**30:
                log('STOP threshold reached'); break
man.close(); arch.close()
log('done files %d raw %d bytes changed_since_scan %d skipped %d'%(n,raw,changed,skipped.__len__()))
for s in skipped: log('skipped '+s)
