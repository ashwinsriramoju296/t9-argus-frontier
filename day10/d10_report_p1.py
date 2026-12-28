"""Write the KWT-PORT-BERTH-GATE report."""


def write(p, meta, root, here, put, src_line):
    r, v, w = p["readings"], p["verdict"], p["value"]
    m = w["money"]
    text = (
        "# KWT-PORT-BERTH-GATE day10 report (2026-12-28) - simulated deployment\n\n"
        "Country: Kuwait. Industry: Ports / Logistics. Fusion: %s.\n\n"
        "## Live reading\n- Marine: %s\n- Wind: %s\n"
        "- Date %s: %s open hours, %s blocked, %s gap. Window %s. Mode %s.\n"
        "- Max wave %s m, max wind %s km/h, max gust %s km/h. Rule: %s.\n\n"
        "## Result, risk, next\n- berth_open=%s. Decision: %s.\n"
        "- Risk killed: %s.\n- Next deployment: %s.\n\n"
        "## Money and ROI\n- Buyer: %s. Price: %s %s/year. Expansion: %s.\n- ROI: %s\n"
        "- MCPs used: %s.\n\n## Thinking skills (%d)\n%s\n\nAgents PASS: %d/7\n"
    ) % (
        w["fusion"], src_line(r["source"]["marine"]), src_line(r["source"]["wind"]),
        r["date"], len(v["open_hours"]), len(v["blocked_hours"]), len(v["gap_hours"]),
        v["window_text"], v["mode"], v["max_wave_m"], v["max_wind_kmh"], v["max_gust_kmh"],
        v["reason"], v["berth_open"], v["decision"], v["risk_killed"],
        v["next_deployment"], m["buyer_archetype"], m["price_kwd_per_year"], w["currency"],
        m["expansion_department"], m["roi"], ", ".join(m["mcps_used"]),
        len(p["skills"]), ", ".join(p["skills"]),
        sum(a["status"] == "PASS" for a in p["log"]))
    put(here, "reports/d10_report_p1.md", text)
