#!/usr/bin/env python3
"""Offline structural verification. Does not establish authorship or canonicality."""
import argparse
from pathlib import Path
from ledger import MAX_EXPORT, LedgerError, strict_loads, validate_snapshot

p = argparse.ArgumentParser(description=__doc__)
p.add_argument('snapshot')
p.add_argument('--checkpoint', help='A previously preserved independent checkpoint')
a = p.parse_args()
try:
    path = Path(a.snapshot)
    if path.stat().st_size > MAX_EXPORT:
        raise LedgerError('Snapshot exceeds the 8 MiB verification limit.')
    snapshot = strict_loads(path.read_bytes())
    checkpoint = None
    if a.checkpoint:
        c = Path(a.checkpoint)
        if c.stat().st_size > 4096:
            raise LedgerError('Checkpoint is too large.')
        checkpoint = strict_loads(c.read_bytes())
    v = validate_snapshot(snapshot, checkpoint)
    print(f"VALID local-demo structure: {v['blocks']} blocks, {v['supply']} demo units")
    print('Head:', v['head_hash'])
    print('Checkpoint checked:', v['checkpoint_checked'])
    print('No distributed consensus, signed ownership, or trusted timestamp is established.')
except (OSError, LedgerError) as e:
    p.exit(1, str(e) + '\n')
