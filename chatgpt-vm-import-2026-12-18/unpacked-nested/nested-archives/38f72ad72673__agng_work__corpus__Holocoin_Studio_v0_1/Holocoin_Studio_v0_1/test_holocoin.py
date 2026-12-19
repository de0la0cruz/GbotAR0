import copy
import json
from pathlib import Path
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from unittest import mock
import uuid
import http.client
import threading
from ledger import *
import studio


def transfer(amount=25, nonce=1, src='studio', dst='commons', memo='test'):
    return {'type':'transfer', 'from':src, 'to':dst, 'amount':amount, 'nonce':nonce, 'memo':memo}

def receipt():
    return {'type':'receipt','sha256':hashlib.sha256(b'example').hexdigest(),'byte_length':7,'label':'example','evidence':'generated-draft'}

class Core(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.l=Ledger(Path(self.tmp.name)/'data'/'ledger.sqlite3'); self.l.initialize()
    def tearDown(self): self.tmp.cleanup()
    def bad(self, s):
        with self.assertRaises(LedgerError): validate_snapshot(s)
    def test_genesis(self): self.assertEqual(self.l.state()['balances'],ALLOCATION)
    def test_transfer(self):
        self.l.append(str(uuid.uuid4()),[transfer()]);self.assertEqual(self.l.state()['balances']['commons'],25)
    def test_receipt(self):
        self.l.append(str(uuid.uuid4()),[receipt()]); self.assertEqual(self.l.state()['receipts'],1)
    def test_atomic_batch(self):
        self.l.append(str(uuid.uuid4()),[transfer(),receipt()]);self.assertEqual(self.l.state()['transfers'],1)
    def test_batch_failure_rolls_back(self):
        with self.assertRaises(LedgerError):self.l.append(str(uuid.uuid4()),[transfer(),transfer(1000,2)])
        self.assertEqual(self.l.state()['balances'], ALLOCATION)
    def test_overspend(self):
        with self.assertRaises(LedgerError):self.l.append(str(uuid.uuid4()),[transfer(1,1,'commons','studio')])
    def test_negative_amount(self):
        with self.assertRaises(LedgerError):self.l.append(str(uuid.uuid4()),[transfer(-1)])
    def test_boolean_amount(self):
        with self.assertRaises(LedgerError):self.l.append(str(uuid.uuid4()),[transfer(True)])
    def test_float_amount(self):
        with self.assertRaises(LedgerError):self.l.append(str(uuid.uuid4()),[transfer(1.5)])
    def test_bad_account(self):
        with self.assertRaises(LedgerError):self.l.append(str(uuid.uuid4()),[transfer(src='external-wallet')])
    def test_self_transfer(self):
        with self.assertRaises(LedgerError):self.l.append(str(uuid.uuid4()),[transfer(dst='studio')])
    def test_nonce_replay(self):
        self.l.append(str(uuid.uuid4()),[transfer()])
        with self.assertRaises(LedgerError):self.l.append(str(uuid.uuid4()),[transfer()])
    def test_idempotency(self):
        op=str(uuid.uuid4());self.l.append(op,[transfer()]);r=self.l.append(op,[transfer()]);self.assertTrue(r['replayed']);self.assertEqual(self.l.state()['height'],1)
    def test_id_conflict(self):
        op=str(uuid.uuid4());self.l.append(op,[transfer()])
        with self.assertRaises(LedgerError):self.l.append(op,[transfer(50)])
    def test_tampered_amount(self):
        self.l.append(str(uuid.uuid4()),[transfer()]);s=self.l.export();s['blocks'][1]['transactions'][0]['event']['amount']=1;self.bad(s)
    def test_tampered_head(self):
        s=self.l.export();s['blocks'][0]['hash']='f'*64;self.bad(s)
    def test_prev_hash(self):
        self.l.append(str(uuid.uuid4()),[transfer()]);s=self.l.export();s['blocks'][1]['previous_hash']=ZERO;self.bad(s)
    def test_merkle_mismatch(self):
        s=self.l.export();s['blocks'][0]['merkle_root']=ZERO;self.bad(s)
    def test_merkle_multi_event(self):
        ids=[hashlib.sha256(bytes([i])).hexdigest() for i in range(3)];self.assertEqual(len(merkle_root(ids)),64);self.assertNotEqual(merkle_root(ids),merkle_root(ids[::-1]))
    def test_extra_field(self):
        s=self.l.export();s['hidden']='bad';self.bad(s)
    def test_snapshot_float_height(self):
        s=self.l.export();s['blocks'][0]['height']=0.0;self.bad(s)
    def test_checkpoint(self):
        cp=self.l.checkpoint();self.l.append(str(uuid.uuid4()),[transfer()]);self.assertTrue(validate_snapshot(self.l.export(),cp)['checkpoint_checked'])
    def test_truncation_checkpoint(self):
        self.l.append(str(uuid.uuid4()),[transfer()]);cp=self.l.checkpoint();s=self.l.export();s['blocks'].pop()
        with self.assertRaises(LedgerError):validate_snapshot(s,cp)
    def test_unanchored_rewrite_limitation(self):
        s=self.l.export();s['blocks'][0]['timestamp_ms']+=1
        b=s['blocks'][0];b['hash']=digest(b'HOLOCOIN_BLOCK_V1\0',{k:v for k,v in b.items() if k!='hash'})
        self.assertTrue(validate_snapshot(s)['valid']) # Demonstrates, does not conceal, operator-rewrite limitation.
    def test_tampered_db_blocks_writes(self):
        with self.l.connect() as c:c.execute('UPDATE blocks SET body=?',(json.dumps({'corrupted':True}),));c.commit()
        with self.assertRaises(LedgerError):self.l.append(str(uuid.uuid4()),[transfer()])
    def test_no_reset(self):
        with self.assertRaises(LedgerError):self.l.initialize()
    def test_persistence(self):
        self.l.append(str(uuid.uuid4()),[transfer()]);self.assertEqual(Ledger(self.l.path).state()['balances']['commons'],25)
    def test_concurrent_nonce(self):
        def go(_):
            try:self.l.append(str(uuid.uuid4()),[transfer(800)]);return True
            except LedgerError:return False
        with ThreadPoolExecutor(max_workers=2) as p:result=list(p.map(go,range(2)))
        self.assertEqual(sum(result),1);self.assertEqual(self.l.state()['balances']['studio'],200)
    def test_duplicate_json_fields(self):
        with self.assertRaises(LedgerError):strict_loads('{"a":1,"a":2}')
    def test_nan_json(self):
        with self.assertRaises(LedgerError):strict_loads('{"a":NaN}')
    def test_path_reference_not_allowed(self):
        r=receipt();r['path']='/private/source'
        with self.assertRaises(LedgerError):self.l.append(str(uuid.uuid4()),[r])
    def test_new_supply_rejected(self):
        with self.assertRaises(LedgerError):self.l.append(str(uuid.uuid4()),[{'type':'mint','amount':999}])

class Device(unittest.TestCase):
    def test_linux_refused(self):
        with mock.patch.object(studio.platform,'system',return_value='Linux'):
            with self.assertRaises(RuntimeError):studio.verify_studio()
    def test_mini_refused(self):
        p=mock.Mock(stdout=json.dumps({'SPHardwareDataType':[{'machine_name':'Mac mini'}]}))
        with mock.patch.object(studio.platform,'system',return_value='Darwin'),mock.patch.object(studio.subprocess,'run',return_value=p):
            with self.assertRaises(RuntimeError):studio.verify_studio()
    def test_studio_fixture(self):
        p=mock.Mock(stdout=json.dumps({'SPHardwareDataType':[{'machine_name':'Mac Studio','serial_number':'DO_NOT_LOG'}]}))
        with mock.patch.object(studio.platform,'system',return_value='Darwin'),mock.patch.object(studio.subprocess,'run',return_value=p):
            self.assertEqual(studio.verify_studio(),{'model':'Mac Studio','system':'macOS'})
    def test_unknown_device_refused(self):
        p=mock.Mock(stdout='{}')
        with mock.patch.object(studio.platform,'system',return_value='Darwin'),mock.patch.object(studio.subprocess,'run',return_value=p):
            with self.assertRaises(RuntimeError):studio.verify_studio()

class HTTP(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.l=Ledger(Path(self.tmp.name)/'l.sqlite');self.s=studio.create_server(self.l);self.thread=threading.Thread(target=self.s.serve_forever,daemon=True);self.thread.start()
    def tearDown(self):self.s.shutdown();self.s.server_close();self.thread.join();self.tmp.cleanup()
    def request(self,path='/api/state',method='GET',data=None,auth=True,origin=True,host=None):
        c=http.client.HTTPConnection(*self.s.server_address,timeout=3)
        headers={'Host':host or self.s.host_header}
        if auth:headers['Authorization']='Bearer '+self.s.token
        if origin:headers['Origin']=self.s.origin if origin is True else origin
        if data is not None:headers['Content-Type']='application/json'
        c.request(method,path,body=None if data is None else json.dumps(data),headers=headers);r=c.getresponse();body=r.read();status=r.status;c.close();return status,body
    def test_no_capability(self):self.assertEqual(self.request(auth=False)[0],401)
    def test_wrong_host(self):self.assertEqual(self.request(host='attacker.test')[0],403)
    def test_bad_origin(self):self.assertEqual(self.request(origin='https://attacker.test')[0],403)
    def test_write_needs_origin(self):self.assertEqual(self.request('/api/initialize','POST',{'confirm':'DEMO ONLY'},origin=False)[0],403)
    def test_initialize_api(self):self.assertEqual(self.request('/api/initialize','POST',{'confirm':'DEMO ONLY'})[0],201)
    def test_private_file_not_served(self):self.assertEqual(self.request('/ledger.sqlite')[0],404)
    def test_traversal_not_served(self):self.assertEqual(self.request('/../ledger.py')[0],404)
    def test_shell_not_exposed(self):self.assertEqual(self.request('/api/shell','POST',{})[0],404)
    def test_asset_and_csp(self):
        c=http.client.HTTPConnection(*self.s.server_address);c.request('GET','/',headers={'Host':self.s.host_header});r=c.getresponse();self.assertEqual(r.status,200);self.assertIn("default-src 'none'",r.getheader('Content-Security-Policy'));r.read();c.close()
    def test_network_bind(self):self.assertEqual(self.s.server_address[0],'127.0.0.1')
    def test_verify_does_not_import(self):
        self.l.initialize();s=self.l.export();status,body=self.request('/api/verify','POST',{'snapshot':s,'checkpoint':None});self.assertEqual(status,200);self.assertEqual(self.l.state()['height'],0)
    def test_receipt_no_raw_bytes(self):
        self.l.initialize();status,body=self.request('/api/append','POST',{'operation_id':str(uuid.uuid4()),'events':[receipt()]});self.assertEqual(status,200);self.assertNotIn('contents',self.l.export()['blocks'][-1]['transactions'][0]['event'])

if __name__=='__main__':unittest.main(verbosity=2)
