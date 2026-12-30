"""ARGUS day12 shared helpers. Stdlib only. Simulated deployments only."""
import datetime
import json
import os

DATE = "2026-12-30"
ROLES = ["Chief Agent", "Research Agent", "Frontier Engineer Agent", "CV/ML Agent",
         "Observation Agent", "Creative Agent", "GTM Agent"]
MCP = {"Chief Agent": "Notion", "Research Agent": "Tavily / public HTTP API",
       "Frontier Engineer Agent": "Firecrawl / GitHub",
       "CV/ML Agent": "Hugging Face / Kaggle dataset read",
       "Observation Agent": "Grafana read / PostHog read",
       "Creative Agent": "Canva", "GTM Agent": "HubSpot read / Slack"}
SKILLS = {
 "p1": ["First Principles", "Systems", "Decomposition", "Constraint", "Trade-off",
        "Bottleneck analysis", "Pre-mortem", "Scenario planning", "Expected value",
        "Signal to noise", "Margin of safety", "Optionality"],
 "p2": ["First Principles", "Bayesian", "Base-rate reasoning", "False positive cost",
        "Adversarial thinking", "Second-order thinking", "Sensitivity analysis",
        "Constraint", "Decomposition", "Expected value", "Pre-mortem", "Decision theory"],
 "p3": ["First Principles", "Systems", "Constraint", "Trade-off", "Bottleneck analysis",
        "Pre-mortem", "Scenario planning", "Expected value", "Signal to noise",
        "Margin of safety", "Optionality", "Base-rate reasoning"],
}


def utcnow():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def write_json(path, obj, compact=False):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        if compact:
            json.dump(obj, fh, separators=(",", ":"), ensure_ascii=False)
        else:
            json.dump(obj, fh, indent=1, ensure_ascii=False)


def read_json(path):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def src_line(s):
    return "%s. Licence: %s. URL: %s. Rows got: %s. Unit: %s. Pull UTC: %s." % (
        s["dataset"], s["licence"], s["url"], s["rows"], s["unit"], s["pull_utc"])


def run_agents(fns, ctx):
    logs = []
    order = ROLES[1:] + ROLES[:1]
    for role in order:
        try:
            if role == "Chief Agent":
                cin = {"logs_read": ["%s:%s" % (a["agent"], a["status"]) for a in logs]}
                out = fns[role](ctx, logs)
            else:
                cin = ctx.get("inputs", {}).get(role, {})
                out = fns[role](ctx)
            status = "PASS"
        except Exception as exc:  # noqa: BLE001
            cin = {"error": str(exc)}
            out, status = {"error": str(exc)}, "FAIL"
        logs.append({"turn": len(logs) + 1, "agent": role, "input": cin,
                     "output": out, "mcp_used": MCP[role], "status": status})
    return logs