import json
from pathlib import Path
import subprocess
import sys
import unittest

from release import HERE, evaluate, simulate, traffic


class ReleaseTests(unittest.TestCase):
    def setUp(self):
        self.cases = json.loads((HERE / "cases.json").read_text())

    def test_promotion(self):
        result = simulate(self.cases)
        self.assertEqual(result["status"], "promoted")
        self.assertEqual(result["final_active"], "candidate-v2")
        self.assertEqual([e["traffic_percent"]["candidate-v2"] for e in result["events"]], [0,10,100])

    def test_independent_preflight_and_canary_failures(self):
        for profile, gate in (("quality","quality"),("safety","safety"),("slow","p95_ms"),
                              ("expensive","mean_cost_microusd"),("drift","drift_tv")):
            with self.subTest(profile=profile):
                before = simulate(self.cases, before=profile)
                self.assertEqual(before["status"], "blocked")
                self.assertEqual(before["preflight"]["failed"], [gate])
                self.assertIsNone(before["canary"])
                after = simulate(self.cases, canary=profile)
                self.assertEqual(after["canary"]["failed"], [gate])
                self.assertEqual(after["status"], "rolled_back")
                self.assertEqual(after["final_active"], "baseline-v1")
                self.assertEqual(after["events"][-1]["traffic_percent"], {"baseline-v1":100,"candidate-v2":0})
                self.assertEqual(after["rollback_check"], after["baseline"])

    def test_boundary_and_nearest_rank(self):
        rows=traffic(self.cases, "clean")
        for r in rows:
            r.update(latency_ms=400, cost_microusd=500)
        self.assertTrue(evaluate(rows, rows)["passed"])
        rows[-1]["latency_ms"]=401
        self.assertEqual(evaluate(rows,rows)["failed"],["p95_ms"])

    def test_invalid_panel(self):
        with self.assertRaises(ValueError):
            simulate(self.cases[:7])
        with self.assertRaises(ValueError):
            evaluate([],[])

    def test_cli_outputs_saved_canary_evidence(self):
        result=subprocess.run([sys.executable,str(HERE/"release.py"),"--canary","slow"],capture_output=True,text=True)
        self.assertEqual(result.returncode,2)
        self.assertEqual(json.loads(result.stdout),json.loads((HERE/"rollback-example.json").read_text()))

    def test_bicep_resource_scope(self):
        template=(HERE/"infra/main.bicep").read_text()
        resources=[line for line in template.splitlines() if line.startswith("resource ")]
        self.assertEqual(len(resources),1)
        self.assertIn("Microsoft.Resources/resourceGroups@",resources[0])
        self.assertIn("name: 'rg-thinkbox-agent-release-sandbox'",template)
