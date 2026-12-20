"""P3 EU bio instrument lab runner. Simulated deployment."""
import csv

from argus import agent


def run_heart(path="heart.data"):
    cols = "age sex cp trestbps chol fbs restecg thalach exang oldpeak slope ca thal num".split()
    rows = [dict(zip(cols, r)) for r in csv.reader(open(path)) if r]
    held = [r for r in rows if r["ca"] == "?" or r["thal"] == "?"]
    pos = sum(r["num"] != "0" for r in rows)
    ctx = {"_input": {"file": path, "rows": len(rows)}, "n": len(rows), "held": len(held), "pos": pos}
    fns = {
        "Research Agent": lambda c: {"source": "UCI Cleveland heart disease", "rows": c["n"]},
        "Frontier Engineer Agent": lambda c: {"gate": "required fields ca and thal", "pipeline": "ingest gate with hold queue"},
        "CV/ML Agent": lambda c: {"positive": c["pos"], "held_missing_ca_or_thal": c["held"], "flag": "incomplete_rows_held" if c["held"] else "clean"},
        "Observation Agent": lambda c: {"alert": "held rows would have passed silently", "risk": "medium", "metric": c["held"]},
        "Creative Agent": lambda c: {"asset": "lab QC alert copy", "text": "6 rows held. Missing ca or thal. Send to QC."},
        "GTM Agent": lambda c: {"buyer": "lab quality manager", "pricing": "EUR 3,500 audit + EUR 1,500 per month", "expand": "ingest gate to cold-chain monitoring"},
        "Chief Agent": lambda c: {"decision": "hold 6 rows, no clinical use without site validation.", "result": "gate blocked incomplete rows", "next": "day 2 new builds"},
    }
    order = ["Chief Agent", "Research Agent", "Frontier Engineer Agent", "CV/ML Agent", "Observation Agent", "Creative Agent", "GTM Agent"]
    mcps = {"Chief Agent": "Notion", "Research Agent": "Tavily", "Frontier Engineer Agent": "GitHub", "CV/ML Agent": "Neon", "Observation Agent": "Grafana", "Creative Agent": "Canva", "GTM Agent": "HubSpot"}
    log = [agent(r, mcps[r], fns[r], ctx) for r in order]
    return {"piece": "P3 EU bio instrument lab", "client": "EU bio instrument lab (archetype)", "label": "simulated deployment", "metrics": {"rows": ctx["n"], "positive": pos, "held": ctx["held"]}, "agents": log}
