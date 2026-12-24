#!/usr/bin/env bash
# Fetch real datasets for ARGUS Day 2 P4, P5, P6. Run from day02/.
set -euo pipefail
mkdir -p data
curl -sSL -m 60 -o data/cleveland.data "https://archive.ics.uci.edu/ml/machine-learning-databases/heart-disease/processed.cleveland.data"
curl -sSL -m 60 -o data/100.hea "https://physionet.org/files/mitdb/1.0.0/100.hea"
curl -sSL -m 60 -o data/100.dat "https://physionet.org/files/mitdb/1.0.0/100.dat"
head -c 64800 data/100.dat > data/100_60s.dat
curl -sSL -m 90 -o data/tox21.csv.gz "https://deepchemdata.s3-us-west-1.amazonaws.com/datasets/tox21.csv.gz"
echo "fetched cleveland.data 100.dat 100_60s.dat tox21.csv.gz"
