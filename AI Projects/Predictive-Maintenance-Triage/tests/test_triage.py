import json
import unittest

from triage import DEFAULT, assess, evaluate, run


class TriageTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(DEFAULT.read_text())

    def test_labelled_dispositions(self):
        for item in run(self.data):
            with self.subTest(alert=item["alert"]):
                self.assertEqual(item["state"], self.data["expected"][item["alert"]])
                if item["state"] != "draft_for_approval":
                    self.assertIsNone(item["draft"])

    def test_draft_requires_supervisor_and_links_both_sources(self):
        result = run(self.data)[0]
        self.assertEqual(result["draft"]["status"], "pending_human_approval")
        self.assertEqual(result["draft"]["approver_role"], "maintenance supervisor")
        self.assertEqual(result["evidence"]["maintenance"]["record"], "H01")
        self.assertEqual(result["evidence"]["inventory"]["kit"], "K01")

    def test_rerun_is_stable_and_nonmutating(self):
        snapshot = json.dumps(self.data)
        self.assertEqual(run(self.data), run(self.data))
        self.assertEqual(snapshot, json.dumps(self.data))

    def test_rejects_invalid_input_samples_and_stock(self):
        alert = self.data["alerts"][0].copy()
        for value in (True, -1, float("inf"), float("nan"), "6", None):
            alert["vibration_mm_s"] = [6, 7, value]
            self.assertEqual(assess(alert, {}, {})["state"], "unknown")
        alert["vibration_mm_s"] = [5, 5, 5]
        for value in (True, -1, None):
            self.assertEqual(assess(alert, self.data["maintenance"], {"K01": {"stock": value}})["state"], "unknown")

    def test_missing_order_field_holds_draft(self):
        del self.data["maintenance"]["M01"]["open_order"]
        self.assertEqual(run(self.data)[0]["state"], "unknown")

    def test_baseline_compares_identical_alerts(self):
        report = evaluate(self.data)
        self.assertEqual((report["before_correct"], report["after_correct"], report["total"]), (3, 8, 8))
