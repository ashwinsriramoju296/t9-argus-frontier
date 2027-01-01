"""Unittest checks B for day14: rules, skills, fusion, synthetic flips."""
import copy
import os
import sys
import unittest
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import d14_core as C  # noqa: E402
import d14_run as R  # noqa: E402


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
        r = R.MODS["p1"].read(meta); w = R.VAL["p1"]
        quiet = copy.deepcopy(r)
        for x in quiet["rows"]:
            x["wave"] = 0.0
            x["swell"] = 0.0
        self.assertFalse(R.MODS["p1"].evaluate(quiet, w)["alert"])
        r = R.MODS["p2"].read(meta); w = R.VAL["p2"]
        stressed = copy.deepcopy(r)
        for x in stressed["rows"]:
            x["sw"] = 1.0
            x["t2m"] = 25.0
        self.assertTrue(R.MODS["p2"].evaluate(stressed, w)["alert"])
        calm = copy.deepcopy(r)
        for x in calm["rows"]:
            x["sw"] = 5.0
            x["t2m"] = 18.0
        self.assertFalse(R.MODS["p2"].evaluate(calm, w)["alert"])
        r = R.MODS["p3"].read(meta); w = R.VAL["p3"]
        watch = copy.deepcopy(r)
        watch["toe_hab"] = 3.5
        self.assertTrue(R.MODS["p3"].evaluate(watch, w)["alert"])
        safe = copy.deepcopy(r)
        safe["toe_hab"] = 2.0
        self.assertFalse(R.MODS["p3"].evaluate(safe, w)["alert"])


if __name__ == "__main__":
    unittest.main()
