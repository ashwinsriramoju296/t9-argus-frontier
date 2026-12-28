"""Write the EU-RAIL-RECOVERY-GATE report."""


def write(p, meta, root, here, put, src_line):
    r, v, w = p["readings"], p["verdict"], p["value"]
    m = w["money"]
    crows = "\n".join(
        "- %s: THS_PAS %s vs %s (ratio %s); MIO_PKM %s vs %s (ratio %s); recovered=%s strong=%s"
        % (k, c["ths_pas"], c["ths_pas_base"], c["ths_ratio"], c["mio_pkm"],
           c["mio_pkm_base"], c["pkm_ratio"], c["recovered"], c["strong"])
        for k, c in v["countries"].items())
    text = (
        "# EU-RAIL-RECOVERY-GATE day10 report (2026-12-28) - simulated deployment\n\n"
        "Country: EU. Industry: Rail / Transport. Fusion: %s.\n\n"
        "## Live reading\n- Rail: %s\n- Dataset updated: %s.\n"
        "- Quarter %s vs baseline %s:\n%s\n\n"
        "## Result, risk, next\n- recovered %s/%s, strong %s/%s, alert=%s, alerts=%s. "
        "Decision: %s.\n- Risk killed: %s.\n- Next deployment: %s.\n\n"
        "## Money and ROI\n- Buyer: %s. Price: %s %s/year. Expansion: %s.\n- ROI: %s\n"
        "- MCPs used: %s.\n\n## Thinking skills (%d)\n%s\n\nAgents PASS: %d/7\n"
    ) % (
        w["fusion"], src_line(r["source"]["rail"]), r["dataset_updated"], v["quarter"],
        v["baseline_quarter"], crows, v["recovered_count"], v["country_count"],
        v["strong_count"], v["country_count"], v["alert"], v["alerts"], v["decision"],
        v["risk_killed"], v["next_deployment"], m["buyer_archetype"],
        m["price_eur_per_year"], w["currency"], m["expansion_department"], m["roi"],
        ", ".join(m["mcps_used"]), len(p["skills"]), ", ".join(p["skills"]),
        sum(a["status"] == "PASS" for a in p["log"]))
    put(here, "reports/d10_report_p3.md", text)
