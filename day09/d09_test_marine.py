"""Unittest checks for day09 Monaco marine window and fallback. Stdlib only."""
import copy
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import d09_common as C  # noqa: E402
import d09_p3_monaco_marine as P3  # noqa: E402

OUT = os.path.join(HERE, "out")


class TestP3Monaco(unittest.TestCase):
    def load(self):
        return (C.read_json(os.path.join(OUT, "d09_readings_p3.json")),
                C.read_json(os.path.join(OUT, "d09_verdict_p3.json")),
                C.read_json(os.path.join(HERE, "d09_value_p3.json")))

    def test_todays_window_matches_rows(self):
        r, v, w = self.load()
        v2 = P3.evaluate(r, w)
        self.assertEqual(v["open_hours"], v2["open_hours"])
        self.assertEqual(v["blocked_hours"], v2["blocked_hours"])
        self.assertEqual(v["mode"], "NORMAL")
        self.assertEqual(len(v["open_hours"]) + len(v["blocked_hours"]), 24)
        self.assertTrue(v["reason"])
        self.assertTrue(v["fallback_rule"])

    def test_null_wave_uses_wind_fallback(self):
        r, v, w = self.load()
        rows = copy.deepcopy(r)
        i = next(i for i, t in enumerate(rows["marine"]["time"])
                 if t.startswith(rows["date"]))
        rows["marine"]["wave_m"][i] = None
        got = P3.evaluate(rows, w)
        self.assertIn(rows["marine"]["time"][i][11:16], got["fallback_hours"])
        self.assertEqual(got["mode"], "DEGRADED-FALLBACK")

    def test_null_wave_and_wind_holds_hour(self):
        r, v, w = self.load()
        rows = copy.deepcopy(r)
        ts = next(t for t in rows["marine"]["time"] if t.startswith(rows["date"]))
        i = rows["marine"]["time"].index(ts)
        j = rows["wind"]["time"].index(ts)
        rows["marine"]["wave_m"][i] = None
        rows["wind"]["speed_kmh"][j] = None
        got = P3.evaluate(rows, w)
        self.assertNotIn(ts[11:16], got["open_hours"])
        self.assertEqual(got["mode"], "DEGRADED-NO-GO")


if __name__ == "__main__":
    unittest.main()
