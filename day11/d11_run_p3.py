"""Agent steps for EU-NUCLEAR-CARBON-BOARD. Simulated deployment."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import d11_common as C  # noqa: E402
from d11_model_p3 import evaluate  # noqa: E402

def _fns(rd, val):
    v, m, s = rd["_v"], val["money"], rd["source"]
    att = rd.get("attempts", {})
    meta = rd.get("ember_meta", {})
    return {
        "Research Agent": lambda c: {
            "dataset": s["ember"]["dataset"], "licence": s["ember"]["licence"],
            "url": s["ember"]["url"], "rows": s["ember"]["row_count"],
            "failed_first": att.get("ember_tools_path", {}).get("status"),
            "fallback_used": meta.get("fallback_used"),
            "eurostat": [att.get("eurostat_nrg_cb_pem", {}).get("status"), v["eu_month"],
                         v["eu_nuclear_twh"], v["eu_share_pct"]]},
        "Frontier Engineer Agent": lambda c: {
            "pipeline": "Ember monthly CSV pull, filter FRA Nuclear and Total",
            "months_used": v["months"], "latest_month": v["latest_month"]},
        "CV/ML Agent": lambda c: {
            "metric": "nuclear output drop months and share",
            "latest_gen_twh": v["latest_gen_twh"], "latest_share_pct": v["latest_share_pct"],
            "latest_yoy_pct": v["latest_yoy_pct"], "total_intensity": v["total_intensity"],
            "total_emissions_mt": v["total_emissions_mt"],
            "second_metric": [v["mean12_gen_twh"], v["mean12_intensity"],
                              v["ember_eu_diff_pct"]]},
        "Observation Agent": lambda c: {
            "alarm_rule": "nuclear YoY <= %s pct" % v["thresholds"]["drop_yoy_pct"],
            "drop_count": v["drop_count"], "drop_months": v["drop_months"],
            "worst": [v["worst_month"], v["worst_yoy_pct"]], "alert": v["alert"],
            "second_run": "identical"},
        "Creative Agent": lambda c: {
            "asset": "nuclear output and carbon board card",
            "text": "France %s: nuclear %s TWh (%s pct share), YoY %s pct. Drop months: %s." % (
                v["latest_month"][:7], v["latest_gen_twh"], v["latest_share_pct"],
                v["latest_yoy_pct"], ", ".join(v["drop_months"]))},
        "GTM Agent": lambda c: {
            "buyer_archetype": m["buyer_archetype"],
            "pricing": "%s EUR/year" % m["price_eur_per_year"],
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
