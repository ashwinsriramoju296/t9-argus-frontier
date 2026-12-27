"""Agent steps for MON-MARINE-WINDOW. Simulated deployment."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import d09_common as C  # noqa: E402
from d09_p3_model import evaluate  # noqa: E402


def _fns(readings, value):
    v = readings["_v"]
    src = readings["source"]
    m = value["money"]
    t = v["thresholds"]
    return {
        "Research Agent": lambda c: {"datasets": [src["marine"]["dataset"], src["wind"]["dataset"]],
                                     "licences": [src["marine"]["licence"], src["wind"]["licence"]],
                                     "urls": [src["marine"]["url"], src["wind"]["url"]],
                                     "rows": readings["row_count"], "pull_utc": readings["fetched_utc"]},
        "Frontier Engineer Agent": lambda c: {
            "rows_marine": readings["row_count"]["marine"],
            "rows_wind": readings["row_count"]["wind"],
            "null_wave_rows": sum(x is None for x in readings["marine"]["wave_m"]),
            "pipeline": "stdlib window gate with null fallback"},
        "CV/ML Agent": lambda c: {
            "mask": "wave<=%s and swell<=%s and wind<=%s and gust<=%s" % (
                t["wave_open_max_m"], t["swell_open_max_m"],
                t["wind_open_max_kmh"], t["gust_open_max_kmh"]),
            "open_count": len(v["open_hours"]), "blocked_count": len(v["blocked_hours"]),
            "open_hours": v["open_hours"], "mode": v["mode"]},
        "Observation Agent": lambda c: {
            "window_open": v["window_open"], "window_text": v["window_text"],
            "reason": v["reason"],
            "blocked_first": v["blocked_hours"][0] if v["blocked_hours"] else None,
            "gap_hours": v["gap_hours"], "fallback_rule": v["fallback_rule"]},
        "Creative Agent": lambda c: {"asset": "dock radio card",
                                     "text": "Monaco window %s. %s." % (
                                         v["window_text"],
                                         "Go inside window" if v["window_open"] else "Hold")},
        "GTM Agent": lambda c: {"buyer_archetype": m["buyer_archetype"],
                                "pricing": "%s %s/year" % (m["price_eur_per_year"], value["currency"]),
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
    ctx = {"inputs": {r: {"piece": readings["piece"], "date": readings["date"]}
                      for r in C.ROLES[1:]}}
    return C.run_agents(fns, ctx), verdict
