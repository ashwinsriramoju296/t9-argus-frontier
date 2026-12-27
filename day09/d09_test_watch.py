"""Unittest checks for day09 Kuwait and Bahrain watch logic. Stdlib only."""
import math
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import d09_common as C  # noqa: E402

OUT = os.path.join(HERE, "out")


def load(name):
    return (C.read_json(os.path.join(OUT, "d09_readings_%s.json" % name)),
            C.read_json(os.path.join(OUT, "d09_verdict_%s.json" % name)),
            C.read_json(os.path.join(OUT, "d09_agents_%s.json" % name)),
            C.read_json(os.path.join(HERE, "d09_value_%s.json" % name)))


class TestP1Kuwait(unittest.TestCase):
    def test_link_budget_matches_readings(self):
        r, v, _, w = load("p1")
        lam = 299792458.0 / (r["link"]["freq_ghz"] * 1e9)
        fspl = 20 * math.log10(4 * math.pi * r["link"]["slant_km"] * 1000 / lam)
        self.assertAlmostEqual(v["fspl_db"], round(fspl, 2), places=2)
        self.assertEqual(v["kp"], r["space_weather"]["kp"])
        self.assertEqual(v["precip_mm"], r["weather"]["precip_mm"])
        want = round(v["cn_db"] - w["thresholds"]["required_cn_db"]
                     - v["rain_fade_db"] - v["interference_db"], 2)
        self.assertEqual(v["margin_db"], want)

    def test_fire_rule_is_real(self):
        r, v, _, w = load("p1")
        fired = []
        if v["margin_db"] < w["thresholds"]["margin_fire_db"]:
            fired.append("margin_db<%s" % w["thresholds"]["margin_fire_db"])
        if v["kp"] >= w["thresholds"]["kp_fire"]:
            fired.append("kp>=%s" % w["thresholds"]["kp_fire"])
        if v["precip_mm"] >= w["thresholds"]["precip_fire_mm"]:
            fired.append("precip_mm>=%s" % w["thresholds"]["precip_fire_mm"])
        self.assertEqual(v["fired_rules"], fired)
        self.assertEqual(v["alert"], bool(fired))
        self.assertTrue(v["operator_action_if_crossed"])


class TestP2Bahrain(unittest.TestCase):
    def test_row_count_and_flag_rate_real(self):
        r, v, _, w = load("p2")
        rows = r["rows"]
        n = len(rows["time"])
        self.assertEqual(v["row_count"], n)
        self.assertEqual(n, r["row_count"])
        self.assertGreaterEqual(n, 24)
        flagged = [i for i in range(n) if rows["temperature_c"][i] > w["thresholds"]["temp_max_c"]
                   or rows["rh_pct"][i] > w["thresholds"]["rh_max_pct"]]
        self.assertEqual(v["flagged_rows"], len(flagged))
        self.assertEqual(v["flag_rate_pct"], round(100.0 * len(flagged) / n, 1))
        self.assertEqual(v["alert"], v["flag_rate_pct"] > w["thresholds"]["flag_rate_fire_pct"])


if __name__ == "__main__":
    unittest.main()
