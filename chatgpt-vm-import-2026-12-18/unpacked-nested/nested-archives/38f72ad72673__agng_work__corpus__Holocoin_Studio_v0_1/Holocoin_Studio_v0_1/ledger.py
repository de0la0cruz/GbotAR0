"""Holocoin v0.1: a single-operator, hash-linked DEMO ledger.

No distributed consensus, signatures, real assets, encryption, or mining.
All amounts are integer demo units. Data is stored locally in plaintext.
"""
from __future__ import annotations
import hashlib
from contextlib import contextmanager
import json
import os
from pathlib import Path
import re
import sqlite3
import time
import uuid

VERSION = '0.1.0'
NETWORK = 'holocoin-local-demo-v1'
SCHEMA = 'holocoin.snapshot/1'
ZERO = '0' * 64
ALLOCATION = {'studio': 1000, 'workshop': 0, 'commons': 0}
MAX_BLOCKS = 1000
MAX_EXPORT = 8 * 1024 * 1024
HEX = re.compile(r'^[0-9a-f]{64}$')

class LedgerError(ValueError):
    pass

def canonical(value) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(',', ':'), ensure_ascii=True, allow_nan=False).encode('ascii')

def digest(domain: bytes, value) -> str:
    return hashlib.sha256(domain + canonical(value)).hexdigest()

def strict_loads(data):
    def pairs(items):
        out = {}
        for k, v in items:
            if k in out:
                raise LedgerError('Duplicate JSON field.')
            out[k] = v
        return out
    def bad_number(value):
        raise LedgerError('Nonfinite number is not allowed.')
    try:
        return json.loads(data, object_pairs_hook=pairs, parse_constant=bad_number)
    except (ValueError, UnicodeError, RecursionError) as exc:
        raise LedgerError('Invalid JSON data.') from exc

def exact(obj, keys):
    if type(obj) is not dict or set(obj) != set(keys):
        raise LedgerError('Unexpected or missing fields.')

def integer(value, low=0, high=2**53 - 1):
    if type(value) is not int or not low <= value <= high:
        raise LedgerError('Expected a bounded integer, not a float or boolean.')
    return value

def text(value, maximum):
    if type(value) is not str or len(value) > maximum or any(ord(c) < 32 for c in value):
        raise LedgerError('Invalid or oversized text.')
    return value

def uuid_text(value):
    if type(value) is not str:
        raise LedgerError('Invalid operation identity.')
    try:
        if str(uuid.UUID(value)) != value:
            raise ValueError()
    except ValueError as exc:
        raise LedgerError('Invalid operation identity.') from exc
    return value

def hash_text(value):
    if type(value) is not str or not HEX.fullmatch(value):
        raise LedgerError('Expected a lowercase SHA-256 digest.')
    return value

def tx_hash(chain_id, op_id, event):
    return digest(b'HOLOCOIN_TX_V1\0', {'chain_id': chain_id, 'operation_id': op_id, 'event': event})

def merkle_root(hashes):
    if not hashes:
        raise LedgerError('A block must contain an event.')
    nodes = [bytes.fromhex(hash_text(x)) for x in hashes]
    while len(nodes) > 1:
        if len(nodes) % 2:
            nodes.append(nodes[-1])
        nodes = [hashlib.sha256(b'HOLOCOIN_NODE_V1\0' + nodes[i] + nodes[i+1]).digest()
                 for i in range(0, len(nodes), 2)]
    return nodes[0].hex()

def make_block(chain_id, height, previous, op_id, events, timestamp):
    txs = [{'id': tx_hash(chain_id, op_id, event), 'event': event} for event in events]
    body = {'version': 1, 'network': NETWORK, 'chain_id': chain_id, 'height': height,
            'timestamp_ms': timestamp, 'previous_hash': previous, 'operation_id': op_id,
            'transactions': txs, 'merkle_root': merkle_root([t['id'] for t in txs])}
    return {**body, 'hash': digest(b'HOLOCOIN_BLOCK_V1\0', body)}

def apply_event(event, balances, nonces):
    if type(event) is not dict:
        raise LedgerError('An event must be an object.')
    if event.get('type') == 'transfer':
        exact(event, ['type', 'from', 'to', 'amount', 'nonce', 'memo'])
        src, dst = event['from'], event['to']
        if type(src) is not str or type(dst) is not str or src not in balances or dst not in balances or src == dst:
            raise LedgerError('Select two different demo accounts.')
        amount = integer(event['amount'], 1, 1000)
        integer(event['nonce'], 1)
        text(event['memo'], 180)
        if event['nonce'] != nonces[src] + 1:
            raise LedgerError('Account nonce is stale or out of sequence; reload state.')
        if balances[src] < amount:
            raise LedgerError('Insufficient demo balance.')
        balances[src] -= amount
        balances[dst] += amount
        nonces[src] = event['nonce']
    elif event.get('type') == 'receipt':
        exact(event, ['type', 'sha256', 'byte_length', 'label', 'evidence'])
        hash_text(event['sha256'])
        integer(event['byte_length'], 0, 25 * 1024 * 1024)
        text(event['label'], 96)
        if event['evidence'] not in ('unreviewed', 'source-copy', 'generated-draft'):
            raise LedgerError('Unknown descriptive evidence label.')
    else:
        raise LedgerError('Unsupported event type.')

def validate_snapshot(snapshot, checkpoint=None):
    exact(snapshot, ['schema', 'network', 'chain_id', 'blocks'])
    if snapshot['schema'] != SCHEMA or snapshot['network'] != NETWORK:
        raise LedgerError('This is not a Holocoin local-demo snapshot.')
    cid = uuid_text(snapshot['chain_id'])
    blocks = snapshot['blocks']
    if type(blocks) is not list or not 1 <= len(blocks) <= MAX_BLOCKS:
        raise LedgerError('Invalid block count.')
    balances, nonces = dict(ALLOCATION), {k: 0 for k in ALLOCATION}
    operations, transaction_ids = set(), set()
    previous, prior_time = ZERO, -1
    receipts, transfers = 0, 0
    for height, b in enumerate(blocks):
        exact(b, ['version', 'network', 'chain_id', 'height', 'timestamp_ms', 'previous_hash',
                  'operation_id', 'transactions', 'merkle_root', 'hash'])
        if type(b['version']) is not int or b['version'] != 1 or b['network'] != NETWORK or b['chain_id'] != cid:
            raise LedgerError('Block version or chain identity mismatch.')
        integer(b['height'])
        if b['height'] != height or b['previous_hash'] != previous:
            raise LedgerError('Block order or previous-hash mismatch.')
        now = integer(b['timestamp_ms'])
        if now <= prior_time:
            raise LedgerError('Timestamps are not strictly increasing local claims.')
        op = uuid_text(b['operation_id'])
        if op in operations:
            raise LedgerError('Repeated operation identity.')
        operations.add(op)
        txs = b['transactions']
        if type(txs) is not list or not 1 <= len(txs) <= 8:
            raise LedgerError('Invalid event count.')
        for t in txs:
            exact(t, ['id', 'event'])
            hash_text(t['id'])
            if t['id'] != tx_hash(cid, op, t['event']) or t['id'] in transaction_ids:
                raise LedgerError('Event fingerprint mismatch or duplicate.')
            transaction_ids.add(t['id'])
            event = t['event']
            if height == 0:
                exact(event, ['type', 'allocations', 'notice'])
                exact(event['allocations'], ALLOCATION)
                for value in event['allocations'].values():
                    integer(value, 0, 1000)
                if len(txs) != 1 or event != {'type': 'genesis', 'allocations': ALLOCATION, 'notice': 'DEMO ONLY — NO MONETARY VALUE'}:
                    raise LedgerError('Invalid genesis allocation.')
            else:
                apply_event(event, balances, nonces)
                receipts += event['type'] == 'receipt'
                transfers += event['type'] == 'transfer'
        if b['merkle_root'] != merkle_root([t['id'] for t in txs]):
            raise LedgerError('Merkle root mismatch.')
        body = {k: v for k, v in b.items() if k != 'hash'}
        if b['hash'] != digest(b'HOLOCOIN_BLOCK_V1\0', body):
            raise LedgerError('Block fingerprint mismatch.')
        hash_text(b['hash'])
        if sum(balances.values()) != 1000 or any(v < 0 for v in balances.values()):
            raise LedgerError('Demo-supply invariant failed.')
        previous, prior_time = b['hash'], now
    if checkpoint is not None:
        exact(checkpoint, ['schema', 'network', 'chain_id', 'height', 'hash'])
        integer(checkpoint['height'])
        if checkpoint['schema'] != 'holocoin.checkpoint/1' or checkpoint['network'] != NETWORK or checkpoint['chain_id'] != cid:
            raise LedgerError('Checkpoint belongs to a different chain or format.')
        h = checkpoint['height']
        if h >= len(blocks) or blocks[h]['hash'] != checkpoint['hash']:
            raise LedgerError('Snapshot does not extend the supplied checkpoint.')
    return {'valid': True, 'chain_id': cid, 'height': len(blocks)-1, 'blocks': len(blocks),
            'head_hash': previous, 'supply': 1000, 'balances': balances, 'nonces': nonces,
            'receipts': receipts, 'transfers': transfers, 'checkpoint_checked': checkpoint is not None}

class Ledger:
    def __init__(self, path):
        self.path = Path(path)
        if self.path.is_symlink():
            raise LedgerError('Refusing a symlink database.')
        self.path.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
        with self.connect() as c:
            c.execute('CREATE TABLE IF NOT EXISTS blocks (height INTEGER PRIMARY KEY, body TEXT NOT NULL)')
            c.commit()
        os.chmod(self.path, 0o600)

    @contextmanager
    def connect(self):
        c = sqlite3.connect(self.path, timeout=5)
        try:
            c.execute('PRAGMA synchronous=FULL')
            with c:
                yield c
        finally:
            c.close()

    def _snapshot(self, c):
        rows = c.execute('SELECT height, body FROM blocks ORDER BY height LIMIT ?', (MAX_BLOCKS + 1,)).fetchall()
        if len(rows) > MAX_BLOCKS:
            raise LedgerError('Stored ledger exceeds the prototype block limit.')
        if not rows:
            return None
        blocks = []
        for i, (h, data) in enumerate(rows):
            if h != i:
                raise LedgerError('Stored sequence has gaps.')
            block = strict_loads(data)
            if type(block) is not dict or 'chain_id' not in block:
                raise LedgerError('Stored block is malformed.')
            blocks.append(block)
        return {'schema': SCHEMA, 'network': NETWORK, 'chain_id': blocks[0]['chain_id'], 'blocks': blocks}

    def initialize(self):
        with self.connect() as c:
            c.execute('BEGIN IMMEDIATE')
            if self._snapshot(c) is not None:
                raise LedgerError('This ledger is already initialized; no reset was performed.')
            cid = str(uuid.uuid4())
            b = make_block(cid, 0, ZERO, str(uuid.uuid4()),
                           [{'type': 'genesis', 'allocations': dict(ALLOCATION), 'notice': 'DEMO ONLY — NO MONETARY VALUE'}],
                           int(time.time() * 1000))
            c.execute('INSERT INTO blocks VALUES (?,?)', (0, canonical(b).decode()))
            c.commit()
        return b

    def export(self):
        with self.connect() as c:
            snapshot = self._snapshot(c)
        if snapshot is None:
            raise LedgerError('Initialize the demo ledger first.')
        validate_snapshot(snapshot)
        return snapshot

    def state(self):
        with self.connect() as c:
            snapshot = self._snapshot(c)
        if snapshot is None:
            return {'initialized': False, 'valid': True, 'network': NETWORK, 'supply': 0, 'balances': {}, 'nonces': {}, 'blocks': []}
        v = validate_snapshot(snapshot)
        return {**v, 'initialized': True, 'network': NETWORK, 'block_count': len(snapshot['blocks']), 'blocks': snapshot['blocks'][-80:]}

    def append(self, op_id, events):
        uuid_text(op_id)
        if type(events) is not list or not 1 <= len(events) <= 8:
            raise LedgerError('Supply one to eight events.')
        with self.connect() as c:
            c.execute('BEGIN IMMEDIATE')
            s = self._snapshot(c)
            if s is None:
                raise LedgerError('Initialize the demo ledger first.')
            v = validate_snapshot(s)
            for block in s['blocks']:
                if block['operation_id'] == op_id:
                    old = [t['event'] for t in block['transactions']]
                    if canonical(old) == canonical(events):
                        return {'block': block, 'replayed': True}
                    raise LedgerError('Operation identity reused with a different payload.')
            if len(s['blocks']) >= MAX_BLOCKS:
                raise LedgerError('This prototype is limited to 1,000 blocks. Export and stop.')
            balances, nonces = dict(v['balances']), dict(v['nonces'])
            for e in events:
                apply_event(e, balances, nonces)
            last = s['blocks'][-1]
            b = make_block(s['chain_id'], len(s['blocks']), last['hash'], op_id, events,
                           max(int(time.time() * 1000), last['timestamp_ms'] + 1))
            s['blocks'].append(b)
            validate_snapshot(s)
            c.execute('INSERT INTO blocks VALUES (?,?)', (b['height'], canonical(b).decode()))
            c.commit()
            return {'block': b, 'replayed': False}

    def checkpoint(self):
        s = self.export()
        b = s['blocks'][-1]
        return {'schema': 'holocoin.checkpoint/1', 'network': NETWORK, 'chain_id': s['chain_id'], 'height': b['height'], 'hash': b['hash']}
