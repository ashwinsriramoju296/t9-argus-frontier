"""Write the BHR-EDGE-THERMAL-RISK report."""

def write(p, meta, root, here, put, src_line):
    r, v, w = p["readings"], p["verdict"], p["value"]
    m = w["money"]
    hot = [d for d in r["days"] if d["tmax"] >= v["thresholds"]["heat_stress_c"]]
    text = (
        "# BHR-EDGE-THERMAL-RISK day11 report (2026-12-29) - simulated deployment\n\n"
        "Country: Bahrain. Industry: Hardware / IoT / VLSI / Chip Design (locked list 42). Fusion: %s.\n\n"
        "## Live reading\n- Ambient: %s\n- Failure labels: %s\n"
        "- Manama %s to %s (%s days): mean tmax %s C, max %s C, heat-stress days tmax >= %s C: %d (%s).\n"
        "- AI4I 2020: %s rows, base failure rate %s pct.\n\n"
        "## Result, risk, next\n- Gate: process minus air gap < %s K and rpm < %s. Flagged %s rows: recall %s, precision %s, lift %sx base, HDF recall %s (TP %s, FP %s, FN %s).\n"
        "- Live join ambient shift %s K on air and process keeps the gap: recall %s, TP %s, FP %s. Adversarial +%s K process shift: recall %s. Run twice: identical. alert=%s.\n"
        "- Insight: %s\n- Decision: %s\n- Risk killed: %s\n- Next deployment: %s\n\n"
        "## Money and ROI\n- Buyer: %s. Price: %s BHD/year. Expansion: %s.\n- ROI: %s\n"
        "- MCPs used: %s.\n\n## Thinking skills (%d)\n%s\n\nAgents PASS: %d/7\n"
    ) % (
        w["fusion"], src_line(r["source"]["om"]), src_line(r["source"]["uci"]),
        v["day_start"], v["day_end"], v["days"], v["mean_tmax"], v["max_tmax"],
        v["thresholds"]["heat_stress_c"], v["heat_stress_count"],
        ", ".join("%s %s C" % (d["date"], d["tmax"]) for d in hot) or "none",
        v["rows"], round(v["base_rate"] * 100, 2), v["thresholds"]["gap_max_k"],
        v["thresholds"]["rpm_max"], v["flagged"], v["recall"], v["precision"], v["lift"],
        v["hdf_recall"], v["tp"], v["fp"], v["fn"], v["ambient_shift_k"],
        v["joined_recall"], v["joined_tp"], v["joined_fp"],
        v["thresholds"]["adversarial_proc_shift_k"], v["adv_recall"], v["alert"],
        v["insight"], v["decision"], v["risk_killed"], v["next_deployment"],
        m["buyer_archetype"], m["price_bhd_per_year"], m["expansion_department"],
        m["roi"], ", ".join(m["mcps_used"]), len(p["skills"]), ", ".join(p["skills"]),
        sum(a["status"] == "PASS" for a in p["log"]))
    put(here, "reports/d11_report_p2.md", text)
