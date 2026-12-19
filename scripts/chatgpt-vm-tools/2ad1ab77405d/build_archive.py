from pathlib import Path
import json, base64, hashlib, secrets, zipfile, mimetypes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

ROOT=Path(__file__).parent
APP=ROOT/'AGNG2_TET_HOLO'
APP.mkdir(exist_ok=True)
lookup={}
def visit(x):
    if isinstance(x,dict):
        if 'library_file_id' in x and 'name' in x: lookup[x['name']]=x
        for v in x.values(): visit(v)
    elif isinstance(x,list):
        for v in x: visit(v)
visit(json.loads((ROOT/'source_search_metadata.json').read_text()))
docs=[]
def add(name,data,origin,extra=None):
    mime=mimetypes.guess_type(name)[0] or 'application/octet-stream'
    try: text=data.decode('utf-8') if Path(name).suffix.lower() in ['.txt','.md','.json','.html','.sha256','.csv'] else ''
    except UnicodeDecodeError: text=''
    d=dict(id='src-'+str(len(docs)+1).zfill(3),title=name,text=text,origin=origin,sha256=hashlib.sha256(data).hexdigest(),bytesBase64=base64.b64encode(data).decode(),mime=mime,size=len(data))
    if extra:d.update(extra)
    docs.append(d)
for p in sorted((ROOT/'chat_sources').glob('*.txt')):
    add(p.name,p.read_bytes(),'User-supplied conversation manuscript, October 13, 2026',{'fidelity':'Wording transcribed from visible chat; LF and tab-separated tables normalized; original message bytes unavailable.'})
for p in sorted((ROOT/'source_downloads').iterdir()):
    if not p.is_file():continue
    m=lookup.get(p.name,{})
    add(p.name,p.read_bytes(),'Retrieved Library copy',{'library_file_id':m.get('library_file_id'),'version_id':m.get('version_id')})
    if p.suffix=='.zip':
        with zipfile.ZipFile(p) as z:
            for info in z.infolist():
                if info.is_dir():continue
                if info.file_size>20_000_000:raise ValueError('Oversized archive member')
                add(info.filename,z.read(info),'Archive member of '+p.name,{'container_sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
scope='Partial source collection: 17 retrieved Library files, 10 readable archive members, and 2 conversation manuscripts. Includes versioned duplicates. This is not the full Mini/iCloud AGNG2 corpus. Device transfer and iCloud upload are pending access.'
payload={'version':1,'scope':scope,'documents':docs,'created':'2026-10-29','status':'noncanonical portable archive','manuscript_provenance':json.loads((ROOT/'chat_sources_metadata.json').read_text())}
raw=json.dumps(payload,ensure_ascii=False,separators=(',',':')).encode()
def encrypt(phrase):
    salt=secrets.token_bytes(16);iv=secrets.token_bytes(12)
    key=PBKDF2HMAC(algorithm=hashes.SHA256(),length=32,salt=salt,iterations=310000).derive(phrase.encode())
    cipher=AESGCM(key).encrypt(iv,raw,None)
    assert AESGCM(key).decrypt(iv,cipher,None)==raw
    try:AESGCM(key).decrypt(iv,cipher[:-1]+bytes([cipher[-1]^1]),None)
    except Exception:pass
    else:raise AssertionError('Tamper rejection failed')
    return {'format':'AGNG-TET-VAULT-1','kdf':'PBKDF2-SHA256','iterations':310000,'salt':base64.b64encode(salt).decode(),'iv':base64.b64encode(iv).decode(),'ciphertext':base64.b64encode(cipher).decode()}
phrase=secrets.token_urlsafe(32)
(ROOT/'AGNG2_TET_HOLO_Unlock_Key.txt').write_text(phrase+'\n')
(ROOT/'AGNG2_TET_HOLO_Unlock_Key.txt').chmod(0o600)
vault=encrypt(phrase)
(APP/'vault.js').write_text('window.AGNG_VAULT = '+json.dumps(vault,separators=(',',':'))+';\n')
(APP/'archive.agng-vault.json').write_text(json.dumps(vault,separators=(',',':'))+'\n')
# Separate QA copy uses a test-only passphrase; it is never included in the deliverable.
test=encrypt('qa-only-archive-test-2026')
(ROOT/'qa-vault.js').write_text('window.AGNG_VAULT = '+json.dumps(test,separators=(',',':'))+';\n')
(ROOT/'build_stats.json').write_text(json.dumps({'documents':len(docs),'source_bytes':sum(d['size'] for d in docs),'unique_content_hashes':len(set(d['sha256'] for d in docs)),'payload_bytes':len(raw),'library_files':17,'archive_members':10,'chat_manuscripts':2,'crypto_roundtrip':True,'tamper_rejection':True},indent=2))
print((ROOT/'build_stats.json').read_text())
