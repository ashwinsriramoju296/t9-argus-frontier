"""Write the BHR-BIO-BATCH-GATE report."""
import os


def write(res, meta, root, here):
    p = res["p2"]
    r, v, w = p["readings"], p["verdict"], p["value"]
    s, m = r["source"]["weather"], w["money"]
    text = (
        "# BHR-BIO-BATCH-GATE day09 report (2026-12-27) - simulated deployment\n\n"
        "Country: Bahrain. Industry: Bio Instrumentation / Manufacturing.\n\n"
        "## Live reading\n"
        "- Dataset: %s. Licence: %s. URL: %s. Rows got: %s (hourly %s to %s UTC). Pull UTC: %s.\n"
        "- Thresholds: flag row when temp > %s C OR RH > %s pct; HOLD when flag rate > %s pct.\n"
        "- Real values: flagged rows %s of %s = %s pct flag rate. By RH: %s, by temp: %s. Max RH %s pct. Temp %s to %s C.\n\n"
        "## Result, risk, next deployment\n"
        "- Result: alert=%s. Decision: %s.\n"
        "- Risk killed: %s.\n"
        "- Next deployment: %s.\n\n"
        "## Money and MCPs\n"
        "- Buyer: %s. Price: %s %s/year. Expansion: %s.\n"
        "- ROI: one avoided batch reject worth more than %s %s pays the year (stated assumption).\n"
        "- MCPs used: %s. Data via public HTTP APIs.\n\n"
        "## Thinking skills (%d)\n%s\n\nAgents PASS: %d/7\n"
    ) % (
        s["dataset"], s["licence"], s["url"], s["row_count"],
        r["rows"]["time"][0], r["rows"]["time"][-1], s["pull_utc"],
        w["thresholds"]["temp_max_c"], w["thresholds"]["rh_max_pct"],
        w["thresholds"]["flag_rate_fire_pct"],
        v["flagged_rows"], v["row_count"], v["flag_rate_pct"], v["by_rh"], v["by_temp"],
        v["max_rh_pct"], v["min_temp_c"], v["max_temp_c"],
        v["alert"], v["decision"], v["risk_killed"], v["next_deployment"],
        m["buyer_archetype"], m["price_bhd_per_year"], w["currency"],
        m["expansion_department"], m["price_bhd_per_year"], w["currency"],
        ", ".join(m["mcps_used"]), len(p["skills"]), ", ".join(p["skills"]),
        sum(a["status"] == "PASS" for a in p["log"]))
    d = os.path.join(here, "reports")
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "d09_report_p2.md"), "w", encoding="utf-8") as fh:
        fh.write(text)
