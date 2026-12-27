# KWT-SATCOM-LINK day09 report (2026-12-27) - simulated deployment

Country: Kuwait. Industry: Radar Systems / Satellite Communications.

## Live reading
- Space weather: NOAA SWPC planetary K-index (3-hour), json product. Licence: Public domain (US Government work, NOAA). URL: https://services.swpc.noaa.gov/products/noaa-planetary-k-index.json. Rows got: 59 (latest 16 stored). Pull UTC: 2026-12-27T10:00:42Z.
- Weather: Open-Meteo forecast API, Kuwait point 29.37N 47.98E. Licence: CC BY 4.0 (Open-Meteo). URL: https://api.open-meteo.com/v1/forecast?latitude=29.37&longitude=47.98&current=temperature_2m,relative_humidity_2m,precipitation,cloud_cover,wind_speed_10m&hourly=precipitation&past_days=1&forecast_days=1&timezone=UTC. Rows got: 48. Pull UTC: 2026-12-27T10:00:42Z.
- Live Kp 1.33 at 2026-12-27T06:00:00 UTC (max 24h 2.33). Kuwait current 2026-12-27T10:00 UTC: temp 21.4 C, RH 31 pct, precip 0.0 mm, cloud 0 pct, wind 13.6 km/h.
- Link budget: 12.5 GHz, 1.2 m dish, 38,000 km, 10 Mbps. FSPL 205.98 dB, gain 41.71 dBi, G/T 19.95 dB/K, C/N0 92.57 dB-Hz, C/N 22.57 dB. Rain fade 0.0 dB, interference 0.0 dB, margin 11.57 dB vs required 11.0 dB.
- Thresholds: FIRE when margin < 3.0 dB OR Kp >= 4.0 OR precip >= 5.0 mm/h.

## Result, risk, next deployment
- Result: alert=False, fired=[]. Decision: Hold nominal Ku-band trunk and keep Kp + weather watch.
- Risk killed: False-alarm capacity cut on a quiet link.
- Operator action if crossed: Step down to QPSK 1/2, add +3 dB uplink, move trunk to backup beam, log Kp and time to spectrum office.
- Next deployment: Bahrain bio instrument batch-gate watch.

## Money and MCPs
- Buyer: Satellite communications and radar operations lead at a Kuwait national telecom and defence electronics operator (archetype). Price: 2400 KWD/year. Expansion: Network operations to RF spectrum planning.
- ROI: payback in one avoided trunk outage day if the trunk carries more than 2400 KWD/day (stated assumption).
- MCPs used: GitHub, Notion. Data via public HTTP APIs.

## Thinking skills (11)
First Principles, Systems, Decomposition, Constraint, Trade-off, Bottleneck analysis, Pre-mortem, Scenario planning, Expected value, Signal to noise, Margin of safety

Agents PASS: 7/7
