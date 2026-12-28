"""Agent steps for EU-RAIL-RECOVERY-GATE. Simulated deployment."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import d10_common as C  # noqa: E402
from d10_model_p3 import evaluate  # noqa: E402


def _fns(rd, val):
    v, m = rd["_v"], val["money"]
    s = rd["source"]["rail"]
    return {
        "Research Agent": lambda c: {"dataset": s["dataset"], "licence": s["licence"],
                                     "updated": rd["dataset_updated"],
                                     "rows": rd["row_count"], "pull_utc": rd["fetched_utc"]},
        "Data Agent": lambda c: {"quarter": v["quarter"], "baseline": v["baseline_quarter"],
                                 "countries": val["countries"],
                                 "rows_present": len(v["countries"])},
        "Model Agent": lambda c: {"min_ths_ratio": v["min_ths_ratio"],
                                  "min_pkm_ratio": v["min_pkm_ratio"],
                                  "max_ths_ratio": v["max_ths_ratio"],
                                  "thresholds": v["thresholds"]},
        "Build Agent": lambda c: {"pipeline": "stdlib baseline ratio gate",
                                  "outputs": ["readings", "verdict", "agent_log"]},
        "Observe Agent": lambda c: {"alert": v["alert"], "alerts": v["alerts"],
                                    "recovered_count": v["recovered_count"],
                                    "strong_count": v["strong_count"],
                                    "country_count": v["country_count"]},
        "Creative Agent": lambda c: {"asset": "rail recovery card",
                                     "text": "EU rail %s vs %s: %s/%s recovered, %s strong." % (
                                         v["quarter"], v["baseline_quarter"],
                                         v["recovered_count"], v["country_count"],
                                         v["strong_count"])},
        "GTM Agent": lambda c: {"buyer_archetype": m["buyer_archetype"],
                                "pricing": "%s EUR/year" % m["price_eur_per_year"],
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
