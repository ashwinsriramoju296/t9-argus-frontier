#!/usr/bin/env bash
# ARGUS Day 2 data pull. Real public sources only.
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p data
curl -s -o data/neows.json "https://api.nasa.gov/neo/rest/v1/feed?start_date=2026-12-19&end_date=2026-12-23&api_key=DEMO_KEY"
curl -s -o data/power_monaco.json "https://power.larc.nasa.gov/api/temporal/daily/point?parameters=WS10M,WD10M,WS10M_MAX,T2M&community=RE&longitude=7.42&latitude=43.73&start=20261101&end=20261220&format=JSON"
curl -s -o data/modis.csv "https://firms.modaps.eosdis.nasa.gov/data/active_fire/modis-c6.1/csv/MODIS_C6_1_Global_7d.csv"
ls -la data
