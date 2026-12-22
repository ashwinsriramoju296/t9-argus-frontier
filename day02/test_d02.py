"""ARGUS Day 2 tests - P1 NeoWs, P2 Kuwait flare, P3 Monaco wind window."""
import json, os, sys, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import d02_p1_neows as p1
import d02_p2_flare as p2
import d02_p3_yacht as p3


def BOXCHECK(s):
    return p2.BOX[0] <= s["lat"] <= p2.BOX[1] and p2.BOX[2] <= s["lon"] <= p2.BOX[3]


class TestP1(unittest.TestCase):
    def test_objects_and_alert(self):
        o = p1.run()
        r = o["result"]
        self.assertGreater(r["objects"], 0)
        self.assertLessEqual(r["review_list"], r["objects"])
        self.assertLessEqual(r["hard_alerts"], r["review_list"])
        self.assertGreater(r["closest"]["ld"], 0)
        self.assertEqual(len(o["agents"]), 7)

    def test_sorted_by_distance(self):
        rows = p1.objects(p1.load())
        self.assertEqual(rows, sorted(rows, key=lambda x: x["km"]))


class TestP2(unittest.TestCase):
    def test_box_and_rule(self):
        r = p2.run()["result"]
        self.assertGreater(r["detections"], 0)
        self.assertLessEqual(r["persistent_sites"], r["sites"])
        self.assertTrue(all(BOXCHECK(s) for s in r["top_sites"]))
        self.assertGreater(r["nights_observed"], 0)


class TestP3(unittest.TestCase):
    def test_windows(self):
        r = p3.run()["result"]
        self.assertGreater(r["days"], 10)
        self.assertGreater(r["trial_windows"], 0)
        if r["best_trial"]:
            self.assertLessEqual(r["best_trial"]["peak_gust"], p3.SAFE_MAX)
        self.assertGreater(r["max_gust"], 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
