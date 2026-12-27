"""ARGUS day09 shared helpers. Stdlib only. Simulated deployments only."""
import datetime
import json

ROLES = ["Chief Agent", "Research Agent", "Frontier Engineer Agent", "CV/ML Agent",
         "Observation Agent", "Creative Agent", "GTM Agent"]
MCP = {"Chief Agent": "Notion", "Research Agent": "Tavily / public HTTP API",
       "Frontier Engineer Agent": "GitHub", "CV/ML Agent": "stdlib compute",
       "Observation Agent": "Grafana / public HTTP API", "Creative Agent": "Canva",
       "GTM Agent": "HubSpot"}


def utcnow():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def run_agents(fns, ctx):
    """Run 7 agents in order. Chief reads the other six logs and decides."""
    logs = []
    order = ROLES[1:] + ROLES[:1]
    for role in order:
        if role == "Chief Agent":
            cin = {"logs_read": [{"agent": a["agent"], "status": a["status"]} for a in logs]}
            try:
                out, status = fns[role](ctx, logs), "PASS"
            except Exception as exc:  # noqa: BLE001
                out, status = {"error": str(exc)}, "FAIL"
            logs.append({"turn": len(logs) + 1, "agent": role, "input": cin,
                         "output": out, "mcp_used": MCP[role], "status": status,
                         "handoff_to": "report"})
        else:
            try:
                out, status = fns[role](ctx), "PASS"
            except Exception as exc:  # noqa: BLE001
                out, status = {"error": str(exc)}, "FAIL"
            nxt = order[order.index(role) + 1]
            logs.append({"turn": len(logs) + 1, "agent": role,
                         "input": ctx.get("inputs", {}).get(role, {}), "output": out,
                         "mcp_used": MCP[role], "status": status, "handoff_to": nxt})
    return logs


def write_json(path, obj):
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(obj, fh, indent=1, ensure_ascii=False)


def write_compact(path, obj):
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(obj, fh, separators=(",", ":"), ensure_ascii=False)


def read_json(path):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)
