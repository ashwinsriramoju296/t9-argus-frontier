"""Agent steps for KWT-SATCOM-LINK. Simulated deployment."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import d09_common as C  # noqa: E402
from d09_p1_model import evaluate  # noqa: E402


def _fns(readings, value):
    v = readings["_v"]
    sw = readings["space_weather"]
    w = readings["weather"]
    s = readings["source"]
    m = value["money"]
    t = value["thresholds"]
    return {
        "Research Agent": lambda c: {"source": [s["space_weather"]["dataset"], s["weather"]["dataset"]],
                                     "kp_latest": sw["kp"], "kp_time": sw["latest_time"],
                                     "rows": [s["space_weather"]["row_count"], s["weather"]["row_count"]]},
        "Frontier Engineer Agent": lambda c: {"fspl_db": v["fspl_db"], "gain_dbi": v["antenna_gain_dbi"],
                                              "gt_db_k": v["gt_db_k"], "cn0_db_hz": v["cn0_db_hz"],
                                              "cn_db": v["cn_db"], "pipeline": "stdlib link budget"},
        "CV/ML Agent": lambda c: {"rain_fade_db": v["rain_fade_db"], "interference_db": v["interference_db"],
                                  "margin_db": v["margin_db"], "required_cn_db": t["required_cn_db"],
                                  "flag": "low_margin" if v["margin_db"] < t["margin_fire_db"] else "nominal"},
        "Observation Agent": lambda c: {"alert": v["alert"], "fired_rules": v["fired_rules"],
                                        "kp": sw["kp"], "max_kp_24h": sw["max_kp_24h"],
                                        "precip_mm": w["precip_mm"], "temp_c": w["temperature_c"],
                                        "operator_action_if_crossed": v["operator_action_if_crossed"]},
        "Creative Agent": lambda c: {"asset": "shift handover card",
                                     "text": "Kp %s, rain %s mm/h, margin %s dB. %s." % (
                                         sw["kp"], w["precip_mm"], v["margin_db"],
                                         "Escalate" if v["alert"] else "Hold nominal")},
        "GTM Agent": lambda c: {"buyer_archetype": m["buyer_archetype"],
                                "pricing": "%s %s/year" % (m["price_kwd_per_year"], value["currency"]),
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
    ctx = {"inputs": {r: {"piece": readings["piece"],
                          "pull_utc": readings["source"]["space_weather"]["pull_utc"]}
                      for r in C.ROLES[1:]}}
    return C.run_agents(fns, ctx), verdict
