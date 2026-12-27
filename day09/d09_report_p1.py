"""Write the KWT-SATCOM-LINK report."""
import os


def write(res, meta, root, here):
    p = res["p1"]
    r, v, w = p["readings"], p["verdict"], p["value"]
    s, m, t = r["source"], w["money"], w["thresholds"]
    text = (
        "# KWT-SATCOM-LINK day09 report (2026-12-27) - simulated deployment\n\n"
        "Country: Kuwait. Industry: Radar Systems / Satellite Communications.\n\n"
        "## Live reading\n"
        "- Space weather: %s. Licence: %s. URL: %s. Rows got: %s (latest 16 stored). Pull UTC: %s.\n"
        "- Weather: %s. Licence: %s. URL: %s. Rows got: %s. Pull UTC: %s.\n"
        "- Live Kp %s at %s UTC (max 24h %s). Kuwait current %s UTC: temp %s C, RH %s pct, precip %s mm, cloud %s pct, wind %s km/h.\n"
        "- Link budget: 12.5 GHz, 1.2 m dish, 38,000 km, 10 Mbps. FSPL %s dB, gain %s dBi, G/T %s dB/K, C/N0 %s dB-Hz, C/N %s dB. Rain fade %s dB, interference %s dB, margin %s dB vs required %s dB.\n"
        "- Thresholds: FIRE when margin < %s dB OR Kp >= %s OR precip >= %s mm/h.\n\n"
        "## Result, risk, next deployment\n"
        "- Result: alert=%s, fired=%s. Decision: %s.\n"
        "- Risk killed: %s.\n"
        "- Operator action if crossed: %s.\n"
        "- Next deployment: %s.\n\n"
        "## Money and MCPs\n"
        "- Buyer: %s. Price: %s %s/year. Expansion: %s.\n"
        "- ROI: payback in one avoided trunk outage day if the trunk carries more than %s %s/day (stated assumption).\n"
        "- MCPs used: %s. Data via public HTTP APIs.\n\n"
        "## Thinking skills (%d)\n%s\n\nAgents PASS: %d/7\n"
    ) % (
        s["space_weather"]["dataset"], s["space_weather"]["licence"], s["space_weather"]["url"],
        s["space_weather"]["row_count"], s["space_weather"]["pull_utc"],
        s["weather"]["dataset"], s["weather"]["licence"], s["weather"]["url"],
        s["weather"]["row_count"], s["weather"]["pull_utc"],
        r["space_weather"]["kp"], r["space_weather"]["latest_time"], r["space_weather"]["max_kp_24h"],
        r["weather"]["time"], r["weather"]["temperature_c"], r["weather"]["rh_pct"],
        r["weather"]["precip_mm"], r["weather"]["cloud_pct"], r["weather"]["wind_kmh"],
        v["fspl_db"], v["antenna_gain_dbi"], v["gt_db_k"], v["cn0_db_hz"], v["cn_db"],
        v["rain_fade_db"], v["interference_db"], v["margin_db"], t["required_cn_db"],
        t["margin_fire_db"], t["kp_fire"], t["precip_fire_mm"],
        v["alert"], v["fired_rules"], v["decision"], v["risk_killed"],
        v["operator_action_if_crossed"], v["next_deployment"],
        m["buyer_archetype"], m["price_kwd_per_year"], w["currency"],
        m["expansion_department"], m["price_kwd_per_year"], w["currency"],
        ", ".join(m["mcps_used"]), len(p["skills"]), ", ".join(p["skills"]),
        sum(a["status"] == "PASS" for a in p["log"]))
    d = os.path.join(here, "reports")
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "d09_report_p1.md"), "w", encoding="utf-8") as fh:
        fh.write(text)
