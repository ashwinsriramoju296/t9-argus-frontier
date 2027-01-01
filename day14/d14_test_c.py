"""Unittest checks C for day14: reports and README."""
import os
import sys
import unittest
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import d14_core as C  # noqa: E402
import d14_run as R  # noqa: E402
ROOT = os.path.dirname(HERE)


class TestReports(unittest.TestCase):
    def test_reports_and_readme(self):
        for name in ("p1", "p2", "p3"):
            with open(os.path.join(HERE, "reports", "d14_report_%s.md" % name), encoding="utf-8") as fh:
                text = fh.read()
            self.assertNotIn("\u2014", text)
            for must in ("simulated deployment", "Rows got:", "Pull UTC:", "Unit:", "Fusion:",
                         "Insight:", "Decision:", "Risk killed:", "Sub-service ID",
                         "ROI:", "Outreach draft", "Agents PASS: 7/7", "Live deploy: FAIL"):
                self.assertIn(must, text)
            self.assertGreaterEqual(len([s for s in C.SKILLS[name] if s in text]), 10)
            self.assertIn("%s %s/year" % (R.VAL[name]["price"], R.VAL[name]["currency"]), text)
        with open(os.path.join(ROOT, "day14", "README.md"), encoding="utf-8") as fh:
            readme = fh.read()
        self.assertIn("simulated deployment", readme)
        self.assertIn("BLOCKED-TOOL", readme)


if __name__ == "__main__":
    unittest.main()
