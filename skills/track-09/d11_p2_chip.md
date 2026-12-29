# SKILL - Day 11 P35 BHR-EDGE-THERMAL-RISK (simulated deployment, 2026-12-29)

- Track: 09 ARGUS, forward deploy frontier multi-agentic engineering
- Piece: P35 Bahrain, industry 42 Hardware / IoT / VLSI / Chip Design, edge hardware failure and thermal risk gate
- Price: BHD 2,900 per year. Buyer archetype: edge hardware reliability lead at a Bahrain IoT device maker. Expansion: reliability gate to field maintenance dispatch and RMA triage.
- Live source: Open-Meteo archive API for Manama 26.23N 50.59E, daily temperature, 2026-11-29 to 2026-12-28, 30 days, joined to UCI AI4I 2020 Predictive Maintenance dataset (UCI id 601, 10000 rows, machine failure label). Pull UTC 2026-12-29.
- Metric: gate predicts failure when process minus air gap < 8.6 K and rpm < 1380. Flagged 115 rows: recall 0.3392, precision 1.0, lift 10.01x over base rate 3.39 pct, HDF recall 1.0 (TP 115, FP 0, FN 224).
- Second metric: live Manama heat-stress days tmax >= 30 C: 1 (2026-12-02, 30.4 C), mean tmax 23.45 C. Ambient join shift -3.4 K on air and process keeps the gap: recall 0.3392. Adversarial +0.5 K process shift: recall 0.1032. Run twice: identical.
- 10 thinking skills: First Principles, Bayesian, Base-rate reasoning, False positive cost, Adversarial thinking, Second-order thinking, Sensitivity analysis, Constraint, Decomposition, Expected value.
- Insight: the gap rule catches all heat-dissipation failures (115/339) with 0 false alarms; Manama gives 1 heat-stress day.
- Decision: approve the edge thermal gate for Bahrain units; keep the 30 C tmax throttle and daily ambient join.
- Risk killed: edge hardware thermal failure miss on a hot day when only process temperature is watched.
- Next deployment: P36 EU nuclear output and carbon risk board.
- Agents: Chief, Research, Frontier Engineer, CV/ML, Observation, Creative, GTM: 7/7 PASS. Log: day11/agent_log_p2.json.
