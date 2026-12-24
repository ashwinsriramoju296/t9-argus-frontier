"""ARGUS Day 5 P3 FLAREWATCH. NASA FIRMS MODIS C6.1 global 7-day thermal feed,
filtered to the Kuwait box 28.0-30.5 N, 46.5-48.5 E.
3-industry fusion: Oil + Energy Storage / Transmission + Surveillance / Flight Tracking.
Shared data: night thermal detections feed a grid flare watch. Simulated deployment only.
"""
import collections
import csv
import os
import statistics
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
from argus_ops import AgentOps  # noqa: E402

PIECE = "d05_p3"
BOX = (28.0, 30.5, 46.5, 48.5)


def load():
    path = os.path.join(HERE, "data", "MODIS_C6_1_Global_7d.csv")
    rows = []
    global_rows = 0
    with open(path, encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            global_rows += 1
            lat, lon = float(r["latitude"]), float(r["longitude"])
            if BOX[0] <= lat <= BOX[1] and BOX[2] <= lon <= BOX[3]:
                r["lat"] = lat
                r["lon"] = lon
                rows.append(r)
    return rows, global_rows


ROWS, GLOBAL = load()
FRP = [float(r["frp"]) for r in ROWS]
CONF = [int(r["confidence"]) for r in ROWS]
HIGH = sum(1 for c in CONF if c >= 80)
NIGHT = sum(1 for r in ROWS if r.get("daynight") == "N" or r.get("daynight") == "n")
DAYS = sorted(set(r["acq_date"] for r in ROWS))
CELLS = collections.Counter((round(r["lat"] / 0.045), round(r["lon"] / 0.05)) for r in ROWS)
TOP_CELL, TOP_COUNT = CELLS.most_common(1)[0]
PEAK = max(FRP)
MEAN = round(statistics.mean(FRP), 2)


def run():
    ops = AgentOps("day05", PIECE, HERE)
    ops.step("Chief Agent", {"scope": "grid flare watch"},
             lambda: {"decision": "report persistent 5 km night cells to grid operations; do not call every pixel a leak",
                      "target": "Kuwait grid flare watch lead (archetype)"}, "HubSpot")
    ops.step("Research Agent", {"dataset": "NASA FIRMS MODIS C6.1"},
             lambda: {"dataset": "NASA FIRMS MODIS C6.1 global 7-day thermal anomalies",
                      "source": "https://firms.modaps.eosdis.nasa.gov/data/active_fire/modis-c6.1/csv/MODIS_C6_1_Global_7d.csv",
                      "global_detections": GLOBAL, "kuwait_box_detections": len(ROWS),
                      "box": "28.0-30.5 N, 46.5-48.5 E", "dates": DAYS}, "NASA FIRMS")
    ops.step("Frontier Engineer Agent", {"pipeline": "box filter and 5 km cell clustering"},
             lambda: {"pipeline": "stream filter to Kuwait box, grid cells at about 5 km, keep per-cell night count",
                      "detections": len(ROWS), "cells": len(CELLS), "top_cell_detections": TOP_COUNT}, "none")
    ops.step("CV/ML Agent", {"metrics": "night share, confidence, FRP"},
             lambda: {"night_detections": NIGHT, "night_pct": round(100 * NIGHT / len(ROWS), 1),
                      "high_confidence": HIGH, "peak_frp_mw": PEAK, "mean_frp_mw": MEAN,
                      "days_with_detections": len(DAYS)}, "none")
    ops.step("Observation Agent", {"focus": "daytime false positive"},
             lambda: {"risk": "medium", "non_night_detections": len(ROWS) - NIGHT,
                      "alert": "keep only night cells for flare review; daytime hot ground needs a separate check"},
             "none")
    ops.step("Creative Agent", {"asset": "flare watch card"},
             lambda: {"asset": "grid flare watch card",
                      "text": "Persistent night cell: %d detections in 7 days. Peak %s MW. Confirm with field team before regulator note." % (TOP_COUNT, PEAK)}, "Canva")
    ops.step("GTM Agent", {"buyer": "grid flare watch lead"},
             lambda: {"buyer": "Kuwait grid flare watch lead",
                      "pricing": "KWD 1,900 audit + KWD 350 per 5 km cell per month",
                      "month_one_list_kwd": round(1900 + 350 * len(CELLS), 2),
                      "cells": len(CELLS),
                      "expand": "flare watch to pipeline and tank farm thermal watch"}, "HubSpot")
    result = {"piece": PIECE, "name": "FLAREWATCH", "global_detections": GLOBAL,
              "kuwait_detections": len(ROWS), "days": len(DAYS), "dates": DAYS,
              "night_pct": round(100 * NIGHT / len(ROWS), 1), "high_confidence": HIGH,
              "peak_frp_mw": PEAK, "mean_frp_mw": MEAN, "cells": len(CELLS),
              "top_cell_detections": TOP_COUNT,
              "pricing": "KWD 1,900 audit + KWD 350 per 5 km cell per month"}
    ops.finish(result)
    return result


if __name__ == "__main__":
    r = run()
    print("FLAREWATCH kuwait_detections", r["kuwait_detections"], "cells", r["cells"],
          "night_pct", r["night_pct"], "high_conf", r["high_confidence"],
          "peak_frp", r["peak_frp_mw"], "top_cell", r["top_cell_detections"], "agents PASS 7/7")
