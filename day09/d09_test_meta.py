"""Unittest checks for day09 real sources and reports. Stdlib only."""
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import d09_common as C  # noqa: E402
import d09_p1_kuwait_satcom as P1  # noqa: E402
import d09_p2_bahrain_biobatch as P2  # noqa: E402
import d09_p3_monaco_marine as P3  # noqa: E402

OUT = os.path.join(HERE, "out")
MODS = (("p1", P1, "KWD"), ("p2", P2, "BHD"), ("p3", P3, "EUR"))


class TestSourcesAndReports(unittest.TestCase):
    def test_real_sources_metadata_and_raw(self):
        meta = C.read_json(os.path.join(HERE, "live", "fetch_meta.json"))
        self.assertEqual(meta["pull_utc"][:10], C.utcnow()[:10])
        kp = C.read_json(os.path.join(HERE, "live", "noaa_kp.json"))
        self.assertEqual(len(kp), meta["kp"]["stored_rows"])
        bhr = C.read_json(os.path.join(HERE, "live", "bhr_wx.json"))
        self.assertEqual(len(bhr["hourly"]["time"]), meta["bhr_wx"]["rows"])
        mar = C.read_json(os.path.join(HERE, "live", "mon_marine.json"))
        self.assertEqual(len(mar["hourly"]["time"]), meta["mon_marine"]["rows"])
        for name, _, _ in MODS:
            r = C.read_json(os.path.join(OUT, "d09_readings_%s.json" % name))
            for s in r["source"].values():
                self.assertTrue(s["url"].startswith("https://"))
                self.assertTrue(s["licence"])
                self.assertGreater(s["row_count"], 0)
                self.assertEqual(s["pull_utc"][:10], C.utcnow()[:10])

    def test_reports_and_day09_md(self):
        with open(os.path.join(ROOT, "day09.md"), encoding="utf-8") as fh:
            root_md = fh.read()
        self.assertEqual(root_md.count("BLOCKED-TOOL"), 1)
        self.assertIn("simulated deployment", root_md)
        for name, mod, cur in MODS:
            path = os.path.join(HERE, "reports", "d09_report_%s.md" % name)
            with open(path, encoding="utf-8") as fh:
                text = fh.read()
            self.assertNotIn("\u2014", text)
            self.assertIn("simulated deployment", text)
            self.assertIn(cur, text)
            self.assertIn("Rows got:", text)
            self.assertIn("Pull UTC:", text)
            found = [s for s in mod.SKILLS if s in text]
            self.assertGreaterEqual(len(found), 10)
        for f in ("Dockerfile", "grafana_dashboard.json"):
            self.assertTrue(os.path.isfile(os.path.join(HERE, f)))


if __name__ == "__main__":
    unittest.main()
