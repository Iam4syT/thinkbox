from main import compare
import unittest

class ForecastAudit(unittest.TestCase):
    def test_improvement_with_a_loss(self):
        self.assertEqual(compare([10,20,30,40], [8,18,28,38], [10,20,30,35]), (0.75,-3,3))
    def test_tie(self):
        self.assertEqual(compare([3], [3], [3]), (0,0,0))
    def test_missing_period(self):
        with self.assertRaises(ValueError): compare([1,2], [1], [1,2])
    def test_nonfinite(self):
        with self.assertRaises(ValueError): compare([float('nan')], [0], [1])
