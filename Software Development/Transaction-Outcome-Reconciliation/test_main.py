from main import summary
import unittest

class Reconciliation(unittest.TestCase):
    def test_duplicate_updates(self):
        self.assertEqual(summary([(1, 'app')], [(1, 1), (1, 1)]), [('app', 1, 1)])
    def test_unreviewed_transaction(self):
        self.assertEqual(summary([(2, 'branch')], []), [('branch', 1, 0)])
    def test_no_activity(self):
        self.assertEqual(summary([], []), [])
    def test_prior_confirmation(self):
        self.assertEqual(summary([(1, 'app')], [(1, 1), (1, 0)]), [('app', 1, 1)])
