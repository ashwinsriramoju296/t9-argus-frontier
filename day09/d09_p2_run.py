"""Agent steps for BHR-BIO-BATCH-GATE. Simulated deployment."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import d09_common as C  # noqa: E402
from d09_p2_model import evaluate  # noqa: E402


def _fns(readings, value):
    v = readings["_v"]
    rows = readings["rows"]
    src = readings["source"]["weather"]
    m = value["money"]
    return {
        "Research Agent": lambda c: {"dataset": src["dataset"], "licence": src["licence"],
                                     "url": src["url"], "row_count": src["row_count"],
                                     "pull_utc": src["pull_utc"],
                                     "window": [rows["time"][0], rows["time"][-1]]},
        "Frontier Engineer Agent": lambda c: {
            "rows_ingested": v["row_count"],
            "null_cells": sum(x is None for k in ("temperature_c", "rh_pct", "gust_kmh")
                              for x in rows[k]),
            "pipeline": "stdlib hourly envelope gate"},
        "CV/ML Agent": lambda c: {"flagged_rows": v["flagged_rows"], "flag_rate_pct": v["flag_rate_pct"],
                                  "by_temp": v["by_temp"], "by_rh": v["by_rh"], "max_rh_pct": v["max_rh_pct"],
                                  "flag": "gate_hold" if v["alert"] else "gate_pass"},
        "Observation Agent": lambda c: {"alert": v["alert"], "first_flagged": v["first_flagged"],
                                        "last_flagged": v["last_flagged"], "max_gust_kmh": v["max_gust_kmh"],
                                        "thresholds": v["thresholds"]},
        "Creative Agent": lambda c: {"asset": "batch release card",
                                     "text": "Row count %s, flag rate %s%%. %s." % (
                                         v["row_count"], v["flag_rate_pct"],
                                         "Hold flagged hours" if v["alert"] else "Release all hours")},
        "GTM Agent": lambda c: {"buyer_archetype": m["buyer_archetype"],
                                "pricing": "%s %s/year" % (m["price_bhd_per_year"], value["currency"]),
                                "expansion_department": m["expansion_department"],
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
