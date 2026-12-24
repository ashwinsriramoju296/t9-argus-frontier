"""Tests for ARGUS Day 5 P1, P2, P3."""
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
sys.path.insert(0, ROOT)
import argus_checks as checks  # noqa: E402
import d05_p1_evidencegate as p1  # noqa: E402
import d05_p2_bookguard as p2  # noqa: E402
import d05_p3_flarewatch as p3  # noqa: E402


class TestP1(unittest.TestCase):
    def test_evidencegate(self):
        r = p1.run()
        self.assertEqual(r["test_ids"], 500)
        self.assertEqual(r["labels"]["yes"], 276)
        self.assertLess(r["keyword_rule_accuracy_pct"], r["majority_accuracy_pct"])
        checks.check_logs(HERE, "d05_p1")
        checks.check_report(os.path.join(HERE, "report_d05_p1.md"),
                            ["Medical AI", "Hotels", "Travel / Tourism"],
                            "EUR", "PubMedQA")


class TestP2(unittest.TestCase):
    def test_bookguard(self):
        r = p2.run()
        self.assertEqual(r["bookings"], 119390)
        self.assertEqual(r["canceled"], 44224)
        self.assertGreater(r["precision"], 0.9)
        checks.check_logs(HERE, "d05_p2")
        checks.check_report(os.path.join(HERE, "report_d05_p2.md"),
                            ["Hotels", "Resorts", "Travel / Tourism"],
                            "EUR", "Kaggle Hotel Booking Demand"]


class TestP3(unittest.TestCase):
    def test_flarewatch(self):
        r = p3.run()
        self.assertEqual(r["kuwait_detections"], 52)
        self.assertEqual(r["cells"], 12)
        self.assertGreater(r["peak_frp_mw"], 0)
        checks.check_logs(HERE, "d05_p3")
        checks.check_report(os.path.join(HERE, "report_d05_p3.md"),
                            ["Oil", "Energy Storage / Transmission", "Surveillance / Flight Tracking"],
                            "KWD", "NASA FIRMS"]


if __name__ == "__main__":
    unittest.main(verbosity=2)
