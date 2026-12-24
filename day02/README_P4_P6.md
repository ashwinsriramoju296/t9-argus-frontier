# ARGUS Day 2 extra - 2026-12-24

New pieces P4, P5 and P6 added for the catch-up shipment. Existing P1, P2 and P3 files and `test_d02.py` are not changed.

## P4 - HEARTDESK
- Industries: Medical AI, Hotels, Travel / Tourism. Fusion: shared buyer (hotel group guest health desk).
- Dataset: UCI Cleveland Heart Disease, 303 records, 139 positive, 164 negative.
- Result: rule TP 65, FP 24, FN 74, TN 140. Precision 73.0 percent, recall 46.8 percent, accuracy 67.7 percent.
- Pricing: BHD 2,200 audit plus BHD 0.35 per guest-night screen.
- Proof: `d02_p4_heartdesk.py`, `agent_log_d02_p4.json`, `logs/`, `report_d02_p4.md`.

## P5 - PULSEWATCH
- Industries: Medical AI, Telecommunication, Space / Mission Control. Fusion: shared data (one ECG stream).
- Dataset: MIT-BIH Arrhythmia record 100, first 60 seconds slice, 21,600 frames at 360 Hz.
- Result: 74 beats, 74.0 bpm, mean RR 812.3 ms, min 656 ms, max 994 ms.
- Pricing: KWD 1,800 audit plus KWD 0.60 per monitored hour.
- Proof: `d02_p5_pulsewatch.py`, `agent_log_d02_p5.json`, `logs/`, `report_d02_p5.md`.

## P6 - TOXSCREEN
- Industries: Fashion, Retail, Medical AI. Fusion: shared data (one ingredient screen).
- Dataset: Tox21, 7,831 compounds, 12 assays, 16,026 missing assay cells.
- Result: 2,872 compounds with 1 or more positive assays, 804 with 3 or more. Top assay SR-ARE at 16.2 percent.
- Pricing: EUR 3,000 audit plus EUR 0.05 per compound screen.
- Proof: `d02_p6_toxscreen.py`, `agent_log_d02_p6.json`, `logs/`, `report_d02_p6.md`.

## Run

```
bash fetch_data_d02_extra.sh
python3 test_d02_extra.py -v
```

Real result: Ran 3 tests, OK.

BLOCKED-TOOL: no hosting credential is available in this run, so the public repo link is the proof of work. No live hosted link. All buyers are archetypes and every deployment is simulated.
