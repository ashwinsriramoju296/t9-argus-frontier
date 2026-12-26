"""Shared pieces for the ARGUS Track 9 day 8 simulated deployments.

Every piece is a *simulated deployment*. Nothing here connects to a live
control room. Readings are the real public values fetched on 2026-12-26 and
stored next to each piece in readings.json.
"""
import json
import os


def load_json(path):
    with open(path, "r", encoding="utf-8") as handle:
        return json.load(handle)


def load_piece(local_dir):
    """Load readings.json and value.json from a piece folder."""
    return (
        load_json(os.path.join(local_dir, "readings.json")),
        load_json(os.path.join(local_dir, "value.json")),
    )


def agent_step(role, agent_input, action, output, status="OK"):
    """One agent log entry: role, input, action, output, status."""
    return {
        "role": role,
        "input": agent_input,
        "action": action,
        "output": output,
        "status": status,
    }


def check_agent_log(log, min_agents=5, required=("Research", "Data", "Model", "Observe", "Chief")):
    roles = [entry["role"] for entry in log]
    missing = [role for role in required if role not in roles]
    return {
        "count": len(log),
        "ok": len(log) >= min_agents and not missing,
        "missing": missing,
    }
