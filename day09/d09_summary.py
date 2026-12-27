"""Write the root day09.md summary."""
import os


def write(res, meta, root, here):
    v1, w1 = res["p1"]["verdict"], res["p1"]["value"]
    v2, w2 = res["p2"]["verdict"], res["p2"]["value"]
    v3, w3 = res["p3"]["verdict"], res["p3"]["value"]
    text = (
        "# ARGUS Track 9 day 09 - 2026-12-27 - simulated deployments\n\n"
        "Three chief-level pieces. Stdlib only, unittest, 7 agents per piece. Real feeds pulled %s UTC.\n\n"
        "| Piece | Country | Real reading | Result | Price |\n|---|---|---|---|---|\n"
        "| KWT-SATCOM-LINK | Kuwait | Kp %s, C/N %s dB, margin %s dB | alert=%s | %s %s/yr |\n"
        "| BHR-BIO-BATCH-GATE | Bahrain | %s/%s rows flagged = %s pct | alert=%s | %s %s/yr |\n"
        "| MON-MARINE-WINDOW | Monaco | window %s (%s open h) | window_open=%s | %s %s/yr |\n\n"
        "Reports: day09/reports/d09_report_p1.md, p2.md, p3.md. Agent logs: day09/out/d09_agents_p*.json.\n"
        "Sources: NOAA SWPC (public domain) and Open-Meteo (CC BY 4.0). Exact URLs in day09/d09_sources.py and each report.\n"
        "Price, buyer archetype, expansion department and MCPs are in each report and d09_value_p*.json.\n"
        "Run: `python3 day09/d09_fetch.py` then `python3 -m unittest discover -s day09 -p 'd09_test_*.py'`.\n"
        "BLOCKED-TOOL: no Docker daemon and no public hosted URL in this environment; day09/Dockerfile and day09/grafana_dashboard.json are committed as proof.\n"
    ) % (
        meta["pull_utc"],
        v1["kp"], v1["cn_db"], v1["margin_db"], v1["alert"],
        w1["money"]["price_kwd_per_year"], w1["currency"],
        v2["flagged_rows"], v2["row_count"], v2["flag_rate_pct"], v2["alert"],
        w2["money"]["price_bhd_per_year"], w2["currency"],
        v3["window_text"], len(v3["open_hours"]), v3["window_open"],
        w3["money"]["price_eur_per_year"], w3["currency"])
    with open(os.path.join(root, "day09.md"), "w", encoding="utf-8") as fh:
        fh.write(text)
