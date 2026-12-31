"""Unittest checks B for day13: rules, skills, fusion, synthetic flips."""
import copy
import os
import sys
import unittest
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import d13_core as C  # noqa: E402
import d13_run as R  # noqa: E402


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
            self.assertTrue(w["sub_service_id"].startswith("ARGUS-SS-P4"))
            for k in ("insight", "decision", "risk_killed", "sub_service_id", "roi", "outreach"):
                self.assertTrue(v[k], k)
            self.assertEqual(w["currency"], {"p1": "KWD", "p2": "BHD", "p3": "EUR"}[name])
            self.assertGreater(w["price"], 0)
            self.assertTrue(w["buyer"] and w["channel"])

    def test_synthetic_changes_flip_rules(self):
        meta = C.read_json(os.path.join(HERE, "live", "fetch_meta.json"))
        r = R.d13_p1.read(meta); w = R.VAL["p1"]
        quiet = copy.deepcopy(r)
        for x in quiet["rows"]:
            x["dust"] = 0.0
            x["pm10"] = 0.0
        self.assertFalse(R.d13_p1.evaluate(quiet, w)["alert"])
        r = R.d13_p2.read(meta); w = R.VAL["p2"]
        hot = copy.deepcopy(r)
        for x in hot["rows"]:
            x["rh"] = 10.0
            x["tmax"] = 30.0
        self.assertTrue(R.d13_p2.evaluate(hot, w)["alert"])
        self.assertEqual(R.d13_p2.evaluate(r, w)["days"], 5)
        r = R.d13_p3.read(meta); w = R.VAL["p3"]
        storm = copy.deepcopy(r)
        storm["rows"][-1]["kp"] = 6.0
        v = R.d13_p3.evaluate(storm, w)
        self.assertTrue(v["storm"] and v["alert"])


if __name__ == "__main__":
    unittest.main()
