# Track 9 ARGUS - Day 8 - 3 chief proofs

**Simulated deployment.** Day 8 of a 20 day run. Date: 2026-12-26.
Each piece is a multi-agent watch system that reads live public data and turns
it into one risk call a chief would act on.

## The 3 pieces

| Piece | Folder | Country | Industries fused | Alert today | Price |
|---|---|---|---|---|---|
| WATERSURGE | `piece1_kuwait_water` | Kuwait (KWD) | 58 Water / Desalination + 59 Hydrology + 7 Renewable Energy | **FIRES** (HIGH) | 1,850 KWD/yr |
| SEAWATCH | `piece2_bahrain_offshore` | Bahrain (BHD) | 12 Deep Sea + 3 Offshore + 39 Telecommunication | clear (LOW) | 3,600 BHD/yr |
| YARDMARGIN | `piece3_monaco_yacht` | Monaco / EU (EUR) | 11 Yacht / Car-Yacht Dealing + 13 Hotel + 54 Growth / Revenue Analytics | clear (LOW) | 12,000 EUR/yr |

Fusion lines:
- WATERSURGE: desalination intake depends on dry-run length and dust load, and solar output sets backup power margin, so one watch reads all three.
- SEAWATCH: offshore crews and subsea telecom cable landings share one sea-state and space-weather window, so one watch calls go/no-go for both.
- YARDMARGIN: a Monaco yacht dealer sells viewing time and a hotel sells the same guest night, so one sea-wave and buyer-wealth watch sets one price.

## Agents

Each piece runs 6 agents: Research, Data, Model, Observe, Red Team, Chief.
Each step is logged in `<piece>/agents_log.json` and `<piece>/run_log.md` with
role, input, action, output and status. The Chief step ends with decision,
risk killed and next action.

Thinking skills per piece: 11 named in each `watch.py` (`THINKING_SKILLS`).

## Live data (real values fetched 2026-12-26 UTC)

Key raw responses are in `live/`. Per-piece readings are in `<piece>/readings.json`.
Sources: NASA POWER, Open-Meteo weather, Open-Meteo air quality, Open-Meteo
marine, NOAA SWPC, USGS earthquakes, World Bank Indicators, Frankfurter (ECB),
CoinGecko, GitHub API, Stack Exchange API.

## Deploy shape

Per piece: `Dockerfile`, `grafana.json`, `schema.json`, `value.json` (real fire
thresholds and money), `readings.json`, `agents_log.json`, `verdict.json`,
`run_log.md`.

BLOCKED-TOOL: no Docker daemon to build the images and no public URL to host a
run, so the files are committed as the deployable shape.

## Run

```
python3 piece1_kuwait_water/watch.py
python3 piece2_bahrain_offshore/watch.py
python3 piece3_monaco_yacht/watch.py
python3 -m pytest tests -q
```

No third-party packages are needed at runtime. Tests need `pytest` only.

## Tests

`python3 -m pytest tests -q` from a fresh clone of this `day08` folder.

## Tools used

GitHub, Google Sheets, Notion, Linear, Jira, Slack, Grafana (search only, instance
was loading), Gmail (draft), HubSpot (search only, zero matches), Hugging Face,
Kaggle. Data reads used public HTTP APIs through the terminal.

## Untouched tools

See the Chief Decision section on the Notion page for the full list of tools not
touched and why.
