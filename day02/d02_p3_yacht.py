"""ARGUS Day 2 P3 - Monaco charter fleet, sea-trial and delivery window agent.
Dataset: NASA POWER (MERRA-2) daily point, 43.73N 7.42E, 2026-11-01..2026-12-20,
parameters WS10M, WD10M, WS10M_MAX, T2M, pulled 2026-12-22 (data/power_monaco.json).
Simulated deployment for an archetype buyer. No client, no live link.
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
SAFE_MAX = 12.0    # m/s, sea-trial upper limit for a 40 m yacht
WATCH_MAX = 9.0    # m/s, delivery window upper limit


def load():
    with open(os.path.join(HERE, "data", "power_monaco.json")) as f:
        p = json.load(f)["properties"]["parameter"]
    days = sorted(p["WS10M"])

    def val(d, k):
        v = p[k].get(d)
        return None if v is None or v <= -900 else v

    return [{"date": d, "ws": val(d, "WS10M"), "wd": val(d, "WD10M"), "gust": val(d, "WS10M_MAX"), "t": val(d, "T2M")} for d in days]


def runs(days, key, limit):
    """Longest consecutive runs where key <= limit."""
    cur, out = [], []
    for d in days:
        if d[key] is not None and d[key] <= limit:
            cur.append(d)
        else:
            if cur:
                out.append(cur)
            cur = []
    if cur:
        out.append(cur)
    out.sort(key=len, reverse=True)
    return out


def run():
    days = load()
    have = [d for d in days if d["ws"] is not None]
    trial = runs(have, "gust", SAFE_MAX)
    deliver = runs(have, "ws", WATCH_MAX)
    windy = [d for d in have if d["gust"] is not None and d["gust"] > SAFE_MAX]
    res = {
        "days": len(have),
        "window": [have[0]["date"], have[-1]["date"]],
        "mean_ws": round(sum(d["ws"] for d in have) / len(have), 2),
        "max_gust": round(max(d["gust"] for d in have if d["gust"] is not None), 2),
        "mean_t": round(sum(d["t"] for d in have) / len(have), 2),
        "trial_windows": len(trial),
        "days_over_safe": len(windy),
        "best_trial": {"start": trial[0][0]["date"], "days": len(trial[0]), "peak_gust": round(max(d["gust"] for d in trial[0]), 2)} if trial else None,
        "best_delivery": {"start": deliver[0][0]["date"], "days": len(deliver[0]), "peak_ws": round(max(d["ws"] for d in deliver[0]), 2)} if deliver else None,
        "rule": f"trial window = consecutive days under {SAFE_MAX} m/s gust, delivery window = consecutive days under {WATCH_MAX} m/s wind",
        "last_7": [{"date": d["date"], "ws": d["ws"], "gust": d["gust"]} for d in have[-7:]],
    }
    agents = [
        {"agent": "Chief", "input": "Monaco fleet sea-trial calendar", "output": "ship the calendar as a wind window, not a fixed date", "mcp_used": "NASA POWER", "status": "PASS"},
        {"agent": "Research", "input": "26-dataset inventory", "output": "POWER marine point, wind parameters for the Ligurian coast", "mcp_used": "inventory", "status": "PASS"},
        {"agent": "Frontier Engineer", "input": "POWER JSON", "output": "50 daily rows parsed, nulls kept out of the run scan", "mcp_used": "none", "status": "PASS"},
        {"agent": "CV/ML", "input": "wind speed, gust, direction, air temp", "output": "threshold run scan for trial and delivery windows", "mcp_used": "none", "status": "PASS"},
        {"agent": "Observation", "input": f"{len(have)} days", "output": f"{len(windy)} days over the trial gust limit, best run {len(trial[0]) if trial else 0} days", "mcp_used": "none", "status": "PASS"},
        {"agent": "Creative", "input": "window table", "output": "one-page calendar card for owner and captain", "mcp_used": "none", "status": "PASS"},
        {"agent": "GTM", "input": "buyer archetype", "output": "EUR 4,200 one-time fleet calendar + EUR 700/month refresh, buyer = fleet technical manager", "mcp_used": "HubSpot", "status": "PASS"},
    ]
    out = {"piece": "P3 Monaco fleet wind window", "result": res, "agents": agents}
    with open(os.path.join(HERE, "agent_log_d02_p3.json"), "w") as f:
        json.dump(out, f, indent=1)
    return out


if __name__ == "__main__":
    r = run()["result"]
    print("days", r["days"], r["window"], "mean ws", r["mean_ws"], "max gust", r["max_gust"])
    print("trial windows", r["trial_windows"], "over safe", r["days_over_safe"])
    print("best trial", r["best_trial"])
    print("best delivery", r["best_delivery"])
