"""Unittest checks for day10 real sources, reports and day10.md. Stdlib only."""
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import d10_common as C  # noqa: E402
from d10_model_p1 import SKILLS as S1  # noqa: E402
from d10_model_p2 import SKILLS as S2  # noqa: E402
from d10_model_p3 import SKILLS as S3  # noqa: E402

OUT = os.path.join(HERE, "out")
MODS = (("p1", S1, "KWD"), ("p2", S2, "BHD"), ("p3", S3, "EUR"))


class TestSourcesAndReports(unittest.TestCase):
    def test_real_sources_metadata_and_raw(self):
        meta = C.read_json(os.path.join(HERE, "live", "fetch_meta.json"))
        self.assertEqual(meta["pull_utc"][:10], C.utcnow()[:10])
        for key, f in (("kwt_marine", "kwt_marine.json"), ("kwt_wind", "kwt_wind.json"),
                       ("bhr_aq", "bhr_aq.json")):
            raw = C.read_json(os.path.join(HERE, "live", f))
            self.assertEqual(len(raw["hourly"]["time"]), meta[key]["rows"])
        rail = C.read_json(os.path.join(HERE, "live", "eu_rail.json"))
        self.assertIn("THS_PAS", rail["dimension"]["unit"]["category"]["index"])
        for name, _, _ in MODS:
            r = C.read_json(os.path.join(OUT, "d10_readings_%s.json" % name))
            for s in r["source"].values():
                self.assertTrue(s["url"].startswith("https://"))
                self.assertTrue(s["licence"])
                self.assertGreater(s["row_count"], 0)
                self.assertEqual(s["pull_utc"][:10], C.utcnow()[:10])

    def test_reports_and_day10_md(self):
        with open(os.path.join(ROOT, "day10.md"), encoding="utf-8") as fh:
            root_md = fh.read()
        self.assertEqual(root_md.count("BLOCKED-TOOL"), 1)
        self.assertIn("simulated deployment", root_md)
        for name, skills, cur in MODS:
            path = os.path.join(HERE, "reports", "d10_report_%s.md" % name)
            with open(path, encoding="utf-8") as fh:
                text = fh.read()
            self.assertNotIn("\u2014", text)
            for must in ("simulated deployment", cur, "Rows got:", "Pull UTC:", "Fusion:",
                         "ROI:"):
                self.assertIn(must, text)
            self.assertGreaterEqual(len([s for s in skills if s in text]), 10)
        for f in ("Dockerfile", "grafana_dashboard.json", "schema.json"):
            self.assertTrue(os.path.isfile(os.path.join(HERE, f)))

    def test_other_day10_sources_not_reused(self):
        for name, _, _ in MODS:
            r = C.read_json(os.path.join(OUT, "d10_readings_%s.json" % name))
            for s in r["source"].values():
                for banned in ("openaq", "nrg_ind_ren", "environment.data.gov.uk",
                               "worldbank", "electricity"):
                    self.assertNotIn(banned, s["url"].lower())


if __name__ == "__main__":
    unittest.main()
