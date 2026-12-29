# SKILL - Day 11 P34 KWT-COAST-RADAR-DUCT (simulated deployment, 2026-12-29)

- Track: 09 ARGUS, forward deploy frontier multi-agentic engineering
- Piece: P34 Kuwait, industry 37 Radar Systems, coastal radar ducting and clutter risk watch
- Price: KWD 4,200 per year. Buyer archetype: coastal radar operations lead at a Kuwait port and border radar operator. Expansion: radar operations to RF propagation engineering and spectrum planning.
- Live source: NASA POWER hourly point API, 29.0N 47.9E, parameters T2M, RH2M, WS2M, PS, window 2026-12-22 to 2026-12-27 UTC, 144 valid hours out of 168. URL in day11/d11_sources.py. Pull UTC 2026-12-29.
- Metric: refractivity N 292.26 to 339.29 N-units. Ducting index DRI = 0.6*max(0,(N-300)/30) + 0.4*max(0,(RH-75)/15) + 0.4*max(0,(4-WS)/3). 6 alarm hours DRI >= 1.2 from 2026-12-26T22:00 to 2026-12-27T03:00 UTC. Peak 2026-12-27T02:00 UTC, N 338.64, DRI 1.44, RH 91.02 pct, WS 2.2 m/s.
- Second metric: 20 super-refractive hours (N >= 330). Drift half A to half B 0.486. RH minus 10 pct recheck gives 0 alarms. Run twice: identical.
- 10 thinking skills: First Principles, Systems, Decomposition, Constraint, Trade-off, Bottleneck analysis, Pre-mortem, Scenario planning, Expected value, Signal to noise.
- Insight: coastal ducting came as one 6-hour cool, humid, low-wind night, not a week-long risk.
- Decision: issue ducting watch 2026-12-26T22:00 to 2026-12-27T03:00 UTC and keep manual low-altitude track confirmation on.
- Risk killed: low-altitude radar false tracks or missed targets on a ducting night.
- Next deployment: P35 Bahrain edge hardware thermal risk gate.
- Agents: Chief, Research, Frontier Engineer, CV/ML, Observation, Creative, GTM: 7/7 PASS. Log: day11/agent_log_p1.json.
