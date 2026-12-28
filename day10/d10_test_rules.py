"""Unittest checks for day10 gate rules and fallbacks. Stdlib only."""
import copy
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import d10_common as C  # noqa: E402
from d10_model_p1 import evaluate as eval_p1  # noqa: E402
from d10_model_p2 import evaluate as eval_p2  # noqa: E402
from d10_model_p3 import evaluate as eval_p3  # noqa: E402

OUT = os.path.join(HERE, "out")


def load(name):
    return (C.read_json(os.path.join(OUT, "d10_readings_%s.json" % name)),
            C.read_json(os.path.join(OUT, "d10_verdict_%s.json" % name)),
            C.read_json(os.path.join(HERE, "d10_value_%s.json" % name)))


class TestP1Kuwait(unittest.TestCase):
    def test_today_window_matches_rows(self):
        r, v, w = load("p1")
        self.assertEqual(v, eval_p1(r, w))
        self.assertEqual(v["mode"], "NORMAL")
        self.assertEqual(len(v["open_hours"]) + len(v["blocked_hours"]), 24)

    def test_null_wave_uses_wind_fallback(self):
        r, v, w = load("p1")
        rows = copy.deepcopy(r)
        rows["marine"]["wave_m"][0] = None
        got = eval_p1(rows, w)
        h = rows["marine"]["time"][0][11:16]
        self.assertEqual(got["mode"], "DEGRADED-FALLBACK")
        self.assertIn(h, got["gap_hours"])
        self.assertIn(h, got["fallback_hours"])

    def test_null_wave_and_wind_holds_hour(self):
        r, v, w = load("p1")
        rows = copy.deepcopy(r)
        rows["marine"]["wave_m"][0] = None
        rows["wind"]["speed_kmh"][0] = None
        got = eval_p1(rows, w)
        self.assertNotIn(rows["marine"]["time"][0][11:16], got["open_hours"])
        self.assertEqual(got["mode"], "DEGRADED-NO-GO")


class TestP2Bahrain(unittest.TestCase):
    def test_flag_count_matches_rows(self):
        r, v, w = load("p2")
        v2 = eval_p2(r, w)
        self.assertEqual(v2["flagged_rows"], v["flagged_rows"])
        self.assertEqual(v2["flag_rate_pct"], v["flag_rate_pct"])
        self.assertEqual(v2, v)
        self.assertEqual(v["row_count"], 24)
        self.assertEqual(v["alert"], v["flag_rate_pct"] > v["thresholds"]["flag_rate_fire_pct"])

    def test_clean_rows_pass_gate(self):
        r, v, w = load("p2")
        rows = copy.deepcopy(r)
        rows["air"]["pm10"] = [10.0] * len(rows["air"]["time"])
        rows["air"]["dust"] = [1.0] * len(rows["air"]["time"])
        got = eval_p2(rows, w)
        self.assertEqual(got["flagged_rows"], 0)
        self.assertFalse(got["alert"])


class TestP3EU(unittest.TestCase):
    def test_ratios_and_counts(self):
        r, v, w = load("p3")
        v2 = eval_p3(r, w)
        self.assertEqual(v2, v)
        self.assertEqual(len(v["countries"]), 4)
        self.assertEqual(v["recovered_count"] + len(v["alerts"]), v["country_count"])
        for c in v["countries"].values():
            self.assertGreater(c["ths_ratio"], 0)
            self.assertGreater(c["pkm_ratio"], 0)

    def test_below_baseline_flags_market(self):
        r, v, w = load("p3")
        rows = copy.deepcopy(r)
        rows["countries"]["DE"]["THS_PAS"][w["quarter"]] = 100.0
        got = eval_p3(rows, w)
        self.assertIn("DE", got["alerts"])
        self.assertTrue(got["alert"])


if __name__ == "__main__":
    unittest.main()
