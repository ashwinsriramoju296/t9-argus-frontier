# Day 04 P2 - SOLARBERTH

Simulated deployment for an archetype buyer. No client data, no live hosted link.

BLOCKED-TOOL: no hosting credential is available in this run, so the public repo link is the proof of work.

## Dataset
- NASA POWER daily point at 29.37 N, 47.98 E, parameter ALLSKY_SFC_SW_DWN, 2026-11-01 to 2026-12-15. Source: https://power.larc.nasa.gov/api/temporal/daily/point . Fetched 2026-12-24 by `fetch_data_d04.sh`.

## 3-industry fusion
- Energy Storage / Transmission
- Oil
- Shipping / Ports

Fusion logic: shared buyer. A port energy manager buys one solar and storage window for cranes, tank farm pumps and berthed ships. One generation forecast and one storage schedule serve all three loads. One site, one power plan.

## Frontier engineering angle
Gap-first ingest. The API sentinel -999 is flagged before any mean is taken. The missing day stays blank and is never interpolated. A seven day rolling window picks the strongest charging window.

## Thinking skills demonstrated
1. First Principles: treat a missing day as missing, not as zero solar.
2. Computational: compute mean, min, max and best 7-day window over 44 valid days.
3. Observation: locate the missing date before planning.
4. Constraint: single point, daily resolution, one parameter.
5. Decision: publish a solar and storage window, not a firm generation guarantee.
6. Economic: price audit plus site monthly fee in KWD.
7. Risk: daily dispatch needs a live meter check because one day is missing.

## Live multi-agent ops evidence
Run: `python3 d04_p2_solarberth.py`. Combined log: `agent_log_d04_p2.json`. Per-agent logs under `logs/` for all 7 agents. The combined log has 7 turns, 7 handoffs, UTC timestamps and PASS status for each agent.

## Result
- Window: 45 days. Valid days: 44. Missing day: 20261106.
- Mean irradiance 3.39 kWh/m2/day. Min 0.4726. Max 4.3534.
- Best 7-day window mean 4.12 kWh/m2/day, from 2026-11-11 to 2026-11-17.
- Decision: publish a berth power window and exclude the missing day from dispatch scores. Do not average the gap.

## Risk
- One missing day in 45. Mitigation: keep the sentinel in the output and refresh before dispatch.
- A single grid point does not cover a whole port. Mitigation: add one point per berth before scale.
- Solar is weather dependent. Mitigation: pair the window with storage state, not a firm output promise.

## ROI
- Pricing: KWD 2,000 audit plus KWD 600 per site per month.
- Year one list value for one site: KWD 2,000 plus KWD 7,200, total KWD 9,200. This is a price model, not a client contract.
- Buyer test: compare the annual fee with one month of port fuel or peak-charge data.

## Outreach message
Subject: a solar and storage window for your berth and tank farm loads

Hello, I built SOLARBERTH from a NASA POWER daily point at 29.37 N, 47.98 E. Over 45 days it found 44 valid days, one missing day, a mean of 3.39 kWh/m2/day and a best 7-day window of 4.12 kWh/m2/day. The proof keeps the missing day blank and never averages it. Code, fetch script and agent logs are in the public repo: https://github.com/ashwinsriramoju296/t9-argus-frontier . Pricing starts at KWD 2,000 audit plus KWD 600 per site per month. This is a simulated deployment, not a client claim.
