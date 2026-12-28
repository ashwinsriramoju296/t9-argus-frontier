"""Agent steps for BHR-DUST-SITE-GATE. Simulated deployment."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import d10_common as C  # noqa: E402
from d10_model_p2 import evaluate  # noqa: E402


def _fns(rd, val):
    v, m = rd["_v"], val["money"]
    a = rd["air"]
    s = rd["source"]["air"]
    return {
        "Research Agent": lambda c: {"dataset": s["dataset"], "licence": s["licence"],
                                     "rows": rd["row_count"], "pull_utc": rd["fetched_utc"]},
        "Data Agent": lambda c: {"date": rd["date"], "hours": len(a["time"]),
                                 "null_pm10": sum(x is None for x in a["pm10"]),
                                 "null_dust": sum(x is None for x in a["dust"])},
        "Model Agent": lambda c: {"max_pm10": v["max_pm10"], "max_dust": v["max_dust"],
                                  "max_pm2_5": v["max_pm2_5"], "thresholds": v["thresholds"]},
        "Build Agent": lambda c: {"pipeline": "stdlib dust flag gate",
                                  "outputs": ["readings", "verdict", "agent_log"],
                                  "dockerfile": "day10/Dockerfile",
                                  "schema": "day10/schema.json"},
        "Observe Agent": lambda c: {"alert": v["alert"], "flagged_rows": v["flagged_rows"],
                                    "flag_rate_pct": v["flag_rate_pct"],
                                    "by_pm10": v["by_pm10"], "by_dust": v["by_dust"],
                                    "first": v["first_flagged"], "last": v["last_flagged"]},
        "Creative Agent": lambda c: {"asset": "site dust card",
                                     "text": "Manama %s: %s/%s hours flagged (%s pct). %s." % (
                                         rd["date"], v["flagged_rows"], v["row_count"],
                                         v["flag_rate_pct"],
                                         "Hold outdoor works" if v["alert"] else "Run shift")},
        "GTM Agent": lambda c: {"buyer_archetype": m["buyer_archetype"],
                                "pricing": "%s BHD/year" % m["price_bhd_per_year"],
                                "expansion_department": m["expansion_department"],
                                "roi": m["roi"], "fusion": val["fusion"],
                                "mcps_used": m["mcps_used"]},
    }


def run(readings, value):
    verdict = evaluate(readings, value)
    readings["_v"] = verdict
    fns = _fns(readings, value)
    fns["Chief Agent"] = lambda c, logs: {
        "decision": verdict["decision"], "risk_killed": verdict["risk_killed"],
        "next_deployment": verdict["next_deployment"], "logs_read": len(logs),
        "all_pass": all(a["status"] == "PASS" for a in logs)}
    ctx = {"inputs": {r: {"piece": readings["piece"], "pull_utc": readings["fetched_utc"]}
                      for r in C.ROLES[1:]}}
    return C.run_agents(fns, ctx), verdict
