#!/usr/bin/env python3
"""Verify the append-only Cosmos receipt chain. Prints VALID or the first broken height."""
import json, hashlib, sys
path = sys.argv[1] if len(sys.argv) > 1 else __file__.rsplit('/', 1)[0] + "/receipts-cosmos.jsonl"
prev = "0" * 64; n = 0
for i, line in enumerate(open(path, encoding="utf-8")):
    if not line.strip():
        continue
    b = json.loads(line); h = b.pop("block_hash")
    calc = hashlib.sha256(json.dumps(b, sort_keys=True, separators=(',', ':'), ensure_ascii=False).encode()).hexdigest()
    if b["prev_hash"] != prev or calc != h or b["height"] != i:
        print("BROKEN at height", i); sys.exit(1)
    prev = h; n += 1
print("VALID", n, "block(s); tip", prev)
