#!/usr/bin/env python3
"""Copy this encrypted app package into an existing, explicitly chosen local root.
Dry run by default. Never deletes, overwrites, invokes SSH, or modifies SOURCE.
This copies only the app snapshot, not an inaccessible Mini corpus.
"""
from __future__ import annotations
import argparse, hashlib, json, shutil
from pathlib import Path
from datetime import datetime, timezone

def sha(path: Path) -> str:
    h=hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda:f.read(1024*1024),b''):h.update(block)
    return h.hexdigest()

def main() -> None:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--destination',action='append',required=True,help='Existing local destination root; repeat for multiple roots.')
    parser.add_argument('--apply',action='store_true',help='Actually copy, after reviewing a dry run.')
    args=parser.parse_args()
    app=Path(__file__).resolve().parent
    manifest_path=app/'APP_MANIFEST.json'
    manifest=json.loads(manifest_path.read_text('utf-8'))
    entries=manifest['files']
    for e in entries:
        rel=Path(e['path'])
        if rel.is_absolute() or '..' in rel.parts:raise SystemExit('Unsafe manifest path.')
        p=app/rel
        if p.is_symlink() or not p.is_file() or p.stat().st_size!=e['bytes'] or sha(p)!=e['sha256']:
            raise SystemExit('Package verification failed: '+str(rel))
    suffix=datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')
    targets=[]
    for text in args.destination:
        candidate=Path(text).expanduser()
        if not candidate.is_dir():raise SystemExit('Destination root does not exist: '+str(candidate))
        dest=candidate.resolve()
        if any(p.casefold() in {'source','sources'} or p.casefold().endswith(' source') for p in dest.parts):
            raise SystemExit('Refusing to place an application inside a SOURCE directory.')
        if dest==app or app in dest.parents:raise SystemExit('Destination cannot be inside this package.')
        target=dest/('AGNG_Magic_v0_2_'+suffix)
        if target.exists():raise SystemExit('Destination already exists; no overwrite permitted.')
        targets.append(target)
    print('Source package hashes verified. Mode: '+('APPLY' if args.apply else 'DRY RUN'))
    for t in targets:print('New copy: '+str(t))
    if not args.apply:
        print('No files written. Add --apply only after verifying the destinations.');return
    for target in targets:
        target.mkdir(exist_ok=False)
        for e in entries:
            src=app/e['path'];dst=target/e['path'];dst.parent.mkdir(parents=True,exist_ok=True)
            shutil.copy2(src,dst)
            if dst.stat().st_size!=e['bytes'] or sha(dst)!=e['sha256']:
                raise SystemExit('Readback mismatch; partial destination retained for inspection: '+str(dst))
        shutil.copy2(manifest_path,target/'APP_MANIFEST.json')
        if sha(manifest_path)!=sha(target/'APP_MANIFEST.json'):raise SystemExit('Manifest readback mismatch.')
        receipt={'operation':'local_copy_only','created_utc':datetime.now(timezone.utc).isoformat(),'files_matched':len(entries),'source_manifest_sha256':sha(manifest_path),'remote_icloud_sync':'NOT_VERIFIED','canonical_admission':'NOT_PERFORMED','mini_studio_transfer':'not inferred from a local copy'}
        (target/'LOCAL_COPY_RECEIPT.json').write_text(json.dumps(receipt,indent=2),'utf-8')
        print('Local copy verified: '+str(target))
if __name__=='__main__':main()
