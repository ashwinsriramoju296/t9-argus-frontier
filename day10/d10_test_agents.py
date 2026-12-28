"""Unittest checks for day10 agents and saved logs. Stdlib only."""
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import d10_common as C  # noqa: E402
import d10_run_p1  # noqa: E402
import d10_run_p2  # noqa: E402
import d10_run_p3  # noqa: E402
from d10_model_p1 import SKILLS as S1  # noqa: E402
from d10_model_p2 import SKILLS as S2  # noqa: E402
from d10_model_p3 import SKILLS as S3  # noqa: E402

OUT = os.path.join(HERE, "out")
MODS = (("p1", d10_run_p1.run, S1, "KWD"), ("p2", d10_run_p2.run, S2, "BHD"),
        ("p3", d10_run_p3.run, S3, "EUR"))
LOG_ORDER = C.ROLES[1:] + C.ROLES[:1]


def load(name):
    return (C.read_json(os.path.join(OUT, "d10_readings_%s.json" % name)),
            C.read_json(os.path.join(HERE, "d10_value_%s.json" % name)),
            C.read_json(os.path.join(OUT, "d10_agents_%s.json" % name)),
            C.read_json(os.path.join(OUT, "d10_verdict_%s.json" % name)))


class TestAgents(unittest.TestCase):
    def test_seven_agents_all_pass_and_log_fields(self):
        for name, _, _, _ in MODS:
            _, _, log, _ = load(name)
            self.assertEqual(len(log), 7)
            self.assertEqual([a["agent"] for a in log], LOG_ORDER)
            for a in log:
                self.assertEqual(a["status"], "PASS")
                self.assertEqual(a["role"], a["agent"])
                for key in ("input", "action", "output", "mcp_used", "handoff_to"):
                    self.assertTrue(str(a[key]).strip(), "%s %s" % (name, key))
            self.assertEqual(C.read_json(os.path.join(HERE, "agent_log_%s.json" % name)), log)

    def test_chief_reads_six_logs_and_decides(self):
        for name, _, _, _ in MODS:
            _, _, log, _ = load(name)
            chief = log[-1]
            self.assertEqual(chief["agent"], "Chief Agent")
            self.assertEqual(len(chief["input"]["logs_read"]), 6)
            self.assertEqual([x["agent"] for x in chief["input"]["logs_read"]], C.ROLES[1:])
            out = chief["output"]
            for k in ("decision", "risk_killed", "next_deployment", "all_pass"):
                self.assertTrue(out[k], k)

    def test_skills_fusion_and_price(self):
        currencies = set()
        for name, _, skills, cur in MODS:
            self.assertGreaterEqual(len(skills), 10)
            self.assertEqual(len(skills), len(set(skills)))
            _, w, _, _ = load(name)
            self.assertEqual(w["currency"], cur)
            self.assertEqual(w["label"], "simulated deployment")
            self.assertEqual(w["fusion"].count("+"), 2)
            m = w["money"]
            for key in ("buyer_archetype", "expansion_department", "roi", "mcps_used"):
                self.assertTrue(m[key])
            self.assertGreater(m["price_%s_per_year" % cur.lower()], 0)
            currencies.add(cur)
        self.assertEqual(len(currencies), 3)

    def test_saved_logs_match_code(self):
        for name, run, _, _ in MODS:
            r, w, log, verdict = load(name)
            new_log, new_verdict = run(r, w)
            r.pop("_v", None)
            self.assertEqual(new_log, log)
            self.assertEqual(new_verdict, verdict)


if __name__ == "__main__":
    unittest.main()
