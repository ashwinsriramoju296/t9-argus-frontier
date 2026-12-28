"""Write the BHR-DUST-SITE-GATE report."""


def write(p, meta, root, here, put, src_line):
    r, v, w = p["readings"], p["verdict"], p["value"]
    m = w["money"]
    text = (
        "# BHR-DUST-SITE-GATE day10 report (2026-12-28) - simulated deployment\n\n"
        "Country: Bahrain. Industry: Construction / Engineering. Fusion: %s.\n\n"
        "## Live reading\n- Air quality: %s\n"
        "- Date %s: %s/%s hours flagged (%s pct). By pm10: %s, by dust: %s. First %s, last %s.\n"
        "- Max pm10 %s ug/m3, max dust %s ug/m3, max pm2.5 %s ug/m3. Thresholds: %s.\n\n"
        "## Result, risk, next\n- alert=%s. Decision: %s.\n"
        "- Risk killed: %s.\n- Next deployment: %s.\n\n"
        "## Money and ROI\n- Buyer: %s. Price: %s %s/year. Expansion: %s.\n- ROI: %s\n"
        "- MCPs used: %s.\n\n## Thinking skills (%d)\n%s\n\nAgents PASS: %d/7\n"
    ) % (
        w["fusion"], src_line(r["source"]["air"]), r["date"], v["flagged_rows"],
        v["row_count"], v["flag_rate_pct"], v["by_pm10"], v["by_dust"],
        v["first_flagged"], v["last_flagged"], v["max_pm10"], v["max_dust"],
        v["max_pm2_5"], v["thresholds"], v["alert"], v["decision"], v["risk_killed"],
        v["next_deployment"], m["buyer_archetype"], m["price_bhd_per_year"], w["currency"],
        m["expansion_department"], m["roi"], ", ".join(m["mcps_used"]),
        len(p["skills"]), ", ".join(p["skills"]),
        sum(a["status"] == "PASS" for a in p["log"]))
    put(here, "reports/d10_report_p2.md", text)
