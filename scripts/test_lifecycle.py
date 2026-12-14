import json
import shutil
import tempfile
import unittest
from pathlib import Path
from lifecycle import ROOT, validate


class Lifecycle(unittest.TestCase):
    def setUp(self):
        work = tempfile.TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.lab = Path(work.name).resolve() / 'Agent-Release-Sandbox'
        shutil.copytree(ROOT/'AI Projects'/self.lab.name, self.lab)
        self.file = self.lab/'lifecycle.json'
        self.data = json.loads(self.file.read_text())

    def blocked(self):
        self.file.write_text(json.dumps(self.data))
        with self.assertRaises((ValueError,KeyError, OSError)):
            validate(self.lab)

    def test_valid(self):
        validate(self.lab)

    def test_each_phase_and_agent_control(self):
        for key in ('mobilise','govern','prototype','deploy','optimise','versions','agentops','monitoring'):
            with self.subTest(key=key):
                v=self.data.pop(key)
                self.blocked()
                self.data[key]=v

    def test_each_signal(self):
        for key in list(self.data['monitoring']):
            with self.subTest(key=key):
                v=self.data['monitoring'].pop(key)
                self.blocked()
                self.data['monitoring'][key]=v

    def test_no_downgrade(self):
        self.data['kind']='software'
        self.blocked()

    def test_no_self_approval(self):
        self.data['release']='approved'
        self.blocked()

    def test_tamper(self):
        (self.lab/'release.py').write_text('changed')
        self.blocked()

    def test_drift_test_removed(self):
        (self.lab/'test_operations.py').unlink()
        self.blocked()

    def test_incomplete_layout(self):
        (self.lab/'README.md').write_text('Only a title')
        self.blocked()

    def test_forged_rollback(self):
        import hashlib
        p=self.lab/'rollback-example.json'
        e=json.loads(p.read_text())
        e['rollback_check']['metrics']['p95_ms']=999
        p.write_text(json.dumps(e))
        self.data['artifacts']['evidence']['sha256']=hashlib.sha256(p.read_bytes()).hexdigest()
        self.blocked()


if __name__ == '__main__':
    unittest.main()
