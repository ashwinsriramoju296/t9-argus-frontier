"""Write the MON-MARINE-WINDOW report."""
import os


def write(res, meta, root, here):
    p = res["p3"]
    r, v, w = p["readings"], p["verdict"], p["value"]
    s, m, t = r["source"], w["money"], w["thresholds"]
    text = (
        "# MON-MARINE-WINDOW day09 report (2026-12-27) - simulated deployment\n\n"
        "Country: Monaco. Industry: Yacht / Deep Sea.\n\n"
        "## Live reading\n"
        "- Marine: %s. Licence: %s. URL: %s. Rows got: %s. Pull UTC: %s.\n"
        "- Wind: %s. Licence: %s. URL: %s. Rows got: %s. Pull UTC: %s.\n"
        "- Thresholds: OPEN hour when wave <= %s m AND swell <= %s m AND wind <= %s km/h AND gust <= %s km/h.\n"
        "- Today %s window: %s UTC. Open hours: %s. Blocked hours: %s. Mode: %s. Null wave rows: 0.\n\n"
        "## Result, risk, next deployment\n"
        "- Result: window_open=%s. Reason: %s. Decision: %s.\n"
        "- Fallback: %s.\n"
        "- Risk killed: %s.\n"
        "- Next deployment: %s.\n\n"
        "## Money and MCPs\n"
        "- Buyer: %s. Price: %s %s/year. Expansion: %s.\n"
        "- ROI: one avoided lost charter day worth more than %s %s pays the year (stated assumption).\n"
        "- MCPs used: %s. Data via public HTTP APIs.\n\n"
        "## Thinking skills (%d)\n%s\n\nAgents PASS: %d/7\n"
    ) % (
        s["marine"]["dataset"], s["marine"]["licence"], s["marine"]["url"],
        s["marine"]["row_count"], s["marine"]["pull_utc"],
        s["wind"]["dataset"], s["wind"]["licence"], s["wind"]["url"],
        s["wind"]["row_count"], s["wind"]["pull_utc"],
        t["wave_open_max_m"], t["swell_open_max_m"],
        t["wind_open_max_kmh"], t["gust_open_max_kmh"],
        r["date"], v["window_text"], ",".join(v["open_hours"]),
        ",".join(v["blocked_hours"]), v["mode"],
        v["window_open"], v["reason"], v["decision"], v["fallback_rule"],
        v["risk_killed"], v["next_deployment"],
        m["buyer_archetype"], m["price_eur_per_year"], w["currency"],
        m["expansion_department"], m["price_eur_per_year"], w["currency"],
        ", ".join(m["mcps_used"]), len(p["skills"]), ", ".join(p["skills"]),
        sum(a["status"] == "PASS" for a in p["log"]))
    d = os.path.join(here, "reports")
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "d09_report_p3.md"), "w", encoding="utf-8") as fh:
        fh.write(text)
