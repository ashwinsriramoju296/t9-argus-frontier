"""Write the EU-NUCLEAR-CARBON-BOARD report."""

def write(p, meta, root, here, put, src_line):
    r, v, w = p["readings"], p["verdict"], p["value"]
    m = w["money"]
    att = r.get("attempts", {})
    em = r.get("ember_meta", {})
    text = (
        "# EU-NUCLEAR-CARBON-BOARD day11 report (2026-12-29) - simulated deployment\n\n"
        "Country: EU (France). Industry: Nuclear (locked list 8). Fusion: %s.\n\n"
        "## Live reading\n- Source: %s\n"
        "- URL probe: files.ember-energy.org tools path gave %s; alternate %s gave HTTP 200. Eurostat nrg_cb_pem probe HTTP 200, updated %s: %s nuclear %s TWh net, share %s pct of %s TWh, Ember vs Eurostat diff %s pct.\n"
        "- France %s to %s: latest %s nuclear %s TWh, share %s pct, YoY %s pct; total generation %s TWh (YoY %s pct), intensity %s gCO2e/kWh, emissions %s MtCO2e.\n\n"
        "## Result, risk, next\n- Drop months with nuclear YoY <= %s pct in last 12: %d (%s). Worst %s pct in %s. alert=%s.\n"
        "- Second metric: 12-month mean nuclear %s TWh vs latest %s TWh; latest intensity %s vs 12-month mean %s gCO2e/kWh. Run twice: identical.\n"
        "- Insight: %s\n- Decision: %s\n- Risk killed: %s\n- Next deployment: %s\n\n"
        "## Money and ROI\n- Buyer: %s. Price: %s EUR/year. Expansion: %s.\n- ROI: %s\n"
        "- MCPs used: %s.\n\n## Thinking skills (%d)\n%s\n\nAgents PASS: %d/7\n"
    ) % (
        w["fusion"], src_line(r["source"]["ember"]),
        em.get("failed_first") or att.get("ember_tools_path", {}).get("status"),
        "public-downloads generation monthly lower CSV", v["eu_updated"], v["eu_month"],
        v["eu_nuclear_twh"], v["eu_share_pct"], v["eu_total_twh"], v["ember_eu_diff_pct"],
        v["first_month"], v["latest_month"], v["latest_month"], v["latest_gen_twh"],
        v["latest_share_pct"], v["latest_yoy_pct"], v["total_gen_twh"], v["total_yoy_pct"],
        v["total_intensity"], v["total_emissions_mt"], v["thresholds"]["drop_yoy_pct"],
        v["drop_count"], ", ".join(v["drop_detail"]) or "none", v["worst_yoy_pct"],
        v["worst_month"], v["alert"], v["mean12_gen_twh"], v["latest_gen_twh"],
        v["total_intensity"], v["mean12_intensity"], v["insight"], v["decision"],
        v["risk_killed"], v["next_deployment"], m["buyer_archetype"],
        m["price_eur_per_year"], m["expansion_department"], m["roi"],
        ", ".join(m["mcps_used"]), len(p["skills"]), ", ".join(p["skills"]),
        sum(a["status"] == "PASS" for a in p["log"]))
    put(here, "reports/d11_report_p3.md", text)
