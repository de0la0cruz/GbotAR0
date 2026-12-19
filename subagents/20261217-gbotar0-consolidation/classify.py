import os, re, json, sys
ROOTS=['/workspace','/home/box']
EXCL_DIRS={'node_modules','__pycache__','.cache','site-packages','.npm','.ollama','.venv','venv','tts-venv','vmbox-venv','.venv-asr','.fwenv','.whv','Cache','Code Cache','GPUCache','Service Worker','.git/objects','.fnm','chrome-profile','.Trash'}
SECRET_DIRS={'.credentials','secrets','.ssh','.aws','tailnet','cli-config'}
SECRET_FILE=re.compile(r'(^\.env(\..*)?$|auth\.json$|cookie|token|secret|credential|\.pem$|\.key$|^id_(rsa|ed25519)|\.p12$|keychain)', re.I)
MEDIA_W=re.compile(r'\.(gguf|safetensors)$', re.I)
BROWSER=re.compile(r'(profile|user-data)', re.I)
tot={}
by_top={}
def add(k,n):
    tot[k]=tot.get(k,0)+n
seen_dev=None
excl_big=[]
for root in ROOTS:
    for dp, dns, fns in os.walk(root, followlinks=False):
        rel=dp
        # classify directory itself
        parts=dp.split('/')
        base=os.path.basename(dp)
        keep=[]
        for d in dns:
            p=os.path.join(dp,d)
            if os.path.islink(p): continue
            cat=None
            if d in SECRET_DIRS: cat='excluded_credentials'
            elif d in EXCL_DIRS or d.endswith('-venv') or d.endswith('venv'): cat='excluded_rebuildable'
            elif d=='chrome-profile' or (BROWSER.search(d) and 'chrome' in d.lower()): cat='excluded_browser'
            if cat:
                sz=0
                for a,b,c in os.walk(p):
                    for f in c:
                        try: sz+=os.lstat(os.path.join(a,f)).st_blocks*512
                        except: pass
                add(cat,sz)
                top='/'.join(p.split('/')[:3]) if p.startswith('/home') else '/'.join(p.split('/')[:3])
                by_top.setdefault(top,{}).setdefault(cat,0)
                by_top[top][cat]+=sz
                if sz>100*1048576: excl_big.append((sz,p,cat))
            else:
                keep.append(d)
        dns[:]=keep
        for f in fns:
            p=os.path.join(dp,f)
            try: st=os.lstat(p)
            except: continue
            if not os.path.isfile(p) and not os.path.islink(p): continue
            sz=st.st_blocks*512
            if os.path.islink(p): cat='symlink'
            elif SECRET_FILE.search(f): cat='excluded_credentials'
            elif MEDIA_W.search(f): cat='excluded_rebuildable'
            elif f.endswith('.lock') and 'grok-reread' in dp: cat='excluded_lock'
            else: cat='included'
            add(cat,sz)
            top='/'.join(p.split('/')[:3])
            by_top.setdefault(top,{}).setdefault(cat,0)
            by_top[top][cat]+=sz
            if cat!='included' and sz>100*1048576: excl_big.append((sz,p,cat))
json.dump({'tot':tot,'by_top':by_top,'excl_big':sorted(excl_big,reverse=True)}, open(sys.argv[1],'w'), indent=1)
for k,v in sorted(tot.items()): print(k, round(v/2**30,2),'GiB')
print('excluded >100MB:')
for s,p,c in sorted(excl_big,reverse=True): print(round(s/1048576),'MB',c,p)
