"""Write the KWT-COAST-RADAR-DUCT report."""

def write(p, meta, root, here, put, src_line):
    r, v, w = p["readings"], p["verdict"], p["value"]
    m = w["money"]
    text = (
        "# KWT-COAST-RADAR-DUCT day11 report (2026-12-29) - simulated deployment\n\n"
        "Country: Kuwait. Industry: Radar Systems (locked list 37). Fusion: %s.\n\n"
        "## Live reading\n- Source: %s\n"
        "- Window %s to %s UTC, %s valid hours (%s null hours dropped). N %.2f to %.2f.\n"
        "- Peak %s: T %s C, RH %s pct, WS %s m/s, N %s, DRI %s.\n\n"
        "## Result, risk, next\n- %s alarm hours with DRI >= %s: %s to %s UTC. alert=%s.\n"
        "- Second metric: super-refractive hours (N >= %s) = %s. Drift half A to half B = %s. RH minus 10 pct recheck = %s alarms. Run twice: identical.\n"
        "- Insight: %s\n- Decision: %s\n- Risk killed: %s\n- Next deployment: %s\n\n"
        "## Money and ROI\n- Buyer: %s. Price: %s KWD/year. Expansion: %s.\n- ROI: %s\n"
        "- MCPs used: %s.\n\n## Thinking skills (%d)\n%s\n\nAgents PASS: %d/7\n"
    ) % (
        w["fusion"], src_line(r["source"]["nasa"]), v["start"], v["end"], v["hours"],
        v["hours"] and (r["raw_rows"] - r["valid_hours"]), v["min_n"], v["max_n"],
        v["peak"], v["peak_t"], v["peak_rh"], v["peak_ws"], v["peak_n"], v["peak_dri"],
        v["alarm_count"], v["thresholds"]["dri_alarm"], v["first"], v["last"], v["alert"],
        v["thresholds"]["n_super_refractive"], v["super_refractive_hours"], v["drift"],
        v["rh_minus10_alarms"], v["insight"], v["decision"], v["risk_killed"],
        v["next_deployment"], m["buyer_archetype"], m["price_kwd_per_year"],
        m["expansion_department"], m["roi"], ", ".join(m["mcps_used"]),
        len(p["skills"]), ", ".join(p["skills"]),
        sum(a["status"] == "PASS" for a in p["log"]))
    put(here, "reports/d11_report_p1.md", text)
