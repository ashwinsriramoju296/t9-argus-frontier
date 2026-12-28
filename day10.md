# ARGUS Track 9 day 10 - 2026-12-28 - simulated deployments

Three chief-level pieces. Stdlib only, unittest, 7 agents per piece. Real feeds pulled 2026-12-28T10:10:37Z UTC.

| Piece | Country | Real reading | Result | Price |
|---|---|---|---|---|
| KWT-PORT-BERTH-GATE | Kuwait | 6 open h, window 00:00 to 05:00 UTC, max wave 0.7 m | berth_open=True | 1850 KWD/yr |
| BHR-DUST-SITE-GATE | Bahrain | 11/24 hours flagged = 45.8 pct | alert=True | 1450 BHD/yr |
| EU-RAIL-RECOVERY-GATE | EU | 4/4 recovered, 2 strong vs 2019-Q2 | alert=False | 6400 EUR/yr |

Reports: day10/reports/d10_report_p1.md, p2.md, p3.md. Agent logs: day10/out/d10_agents_p*.json and day10/agent_log_p*.json.
Sources: Open-Meteo marine, forecast and air-quality (CC BY 4.0) and Eurostat rail_pa_quartal (CC BY 4.0). Exact URLs in day10/d10_sources.py and each report.
Run: `python3 day10/d10_fetch.py` then `python3 -m unittest discover -s day10 -p 'd10_test_*.py'`.
BLOCKED-TOOL: no Docker daemon and no public hosted URL in this environment; day10/Dockerfile, day10/grafana_dashboard.json and day10/schema.json are committed as proof.
