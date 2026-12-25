import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
sys.path.insert(0, ROOT)
import argus_checks as checks
import d06_p1_charterjet as p1
import d06_p2_refitslot as p2
import d06_p3_watchaudit as p3


class TestP1(unittest.TestCase):
    def test_charterjet(self):
        r = p1.run()
        self.assertEqual(r["destinations"], 98)
        self.assertGreater(r["flagged_crew_rest"], 0)
        checks.check_logs(HERE, "d06_p1")


class TestP2(unittest.TestCase):
    def test_refitslot(self):
        r = p2.run()
        self.assertGreater(r["refit_capable"], 100)
        self.assertGreater(r["dry_dock_yards"], 0)
        checks.check_logs(HERE, "d06_p2")


class TestP3(unittest.TestCase):
    def test_watchaudit(self):
        r = p3.run()
        self.assertEqual(r["rows"], 3932)
        self.assertGreater(r["complete_provenance"], 0)
        checks.check_logs(HERE, "d06_p3")


if __name__ == "__main__":
    unittest.main(verbosity=2)