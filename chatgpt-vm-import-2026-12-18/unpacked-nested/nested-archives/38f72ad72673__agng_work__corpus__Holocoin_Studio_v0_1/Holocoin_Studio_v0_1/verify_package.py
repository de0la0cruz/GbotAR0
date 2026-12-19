#!/usr/bin/env python3
"""Check package payload bytes against its included (unsigned) manifest."""
import hashlib
import json
from pathlib import Path
import sys
root=Path(__file__).resolve().parent
try:
    m=json.loads((root/'MANIFEST.json').read_text('utf-8'))
    files=m['files']
    for item in files:
        relative=Path(item['path'])
        if relative.is_absolute() or '..' in relative.parts:
            raise ValueError('Unsafe manifest path.')
        p=root/relative
        if p.is_symlink() or not p.resolve().is_relative_to(root) or not p.is_file():
            raise ValueError('Unexpected package member.')
        data=p.read_bytes()
        if len(data)!=item['bytes'] or hashlib.sha256(data).hexdigest()!=item['sha256']:
            raise ValueError('Mismatch: '+str(relative))
    print(f"Verified {len(files)} listed payload files.")
    print('Unsigned manifest: byte integrity, not independent authenticity or security approval.')
except (ValueError,KeyError,TypeError,OSError) as e:
    print(str(e),file=sys.stderr);raise SystemExit(1)
