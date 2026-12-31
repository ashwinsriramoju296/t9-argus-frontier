# KWT-SATCOM-DUST-MARGIN day13 report (2026-12-31) - simulated deployment

Country: Kuwait. Industry: SatCom. Fusion: SatCom + Oil + Telecom.
Why one buyer: The field telecom operator keeps oil-field SCADA on satellite, the oil control room on the same link and the telecom SLA on the same dashboard.

## Live reading
- Open-Meteo air-quality API, Kuwait oil field 29.0N 47.5E. Licence: CC BY 4.0 (Open-Meteo). URL: https://air-quality-api.open-meteo.com/v1/air-quality?latitude=29.0&longitude=47.5&hourly=dust,pm10,pm2_5&past_days=1&forecast_days=1&timezone=UTC. Rows got: 48. Unit: ug/m3. Pull UTC: 2026-12-31T09:49:41Z.
- 2026-12-31 UTC: 24 hours. Peak dust 478.0 ug/m3 at 2026-12-31T22:00. Peak PM10 320.4 ug/m3 at 2026-12-31T22:00. Dust range 86.0 to 478.0.
- Result: 13 fade hours (2026-12-31T07:00 to 2026-12-31T23:00 UTC). alert=True. Run twice: identical.

## Result, risk, next
- Insight: Dust fade, not rain, sets the VSAT margin: 13 hours cross the line on 2026-12-31 UTC and dust peaks at 478.0 ug/m3 at 2026-12-31T22:00, with PM10 at 320.4 ug/m3.
- Decision: Switch field VSAT traffic to the backup transponder and cap low-margin links in the 13 flagged hours, 2026-12-31T07:00 to 2026-12-31T23:00 UTC; keep the normal schedule outside them.
- Risk killed: A satellite link drop during a dust storm that cuts SCADA telemetry from the oil field
- Sub-service ID: ARGUS-SS-P40. Next deployment: P41 Bahrain SoC thermal yield gate next

## Money and ROI
- Buyer: VSAT network operations lead at a Kuwait oil-field communications operator (archetype). Price: 4600 KWD/year. Expansion: Kuwait energy telecom forum briefing, then a direct note to the operator NOC desk.
- ROI: Payback if one avoided VSAT outage and one avoided SLA credit during a dust event save more than 4600 KWD/year (stated assumption).
- MCPs used: GitHub, Notion, Slack, Linear, Jira, Google Sheets, Canva, Tavily, Grafana, PostHog, HubSpot, Google Tasks.

## Thinking skills (12)
First Principles, Systems thinking, Constraint analysis, Second-order effects, Bottleneck analysis, Pre-mortem, Scenario planning, Expected value, Signal to noise, Margin of safety, Inversion, Leverage points

## Agents (7)
- Research Agent: PASS. mcp_used: Tavily / NASA POWER read.
- Frontier Engineer Agent: PASS. mcp_used: GitHub / Firecrawl.
- CV/ML Agent: PASS. mcp_used: Hugging Face / Kaggle read.
- Observation Agent: PASS. mcp_used: Grafana read / PostHog read.
- Creative Agent: PASS. mcp_used: Canva.
- GTM Agent: PASS. mcp_used: HubSpot read / Slack.
- Chief Agent: PASS. mcp_used: Notion.

Agents PASS: 7/7

## Outreach draft (draft only, not sent)
Subject: KWT-SATCOM-DUST-MARGIN
Draft: Lead with today's dust: 13 hours cross the fade line and dust peaks at 478 ug/m3 at 22:00 UTC. Offer a two-week pilot on the operator's VSAT telemetry log.

Live deploy: FAIL (no Docker daemon, no hosted URL). Repo, Dockerfile, grafana_dashboard.json and schema.json committed as proof.
Fetched UTC: 2026-12-31T09:49:41Z.
