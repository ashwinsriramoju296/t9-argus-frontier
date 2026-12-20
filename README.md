# ARGUS - Track 9 Forward Deploy Frontier Multi-Agentic Engineering

Simulated deployments only. Real datasets. 7 agents per piece. No fake client, live link or metric.

## Day 1 - 2026-12-20

| Piece | Archetype | Industry | Country | Agents PASS | Real metric |
|---|---|---|---|---|---|
| P1 Integration design + run | Kuwait refinery | Oil / Offshore | Kuwait | 7/7 | 19 days, solar 0.4726 to 3.6175, drop 86.9 pct, 5 missing days |
| P2 Live multi-agent run | Bahrain telecom operator | Telecommunication | Bahrain | 7/7 | 7,043 rows, month-to-month cohort 3,875, churn 1,655 = 42.71 pct |
| P3 Chief report run | EU bio instrument lab | Bio Instrumentation | EU | 7/7 | 303 rows, 139 positive, 6 held (missing ca or thal) |

## Agent roles (same 7 in every piece)
1 Chief Agent - decision
2 Research Agent - data source check
3 Frontier Engineer Agent - pipeline
4 CV/ML Agent - metric
5 Observation Agent - alert and risk
6 Creative Agent - handover asset
7 GTM Agent - buyer, pricing, expansion

Each agent log line has input, output, mcp_used, status. Logs: `agent_log_p1.json`, `agent_log_p2.json`, `agent_log_p3.json`.

## Run
```
python3 argus.py      # P1 -> agent_log_p1.json
python3 -c "import json,p2_telco; json.dump(p2_telco.run_telco(), open('agent_log_p2.json','w'))"
python3 -c "import json,p3_heart; json.dump(p3_heart.run_heart(), open('agent_log_p3.json','w'))"
python3 -m unittest   # 4 tests
```
Datasets: fetch with `bash fetch_data.sh`.

## Deploy status
- Dockerfile and Grafana dashboard JSON committed. Docker build not run (no docker daemon in build machine). Grafana panel not live.
- No hosted live link. Logged FAIL for live deploy.

## Pricing and expansion
- P1 Kuwait refinery: KWD 2,500 audit + KWD 1,200 per asset/yr. Buyer: operations planning head. Expand: operations planning to maintenance.
- P2 Bahrain telecom operator: BHD 1,400 pilot + BHD 0.35 per subscriber/month. Buyer: retention desk head. Expand: care queue to outbound campaigns.
- P3 EU bio instrument lab: EUR 3,500 audit + EUR 1,500/month. Buyer: quality manager. Expand: ingest gate to cold-chain monitoring.