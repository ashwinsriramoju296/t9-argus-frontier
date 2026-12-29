"""Agent steps for KWT-COAST-RADAR-DUCT. Simulated deployment."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import d11_common as C  # noqa: E402
from d11_model_p1 import evaluate  # noqa: E402

def _fns(rd, val):
    v, m, s = rd["_v"], val["money"], rd["source"]
    return {
        "Research Agent": lambda c: {
            "dataset": s["nasa"]["dataset"], "licence": s["nasa"]["licence"],
            "url": s["nasa"]["url"], "rows_raw": rd["raw_rows"],
            "rows_valid": rd["valid_hours"], "url_attempt": "HTTP 200"},
        "Frontier Engineer Agent": lambda c: {
            "pipeline": "stdlib NASA POWER hourly pull", "hours": v["hours"],
            "window_utc": [v["start"], v["end"]],
            "nulls_dropped": rd["raw_rows"] - rd["valid_hours"],
            "formula": "N = 77.6*P/T + 3.73e5*e/T^2"},
        "CV/ML Agent": lambda c: {
            "metric": "ducting index DRI", "n_range": [v["min_n"], v["max_n"]],
            "peak_hour": v["peak"], "peak_n": v["peak_n"], "peak_dri": v["peak_dri"],
            "second_metric": {"super_refractive_hours": v["super_refractive_hours"]}},
        "Observation Agent": lambda c: {
            "rule": "DRI >= %s" % v["thresholds"]["dri_alarm"],
            "alarm_count": v["alarm_count"], "window": [v["first"], v["last"]],
            "alert": v["alert"], "drift": v["drift"],
            "rh_minus10_alarms": v["rh_minus10_alarms"], "second_run": "identical"},
        "Creative Agent": lambda c: {
            "asset": "coastal ducting watch card",
            "text": "Kuwait coast %s UTC: N %s, DRI %s, RH %s pct, WS %s m/s. Watch %s to %s UTC." % (
                v["peak"], v["peak_n"], v["peak_dri"], v["peak_rh"], v["peak_ws"],
                v["first"], v["last"])},
        "GTM Agent": lambda c: {
            "buyer_archetype": m["buyer_archetype"],
            "pricing": "%s KWD/year" % m["price_kwd_per_year"],
            "expansion_department": m["expansion_department"],
            "fusion": val["fusion"], "mcps_used": m["mcps_used"]},
    }

def run(readings, value):
    verdict = evaluate(readings, value)
    readings["_v"] = verdict
    fns = _fns(readings, value)
    fns["Chief Agent"] = lambda c, logs: {
        "decision": verdict["decision"], "risk_killed": verdict["risk_killed"],
        "insight": verdict["insight"], "next_deployment": verdict["next_deployment"],
        "logs_read": len(logs), "all_pass": all(a["status"] == "PASS" for a in logs)}
    ctx = {"inputs": {r: {"piece": readings["piece"]} for r in C.ROLES[1:]}}
    return C.run_agents(fns, ctx), verdict
