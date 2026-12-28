"""Write the root day10.md summary."""


def write(res, meta, root, here, put, src_line):
    v1, w1 = res["p1"]["verdict"], res["p1"]["value"]
    v2, w2 = res["p2"]["verdict"], res["p2"]["value"]
    v3, w3 = res["p3"]["verdict"], res["p3"]["value"]
    md = (
        "# ARGUS Track 9 day 10 - 2026-12-28 - simulated deployments\n\n"
        "Three chief-level pieces. Stdlib only, unittest, 7 agents per piece. "
        "Real feeds pulled %s UTC.\n\n"
        "| Piece | Country | Real reading | Result | Price |\n|---|---|---|---|---|\n"
        "| KWT-PORT-BERTH-GATE | Kuwait | %s open h, window %s, max wave %s m | berth_open=%s | %s KWD/yr |\n"
        "| BHR-DUST-SITE-GATE | Bahrain | %s/%s hours flagged = %s pct | alert=%s | %s BHD/yr |\n"
        "| EU-RAIL-RECOVERY-GATE | EU | %s/%s recovered, %s strong vs 2019-Q2 | alert=%s | %s EUR/yr |\n\n"
        "Reports: day10/reports/d10_report_p1.md, p2.md, p3.md. "
        "Agent logs: day10/out/d10_agents_p*.json and day10/agent_log_p*.json.\n"
        "Sources: Open-Meteo marine, forecast and air-quality (CC BY 4.0) and Eurostat "
        "rail_pa_quartal (CC BY 4.0). Exact URLs in day10/d10_sources.py and each report.\n"
        "Run: `python3 day10/d10_fetch.py` then "
        "`python3 -m unittest discover -s day10 -p 'd10_test_*.py'`.\n"
        "BLOCKED-TOOL: no Docker daemon and no public hosted URL in this environment; "
        "day10/Dockerfile, day10/grafana_dashboard.json and day10/schema.json are committed as proof.\n"
    ) % (
        meta["pull_utc"], len(v1["open_hours"]), v1["window_text"], v1["max_wave_m"],
        v1["berth_open"], w1["money"]["price_kwd_per_year"], v2["flagged_rows"],
        v2["row_count"], v2["flag_rate_pct"], v2["alert"],
        w2["money"]["price_bhd_per_year"], v3["recovered_count"], v3["country_count"],
        v3["strong_count"], v3["alert"], w3["money"]["price_eur_per_year"])
    put(root, "day10.md", md)
