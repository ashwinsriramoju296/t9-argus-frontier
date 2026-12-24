# ARGUS Day 4 - 2026-12-24

Three multi-agent proofs, 7 named agents each, 7 thinking skills, 3-industry fusion, real public datasets.

## P1 - TURBOTRIAGE
- Industries: Aircraft MRO, Aerospace, Defence Electronics. Fusion: shared buyer (fleet maintenance command).
- Dataset: NASA C-MAPSS FD001, 100 engines, 20,631 rows.
- Result: mean life 206.3 cycles, median 199, min 128, max 362. Fleet prior MAE 33.7 cycles. Midlife sensor trend MAE 114.3 cycles. Late alarm 7 flags, 6 true, 1 false, precision 85.7 percent.
- Pricing: KWD 2,800 audit plus KWD 450 per engine per year.
- Proof: `d04_p1_turbotriage.py`, `agent_log_d04_p1.json`, `logs/`, `report_d04_p1.md`.

## P2 - SOLARBERTH
- Industries: Energy Storage / Transmission, Oil, Shipping / Ports. Fusion: shared buyer (port energy manager).
- Dataset: NASA POWER daily point 29.37 N, 47.98 E, 2026-11-01 to 2026-12-15.
- Result: 45 days, 44 valid, missing day 20261106, mean 3.39 kWh/m2/day, min 0.4726, max 4.3534, best 7-day mean 4.12 from 2026-11-11 to 2026-11-17.
- Pricing: KWD 2,000 audit plus KWD 600 per site per month.
- Proof: `d04_p2_solarberth.py`, `agent_log_d04_p2.json`, `logs/`, `report_d04_p2.md`.

## P3 - LINKCHURN
- Industries: Telecommunication, UAV / Drone, Surveillance / Flight Tracking. Fusion: shared revenue (one retention desk).
- Dataset: IBM Telco Customer Churn, 7,043 customers, 1,869 churned.
- Result: churn 26.54 percent. Month-to-month 42.7 percent, one year 11.3 percent, two year 2.8 percent. Rule flags 860, precision 69.2 percent, recall 31.8 percent, accuracy 78.1 percent.
- Pricing: BHD 1,600 audit plus BHD 0.35 per subscriber per month.
- Proof: `dd4_p3_linkchurn.py`, `agent_log_d04_p3.json`, `logs/`, `report_d04_p3.md`.

## Run

```
bash fetch_data_d04.sh
python3 test_d04.py -v
```

Real result: Ran 3 tests, OK.

BLOCKED-TOOL: no hosting credential is available in this run, so the public repo link is the proof of work. No live hosted link. All buyers are archetypes and every deployment is simulated.
