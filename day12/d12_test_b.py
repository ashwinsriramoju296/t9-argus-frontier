"""Unittest checks B for day12: rules and skills."""
import copy
import os
import sys
import unittest
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import d12_core as C  # noqa: E402
import d12_run as R  # noqa: E402


class TestRulesAndSkills(unittest.TestCase):
    def test_rules_and_skills_and_fusion(self):
        meta = C.read_json(os.path.join(HERE, "live", "fetch_meta.json"))
        for name in ("p1", "p2", "p3"):
            mod, w = R.MODS[name], R.VAL[name]
            r = mod.read(meta)
            v = C.read_json(os.path.join(HERE, "verdict_%s.json" % name))
            self.assertEqual(mod.evaluate(r, w), v)
            log, v2 = R.run_piece(name, r, w, mod.evaluate)
            self.assertEqual(v2, v)
            self.assertTrue(all(a["status"] == "PASS" for a in log))
            self.assertGreaterEqual(len(C.SKILLS[name]), 10)
            self.assertEqual(len(C.SKILLS[name]), len(set(C.SKILLS[name])))
            self.assertEqual(w["fusion"].count("+"), 2)
            self.assertTrue(w["sub_service_id"].startswith("ARGUS-SS-P3"))
            for k in ("insight", "decision", "risk_killed", "sub_service_id", "roi", "outreach"):
                self.assertTrue(v[k], k)
            self.assertEqual(w["currency"], {"p1": "KWD", "p2": "BHD", "p3": "EUR"}[name])
            self.assertGreater(w["price"], 0)
            self.assertTrue(w["buyer"] and w["channel"])

    def test_synthetic_changes_flip_rules(self):
        meta = C.read_json(os.path.join(HERE, "live", "fetch_meta.json"))
        r = R.d12_p1.read(meta); w = R.VAL["p1"]; v = R.d12_p1.evaluate(r, w)
        rows = copy.deepcopy(r); rows["rows"][0]["pm10"] = 0.0; rows["rows"][0]["gust"] = 0.0
        self.assertLessEqual(R.d12_p1.evaluate(rows, w)["alert"], v["alert"])
        r = R.d12_p2.read(meta); w = R.VAL["p2"]
        rows = copy.deepcopy(r); rows["inflation"][0]["value"] = 5.0
        self.assertTrue(R.d12_p2.evaluate(rows, w)["stress_alert"])
        r = R.d12_p3.read(meta); w = R.VAL["p3"]; v = R.d12_p3.evaluate(r, w)
        sel = [x for x in r["rows"] if x["ts"].startswith("2026-12-31")]
        pk = max(sel, key=lambda x: x["wave"])
        self.assertGreater(pk["wave"], 0.40)
        self.assertTrue(any(not (x["wave"] <= 0.40 and x["gust"] <= 25.0)
                            for x in sel if x["ts"] >= v["first_closed"]))


if __name__ == "__main__":
    unittest.main()
