"""P2 Bahrain telecom operator runner. Simulated deployment."""
import csv

from argus import agent


def run_telco(path="telco.csv"):
    rows = list(csv.DictReader(open(path)))
    mm = [r for r in rows if r["Contract"] == "Month-to-month"]
    mm_churn = sum(r["Churn"] == "Yes" for r in mm)
    rate = round(100 * mm_churn / len(mm), 2)
    ctx = {"_input": {"file": path, "rows": len(rows)}, "n": len(rows), "mm_churn": mm_churn, "mm": len(mm), "rate": rate}
    fns = {
        "Research Agent": lambda c: {"source": "IBM Telco Customer Churn", "rows": c["n"]},
        "Frontier Engineer Agent": lambda c: {"ingest": "per-class feature tables", "pipeline": "care-queue panel"},
        "CV/ML Agent": lambda c: {"cohort": "month-to-month", "n": c["mm"], "churn": c["mm_churn"], "churn_rate_pct": c["rate"], "flag": "high_churn_cohort" if c["rate"] >= 40 else "normal"},
        "Observation Agent": lambda c: {"alert": "month-to-month cohort churn above 40 pct", "risk": "medium", "metric": c["rate"]},
        "Creative Agent": lambda c: {"asset": "care agent panel copy", "text": "Month-to-month contract. Offer a 12-month plan before the call ends."},
        "GTM Agent": lambda c: {"buyer": "retention desk head", "pricing": "BHD 1,400 pilot + BHD 0.35 per subscriber per month", "expand": "care queue to outbound campaigns"},
        "Chief Agent": lambda c: {"decision": "pilot on the month-to-month cohort first.", "result": "cohort churn rate measured", "next": "same runner on EU bio lab"},
    }
    order = ["Chief Agent", "Research Agent", "Frontier Engineer Agent", "CV/ML Agent", "Observation Agent", "Creative Agent", "GTM Agent"]
    mcps = {"Chief Agent": "Notion", "Research Agent": "Kaggle", "Frontier Engineer Agent": "GitHub", "CV/ML Agent": "Neon", "Observation Agent": "Grafana", "Creative Agent": "Canva", "GTM Agent": "HubSpot"}
    log = [agent(r, mcps[r], fns[r], ctx) for r in order]
    return {"piece": "P2 Bahrain telecom operator", "client": "Bahrain telecom operator (archetype)", "label": "simulated deployment", "metrics": {"rows": ctx["n"], "mm": ctx["mm"], "mm_churn": ctx["mm_churn"], "mm_churn_rate_pct": rate}, "agents": log}
