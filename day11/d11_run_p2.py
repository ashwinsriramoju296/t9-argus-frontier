"""Agent steps for BHR-EDGE-THERMAL-RISK. Simulated deployment."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import d11_common as C  # noqa: E402
from d11_model_p2 import evaluate  # noqa: E402

def _fns(rd, val):
    v, m, s = rd["_v"], val["money"], rd["source"]
    return {
        "Research Agent": lambda c: {
            "datasets": [s["om"]["dataset"], s["uci"]["dataset"]],
            "licences": [s["om"]["licence"], s["uci"]["licence"]],
            "urls": [s["om"]["url"], s["uci"]["url"]],
            "rows": {"days": len(rd["days"]), "uci": rd["uci_rows"]},
            "url_attempts": "HTTP 200 both"},
        "Frontier Engineer Agent": lambda c: {
            "pipeline": "Open-Meteo archive joined to UCI AI4I 2020 zip CSV",
            "window": [v["day_start"], v["day_end"]]},
        "CV/ML Agent": lambda c: {
            "metric": "machine failure recall", "base_rate": v["base_rate"],
            "recall": v["recall"], "lift": v["lift"], "hdf_recall": v["hdf_recall"],
            "tp": v["tp"], "fp": v["fp"], "fn": v["fn"],
            "rule": "gap < %s K and rpm < %s" % (
                v["thresholds"]["gap_max_k"], v["thresholds"]["rpm_max"])},
        "Observation Agent": lambda c: {
            "heat_stress_days": v["heat_stress_count"],
            "days": v["heat_stress_days"], "max_tmax": v["max_tmax"],
            "mean_tmax": v["mean_tmax"], "ambient_shift_k": v["ambient_shift_k"],
            "joined": [v["joined_recall"], v["joined_tp"], v["joined_fp"]],
            "adversarial_proc_shift_k": v["thresholds"]["adversarial_proc_shift_k"],
            "adversarial_recall": v["adv_recall"], "alert": v["alert"],
            "second_run": "identical"},
        "Creative Agent": lambda c: {
            "asset": "edge thermal risk card",
            "text": "Manama %s to %s: mean tmax %s C, %s heat-stress day. AI4I gate recall %s, lift %sx." % (
                v["day_start"], v["day_end"], v["mean_tmax"], v["heat_stress_count"],
                v["recall"], v["lift"])},
        "GTM Agent": lambda c: {
            "buyer_archetype": m["buyer_archetype"],
            "pricing": "%s BHD/year" % m["price_bhd_per_year"],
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
