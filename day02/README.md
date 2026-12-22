# ARGUS Day 2 - 2026-12-22

Three deployments, three real public datasets, 7 agents each. Fresh clone check on 2026-12-22: `bash fetch_data_d02.sh`, `python3 test_d02.py` -> Ran 4 tests, OK. Agent logs: 21 of 21 steps PASS.
All three buyers are simulated archetypes. No client, no live hosted link.

## P1 - Bahrain space surveillance centre, planetary-defence watchboard
- Dataset: NASA NeoWs close-approach feed, 2026-12-19 to 2026-12-23, live pull.
- Reading: 30 objects, 1 flagged hazardous by NASA. No object inside the hard alert bar (20 lunar distances and 50 m across).
- Closest pass: 2018 FQ4, 16.673 lunar distances, 6,411,951 km, 10.41 km/s, about 23 m.
- Review list, 2 objects: 2015 MN116 (95.79 LD, about 667 m, risk score 4.73) and 208023 1999 AQ10 (77.08 LD, about 466 m, score 0.41, NASA flag).
- Decision: today the board shows a review list, not a page. The page rule is unchanged.
- Money: BHD 2,200 audit plus BHD 480 per month for the feed watch. Buyer: space surveillance operations head. Expand: watchboard to launch-window planning.
- Proof: `d02_p1_neows.py`, `agent_log_d02_p1.json`.

## P2 - Kuwait upstream operator, persistent flare watch
- Dataset: NASA FIRMS MODIS C6.1 global 7-day thermal feed, pulled 2026-12-22. Same feed the observation track read this morning for wildfire events; this piece asks which hot spots repeat on several nights at one place (industrial flare). Different question, different rule.
- Reading: 37 detections inside the Kuwait box 28.0-30.5 N, 46.5-48.5 E over 8 days. 19 at night (51.4 pct). 12 with confidence 80 or higher. Peak fire radiative power 97.65 MW.
- 5 km grid clustering gives 10 sites. 2 sites pass the 3-night bar.
  - 30.361 N 47.3444 E: 14 detections, 5 nights, peak 97.65 MW, mean 34.23 MW.
  - 29.0082 N 47.7495 E: 6 detections, 3 nights, peak 52.99 MW, mean 30.88 MW.
- Decision: report two sites, not 37 pixels. Send the site card to the operations planner, keep the rest in the log.
- Money: KWD 1,900 audit plus KWD 350 per month per field. Buyer: upstream operations planning head. Expand: planning to maintenance.
- Proof: `d02_p2_flare.py`, `agent_log_d02_p2.json`.

## P3 - Monaco charter fleet, sea-trial and delivery window
- Dataset: NASA POWER MERRA-2 daily point, 43.73 N 7.42 E (Ligurian Sea off Monaco), 2026-11-01 to 2026-12-18, parameters WS10M, WD10M, WS10M_MAX, T2M, pulled 2026-12-22.
- Reading: 48 usable days. Mean wind 5.23 m/s. Peak daily gust 14.37 m/s. 5 days over the 12 m/s trial gust limit.
- Best trial window: 25 days from 2026-11-24, peak gust 9.65 m/s.
- Best delivery window: 26 days from 2026-11-23, peak wind 8.78 m/s.
- Decision: book sea trials inside the window, not on a fixed date. The last 7 days of the record stay out of the window because the run ends.
- Money: EUR 4,200 one-time fleet calendar plus EUR 700 per month refresh. Buyer: fleet technical manager. Expand: calendar to berth and crew planning.
- Proof: `d02_p3_yacht.py`, `agent_log_d02_p3.json`.

## Failed or blocked today
- No live hosted link: no hosting tool in this stack. Repo, Dockerfile and dashboard JSON are the deployment proof.
- No Grafana write tool: dashboard spec only.
- 3 of 3 buyer notes are outreach drafts, not sent.
