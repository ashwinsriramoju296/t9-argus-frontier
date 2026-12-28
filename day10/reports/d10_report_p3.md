# EU-RAIL-RECOVERY-GATE day10 report (2026-12-28) - simulated deployment

Country: EU. Industry: Rail / Transport. Fusion: Rail / Transport + Energy / Utilities + Real Estate / Infrastructure.

## Live reading
- Rail: Eurostat rail_pa_quartal, passengers transported, EU countries. Licence: Eurostat reuse policy (CC BY 4.0). URL: https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/rail_pa_quartal?format=JSON&lang=EN. Rows got: 91. Pull UTC: 2026-12-28T10:10:37Z.
- Dataset updated: 2026-12-04T23:00:00+0100.
- Quarter 2026-Q2 vs baseline 2019-Q2:
- DE: THS_PAS 765020 vs 725410 (ratio 1.0546); MIO_PKM 29381 vs 24858 (ratio 1.182); recovered=True strong=True
- FR: THS_PAS 345116 vs 339968 (ratio 1.0151); MIO_PKM 29210 vs 24835 (ratio 1.1762); recovered=True strong=False
- ES: THS_PAS 172073 vs 160348 (ratio 1.0731); MIO_PKM 8911 vs 7390 (ratio 1.2058); recovered=True strong=True
- IT: THS_PAS 228131 vs 225385 (ratio 1.0122); MIO_PKM 14993 vs 14806 (ratio 1.0126); recovered=True strong=False

## Result, risk, next
- recovered 4/4, strong 2/4, alert=False, alerts=[]. Decision: Release 2 expansion budget; 2 of 4 markets at strong recovery.
- Risk killed: Stalled investment after rail demand has recovered.
- Next deployment: Kuwait berth gate next cycle.

## Money and ROI
- Buyer: Network planning and investment lead at an EU rail operator or transport authority (archetype). Price: 6400 EUR/year. Expansion: Network planning to depot energy procurement.
- ROI: Payback if one deferred corridor capacity tranche avoids more than 6400 EUR/year in holding and re-tender cost (stated assumption).
- MCPs used: GitHub, Notion, Canva.

## Thinking skills (12)
First Principles, Systems, Decomposition, Constraint, Trade-off, Base rates, Sensitivity analysis, Pre-mortem, Scenario planning, Expected value, Leverage points, Signal to noise

Agents PASS: 7/7
