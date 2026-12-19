import os, shutil, re, fnmatch
B='/workspace/GbotAR0/chatgpt-vm-import-2026-12-18'
S=B+'/unpacked-nested/edgar-workspace-tar/scratch'
C=B+'/curated'
SECRET=re.compile(rb'BEGIN [A-Z ]*PRIVATE KEY|sk-[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{30,}|AKIA[0-9A-Z]{16}')
excluded=[]
def skip_dir(p):
    return any(x in p for x in ('site-packages','node_modules','/env/','neo4j-community','.git/'))
def copyf(src, dst):
    if os.path.exists(dst): return
    try:
        if os.path.getsize(src) < 50_000_000:
            with open(src,'rb') as f:
                if SECRET.search(f.read()):
                    excluded.append(os.path.relpath(src,S)); return
    except Exception: pass
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copy2(src,dst)
def copyp(rel, cat, sub=None):
    src=os.path.join(S,rel)
    if not os.path.exists(src): print('MISSING',rel); return
    base=sub or rel.replace('/','__') if not os.path.isdir(src) or sub else sub
    if os.path.isfile(src):
        copyf(src, os.path.join(C,cat, sub or rel.replace('/','__')))
    else:
        for dp,dn,fn in os.walk(src):
            if skip_dir(dp+'/'): dn[:]=[]; continue
            for f in fn:
                s=os.path.join(dp,f)
                if os.path.islink(s): continue
                r=os.path.relpath(s,src)
                copyf(s, os.path.join(C,cat, sub or os.path.basename(rel.rstrip('/')), r))
# TOPOLOGIES
for d in ['99ffd2716cfa/aen-triad-mcp-workflow','99ffd2716cfa/aen-critical-map-rationalization-v1.0.0','99ffd2716cfa/aen-executable-truth-addendum-v1.1.0',
 '99ffd2716cfa/agng-sector9-agent-peer-fabric-v1.0.0','99ffd2716cfa/agng-sector11-dual-host-mirror-fabric-v1.0.0','99ffd2716cfa/agng-sector12-5-air-aen-publication-ring-v1.0.0',
 '99ffd2716cfa/agng-inbox-symphony-v1.0.0','49117e28927e/AGNG_RHIZOMIC_CRITICAL_PATH_SYNC_RELAY_v1_0','49117e28927e/AGNG_RHIZOMIC_CRITICAL_PATH_SYNC_RELAY_v1_1','49117e28927e/AGNG_RHIZOMIC_CRITICAL_PATH_SYNC_RELAY_v1_2',
 '49117e28927e/AGNG_TRIAD_CANONICALIZATION_CURSOR_HARD_PEN_REALIGNMENT_v1','49117e28927e/AGNG_TRIAD_PEACH_ROOT_COREADER_v1_3','49117e28927e/C0_CURSOR_TWO_HANDSHAKE_CANONICAL_PATH_v1',
 '49117e28927e/C0_CURSOR_GROK_THREE_PAIR_CUSTODY_SUCCESSOR_ADDENDUM_v1','49117e28927e/C0_CURSOR_GROK_THREE_PAIR_LIVE_ACTIVATION_EXECUTION_ENVELOPE_v2',
 '38f72ad72673/AGNG_RHIZOMIC_ATLAS_2026-11-20','4e6b8f10535a']:
    copyp(d,'topologies')
for f in ['99ffd2716cfa/AGNG_Six_Agent_Synchrony_Research_Decision_Note_v1.0.0.md','99ffd2716cfa/AGNG_Six_Agent_Synchrony_Method_Installer_Prompt_v1.0.0.md','99ffd2716cfa/AGNG_Six_Agent_Synchrony_Universal_Adoption_Prompt_v1.0.0.md',
 '99ffd2716cfa/AGNG_Sector9_Identical_Owner_Prompt_v1.0.0.md','99ffd2716cfa/AGNG_Sector11_Identical_Owner_Prompt_v1.0.0.md','99ffd2716cfa/AEN_Critical_Map_Identical_Owner_Prompt_v1.0.0.md',
 '99ffd2716cfa/AGNG_Inbox_Symphony_Identical_Owner_Prompt_v1.0.0.md','99ffd2716cfa/AGNG_Inbox_Symphony_Universal_Lane_Adoption_Prompt_v1.0.0.md',
 '4e6b8f10535a/AGNG_Tree3_Topology.png','4e6b8f10535a/tree_topology_notes.txt','49117e28927e/Phenomenological_Differential_Topologics_Regex_Guide.md']:
    copyp(f,'topologies', sub='owner-prompts-and-maps/'+os.path.basename(f))
# OPERATIONS AND MODELS
copyp('49117e28927e','operations-and-models', sub='49117e28927e-owner-contracts-and-work-orders')
for d in ['99ffd2716cfa/agng-sector10-computer-use-custody-v1.0.0','99ffd2716cfa/agng-sector10-10-24gb-unified-memory-recalibration-v1.0.0','99ffd2716cfa/agng-sector12-regex-astsp-sse-v1.0.0',
 '99ffd2716cfa/agng-sector13-g-rag-op-v1.0.0','99ffd2716cfa/agng-sector13-g-rag-op-constitutional-v2.0.0','99ffd2716cfa/agng-sector13-rase-use-prompts-series001-v1.0.0','99ffd2716cfa/agng-sector13a-rldlomlan-generation-routing-addendum-v1.0.0',
 '99ffd2716cfa/agng-sector13b-corpus-epistemics-resource-governance-v1.0.0','99ffd2716cfa/agng-sector14-local-tee-v1.0.0','99ffd2716cfa/agng-sector14-2-aporia-resolution-charter-v1.0.0','99ffd2716cfa/agng-sector16-exhaustive-open-edge-closure-v1.0.0',
 '99ffd2716cfa/agng-c0-owner-mobile-auth-bridge-v1.1.0','99ffd2716cfa/agng-c0-owner-mobile-executive-bridge-v2.0.0',
 '49117e28927e/AGNG_ROOT_AGNOSTIC_PEACH_INBOX_WATCHER_v1','49117e28927e/AGNG_ROOT_AGNOSTIC_PEACH_INBOX_WATCHER_v1_1','49117e28927e/AGNG_ROOT_DESCENDANT_PEACH_INBOX_WATCHER_v1_2',
 '49117e28927e/C0_MODUS_OPERANDI_COVERAGE_TO_CLOSURE_v1','49117e28927e/AGNG_Claude_Codex_Bridge_Package']:
    copyp(d,'operations-and-models')
for f in sorted(os.listdir(S+'/99ffd2716cfa')):
    if os.path.isfile(S+'/99ffd2716cfa/'+f) and (f.endswith('.md') or f.endswith('.json') or 'SHA256' in f):
        copyp('99ffd2716cfa/'+f,'operations-and-models', sub='99ffd2716cfa-owner-prompts-and-receipts/'+f)
copyp('58af9bfb4a33','operations-and-models', sub='58af9bfb4a33-provider-rotation-handoff')
# WORKING WITH EDGAR
for f,sub in [('49117e28927e/C0_MODUS_OPERANDI_COVERAGE_TO_CLOSURE_v1/Owner_Corrections_One_for_One_Coverage_Matrix.v1.md','Owner_Corrections_One_for_One_Coverage_Matrix.v1.md'),
 ('49117e28927e/C0_MODUS_OPERANDI_COVERAGE_TO_CLOSURE_v1/C0_Canonical_Modus_Operandi_Coverage_to_Closure_Workflow_with_A1_PEACH.v1.md','C0_Canonical_Modus_Operandi_Coverage_to_Closure_Workflow_with_A1_PEACH.v1.md'),
 ('6aba0d16a324/anima_delivery/ANIMA_MASTER_TASKS.md','ANIMA_MASTER_TASKS.md'),('6aba0d16a324/anima_delivery/ANIMA_SOURCE_INDEX.md','ANIMA_SOURCE_INDEX.md'),
 ('aff6514d6e2f/calls/Reasoning-call-transcript-2026-12-13.md','Reasoning-call-transcript-2026-12-13-Holderlin-Studio-handoff.md'),
 ("unpacked/CHATGPT VM as of 12-18-26 2/Edgars Workspace Manifest.md",'Edgars-Workspace-Manifest.md')]:
    if f.startswith('unpacked/'):
        src=os.path.join(B,f); dst=os.path.join(C,'working-with-edgar',sub); os.makedirs(os.path.dirname(dst),exist_ok=True)
        if not os.path.exists(dst): shutil.copy2(src,dst)
    else: copyp(f,'working-with-edgar',sub=sub)
copyp('6aba0d16a324/anima_delivery','working-with-edgar', sub='anima_delivery')
# CONTEXT AND REFERENCE
for d in ['49117e28927e/corpus17_analysis','49117e28927e/seed_analysis','49117e28927e/seed_extracted','38f72ad72673/agng_work','38f72ad72673/AGNG_DIALOGUE_ADDENDUM_2026-11-22','38f72ad72673/AGNG_DIALOGUE_READING_2026-11-22',
 '2ad1ab77405d/AGNG2_TET_HOLO','b28762da8ba4/chapters','98f24126f055','6aba0d16a324/anima_recovered_sources','a2a0e3dfebf5']:
    copyp(d,'context-and-reference')
for f in ['49117e28927e/AGNG_Seed_Corpus_Terminology_Addendum_Report.v1.md','49117e28927e/AGNG_Seed_Corpus_Terminology_Addendum_Terms.v1.txt','49117e28927e/Phenomenological_Differential_Topologics_Terms.txt']:
    copyp(f,'context-and-reference', sub=os.path.basename(f))
for f in sorted(os.listdir(S)):
    if os.path.isfile(S+'/'+f): copyp(f,'context-and-reference', sub='scratch-root/'+f)
# SCRIPTS AND TOOLS
for dp,dn,fn in os.walk(S):
    if skip_dir(dp+'/'): dn[:]=[]; continue
    for f in fn:
        if f.endswith(('.py','.mjs','.sh','.js','.cjs')) and not f.endswith('.min.js'):
            s=os.path.join(dp,f); r=os.path.relpath(s,S)
            if '/tmp/' in '/'+r: continue
            copyf(s, os.path.join(C,'scripts-and-tools', r.replace('/','__') if r.count('/')==0 else os.path.dirname(r).split('/')[0]+'/'+r.split('/',1)[1]))
print('excluded-secret-pattern files:', sorted(set(excluded)))
