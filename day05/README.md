# ARGUS Day 5 - 2026-12-24

Three multi-agent proofs, 7 named agents each, 7 thinking skills, 3-industry fusion, real public datasets.

## P1 - EVIDENCEGATE
- Industries: Medical AI, Hotels, Travel / Tourism. Fusion: shared buyer (hotel group and travel health desk).
- Dataset: PubMedQA expert-labeled PQA-L test split, 500 official test IDs.
- Result: labels yes 276, no 169, maybe 55. Majority label accuracy 55.2 percent. Keyword rule accuracy 50.8 percent. Mean contexts 3.38. Decision: reject answer engine, ship evidence retrieval with abstain.
- Pricing: EUR 2,400 audit plus EUR 0.10 per question.
- Proof: `d05_p1_evidencegate.py`, `agent_log_d05_p1.json`, `logs/`, `report_d05_p1.md`.

## P2 - BOOKGUARD
- Industries: Hotels, Resorts, Travel / Tourism. Fusion: shared revenue (one cancellation review queue).
- Dataset: Kaggle Hotel Booking Demand, 119,390 bookings, 44,224 canceled.
- Result: cancel rate 37.04 percent. Rule flags 11,566, precision 99.5 percent, recall 26.0 percent, accuracy 72.6 percent.
- Pricing: EUR 3,500 audit plus EUR 0.02 per booking scored.
- Proof: `d05_p2_bookguard.py`, `agent_log_d05_p2.json`, `logs/`, `report_d05_p2.md`.

## P3 - FLAREWATCH
- Industries: Oil, Energy Storage / Transmission, Surveillance / Flight Tracking. Fusion: shared data (one night thermal feed).
- Dataset: NASA FIRMS MODIS C6.1 global 7-day feed, Kuwait box 28.0 to 30.5 N, 46.5 to 48.5 E.
- Result: 45,899 global detections. Kuwait box: 52 detections over 7 dates, 57.7 percent night, 14 high confidence, peak FRP 97.65 MW, mean 22.32 MW, 12 cells, top cell 16 detections.
- Pricing: KWD 1,900 audit plus KWD 350 per 5 km cell per month.
- Proof: `d05_p3_flarewatch.py`, `agent_log_d05_p3.json`, `logs/`, `report_d05_p3.md`.

## Run

```
bash fetch_data_d05.sh
python3 test_d05.py -v
```

Real result: Ran 3 tests, OK.

BLOCKED-TOOL: no hosting credential is available in this run, so the public repo link is the proof of work. No live hosted link. All buyers are archetypes and every deployment is simulated.
