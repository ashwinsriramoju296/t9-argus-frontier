# MON-MARINE-WINDOW day09 report (2026-12-27) - simulated deployment

Country: Monaco. Industry: Yacht / Deep Sea.

## Live reading
- Marine: Open-Meteo marine API, Monaco point 43.73N 7.42E. Licence: CC BY 4.0 (Open-Meteo). URL: https://marine-api.open-meteo.com/v1/marine?latitude=43.73&longitude=7.42&hourly=wave_height,wave_period,swell_wave_height&past_days=1&forecast_days=1&timezone=UTC. Rows got: 48. Pull UTC: 2026-12-27T10:00:42Z.
- Wind: Open-Meteo forecast API, Monaco point 43.73N 7.42E. Licence: CC BY 4.0 (Open-Meteo). URL: https://api.open-meteo.com/v1/forecast?latitude=43.73&longitude=7.42&hourly=wind_speed_10m,wind_gusts_10m&past_days=1&forecast_days=1&timezone=UTC. Rows got: 48. Pull UTC: 2026-12-27T10:00:42Z.
- Thresholds: OPEN hour when wave <= 0.45 m AND swell <= 0.4 m AND wind <= 10.0 km/h AND gust <= 20.0 km/h.
- Today 2026-12-27 window: 00:00 to 11:00 UTC. Open hours: 00:00,01:00,04:00,05:00,06:00,07:00,08:00,09:00,10:00,11:00. Blocked hours: 02:00,03:00,12:00,13:00,14:00,15:00,16:00,17:00,18:00,19:00,20:00,21:00,22:00,23:00. Mode: NORMAL. Null wave rows: 0.

## Result, risk, next deployment
- Result: window_open=True. Reason: wave <= 0.45 m, swell <= 0.4 m, wind <= 10.0 km/h, gust <= 20.0 km/h. Decision: Run marine ops inside 00:00 to 11:00 window; no-go outside.
- Fallback: if marine wave is null: reopen only on wind-only gate (wind <= 10.0 km/h, gust <= 20.0 km/h) and mark DEGRADED; if wind is null too, hold.
- Risk killed: Crew and vessel sent to sea outside a safe wave and wind window.
- Next deployment: Kuwait satcom link-budget watch next cycle.

## Money and MCPs
- Buyer: Yacht charter and deep-sea survey operations manager in Monaco (archetype). Price: 4200 EUR/year. Expansion: Marine operations to insurance underwriting.
- ROI: one avoided lost charter day worth more than 4200 EUR pays the year (stated assumption).
- MCPs used: GitHub, Notion. Data via public HTTP APIs.

## Thinking skills (11)
First Principles, Systems, Decomposition, Constraint, Trade-off, Optionality, Scenario planning, Pre-mortem, Base rates, Expected value, Margin of safety

Agents PASS: 7/7
