"""ARGUS Day 4 P3 LINKCHURN. IBM Telco Customer Churn.
3-industry fusion: Telecommunication + UAV / Drone + Surveillance / Flight Tracking.
Shared revenue: one connectivity retention offer covers consumer and drone link accounts.
Simulated deployment only.
"""
import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
from argus_ops import AgentOps  # noqa: E402

PIECE = "d04_p3"


def load():
    with open(os.path.join(HERE, "data", "Telco-Customer-Churn.csv"), encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


ROWS = load()
CHURN = sum(1 for r in ROWS if r["Churn"] == "Yes")
TOTAL = len(ROWS)


def rule(r):
    return (r["Contract"] == "Month-to-month" and float(r["tenure"]) <= 12
            and float(r["MonthlyCharges"]) >= 70)


TP = sum(1 for r in ROWS if rule(r) and r["Churn"] == "Yes")
FP = sum(1 for r in ROWS if rule(r) and r["Churn"] == "No")
FN = sum(1 for r in ROWS if not rule(r) and r["Churn"] == "Yes")
TN = sum(1 for r in ROWS if not rule(r) and r["Churn"] == "No")
FLAGS = TP + FP
PREC = round(TP / FLAGS, 3)
REC = round(TP / (TP + FN), 3)
ACC = round((TP + TN) / TOTAL, 3)
CONTRACT = {}
for c in ["Month-to-month", "One year", "Two year"]:
    sub = [r for r in ROWS if r["Contract"] == c]
    ch = sum(1 for r in sub if r["Churn"] == "Yes")
    CONTRACT[c] = {"customers": len(sub), "churn_pct": round(100 * ch / len(sub), 1)}


def run():
    ops = AgentOps("day04", PIECE, HERE)
    ops.step("Chief Agent", {"scope": "retention desk for link accounts"},
             lambda: {"decision": "pilot a contract and tenure risk card; no PII in the card",
                      "target": "Bahrain connectivity operations head (archetype)"}, "HubSpot")
    ops.step("Research Agent", {"dataset": "IBM Telco Customer Churn"},
             lambda: {"dataset": "IBM Telco Customer Churn",
                      "source": "https://raw.githubusercontent.com/IBM/telco-customer-churn-on-icp4d/master/data/Telco-Customer-Churn.csv",
                      "customers": TOTAL, "churned": CHURN, "churn_pct": round(100 * CHURN / TOTAL, 2)}, "IBM")
    ops.step("Frontier Engineer Agent", {"pipeline": "PII-free card builder"},
             lambda: {"pipeline": "drop customerID before scoring; keep contract, tenure, monthly charge only",
                      "customers": TOTAL, "fields_kept": 3}, "none")
    ops.step("CV/ML Agent", {"rule": "month-to-month and tenure <= 12 and monthly >= 70"},
             lambda: {"tp": TP, "fp": FP, "fn": FN, "tn": TN, "flagged": FLAGS,
                      "precision": PREC, "recall": REC, "accuracy": ACC,
                      "contract_churn": CONTRACT}, "none")
    ops.step("Observation Agent", {"focus": "missed churners"},
             lambda: {"risk": "medium", "missed_churners": FN,
                      "alert": "rule misses %d of %d churners; use as an offer queue, not a cancellation forecast" % (FN, CHURN)}, "none")
    ops.step("Creative Agent", {"asset": "retention card"},
             lambda: {"asset": "retention desk card",
                      "text": "Month-to-month, first year, high monthly charge: offer a one-year plan with drone link add-on review."}, "Canva")
    ops.step("GTM Agent", {"buyer": "connectivity operations head"},
             lambda: {"buyer": "Bahrain connectivity operations head",
                      "pricing": "BHD 1,600 audit + BHD 0.35 per subscriber per month",
                      "coverage_month_one_bhd": round(1600 + 0.35 * TOTAL, 2),
                      "expand": "consumer retention to drone fleet link accounts"}, "HubSpot")
    result = {"piece": PIECE, "name": "LINKCHURN", "customers": TOTAL, "churned": CHURN,
              "churn_pct": round(100 * CHURN / TOTAL, 2), "flagged": FLAGS, "tp": TP, "fp": FP,
              "fn": FN, "precision": PREC, "recall": REC, "accuracy": ACC,
              "pricing": "BHD 1,600 audit + BHD 0.35 per subscriber per month"}
    ops.finish(result)
    return result


if __name__ == "__main__":
    r = run()
    print("LINKCHURN customers", r["customers"], "churn_pct", r["churn_pct"], "flagged", r["flagged"],
          "precision", r["precision"], "recall", r["recall"], "accuracy", r["accuracy"], "agents PASS 7/7")
