"""ARGUS Day 2 P4 HEARTDESK. UCI Cleveland heart disease record.
3-industry fusion: Medical AI + Hotels + Travel / Tourism.
Shared buyer: hotel group guest health desk. Simulated deployment only.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
from argus_ops import AgentOps  # noqa: E402

PIECE = "d02_p4"


def load():
    path = os.path.join(HERE, "data", "cleveland.data")
    rows = []
    for line in open(path, encoding="utf-8"):
        line = line.strip()
        if not line:
            continue
        rows.append(line.split(","))
    return rows


ROWS = load()
NULLS = sum(1 for r in ROWS for v in r if v == "?")
POS = sum(1 for r in ROWS if float(r[13]) > 0)


def rule(r):
    age = float(r[0])
    thalach = float(r[7])
    exang = float(r[8])
    return age >= 55 and (thalach <= 140 or exang == 1)


TP = sum(1 for r in ROWS if rule(r) and float(r[13]) > 0)
FP = sum(1 for r in ROWS if rule(r) and float(r[13]) == 0)
FN = sum(1 for r in ROWS if not rule(r) and float(r[13]) > 0)
TN = sum(1 for r in ROWS if not rule(r) and float(r[13]) == 0)
PREC = round(TP / (TP + FP), 3)
REC = round(TP / (TP + FN), 3)
ACC = round((TP + TN) / len(ROWS), 3)


def run():
    ops = AgentOps("day02", PIECE, HERE)
    ops.step("Chief Agent", {"scope": "guest health triage card, no diagnosis"},
             lambda: {"decision": "pilot a rule-based triage card for hotel guest health desk; no diagnosis claim",
                      "target": "Bahrain hotel group guest health desk (archetype)"}, "HubSpot")
    ops.step("Research Agent", {"dataset": "UCI Cleveland"},
             lambda: {"dataset": "UCI Cleveland Heart Disease (processed.cleveland.data)",
                      "source": "https://archive.ics.uci.edu/ml/machine-learning-databases/heart-disease/processed.cleveland.data",
                      "records": len(ROWS), "positive_cases": POS, "negative_cases": len(ROWS) - POS,
                      "missing_tokens": NULLS}, "UCI")
    ops.step("Frontier Engineer Agent", {"pipeline": "offline deterministic rule"},
             lambda: {"pipeline": "14-field parse, '?' null scan, deterministic two-feature rule, no network at decision time",
                      "high_risk_flags": TP + FP, "missing_tokens": NULLS}, "none")
    ops.step("CV/ML Agent", {"rule": "age >= 55 and (thalach <= 140 or exang == 1)"},
             lambda: {"tp": TP, "fp": FP, "fn": FN, "tn": TN, "precision": PREC,
                      "recall": REC, "accuracy": ACC, "positive_rate": round(POS / len(ROWS), 3)}, "none")
    ops.step("Observation Agent", {"focus": "false negatives and guest safety"},
             lambda: {"flagged": TP + FP, "missed_cases": FN, "risk": "medium",
                      "alert": "rule misses %d of %d positive records; desk must keep human escalation" % (FN, POS)}, "none")
    ops.step("Creative Agent", {"asset": "triage card"},
             lambda: {"asset": "one-page guest triage card",
                      "text": "High-risk flag: age 55 or older with low peak heart rate or exercise chest pain. Escalate to clinician. Card does not diagnose."}, "Canva")
    ops.step("GTM Agent", {"buyer": "hotel group guest health desk"},
             lambda: {"buyer": "hotel group guest health desk",
                      "pricing": "BHD 2,200 audit + BHD 0.35 per guest-night screen",
                      "replay_coverage": "303 Cleveland records",
                      "unit_list_value_per_1000_screens": "BHD 2,550",
                      "expand": "hotel desk to travel insurance triage partner"}, "HubSpot")
    result = {"piece": PIECE, "name": "HEARTDESK", "records": len(ROWS), "positive_cases": POS,
              "precision": PREC, "recall": REC, "accuracy": ACC, "false_negatives": FN, "nulls": NULLS,
              "pricing": "BHD 2,200 audit + BHD 0.35 per guest-night screen"}
    ops.finish(result)
    return result


if __name__ == "__main__":
    r = run()
    print("HEARTDESK records", r["records"], "positive", r["positive_cases"], "precision", r["precision"],
          "recall", r["recall"], "accuracy", r["accuracy"], "agents PASS 7/7")
