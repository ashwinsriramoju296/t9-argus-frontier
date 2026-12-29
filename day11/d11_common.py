"""ARGUS day11 shared helpers. Stdlib only. Simulated deployments only."""
import datetime
import json
import os

ROLES = ["Chief Agent", "Research Agent", "Frontier Engineer Agent", "CV/ML Agent",
         "Observation Agent", "Creative Agent", "GTM Agent"]
MCP = {"Chief Agent": "Notion", "Research Agent": "Tavily / public HTTP API",
       "Frontier Engineer Agent": "Firecrawl / GitHub",
       "CV/ML Agent": "Hugging Face / Kaggle dataset read",
       "Observation Agent": "Grafana read / PostHog read",
       "Creative Agent": "Canva", "GTM Agent": "HubSpot read / Slack"}


def utcnow():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def put(base, rel, text):
    path = os.path.join(base, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)


def src_line(s):
    return ("%s. Licence: %s. URL: %s. Rows got: %s. Pull UTC: %s." %
            (s["dataset"], s["licence"], s["url"], s["row_count"], s["pull_utc"]))


def write_json(path, obj):
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(obj, fh, indent=1, ensure_ascii=False)


def write_compact(path, obj):
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(obj, fh, separators=(",", ":"), ensure_ascii=False)


def read_json(path):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def run_agents(fns, ctx):
    """Run 7 agents in order. Chief reads the other six logs and decides."""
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
