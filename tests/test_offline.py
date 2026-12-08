import json, tempfile, unittest, hashlib
from pathlib import Path
from tools.check_fixtures import check
from tools.check_qualification import evaluate, CATALOG
from tools.manifest import manifest

class OfflineTests(unittest.TestCase):
    def setUp(self):
        self.catalog=json.loads(CATALOG.read_text())
        self.record={'range_id':'synthetic','profile':'minimal','revision':'example','reviewer':'fixture-reviewer','review_decision':'ACCEPTED','results':[{'id':c['id'],'status':'PASS','evidence':['synthetic-reference']} for c in self.catalog]}
    def test_fixtures(self): self.assertEqual(sum(check().values()),4)
    def test_complete_record(self): self.assertEqual(evaluate(self.record,self.catalog),[])
    def test_failure_blocks(self):
        self.record['results'][2]['status']='FAIL'; self.assertTrue(evaluate(self.record,self.catalog))
    def test_missing_evidence(self):
        self.record['results'][0]['evidence']=[]; self.assertTrue(evaluate(self.record,self.catalog))
    def test_missing_id(self):
        self.record['results'].pop(); self.assertTrue(evaluate(self.record,self.catalog))
    def test_optional_na(self):
        r=self.record['results'][8]; r.update(status='N/A',notes='Snort absent',na_approved_by='reviewer'); self.assertEqual(evaluate(self.record,self.catalog),[])
    def test_mandatory_na(self):
        self.record['results'][0].update(status='N/A',notes='not done',na_approved_by='reviewer'); self.assertTrue(evaluate(self.record,self.catalog))
    def test_manifest(self):
        with tempfile.TemporaryDirectory() as d:
            Path(d,'fixture').write_bytes(b'abc'); self.assertEqual(manifest(d)[0]['sha256'],hashlib.sha256(b'abc').hexdigest())
    def test_duplicate_id(self):
        self.record['results'].append(self.record['results'][0]); self.assertTrue(evaluate(self.record,self.catalog))
    def test_pending_review(self):
        self.record['review_decision']='PENDING'; self.assertTrue(evaluate(self.record,self.catalog))
