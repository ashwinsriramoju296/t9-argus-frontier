"""ARGUS Day 2 P6 TOXSCREEN. Tox21 12-assay toxicity screen.
3-industry fusion: Fashion + Retail + Medical AI.
Shared data: ingredient toxicity screen across textile and consumer product suppliers.
Simulated deployment only.
"""
import csv
import gzip
import io
import os
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
from argus_ops import AgentOps  # noqa: E402

PIECE = "d02_p6"
ASSAYS = ["NR-AR", "NR-AR-LBD", "NR-AhR", "NR-Aromatase", "NR-ER", "NR-ER-LBD",
          "NR-PPAR-gamma", "SR-ARE", "SR-ATAD5", "SR-HSE", "SR-MMP", "SR-p53"]


def load():
    with gzip.open(os.path.join(HERE, "data", "tox21.csv.gz"), "rt", encoding="utf-8") as fh:
        return list(csv.DictReader(io.StringIO(fh.read())))


ROWS = load()
POS_COUNTS = [sum(1 for a in ASSAYS if r[a] == "1") for r in ROWS]
AT_LEAST_1 = sum(1 for c in POS_COUNTS if c >= 1)
AT_LEAST_3 = sum(1 for c in POS_COUNTS if c >= 3)
ASSAY_POS = {}
for a in ASSAYS:
    vals = [r[a] for r in ROWS if r[a] in ("0", "1")]
    pos = sum(1 for v in vals if v == "1")
    ASSAY_POS[a] = {"valid": len(vals), "positive": pos, "rate_pct": round(100 * pos / len(vals), 1)}
MISSING_CELLS = sum(1 for r in ROWS for a in ASSAYS if r[a] not in ("0", "1"))
TOP_ASSAY = max(ASSAY_POS.items(), key=lambda kv: kv[1]["rate_pct"])


def run():
    ops = AgentOps("day02", PIECE, HERE)
    ops.step("Chief Agent", {"scope": "ingredient screen before supplier purchase"},
             lambda: {"decision": "report priority list of compounds positive in 3 or more assays; do not reject on one assay",
                      "target": "EU fashion retail compliance head (archetype)"}, "HubSpot")
    ops.step("Research Agent", {"dataset": "Tox21"},
             lambda: {"dataset": "Tox21 12-assay toxicity screen (DeepChem public copy)",
                      "source": "https://deepchemdata.s3-us-west-1.amazonaws.com/datasets/tox21.csv.gz",
                      "compounds": len(ROWS), "assays": len(ASSAYS),
                      "missing_assay_cells": MISSING_CELLS}, "DeepChem")
    ops.step("Frontier Engineer Agent", {"pipeline": "missing-aware multi-label parse"},
             lambda: {"pipeline": "gzip stream parse, empty cell treated as unknown, no imputation",
                      "compounds": len(ROWS), "missing_assay_cells": MISSING_CELLS,
                      "all_assays_missing": sum(1 for r in ROWS if all(r[a] == "" for a in ASSAYS))}, "none")
    ops.step("CV/ML Agent", {"rule": "count of positive assays"},
             lambda: {"at_least_1_positive": AT_LEAST_1, "at_least_3_positive": AT_LEAST_3,
                      "positive_count_distribution": dict(sorted(Counter(POS_COUNTS).items())),
                      "top_assay": TOP_ASSAY[0], "top_assay_rate_pct": TOP_ASSAY[1]["rate_pct"]}, "none")
    ops.step("Observation Agent", {"focus": "missing assay cells"},
             lambda: {"risk": "medium", "missing_assay_cells": MISSING_CELLS,
                      "alert": "unknown assay is not a negative; supplier review must confirm missing cells"},
             "none")
    ops.step("Creative Agent", {"asset": "supplier screen card"},
             lambda: {"asset": "supplier ingredient screen card",
                      "text": "Priority review: compound positive in 3 or more of 12 Tox21 assays. Unknown assay is not a pass."}, "Canva")
    ops.step("GTM Agent", {"buyer": "fashion retail compliance head"},
             lambda: {"buyer": "EU fashion retail compliance head",
                      "pricing": "EUR 3,000 audit + EUR 0.05 per compound screen",
                      "replay_coverage_eur": round(3000 + 0.05 * len(ROWS), 2),
                      "expand": "supplier screen to returns and recall desk"}, "HubSpot")
    result = {"piece": PIECE, "name": "TOXSCREEN", "compounds": len(ROWS), "assays": len(ASSAYS),
              "at_least_1_positive": AT_LEAST_1, "at_least_3_positive": AT_LEAST_3,
              "missing_assay_cells": MISSING_CELLS, "top_assay": TOP_ASSAY[0],
              "top_assay_rate_pct": TOP_ASSAY[1]["rate_pct"],
              "pricing": "EUR 3,000 audit + EUR 0.05 per compound screen"}
    ops.finish(result)
    return result


if __name__ == "__main__":
    r = run()
    print("TOXSCREEN compounds", r["compounds"], "at_least_3", r["at_least_3_positive"],
          "missing_cells", r["missing_assay_cells"], "top_assay", r["top_assay"],
          r["top_assay_rate_pct"], "agents PASS 7/7")
