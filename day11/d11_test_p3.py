"""Unittest checks for day11 P3 EU nuclear rule and Eurostat cross-check."""
import copy
import os
import sys
import unittest
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import d11_common as C  # noqa: E402
from d11_model_p3 import evaluate as eval_p3  # noqa: E402
OUT = os.path.join(HERE, "out")

def load():
    return (C.read_json(os.path.join(OUT, "d11_readings_p3.json")),
            C.read_json(os.path.join(OUT, "d11_verdict_p3.json")),
            C.read_json(os.path.join(HERE, "d11_value_p3.json")))

class TestP3EU(unittest.TestCase):
    def test_share_and_drop_months(self):
        r, v, w = load()
        self.assertEqual(eval_p3(r, w), v)
        self.assertEqual(v["months"], 12)
        self.assertEqual(v["drop_count"], len(v["drop_months"]))
        self.assertEqual(v["latest_month"], "2026-11-01")
        self.assertTrue(0 < v["latest_share_pct"] <= 100)
        self.assertEqual(v["alert"], v["drop_count"] >= 1 and
                         v["latest_yoy_pct"] <= w["thresholds"]["drop_yoy_pct"])

    def test_stable_month_clears_alert_and_synthetic_drop_flags(self):
        r, v, w = load()
        rows = copy.deepcopy(r)
        rows["nuclear"][-1]["yoy_pct"] = 2.0
        self.assertLess(eval_p3(rows, w)["drop_count"], v["drop_count"])
        rows = copy.deepcopy(r)
        rows["nuclear"][-1]["yoy_pct"] = -12.0
        self.assertIn("2026-11", eval_p3(rows, w)["drop_months"])

    def test_eurostat_cross_check_close_to_ember(self):
        r, v, w = load()
        self.assertTrue(v["eu_month"].startswith("2026-"))
        self.assertGreater(v["eu_nuclear_twh"], 0)
        self.assertGreater(v["eu_share_pct"], 0)
        self.assertLess(abs(v["ember_eu_diff_pct"]), 5.0)

if __name__ == "__main__":
    unittest.main()
