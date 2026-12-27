"""Unittest checks for day09 agents and saved logs. Stdlib only."""
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import d09_common as C  # noqa: E402
import d09_p1_kuwait_satcom as P1  # noqa: E402
import d09_p2_bahrain_biobatch as P2  # noqa: E402
import d09_p3_monaco_marine as P3  # noqa: E402

OUT = os.path.join(HERE, "out")
MODS = (("p1", P1, "KWD"), ("p2", P2, "BHD"), ("p3", P3, "EUR"))
LOG_ORDER = C.ROLES[1:] + C.ROLES[:1]


def load(name):
    return (C.read_json(os.path.join(OUT, "d09_readings_%s.json" % name)),
            C.read_json(os.path.join(HERE, "d09_value_%s.json" % name)),
            C.read_json(os.path.join(OUT, "d09_agents_%s.json" % name)),
            C.read_json(os.path.join(OUT, "d09_verdict_%s.json" % name)))


class TestAgents(unittest.TestCase):
    def test_seven_agents_all_pass_and_log_fields(self):
        for name, _, _ in MODS:
            _, _, log, _ = load(name)
            self.assertEqual(len(log), 7)
            self.assertEqual([a["agent"] for a in log], LOG_ORDER)
            for a in log:
                self.assertEqual(a["status"], "PASS")
                for key in ("input", "output", "mcp_used", "handoff_to"):
                    self.assertTrue(str(a[key]).strip(), "%s %s" % (name, key))

    def test_chief_reads_six_logs_and_decides(self):
        for name, _, _ in MODS:
            _, _, log, _ = load(name)
            chief = log[-1]
            self.assertEqual(chief["agent"], "Chief Agent")
            self.assertEqual(len(chief["input"]["logs_read"]), 6)
            self.assertEqual([x["agent"] for x in chief["input"]["logs_read"]], C.ROLES[1:])
            out = chief["output"]
            self.assertTrue(out["decision"])
            self.assertTrue(out["risk_killed"])
            self.assertTrue(out["next_deployment"])
            self.assertTrue(out["all_pass"])

    def test_each_piece_has_ten_plus_skills(self):
        for _, mod, _ in MODS:
            skills = mod.SKILLS
            self.assertGreaterEqual(len(skills), 10)
            self.assertEqual(len(skills), len(set(skills)))

    def test_price_buyer_expansion_mcps(self):
        for name, _, cur in MODS:
            _, w, _, _ = load(name)
            self.assertEqual(w["currency"], cur)
            m = w["money"]
            self.assertTrue(m["buyer_archetype"])
            self.assertTrue(m["expansion_department"])
            self.assertTrue(m["mcps_used"])
            self.assertGreater(m["price_%s_per_year" % cur.lower()], 0)

    def test_saved_logs_match_code(self):
        for name, mod, _ in MODS:
            r, w, log, verdict = load(name)
            new_log, new_verdict = mod.run(r, w)
            r.pop("_v", None)
            self.assertEqual(new_log, log)
            self.assertEqual(new_verdict, verdict)


if __name__ == "__main__":
    unittest.main()
