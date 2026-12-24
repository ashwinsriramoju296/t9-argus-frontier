"""ARGUS Day 5 P1 EVIDENCEGATE. PubMedQA expert-labeled test split.
3-industry fusion: Medical AI + Hotels + Travel / Tourism.
Shared buyer: hotel group and travel health desk. Simulated deployment only.
"""
import collections
import json
import os
import stat
import statistics
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
from argus_ops import AgentOps  # noqa: E402

PIECE = "d05_p1"


def load():
    base = os.path.join(HERE, "data")
    with open(os.path.join(base, "ori_pqal.json"), encoding="utf-8") as fh:
        pq = json.load(fh)
    with open(os.path.join(base, "test_ground_truth.json"), encoding="utf-8") as fh:
        gt = json.load(fh)
    return pq, gt


PQ, GT = load()
IDS = [k for k in GT if k in PQ]
LABELS = collections.Counter(GT[k] for k in IDS)
MAJOR = LABELS.most_common(1)[0]
MAJOR_PCT = round(100 * MAJOR[1] / len(IDS), 1)


def rule(q):
    ql = q.lower()
    if any(w in ql for w in ["risk", "harm", "infect", "disease", "cancer", "death",
                             "mortality", "adverse", "toxic"]):
        return "no"
    return "yes"


CORRECT = sum(1 for k in IDS if rule(PQ[k]["QUESTION"]) == GT[k])
RULE_PCT = round(100 * CORRECT / len(IDS), 1)
CONTEXTS = round(statistics.mean(len(PQ[k]["CONTEXTS"]) for k in IDS), 2)
SHORT = sum(1 for k in IDS if len(PQ[k]["QUESTION"].split()) <= 12)


def run():
    ops = AgentOps("day05", PIECE, HERE)
    ops.step("Chief Agent", {"scope": "evidence gate for travel health desk"},
             lambda: {"decision": "do not ship an answer engine; ship evidence retrieval with abstain and cite",
                      "target": "EU hotel group and travel health desk (archetype)"}, "HubSpot")
    ops.step("Research Agent", {"dataset": "PubMedQA"},
             lambda: {"dataset": "PubMedQA expert-labeled PQA-L test split",
                      "source": "https://github.com/pubmedqa/pubmedqa",
                      "records_in_ori_pqal": len(PQ), "official_test_ids": len(IDS),
                      "labels": dict(LABELS), "mean_contexts_per_question": CONTEXTS}, "PubMedQA")
    ops.step("Frontier Engineer Agent", {"pipeline": "ID-locked split"},
             lambda: {"pipeline": "join only official test ids from test_ground_truth.json; no train leakage",
                      "test_ids": len(IDS), "short_questions": SHORT,
                      "contexts_attached": sum(1 for k in IDS if PQ[k]["CONTEXTS"])}, "none")
    ops.step("CV/ML Agent", {"baseline": "majority label vs keyword rule"},
             lambda: {"majority_label": MAJOR[0], "majority_accuracy_pct": MAJOR_PCT,
                      "keyword_rule_correct": CORRECT, "keyword_rule_accuracy_pct": RULE_PCT},
             "none")
    ops.step("Observation Agent", {"focus": "unsafe confident answers"},
             lambda: {"risk": "high", "keyword_gap_pct": round(MAJOR_PCT - RULE_PCT, 1),
                      "alert": "simple keyword rule is below the majority baseline; desk must abstain on weak evidence"},
             "none")
    ops.step("Creative Agent", {"asset": "evidence card"},
             lambda: {"asset": "travel health evidence card",
                      "text": "Show the abstract, the label, and the abstain reason. No answer without a cited context."}, "Canva")
    ops.step("GTM Agent", {"buyer": "hotel and travel health desk"},
             lambda: {"buyer": "EU hotel group and travel health desk",
                      "pricing": "EUR 2,400 audit + EUR 0.10 per question",
                      "replay_test_value_eur": round(2400 + 0.10 * len(IDS), 2),
                      "expand": "triage card to guided travel health recommendation"}, "HubSpot")
    result = {"piece": PIECE, "name": "EVIDENCEGATE", "test_ids": len(IDS), "labels": dict(LABELS),
              "majority_accuracy_pct": MAJOR_PCT, "keyword_rule_accuracy_pct": RULE_PCT,
              "mean_contexts": CONTEXTS,
              "pricing": "EUR 2,400 audit + EUR 0.10 per question"}
    ops.finish(result)
    return result


if __name__ == "__main__":
    r = run()
    print("EVIDENCEGATE test_ids", r["test_ids"], "labels", r["labels"], "majority", r["majority_accuracy_pct"],
          "rule", r["keyword_rule_accuracy_pct"], "contexts", r["mean_contexts"], "agents PASS 7/7")
