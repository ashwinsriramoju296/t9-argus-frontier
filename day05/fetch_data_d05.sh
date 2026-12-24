#!/usr/bin/env bash
# Fetch real datasets for ARGUS Day 5 P1, P2, P3. Run from day05/.
set -euo pipefail
mkdir -p data
curl -sSL -m 120 -o data/ori_pqal.json "https://raw.githubusercontent.com/pubmedqa/pubmedqa/1f00b98d5cc626844bf8c4ca513b6e62c40071ec/data/ori_pqal.json"
curl -sSL -m 60 -o data/test_ground_truth.json "https://raw.githubusercontent.com/pubmedqa/pubmedqa/master/data/test_ground_truth.json"
curl -sSL -m 120 -o data/hotels.csv "https://raw.githubusercontent.com/rfordatascience/tidytuesday/master/data/2020/2020-02-11/hotels.csv"
curl -sSL -m 120 -o data/MODIS_C6_1_Global_7d.csv "https://firms.modaps.eosdis.nasa.gov/data/active_fire/modis-c6.1/csv/MODIS_C6_1_Global_7d.csv"
echo "fetched ori_pqal.json test_ground_truth.json hotels.csv MODIS_C6_1_Global_7d.csv"
