"""Unittest checks for day11 agents and saved logs. Stdlib only."""
import os
import sys
import unittest
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import d11_common as C  # noqa: E402
import d11_run_p1  # noqa: E402
import d11_run_p2  # noqa: E402
import d11_run_p3  # noqa: E402
from d11_model_p1 import SKILLS as S1  # noqa: E402
from d11_model_p2 import SKILLS as S2  # noqa: E402
from d11_model_p3 import SKILLS as S3  # noqa: E402
OUT = os.path.join(HERE, "out")
MODS = (("p1", d11_run_p1.run, S1, "KWD"), ("p2", d11_run_p2.run, S2, "BHD"),
        ("p3", d11_run_p3.run, S3, "EUR"))
ROLES = ["Chief Agent", "Research Agent", "Frontier Engineer Agent", "CV/ML Agent",
         "Observation Agent", "Creative Agent", "GTM Agent"]
ORDER = ROLES[1:] + ROLES[:1]

def load(name):
    return (C.read_json(os.path.join(OUT, "d11_readings_%s.json" % name)),
            C.read_json(os.path.join(HERE, "d11_value_%s.json" % name)),
            C.read_json(os.path.join(OUT, "d11_agents_%s.json" % name)),
            C.read_json(os.path.join(OUT, "d11_verdict_%s.json" % name)))

class TestAgents(unittest.TestCase):
    def test_seven_agents_all_pass_and_log_fields(self):
        for name in ("p1", "p2", "p3"):
            log = load(name)[2]
            self.assertEqual(len(log), 7)
            self.assertEqual([a["agent"] for a in log], ORDER)
            for a in log:
                self.assertEqual(a["status"], "PASS")
                self.assertTrue(a["output"] and a["mcp_used"].strip())
            self.assertEqual(C.read_json(os.path.join(HERE, "agent_log_%s.json" % name)), log)

    def test_chief_reads_six_logs_and_decides(self):
        for name in ("p1", "p2", "p3"):
            chief = load(name)[2][-1]
            self.assertEqual(chief["agent"], "Chief Agent")
            self.assertEqual([x.split(":")[0] for x in chief["input"]["logs_read"]], ROLES[1:])
            for k in ("decision", "risk_killed", "insight", "next_deployment", "all_pass"):
                self.assertTrue(chief["output"][k], k)
            self.assertEqual(chief["output"]["logs_read"], 6)

    def test_skills_fusion_and_price(self):
        curs = set()
        for name, _, skills, cur in MODS:
            self.assertGreaterEqual(len(skills), 10)
            self.assertEqual(len(skills), len(set(skills)))
            _, w, _, v = load(name)
            self.assertEqual(w["currency"], cur)
            self.assertEqual((w["label"], w["fusion"].count("+")), ("simulated deployment", 2))
            m = w["money"]
            for key in ("buyer_archetype", "expansion_department", "roi", "mcps_used"):
                self.assertTrue(m[key])
            self.assertGreater(m["price_%s_per_year" % cur.lower()], 0)
            self.assertTrue(v["insight"] and v["decision"] and v["risk_killed"])
            curs.add(cur)
        self.assertEqual(len(curs), 3)

    def test_saved_logs_match_code_and_run_twice(self):
        for name, run, _, _ in MODS:
            r, w, log, verdict = load(name)
            new_log, new_verdict = run(r, w)
            r.pop("_v", None)
            self.assertEqual(new_log, log)
            self.assertEqual(new_verdict, verdict)
            again, v2 = run(r, w)
            r.pop("_v", None)
            self.assertEqual((again, v2), (new_log, new_verdict))

if __name__ == "__main__":
    unittest.main()
