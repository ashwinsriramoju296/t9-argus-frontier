#!/usr/bin/env bash
# Fetch real datasets for ARGUS Day 6 P1, P2, P3. Run from day06/.
set -euo pipefail
mkdir -p data
curl -sSL -m 180 -o data/airline_routes.json "https://raw.githubusercontent.com/Jonty/airline-route-data/main/airline_routes.json"
curl -sSL -m 120 -o data/ports.csv "https://datahub.io/core/world-port-index/r/ports.csv"
curl -sSL -m 120 -o data/vacheron.csv "https://raw.githubusercontent.com/philmorefkoung/Webscrapped-Watch-Dataset/master/dataset/vacheron.csv"
echo "fetched airline_routes.json ports.csv vacheron.csv"