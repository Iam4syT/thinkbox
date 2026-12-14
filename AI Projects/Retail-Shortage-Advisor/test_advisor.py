import json
import unittest
from pathlib import Path
from advisor import assess

class ShortageTests(unittest.TestCase):
    def setUp(self):
        self.case = json.loads(Path(__file__).with_name("case.json").read_text())

    def test_reference_and_delay_flip(self):
        report = assess(self.case)
        self.assertEqual((report["forecast_units"], report["opening_stock"], report["gap"]), (1000, 400, 600))
        standard, express = report["options"]
        self.assertEqual(report["baseline_hold"]["sold"], 400)
        self.assertEqual(standard["on_time"]["increment_vs_hold_pence"], 320000)
        self.assertEqual(express["on_time"]["increment_vs_hold_pence"], 540000)
        self.assertEqual(express["delayed"]["increment_vs_hold_pence"], 140000)
        self.assertEqual(report["decision"], "buyer_review")
        self.assertEqual(report["execution"], "advisory_only")

    def test_late_demand_rewards_lower_cost(self):
        self.case["demand_by_day"] = [0, 0, 0, 0, 400, 300, 300]
        self.assertEqual(assess(self.case)["on_time_leaders"], ["standard"])

    def test_reliable_express(self):
        self.case["offers"][1]["possible_delay_days"] = 0
        self.assertEqual(assess(self.case)["decision"], "propose_for_buyer_approval")

    def test_cash_and_capacity_limit(self):
        self.case["cash_limit_pence"] = 100000
        self.case["offers"][0]["capacity"] = 30
        r = assess(self.case)
        self.assertEqual([o["quantity"] for o in r["options"]], [30, 90])

    def test_zero_gap(self):
        self.case["opening_stock"] = 1100
        self.assertEqual(assess(self.case)["decision"], "no_shortage")

    def test_after_window_and_negative_margin(self):
        self.case["offers"][0]["arrival_day"] = 8
        self.case["offers"][1]["unit_cost_pence"] = 2500
        r = assess(self.case)
        self.assertEqual(r["decision"], "hold")
        self.assertEqual(r["options"][0]["on_time"]["in_transit"], 600)

    def test_zero_budget(self):
        self.case["cash_limit_pence"] = 0
        self.assertEqual(assess(self.case)["decision"], "hold")

    def test_ties_referred_to_buyer(self):
        self.case["offers"][1] = dict(self.case["offers"][0], name="other")
        self.assertEqual(assess(self.case)["decision"], "buyer_review")

    def test_invalid_demand(self):
        self.case["demand_by_day"][0] = -1
        with self.assertRaises(ValueError):
            assess(self.case)

    def test_repeated_name(self):
        self.case["offers"][1]["name"] = "standard"
        with self.assertRaises(ValueError):
            assess(self.case)
