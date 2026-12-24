"""Tests for ARGUS Day 4 P1, P2, P3."""
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
sys.path.insert(0, ROOT)
import argus_checks as checks  # noqa: E402
import d04_p1_turbotriage as p1  # noqa: E402
import d04_p2_solarberth as p2  # noqa: E402
import d04_p3_linkchurn as p3  # noqa: E402


class TestP1(unittest.TestCase):
    def test_turbotriage(self):
        r = p1.run()
        self.assertEqual(r["engines"], 100)
        self.assertEqual(r["rows"], 20631)
        self.assertEqual(r["late_alarm_flags"], 7)
        self.assertLess(r["prior_mae_cycles"], r["trend_mae_cycles"])
        checks.check_logs(HERE, "d04_p1")
        checks.check_report(os.path.join(HERE, "report_d04_p1.md"),
                            ["Aircraft MRO", "Aerospace", "Defence Electronics"],
                            "KWD", "NASA C-MAPSS")


class TestP2(unittest.TestCase):
    def test_solarberth(self):
        r = p2.run()
        self.assertEqual(r["days"], 45)
        self.assertEqual(r["valid_days"], 44)
        self.assertEqual(r["missing_days"], ["20261106"])
        self.assertGreater(r["best_7day_mean"], 0)
        checks.check_logs(HERE, "d04_p2")
        checks.check_report(os.path.join(HERE, "report_d04_p2.md"),
                            ["Energy Storage / Transmission", "Oil", "Shipping / Ports"],
                            "KWD", "NASA POWER")


class TestP3(unittest.TestCase):
    def test_linkchurn(self):
        r = p3.run()
        self.assertEqual(r["customers"], 7043)
        self.assertEqual(r["churned"], 1869)
        self.assertGreater(r["precision"], 0.6)
        checks.check_logs(HERE, "d04_p3")
        checks.check_report(os.path.join(HERE, "report_d04_p3.md"),
                            ["Telecommunication", "UAV / Drone", "Surveillance / Flight Tracking"],
                            "BHD", "IBM Telco")


if __name__ == "__main__":
    unittest.main(verbosity=2)
