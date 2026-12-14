"""Separate shifts in request mix from changes to expected decisions."""
import json
import unittest
import release


class Monitoring(unittest.TestCase):
    def test_changed_label_with_same_mix(self):
        cases = json.loads((release.HERE / 'cases.json').read_text())
        reference = release.traffic(cases, 'clean')
        cases[0]['expected'] = 'review'
        current = release.traffic(cases, 'clean')
        result = release.evaluate(current, reference)
        self.assertEqual(result['metrics']['drift_tv'], 0)
        self.assertEqual(result['failed'], ['quality'])
        self.assertEqual(result['metrics']['quality'], 7/8)

    def test_changed_mix_with_same_labels(self):
        cases = json.loads((release.HERE / 'cases.json').read_text())
        result = release.simulate(cases, canary='drift')
        self.assertEqual(result['canary']['failed'], ['drift_tv'])
        self.assertEqual(result['status'], 'rolled_back')
