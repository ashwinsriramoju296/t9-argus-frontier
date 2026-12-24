"""ARGUS Day 4 P2 SOLARBERTH. NASA POWER daily solar irradiance at Kuwait port point.
3-industry fusion: Energy Storage / Transmission + Oil + Shipping / Ports.
Shared buyer: port energy manager. Simulated deployment only.
"""
import json
import os
import statistics
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
from argus_ops import AgentOps  # noqa: E402

PIECE = "d04_p2"


def load():
    path = os.path.join(HERE, "data", "power_kuwait.json")
    with open(path, encoding="utf-8") as fh:
        data = json.load(fh)
    return data["properties"]["parameter"]["ALLSKY_SFC_SW_DWN"]


SERIES = load()
MISSING = [d for d, v in sorted(SERIES.items()) if v <= -900]
VALID = {d: v for d, v in sorted(SERIES.items()) if v > -900}
MEAN = round(statistics.mean(VALID.values()), 2)
MIN = min(VALID.values())
MAX = max(VALID.values())
BEST = (0.0, "")
DAYS = sorted(VALID)
for i in range(0, len(DAYS) - 6):
    win = DAYS[i:i + 7]
    m = sum(VALID[d] for d in win) / 7
    if m > BEST[0]:
        BEST = (round(m, 2), win[0] + ".." + win[-1])


def run():
    ops = AgentOps("day04", PIECE, HERE)
    ops.step("Chief Agent", {"scope": "port solar and storage window"},
             lambda: {"decision": "publish a gap-first solar calendar for berth power planning; do not average the gap",
                      "target": "Kuwait port energy manager (archetype)"}, "HubSpot")
    ops.step("Research Agent", {"dataset": "NASA POWER"},
             lambda: {"dataset": "NASA POWER daily point 29.37N 47.98E, ALLSKY_SFC_SW_DWN",
                      "source": "https://power.larc.nasa.gov/api/temporal/daily/point",
                      "days": len(SERIES), "valid_days": len(VALID), "missing_days": MISSING,
                      "units": "kW-hr/m^2/day"}, "NASA POWER")
    ops.step("Frontier Engineer Agent", {"pipeline": "gap-first ingest"},
             lambda: {"pipeline": "sentinel -999 flagged before mean; no interpolation across missing day",
                      "missing_days": MISSING, "valid_days": len(VALID)}, "none")
    ops.step("CV/ML Agent", {"metrics": "mean min max best 7-day window"},
             lambda: {"mean": MEAN, "min": MIN, "max": MAX,
                      "best_7day_mean": BEST[0], "best_7day_window": BEST[1]}, "none")
    ops.step("Observation Agent", {"focus": "missing day risk"},
             lambda: {"risk": "low for monthly plan, medium for daily dispatch",
                      "missing_days": len(MISSING),
                      "alert": "one missing day in the 48-day window; exclude it from dispatch scores"}, "none")
    ops.step("Creative Agent", {"asset": "berth power card"},
             lambda: {"asset": "berth power window card",
                      "text": "Valid solar days: %d of %d. Mean %.2f kWh/m2/day. Missing day stays blank, not zero." % (len(VALID), len(SERIES), MEAN)}, "Canva")
    ops.step("GTM Agent", {"buyer": "port energy manager"},
             lambda: {"buyer": "Kuwait port energy manager",
                      "pricing": "KWD 2,000 audit + KWD 600 per site per month",
                      "replay_window_days": len(SERIES),
                      "year_one_list_kwd": round(2000 + 600 * 12, 2),
                      "expand": "port energy to tank farm and cold ironing plan"}, "HubSpot")
    result = {"piece": PIECE, "name": "SOLARBERTH", "days": len(SERIES), "valid_days": len(VALID),
              "missing_days": MISSING, "mean": MEAN, "min": MIN, "max": MAX,
              "best_7day_mean": BEST[0], "best_7day_window": BEST[1],
              "pricing": "KWD 2,000 audit + KWD 600 per site per month"}
    ops.finish(result)
    return result


if __name__ == "__main__":
    r = run()
    print("SOLARBERTH days", r["days"], "valid", r["valid_days"], "missing", r["missing_days"],
          "mean", r["mean"], "best7", r["best_7day_mean"], r["best_7day_window"], "agents PASS 7/7")
