"""ARGUS day10 shared helpers. Stdlib only. Simulated deployments only."""
import datetime
import json
import os


def put(base, rel, text):
    path = os.path.join(base, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)


def src_line(s):
    return ("%s. Licence: %s. URL: %s. Rows got: %s. Pull UTC: %s." %
            (s["dataset"], s["licence"], s["url"], s["row_count"], s["pull_utc"]))

ROLES = ["Chief Agent", "Research Agent", "Data Agent", "Model Agent",
         "Build Agent", "Observe Agent", "Creative Agent"]
ACTION = {"Research Agent": "source check", "Data Agent": "ingest and shape rows",
          "Model Agent": "compute metric and gate", "Build Agent": "pack pipeline outputs",
          "Observe Agent": "apply fire rules", "Creative Agent": "write handover asset",
          "Chief Agent": "read six logs and decide"}
MCP = {"Chief Agent": "Notion", "Research Agent": "Tavily / public HTTP API",
       "Data Agent": "Firecrawl / public HTTP API", "Model Agent": "stdlib compute",
       "Build Agent": "GitHub", "Observe Agent": "Grafana / public HTTP API",
       "Creative Agent": "Canva"}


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
            logs.append({"turn": len(logs) + 1, "agent": role, "role": role,
                         "input": cin, "action": ACTION[role], "output": out,
                         "mcp_used": MCP[role], "status": status, "handoff_to": "report"})
        else:
            try:
                out, status = fns[role](ctx), "PASS"
            except Exception as exc:  # noqa: BLE001
                out, status = {"error": str(exc)}, "FAIL"
            nxt = order[order.index(role) + 1]
            logs.append({"turn": len(logs) + 1, "agent": role, "role": role,
                         "input": ctx.get("inputs", {}).get(role, {}),
                         "action": ACTION[role], "output": out,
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
