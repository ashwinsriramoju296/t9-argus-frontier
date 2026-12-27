# ARGUS Track 9 day 09 - 2026-12-27 - simulated deployments

Three chief-level pieces. Stdlib only, unittest, 7 agents per piece. Real feeds pulled 2026-12-27T10:00:42Z UTC.

| Piece | Country | Real reading | Result | Price |
|---|---|---|---|---|
| KWT-SATCOM-LINK | Kuwait | Kp 1.33, C/N 22.57 dB, margin 11.57 dB | alert=False | 2400 KWD/yr |
| BHR-BIO-BATCH-GATE | Bahrain | 24/72 rows flagged = 33.3 pct | alert=True | 1250 BHD/yr |
| MON-MARINE-WINDOW | Monaco | window 00:00 to 11:00 UTC (10 open h) | window_open=True | 4200 EUR/yr |

Reports: day09/reports/d09_report_p1.md, p2.md, p3.md. Agent logs: day09/out/d09_agents_p*.json.
Sources: NOAA SWPC (public domain) and Open-Meteo (CC BY 4.0). Exact URLs in day09/d09_sources.py and each report.
Price, buyer archetype, expansion department and MCPs are in each report and d09_value_p*.json.
Run: `python3 day09/d09_fetch.py` then `python3 -m unittest discover -s day09 -p 'd09_test_*.py'`.
BLOCKED-TOOL: no Docker daemon and no public hosted URL in this environment; day09/Dockerfile and day09/grafana_dashboard.json are committed as proof.
