# Day 05 P3 - FLAREWATCH

Simulated deployment for an archetype buyer. No client data, no live hosted link.

BLOCKED-TOOL: no hosting credential is available in this run, so the public repo link is the proof of work.

## Dataset
- NASA FIRMS MODIS C6.1 global 7-day thermal anomalies, filtered to the Kuwait box 28.0 to 30.5 N, 46.5 to 48.5 E. Global file 45,899 detections, box 52 detections over 7 dates. Source: https://firms.modaps.eosdis.nasa.gov/data/active_fire/modis-c6.1/csv/MODIS_C6_1_Global_7d.csv . Fetched 2026-12-24 by `fetch_data_d05.sh`.

## 3-industry fusion
- Oil
- Energy Storage / Transmission
- Surveillance / Flight Tracking

Fusion logic: shared data. One night thermal detection feed serves oil flare review and grid operations. The same 5 km cell card feeds the flight tracking watch desk. One data feed, three operators, one escalation path.

## Frontier engineering angle
Box filter into about 5 km cells with a night-only review gate. The pipeline streams 45,899 global rows and keeps only the Kuwait box. The cell card ranks persistence, not a single hot pixel.

## Thinking skills demonstrated
1. First Principles: a flare is a repeated night source at one place, not one bright pixel.
2. Computational: count detections, night share, confidence and FRP in the box.
3. Observation: separate night and day detections before a regulator note.
4. Constraint: one global CSV, no live satellite tasking, standard library only.
5. Decision: send 12 cell cards to operations, not all 52 detections.
6. Economic: price audit plus per-cell monthly fee in KWD.
7. Risk: daytime hot ground can mimic a flare, so keep the night gate.

## Live multi-agent ops evidence
Run: `python3 d05_p3_flarewatch.py`. Combined log: `agent_log_d05_p3.json`. Per-agent logs under `logs/` for all 7 agents. The combined log has 7 turns, 7 handoffs, UTC timestamps and PASS status for each agent.

## Result
- Global detections: 45,899. Kuwait box detections: 52. Dates: 2026-12-17 to 2026-12-24 (7 dates).
- Night detections: 30 of 52, 57.7 percent.
- High confidence 80 or above: 14. Peak FRP 97.65 MW. Mean FRP 22.32 MW.
- Cells: 12. Top cell: 16 detections in 7 days.
- Decision: report 12 cell cards with the top cell first. Keep night gate for flare review and send daytime detections to a separate ground check.

## Risk
- Daytime hot ground can be mistaken for a flare. Mitigation: night gate plus field confirmation before any regulator note.
- MODIS resolution is coarse. Mitigation: use cell persistence, not exact coordinates, in the card.
- One week is short. Mitigation: refresh weekly and track cell persistence across weeks.

## ROI
- Pricing: KWD 1,900 audit plus KWD 350 per 5 km cell per month.
- Month one list value on 12 box cells: KWD 1,900 plus KWD 4,200, total KWD 6,100. This is a price model, not a client contract.
- Buyer test: one month of field checks on the top 2 cells against the audit and cell fee.

## Outreach message
Subject: persistent night thermal cells for your flare and grid watch

Hello, I built FLAREWATCH on the NASA FIRMS MODIS C6.1 global 7-day feed. In the Kuwait box it found 52 detections across 7 dates, 57.7 percent at night, a peak FRP of 97.65 MW and 12 about-5 km cells, with one cell holding 16 detections. The output is 12 cell cards for field confirmation, not an accusation against any operator. Code, fetch script and agent logs are in the public repo: https://github.com/ashwinsriramoju296/t9-argus-frontier . Pricing starts at KWD 1,900 audit plus KWD 350 per 5 km cell per month. This is a simulated deployment, not a client claim.
