"""ARGUS shared multi-agent ops logger. Stdlib only. Simulated deployments only.

Every piece uses the same 7 named agents. Each agent writes its own log file
under <day>/logs/<piece>/ and the combined run log is <day>/agent_log_<piece>.json.
Every log line carries a real UTC timestamp, turn number, handoff_from,
handoff_to, mcp_used, input, output and status.
"""
import json
import os
from datetime import datetime, timezone

ROLES = [
    "Chief Agent",
    "Research Agent",
    "Frontier Engineer Agent",
    "CV/ML Agent",
    "Observation Agent",
    "Creative Agent",
    "GTM Agent",
]


def now_utc():
    return datetime.now(timezone.utc).isoformat(timespec="milliseconds").replace("+00:00", "Z")


def slug(role):
    return role.lower().replace("/", "_").replace(" ", "_")


class AgentOps:
    def __init__(self, day, piece, here):
        self.day = day
        self.piece = piece
        self.here = here
        self.logs_dir = os.path.join(here, "logs", piece)
        os.makedirs(self.logs_dir, exist_ok=True)
        self.entries = []
        self.turn = 0

    def step(self, role, agent_input, fn, mcp_used="none"):
        idx = ROLES.index(role)
        nxt = ROLES[idx + 1] if idx + 1 < len(ROLES) else "operator_handoff"
        prev = ROLES[idx - 1] if idx > 0 else "start"
        self.turn += 1
        ts = now_utc()
        try:
            out = fn()
            status = "PASS"
        except Exception as exc:  # noqa: BLE001
            out = {"error": str(exc)}
            status = "FAIL"
        entry = {
            "piece": self.piece,
            "agent": role,
            "turn": self.turn,
            "timestamp": ts,
            "handoff_from": prev,
            "handoff_to": nxt,
            "mcp_used": mcp_used,
            "input": agent_input,
            "output": out,
            "status": status,
        }
        self.entries.append(entry)
        path = os.path.join(self.logs_dir, slug(role) + ".json")
        with open(path, "w", encoding="utf-8") as handle:
            json.dump(
                {"piece": self.piece, "agent": role, "entries": [entry]},
                handle,
                indent=1,
                sort_keys=True,
            )
        return out

    def finish(self, result):
        combined = {
            "piece": self.piece,
            "day": self.day,
            "label": "simulated deployment for an archetype buyer",
            "roles": ROLES,
            "turns": len(self.entries),
            "handoffs": [
                {"from": e["agent"], "to": e["handoff_to"], "timestamp": e["timestamp"]}
                for e in self.entries
            ],
            "result": result,
            "agents": self.entries,
        }
        path = os.path.join(self.here, "agent_log_%s.json" % self.piece)
        with open(path, "w", encoding="utf-8") as handle:
            json.dump(combined, handle, indent=1, sort_keys=True)
        return combined
