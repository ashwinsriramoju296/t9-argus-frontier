"""Unittest checks A for day12: live meta, agents, own log files."""
import os
import sys
import unittest
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import d12_core as C  # noqa: E402
import d12_run as R  # noqa: E402


class TestMetaAndAgents(unittest.TestCase):
    def test_live_meta_today_and_fail_logged(self):
        meta = C.read_json(os.path.join(HERE, "live", "fetch_meta.json"))
        self.assertEqual(meta["pull_utc"][:10], C.utcnow()[:10])
        self.assertEqual(len(meta["failed"]), 1)
        self.assertEqual(meta["failed"][0]["key"], "wb_lend")
        for k in ("kwt_wx", "kwt_aq", "wb_infl", "wb_gdp", "mon_marine", "mon_wx", "fx"):
            s = meta["sources"][k]
            self.assertTrue(s["url"].startswith("https://") and s["licence"] and s["unit"])
            self.assertGreater(s["rows"], 0)
            self.assertEqual(s["pull_utc"][:10], C.utcnow()[:10])

    def test_agents_seven_pass_and_own_log_files(self):
        for name in ("p1", "p2", "p3"):
            w = R.VAL[name]
            log = C.read_json(os.path.join(HERE, "agent_log_%s.json" % name))
            self.assertEqual(len(log), 7)
            self.assertEqual([a["agent"] for a in log], C.ROLES[1:] + C.ROLES[:1])
            for a in log:
                self.assertEqual(a["status"], "PASS")
                self.assertTrue(a["output"] and a["mcp_used"].strip())
            for role in C.ROLES:
                f = os.path.join(HERE, "logs", "%s_%s.json" % (name, R.KEYS[role]))
                self.assertTrue(os.path.isfile(f))
                rec = C.read_json(f)
                self.assertEqual(rec["agent"], role)
                self.assertEqual(rec["step"]["status"], "PASS")
                self.assertEqual(rec["step"]["turn"], [a["agent"] for a in log].index(role) + 1)
            chief = log[-1]
            self.assertEqual(chief["output"]["logs_read"], 6)
            self.assertEqual(chief["output"]["sub_service_id"], w["sub_service_id"])
            self.assertTrue(chief["output"]["all_pass"])


if __name__ == "__main__":
    unittest.main()
