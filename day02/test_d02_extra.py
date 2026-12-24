"""Tests for ARGUS Day 2 P4, P5, P6 (new pieces; existing P1-P3 untouched)."""
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
sys.path.insert(0, ROOT)
import argus_checks as checks  # noqa: E402
import d02_p4_heartdesk as p4  # noqa: E402
import d02_p5_pulsewatch as p5  # noqa: E402
import d02_p6_toxscreen as p6  # noqa: E402


class TestP4(unittest.TestCase):
    def test_heartdesk(self):
        r = p4.run()
        self.assertEqual(r["records"], 303)
        self.assertEqual(r["positive_cases"], 139)
        self.assertGreater(r["accuracy"], 0.6)
        checks.check_logs(HERE, "d02_p4")
        checks.check_report(os.path.join(HERE, "report_d02_p4.md"),
                            ["Medical AI", "Hotels", "Travel / Tourism"], "BHD", "UCI Cleveland")


class TestP5(unittest.TestCase):
    def test_pulsewatch(self):
        r = p5.run()
        self.assertEqual(r["samples"], 21600)
        self.assertGreater(r["beats"], 50)
        self.assertGreater(r["mean_rr_ms"], 500)
        checks.check_logs(HERE, "d02_p5")
        checks.check_report(os.path.join(HERE, "report_d02_p5.md"),
                            ["Medical AI", "Telecommunication", "Space / Mission Control"],
                            "KWD", "MIT-BIH Arrhythmia")


class TestP6(unittest.TestCase):
    def test_toxscreen(self):
        r = p6.run()
        self.assertEqual(r["compounds"], 7831)
        self.assertEqual(r["assays"], 12)
        self.assertGreater(r["at_least_3_positive"], 0)
        checks.check_logs(HERE, "d02_p6")
        checks.check_report(os.path.join(HERE, "report_d02_p6.md"),
                            ["Fashion", "Retail", "Medical AI"], "EUR", "Tox21")


if __name__ == "__main__":
    unittest.main(verbosity=2)
