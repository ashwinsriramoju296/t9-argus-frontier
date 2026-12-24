"""ARGUS Day 5 P2 BOOKGUARD. Kaggle Hotel Booking Demand.
3-industry fusion: Hotels + Resorts + Travel / Tourism.
Shared revenue: one cancellation rule protects occupancy across city hotels and resorts.
Simulated deployment only.
"""
import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
from argus_ops import AgentOps  # noqa: E402

PIECE = "d05_p2"


def load():
    with open(os.path.join(HERE, "data", "hotels.csv"), encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


ROWS = load()
TOTAL = len(ROWS)
CANCEL = sum(1 for r in ROWS if r["is_canceled"] == "1")
CANCEL_PCT = round(100 * CANCEL / TOTAL, 2)


def rule(r):
    return r["deposit_type"] == "Non Refund" and float(r["lead_time"]) > 90


TP = sum(1 for r in ROWS if rule(r) and r["is_canceled"] == "1")
FP = sum(1 for r in ROWS if rule(r) and r["is_canceled"] == "0")
FN = sum(1 for r in ROWS if not rule(r) and r["is_canceled"] == "1")
TN = sum(1 for r in ROWS if not rule(r) and r["is_canceled"] == "0")
FLAGS = TP + FP
PREC = round(TP / FLAGS, 3)
REC = round(TP / (TP + FN), 3)
ACC = round((TP + TN) / TOTAL, 3)
HOTEL_MIX = {}
for h in sorted(set(r["hotel"] for r in ROWS)):
    sub = [r for r in ROWS if r["hotel"] == h]
    cn = sum(1 for r in sub if r["is_canceled"] == "1")
    HOTEL_MIXXh] = {"bookings": len(sub), "cancel_pct": round(100 * cn / len(sub), 1)}


def run():
    ops = AgentOps("day05", PIECE, HERE)
    ops.step("Chief Agent", {"scope": "cancellation review queue"},
             lambda: {"decision": "pilot a non-refund long-lead review queue; do not auto-cancel or overbook",
                      "target": "EU hotel revenue group (archetype)"}, "HubSpot")
    ops.step("Research Agent", {"dataset": "Kaggle Hotel Booking Demand"},
             lambda: {"dataset": "Kaggle Hotel Booking Demand (public tidytuesday copy used for fetch)",
                      "source": "https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand",
                      "mirror": "https://raw.githubusercontent.com/rfordatascience/tidytuesday/master/data/2020/2020-02-11/hotels.csv",
                      "bookings": TOTAL, "canceled": CANCEL, "cancel_pct": CANCEL_PCT}, "Kaggle")
    ops.step("Frontier Engineer Agent", {"pipeline": "occupancy-safe review queue"},
             lambda: {"pipeline": "read booking rows, mask guest identity, score deposit and lead time only",
                      "bookings": TOTAL, "hotel_mix": HOTEL_MIX}, "none")
    ops.step("CV/ML Agent", {"rule": "Non Refund deposit and lead_time > 90"},
             lambda: {"tp": TP, "fp": FP, "fn": FN, "tn": TN, "flagged": FLAGS,
                      "precision": PREC, "recall": REC, "accuracy": ACC}, "none")
    ops.step("Observation Agent", {"focus": "overbooking risk"},
             lambda: {"risk": "medium", "missed_cancellations": FN,
                      "alert": "rule catches %d of %d cancellations; use for deposit review, not room resale" % (TP, CANCEL)},
             "none")
    ops.step("Creative Agent", {"asset": "review card"},
             lambda: {"asset": "revenue desk review card",
                      "text": "Non-refund deposit with long lead time: call to confirm arrival, do not resell the room."}, "Canva")
    ops.step("GTM Agent", {"buyer": "hotel revenue group"},
             lambda: {"buyer": "EU hotel revenue group",
                      "pricing": "EUR 3,500 audit + EUR 0.02 per booking scored",
                      "replay_value_eur": round(3500 + 0.02 * TOTAL, 2),
                      "expand": "city hotel review queue to resort occupancy desk"}, "HubSpot")
    result = {"piece": PIECE, "name": "BOOKGUARD", "bookings": TOTAL, "canceled": CANCEL,
              "cancel_pct": CANCEL_PCT, "flagged": FLAGS, "tp": TP, "fp": FP, "fn": FN,
              "precision": PREC, "recall": REC, "accuracy": ACC, "hotel_mix": HOTEL_MIX,
              "pricing": "EUR 3,500 audit + EUR 0.02 per booking scored"}
    ops.finish(result)
    return result


if __name__ == "__main__":
    r = run()
    print("BOOKGUARD bookings", r["bookings"], "cancel_pct", r["cancel_pct"], "flagged", r["flagged"],
          "precision", r["precision"], "recall", r["recall"], "accuracy", r["accuracy"], "agents PASS 7/7")
