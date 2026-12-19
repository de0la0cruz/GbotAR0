import os, re, json, collections
ROOTS=['/workspace','/home/box']
EXCL_DIRS={'node_modules','__pycache__','.cache','site-packages','.npm','.ollama','.venv','venv','tts-venv','vmbox-venv','.venv-asr','.fwenv','.whv','chrome-profile'}
SECRET_DIRS={'.credentials','secrets','.ssh','.aws','tailnet','cli-config','keyrings'}
SECRET_FILE=re.compile(r'(^\.env(\..*)?$|auth\.json$|cookie|token|secret|credential|\.pem$|\.key$|^id_(rsa|ed25519)|\.p12$)', re.I)
MODEL=re.compile(r'\.(gguf|safetensors)$', re.I)
def topkey(p):
    s=p.split('/')
    return '/'.join(s[:4]) if p.startswith('/home/box/') else '/'.join(s[:3])
agg=collections.defaultdict(lambda: collections.Counter())
files=[]
cred=[]
def walk(p, top, forced=None):
    try: ents=list(os.scandir(p))
    except: return
    for e in ents:
        ep=e.path
        try: st=e.stat(follow_symlinks=False)
        except: continue
        t=top or topkey(ep)
        if e.is_symlink():
            agg[t]['symlink']+=st.st_size; continue
        if e.is_dir(follow_symlinks=False):
            n=e.name; cat=forced
            if cat is None:
                if n in SECRET_DIRS: cat='x_credentials'
                elif n in EXCL_DIRS or n.endswith('venv') or n in ('Cache','Code Cache','GPUCache'): cat='x_rebuildable'
                elif ep in ('/home/box/.local/ollama',): cat='x_rebuildable'
            walk(ep,t,cat)
        elif e.is_file(follow_symlinks=False):
            sz=st.st_blocks*512; cat=forced
            if cat is None:
                if SECRET_FILE.search(e.name): cat='x_credentials'
                elif MODEL.search(e.name): cat='x_rebuildable'
                elif e.name.endswith('.lock') and 'grok-reread' in ep: cat='x_lock'
                else: cat='included'
            agg[t][cat]+=sz
            if cat=='included': files.append((st.st_size, ep, st.st_ino, st.st_dev))
            if cat=='x_credentials': cred.append((sz,ep))
for r in ROOTS: walk(r,None)
tot=collections.Counter()
for t,c in agg.items(): tot.update(c)
for k,v in tot.items(): print(k, round(v/2**30,2),'GiB')
print('--- per top (included MB)')
for t,c in sorted(agg.items(), key=lambda x:-x[1]['included'])[:70]:
    print(f"{c['included']/1048576:9.1f}  {t}   "+' '.join(f'{k}={v/1048576:.0f}M' for k,v in c.items() if k!='included'))
# hardlink dedupe
seen=set(); uniq=0
for sz,ep,ino,dev in files:
    if (dev,ino) in seen: continue
    seen.add((dev,ino)); uniq+=sz
print('included unique bytes (apparent, dedup hardlinks) GiB', round(uniq/2**30,2), 'files', len(files), 'unique', len(seen))
json.dump({'agg':{k:dict(v) for k,v in agg.items()},'tot':dict(tot)}, open('classify2.json','w'), indent=1)
with open('included_files.tsv','w') as f:
    for sz,ep,ino,dev in files: f.write(f"{sz}\t{ep}\n")
with open('excluded_credentials_paths.txt','w') as f:
    for sz,ep in sorted(cred,reverse=True): f.write(f"{sz}\t{ep}\n")
print('credential-pattern matches:', len(cred))
