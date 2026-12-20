import unittest

import argus
import p2_telco
import p3_heart


class TestArgus(unittest.TestCase):
    def test_power_metrics_real(self):
        r = argus.run_power()
        self.assertEqual(r["metrics"]["min_solar"], 0.4726)
        self.assertEqual(r["metrics"]["max_solar"], 3.6175)
        self.assertEqual(r["metrics"]["drop_pct"], 86.9)
        self.assertEqual(len(r["metrics"]["missing_solar"]), 5)

    def test_telco_real(self):
        r = p2_telco.run_telco()
        self.assertEqual(r["metrics"]["rows"], 7043)
        self.assertGreater(r["metrics"]["mm_churn_rate_pct"], 40)

    def test_heart_real(self):
        r = p3_heart.run_heart()
        self.assertEqual(r["metrics"]["rows"], 303)
        self.assertEqual(r["metrics"]["held"], 6)

    def test_seven_agents_all_pass(self):
        for r in (argus.run_power(), p2_telco.run_telco(), p3_heart.run_heart()):
            self.assertEqual(len(r["agents"]), 7)
            self.assertTrue(all(a["status"] == "PASS" for a in r["agents"]))
            for a in r["agents"]:
                self.assertIn("mcp_used", a)
                self.assertIn("input", a)
                self.assertIn("output", a)


if __name__ == "__main__":
    unittest.main()
