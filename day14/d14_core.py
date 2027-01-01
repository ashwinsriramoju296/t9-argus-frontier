"""ARGUS day14 shared helpers. Stdlib only. Simulated deployments only."""
import datetime
import json
import os

DATE = "2027-01-01"
ROLES = ["Chief Agent", "Research Agent", "Data Agent", "Model Agent",
         "Build Agent", "Observe Agent", "Creative Agent"]
MCP = {"Research Agent": "Tavily / public HTTP read",
       "Data Agent": "Open-Meteo / NASA POWER / Eurostat read",
       "Model Agent": "Hugging Face / Kaggle read",
       "Build Agent": "GitHub / Firecrawl",
       "Observe Agent": "Grafana read / PostHog read",
       "Creative Agent": "Canva",
       "Chief Agent": "Notion"}
SKILLS = {
 "p1": ["First Principles", "Systems thinking", "Constraint analysis", "Second-order effects", "Bottleneck analysis", "Pre-mortem", "Scenario planning", "Expected value", "Signal to noise", "Margin of safety", "Inversion", "Leverage points"],
 "p2": ["First Principles", "Bayesian update", "Base rates", "Red team", "Sensitivity analysis", "Opportunity cost", "Decision tree", "False-positive cost", "Decomposition", "Pre-mortem", "Expected value", "Root cause"],
 "p3": ["First Principles", "Red team", "Inversion", "Second-order effects", "Constraint analysis", "Bayesian update", "Pre-mortem", "Decision tree", "Scenario planning", "Base rates", "Sensitivity analysis", "Margin of safety"],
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
    for role in ROLES[1:] + ROLES[:1]:
        try:
            if role == "Chief Agent":
                cin = {"logs_read": ["%s:%s" % (a["agent"], a["status"]) for a in logs]}
                out = fns[role](ctx, logs)
            else:
                cin = ctx.get("inputs", {}).get(role, {})
                out = fns[role](ctx)
            status = "PASS"
        except Exception as exc:  # noqa: BLE001
            cin, out, status = {"error": str(exc)}, {"error": str(exc)}, "FAIL"
        logs.append({"turn": len(logs) + 1, "agent": role, "input": cin,
                     "output": out, "mcp_used": MCP[role], "status": status,
                     "timestamp": __import__("datetime").datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                     "handoff_to": (ROLES[(ROLES.index(role)+1) % len(ROLES)]),
                     "handoff_from": (ROLES[ROLES.index(role)-1] if ROLES.index(role) > 0 else "report")})
    return logs
