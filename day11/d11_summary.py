"""Write the root day11.md summary."""

def write(res, meta, root, here, put, src_line):
    v1, w1 = res["p1"]["verdict"], res["p1"]["value"]
    v2, w2 = res["p2"]["verdict"], res["p2"]["value"]
    v3, w3 = res["p3"]["verdict"], res["p3"]["value"]
    md = (
        "# ARGUS Track 9 day 11 - 2026-12-29 - simulated deployments\n\n"
        "Three chief-level pieces. Stdlib only, unittest, 7 agents per piece. "
        "Real feeds pulled %s UTC.\n\n"
        "| Piece | Country | Real reading | Result | Price |\n|---|---|---|---|---|\n"
        "| KWT-COAST-RADAR-DUCT | Kuwait | %s alarm h, peak %s, N %s, DRI %s | alert=%s | %s KWD/yr |\n"
        "| BHR-EDGE-THERMAL-RISK | Bahrain | recall %s, lift %sx base, %s heat-stress day | alert=%s | %s BHD/yr |\n"
        "| EU-NUCLEAR-CARBON-BOARD | EU | share %s pct, %s drop months, YoY %s pct | alert=%s | %s EUR/yr |\n\n"
        "Reports: day11/reports/d11_report_p1.md, p2.md, p3.md. "
        "Agent logs: day11/out/d11_agents_p*.json and day11/agent_log_p*.json.\n"
        "Sources: NASA POWER hourly (Kuwait coast), Open-Meteo archive (Manama, CC BY 4.0), "
        "UCI AI4I 2020 id 601 (CC BY 4.0), Ember monthly electricity CSV (CC BY 4.0). "
        "Exact URLs in day11/d11_sources.py and each report. Ember tools-path URL returned "
        "HTTP 404; the public-downloads release CSV worked.\n"
        "Run: `python3 day11/d11_fetch.py` then "
        "`python3 -m unittest discover -s day11 -p 'd11_test_*.py'`.\n"
        "BLOCKED-TOOL: no Docker daemon, no public hosted URL, no Grafana write and no Neon "
        "in this environment; day11/Dockerfile, day11/grafana_dashboard.json and "
        "day11/schema.json are committed as proof.\n"
    ) % (
        meta["pull_utc"], v1["alarm_count"], v1["peak"], v1["peak_n"], v1["peak_dri"],
        v1["alert"], w1["money"]["price_kwd_per_year"], v2["recall"], v2["lift"],
        v2["heat_stress_count"], v2["alert"], w2["money"]["price_bhd_per_year"],
        v3["latest_share_pct"], v3["drop_count"], v3["latest_yoy_pct"], v3["alert"],
        w3["money"]["price_eur_per_year"])
    put(root, "day11.md", md)
