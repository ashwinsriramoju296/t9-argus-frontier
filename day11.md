# ARGUS Track 9 day 11 - 2026-12-29 - simulated deployments

Three chief-level pieces. Stdlib only, unittest, 7 agents per piece. Real feeds pulled 2026-12-29T10:47:13Z UTC.

| Piece | Country | Real reading | Result | Price |
|---|---|---|---|---|
| KWT-COAST-RADAR-DUCT | Kuwait | 6 alarm h, peak 2026-12-27T02:00, N 338.64, DRI 1.44 | alert=True | 4200 KWD/yr |
| BHR-EDGE-THERMAL-RISK | Bahrain | recall 0.3392, lift 10.01x base, 1 heat-stress day | alert=True | 2900 BHD/yr |
| EU-NUCLEAR-CARBON-BOARD | EU | share 68.034 pct, 4 drop months, YoY -8.414 pct | alert=True | 7500 EUR/yr |

Reports: day11/reports/d11_report_p1.md, p2.md, p3.md. Agent logs: day11/out/d11_agents_p*.json and day11/agent_log_p*.json.
Sources: NASA POWER hourly (Kuwait coast), Open-Meteo archive (Manama, CC BY 4.0), UCI AI4I 2020 id 601 (CC BY 4.0), Ember monthly electricity CSV (CC BY 4.0). Exact URLs in day11/d11_sources.py and each report. Ember tools-path URL returned HTTP 404; the public-downloads release CSV worked.
Run: `python3 day11/d11_fetch.py` then `python3 -m unittest discover -s day11 -p 'd11_test_*.py'`.
BLOCKED-TOOL: no Docker daemon, no public hosted URL, no Grafana write and no Neon in this environment; day11/Dockerfile, day11/grafana_dashboard.json and day11/schema.json are committed as proof.
