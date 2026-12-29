"""Unittest checks for day11 real sources, reports and day11.md. Stdlib only."""
import os
import sys
import unittest
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import d11_common as C  # noqa: E402
from d11_model_p1 import SKILLS as S1  # noqa: E402
from d11_model_p2 import SKILLS as S2  # noqa: E402
from d11_model_p3 import SKILLS as S3  # noqa: E402
OUT = os.path.join(HERE, "out")
MODS = (("p1", S1, "KWD"), ("p2", S2, "BHD"), ("p3", S3, "EUR"))

class TestSourcesAndReports(unittest.TestCase):
    def test_real_sources_metadata_and_raw(self):
        meta = C.read_json(os.path.join(HERE, "live", "fetch_meta.json"))
        self.assertEqual(meta["pull_utc"][:10], C.utcnow()[:10])
        par = C.read_json(os.path.join(HERE, "live", "nasa_kwt.json"))["properties"]["parameter"]
        for k in ("T2M", "RH2M", "WS2M", "PS"):
            self.assertEqual(len(par[k]), meta["nasa_kwt"]["rows"])
        self.assertGreaterEqual(meta["nasa_kwt"]["valid"], 100)
        self.assertEqual(meta["bhr_manama"]["rows"], 30)
        om = C.read_json(os.path.join(HERE, "live", "bhr_manama.json"))
        self.assertEqual(len(om["daily"]["time"]), meta["bhr_manama"]["rows"])
        with open(os.path.join(HERE, "live", "ai4i2020.csv"), encoding="utf-8-sig") as fh:
            self.assertEqual(sum(1 for _ in fh) - 1, 10000)
        self.assertIn("404", meta["eu_nuclear"]["failed_first"])
        self.assertTrue(meta["eu_nuclear"]["fallback_used"].startswith("https://"))
        for name, _, _ in MODS:
            r = C.read_json(os.path.join(OUT, "d11_readings_%s.json" % name))
            for s in r["source"].values():
                self.assertTrue(s["url"].startswith("https://") and s["licence"])
                self.assertGreater(s["row_count"], 0)
                self.assertEqual(s["pull_utc"][:10], C.utcnow()[:10])

    def test_reports_and_day11_md(self):
        with open(os.path.join(ROOT, "day11.md"), encoding="utf-8") as fh:
            root_md = fh.read()
        self.assertEqual(root_md.count("BLOCKED-TOOL"), 1)
        self.assertIn("simulated deployment", root_md)
        for name, skills, cur in MODS:
            path = os.path.join(HERE, "reports", "d11_report_%s.md" % name)
            text = open(path, encoding="utf-8").read()
            self.assertNotIn("\u2014", text)
            for must in ("simulated deployment", cur, "Rows got:", "Pull UTC:",
                         "Fusion:", "ROI:", "Insight:", "Decision:", "Risk killed:"):
                self.assertIn(must, text)
            self.assertGreaterEqual(len([s for s in skills if s in text]), 10)
            self.assertIn("Agents PASS: 7/7", text)
        for f in ("Dockerfile", "grafana_dashboard.json", "schema.json"):
            self.assertTrue(os.path.isfile(os.path.join(HERE, f)))

    def test_other_day_sources_not_reused(self):
        for name, _, _ in MODS:
            r = C.read_json(os.path.join(OUT, "d11_readings_%s.json" % name))
            for s in r["source"].values():
                for banned in ("noaa", "swpc", "openaq", "rail_pa_quartal",
                               "marine-api", "eurostat.europa.eu"):
                    self.assertNotIn(banned, s["url"].lower())

if __name__ == "__main__":
    unittest.main()
