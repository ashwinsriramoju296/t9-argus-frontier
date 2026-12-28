"""Agent steps for KWT-PORT-BERTH-GATE. Simulated deployment."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import d10_common as C  # noqa: E402
from d10_model_p1 import evaluate  # noqa: E402


def _fns(rd, val):
    v, m = rd["_v"], val["money"]
    mar, wind = rd["marine"], rd["wind"]
    s = rd["source"]
    return {
        "Research Agent": lambda c: {
            "datasets": [s["marine"]["dataset"], s["wind"]["dataset"]],
            "licences": [s["marine"]["licence"], s["wind"]["licence"]],
            "rows": rd["row_count"], "pull_utc": rd["fetched_utc"]},
        "Data Agent": lambda c: {"date": rd["date"], "hours": len(mar["time"]),
                                 "null_wave": sum(x is None for x in mar["wave_m"]),
                                 "null_wind": sum(x is None for x in wind["speed_kmh"])},
        "Model Agent": lambda c: {"max_wave_m": v["max_wave_m"],
                                  "max_wind_kmh": v["max_wind_kmh"],
                                  "max_gust_kmh": v["max_gust_kmh"], "mode": v["mode"],
                                  "thresholds": v["thresholds"]},
        "Build Agent": lambda c: {"pipeline": "stdlib berth window gate",
                                  "outputs": ["readings", "verdict", "agent_log"]},
        "Observe Agent": lambda c: {"berth_open": v["berth_open"],
                                    "open_hours": len(v["open_hours"]),
                                    "blocked_hours": len(v["blocked_hours"]),
                                    "window": v["window_text"], "mode": v["mode"]},
        "Creative Agent": lambda c: {"asset": "berth watch card",
                                     "text": "Kuwait berth %s: wave max %s m, wind max %s km/h. "
                                             "Open %s." % (rd["date"], v["max_wave_m"],
                                                           v["max_wind_kmh"], v["window_text"])},
        "GTM Agent": lambda c: {"buyer_archetype": m["buyer_archetype"],
                                "pricing": "%s KWD/year" % m["price_kwd_per_year"],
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
