import os, re, json, collections, stat
ROOTS=['/workspace','/home/box']
WORK='/workspace/GbotAR0/subagents/20261217-gbotar0-consolidation'
TEXT={'.md','.txt','.json','.jsonl','.yaml','.yml','.tsv','.csv','.py','.sh','.js','.ts','.toml','.html'}
TREE_PREFIX=('/workspace/GbotAR0/','/home/box/GbotAR0/','/home/box/agent-data/workflows/')
FORCE_FILES={'/home/box/agent-data/agents/3995d7b1-122f-4cc4-bf5c-62affc0f9dfa/profile.json','/home/box/agent-data/agents/3995d7b1-122f-4cc4-bf5c-62affc0f9dfa/settings.json'}
REBUILD_DIRS={'node_modules','__pycache__','.cache','site-packages','.npm','.ollama','.venv','venv','tts-venv','vmbox-venv','.venv-asr','.fwenv','.whv','chrome-profile','Cache','Code Cache','GPUCache'}
SECRET_DIRS={'.credentials','secrets','.ssh','.aws','tailnet','cli-config','keyrings'}
TOOL_DIRS={'/home/box/untrusted-turns','/home/box/.codex','/home/box/.grok/sessions','/home/box/.grok/downloads','/home/box/.grok/memtrace'}
SECRET_NAME=re.compile(r'(^\.env(\..*)?$|auth\.json|cookie|\.pem$|\.key$|^id_(rsa|ed25519|ecdsa)|^\.netrc$|credentials|secret|token|password|passwd|\.p12$|\.pfx$|keychain|\.kdbx$)', re.I)
MODEL=re.compile(r'\.(gguf|safetensors|onnx)$', re.I)
BROWSER_DB=re.compile(r'^(Cookies|Login Data|Web Data)(-journal)?$', re.I)
MEDIA=re.compile(r'\.(mp4|mov|m4a|mp3|wav|jpg|jpeg|png|webp|gif|heic|aac|mkv|avi)$', re.I)
cands=[]; excl=collections.defaultdict(list)
def walk(p, forced_excl=None):
    try: ents=list(os.scandir(p))
    except Exception as e: return
    for e in ents:
        ep=e.path
        try: st=e.stat(follow_symlinks=False)
        except: continue
        if e.is_symlink(): continue
        if e.is_dir(follow_symlinks=False):
            n=e.name; fx=forced_excl
            if fx is None:
                if n in SECRET_DIRS: fx='credentials_dir'
                elif ep in TOOL_DIRS or (n in ('sessions',) and '/.grok/' in ep): fx='tool_session_data'
                elif n in REBUILD_DIRS or n.endswith('venv'): fx='rebuildable'
            walk(ep, fx); continue
        if not e.is_file(follow_symlinks=False): continue
        n=e.name; ext=os.path.splitext(n)[1].lower()
        in_tree = ep.startswith(TREE_PREFIX) or ep in FORCE_FILES
        is_b = ext in TEXT
        if not (in_tree or is_b): continue
        reason=forced_excl
        if reason is None:
            if SECRET_NAME.search(n) or BROWSER_DB.search(n) or '/.grok/auth' in ep: reason='credential_name'
            elif MODEL.search(n): reason='rebuildable'
            elif n.endswith('.lock') and 'grok-reread' in ep: reason='runner_lock'
            elif in_tree and not is_b and MEDIA.search(n): reason='tree_media'
        if reason: excl[reason].append((st.st_size, ep)); continue
        cands.append((st.st_size, ep, 'tree' if in_tree else 'B', st.st_ino, st.st_dev))
for r in ROOTS: walk(r)
json.dump({'cands':cands,'excl':excl}, open(WORK+'/select_b.json','w'))
print('candidates', len(cands), round(sum(c[0] for c in cands)/2**30,3),'GiB')
print(' tree', sum(1 for c in cands if c[2]=='tree'), ' B', sum(1 for c in cands if c[2]=='B'))
for k,v in excl.items(): print('excl', k, len(v), round(sum(s for s,_ in v)/1048576,1),'MiB')
