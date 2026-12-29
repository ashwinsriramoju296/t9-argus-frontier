"""Unittest checks for day11 P1 and P2 rules, second metrics and adversarial checks."""
import copy
import os
import sys
import unittest
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import d11_common as C  # noqa: E402
from d11_model_p1 import evaluate as eval_p1  # noqa: E402
from d11_model_p2 import evaluate as eval_p2  # noqa: E402
OUT = os.path.join(HERE, "out")

def load(name):
    return (C.read_json(os.path.join(OUT, "d11_readings_%s.json" % name)),
            C.read_json(os.path.join(OUT, "d11_verdict_%s.json" % name)),
            C.read_json(os.path.join(HERE, "d11_value_%s.json" % name)))

class TestP1Kuwait(unittest.TestCase):
    def test_rule_matches_saved(self):
        r, v, w = load("p1")
        self.assertEqual(eval_p1(r, w), v)
        self.assertEqual(v["hours"], 144)
        self.assertGreater(v["alarm_count"], 0)
        self.assertEqual(v["alert"], v["alarm_count"] > 0)
        self.assertGreaterEqual(v["peak_dri"], w["thresholds"]["dri_alarm"])
        self.assertEqual(len(v["peak"]), 16)

    def test_humid_calm_hour_alarms_and_dry_hour_does_not(self):
        r, v, w = load("p1")
        rows = copy.deepcopy(r)
        rows["rows"][0].update({"t": 14.0, "rh": 95.0, "ws": 1.0, "ps": 101.5})
        self.assertGreaterEqual(eval_p1(rows, w)["alarm_count"], 1)
        rows = copy.deepcopy(r)
        for row in rows["rows"]:
            row.update({"rh": 20.0, "ws": 8.0, "t": 35.0})
        got = eval_p1(rows, w)
        self.assertEqual(got["alarm_count"], 0)
        self.assertFalse(got["alert"])

class TestP2Bahrain(unittest.TestCase):
    def test_recall_and_lift_match_rows(self):
        r, v, w = load("p2")
        self.assertEqual(eval_p2(r, w), v)
        self.assertEqual(v["rows"], 10000)
        self.assertEqual(v["tp"] + v["fn"], round(v["base_rate"] * v["rows"]))
        self.assertAlmostEqual(v["recall"], v["tp"] / (v["tp"] + v["fn"]), places=3)
        self.assertAlmostEqual(v["lift"], v["recall"] / v["base_rate"], places=1)
        self.assertEqual(v["heat_stress_count"], len(v["heat_stress_days"]))

    def test_adversarial_shift_raises_recall_and_clean_case_is_zero(self):
        r, v, w = load("p2")
        self.assertLess(v["adv_recall"], v["recall"])
        rows = copy.deepcopy(r)
        rows["uci"]["proc"] = [a - 1.0 for a in rows["uci"]["proc"]]
        self.assertGreater(eval_p2(rows, w)["recall"], v["recall"])
        rows = copy.deepcopy(r)
        rows["uci"]["fail"] = [0] * len(rows["uci"]["fail"])
        rows["uci"]["hdf"] = [0] * len(rows["uci"]["hdf"])
        self.assertEqual(eval_p2(rows, w)["recall"], 0.0)

if __name__ == "__main__":
    unittest.main()
