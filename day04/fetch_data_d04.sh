#!/usr/bin/env bash
# Fetch real datasets for ARGUS Day 4 P1, P2, P3. Run from day04/.
set -euo pipefail
mkdir -p data
curl -sSL -m 120 -o data/train_FD001.txt "https://raw.githubusercontent.com/cyrilli/TurboEngine_Dataset_NASA/master/CMAPSSData/train_FD001.txt"
curl -sSL -m 60 -o data/power_kuwait.json "https://power.larc.nasa.gov/api/temporal/daily/point?parameters=ALLSKY_SFC_SW_DWN&community=RE&longitude=47.98&latitude=29.37&start=20261101&end=20261215&format=JSON"
curl -sSL -m 90 -o data/Telco-Customer-Churn.csv "https://raw.githubusercontent.com/IBM/telco-customer-churn-on-icp4d/master/data/Telco-Customer-Churn.csv"
echo "fetched train_FD001.txt power_kuwait.json Telco-Customer-Churn.csv"
