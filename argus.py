"""ARGUS: stdlib multi-agent runner for frontier deployments. Simulated deployments only."""
import json

MISSING = -900.0


def agent(role, mcp, fn, ctx):
    try:
        out = fn(ctx)
        return {"agent": role, "mcp_used": mcp, "input": ctx.get("_input", {}), "output": out, "status": "PASS"}
    except Exception as e:  # noqa: BLE001
        return {"agent": role, "mcp_used": mcp, "input": ctx.get("_input", {}), "output": {"error": str(e)}, "status": "FAIL"}


def research(ctx):
    return {"source": "NASA POWER daily point 29.37N 47.98E", "days": ctx["n_days"], "fields": ["solar", "temp"]}


def engineer(ctx):
    return {"valid_solar_days": ctx["valid_solar"], "missing_solar": ctx["missing_solar"], "pipeline": "gap-first ingest"}


def ml(ctx):
    hi, lo = ctx["max_solar"], ctx["min_solar"]
    drop = round(100 * (hi - lo) / hi, 1)
    return {"min": lo, "max": hi, "drop_pct": drop, "flag": "low_value_outlier" if drop >= 50 else "normal"}


def observation(ctx):
    return {"alert": "feed gap and low-solar outlier", "risk": "medium", "metric": ctx["drop_pct"]}


def creative(ctx):
    return {"asset": "one alert card copy for shift handover", "text": "Solar feed gap. Do not average the gap. Cross-check before dispatch."}


def gtm(ctx):
    return {"buyer": "refinery operations planning head", "pricing": "KWD 2,500 audit + KWD 1,200 per asset per year", "expand": "operations planning to maintenance"}


def chief(ctx):
    return {"decision": "data-quality alert. Hold solar-driven dispatch until cross-check.", "result": "alert raised on 19 days of data", "next": "same runner on Bahrain care queue"}


def run_power(path="power.json"):
    d = json.load(open(path))["properties"]["parameter"]
    solar = d["ALLSKY_SFC_SW_DWN"]
    vals = {k: v for k, v in solar.items() if v > MISSING}
    ctx = {"_input": {"file": path, "days": len(solar)}, "n_days": len(solar), "valid_solar": len(vals), "missing_solar": [k for k, v in solar.items() if v <= MISSING], "min_solar": min(vals.values()), "max_solar": max(vals.values())}
    log = []
    for role, mcp, fn in [("Chief Agent", "Notion", chief), ("Research Agent", "NASA POWER API", research), ("Frontier Engineer Agent", "GitHub", engineer), ("CV/ML Agent", "Neon", ml), ("Observation Agent", "Grafana", observation), ("Creative Agent", "Canva", creative), ("GTM Agent", "HubSpot", gtm)]:
        r = agent(role, mcp, fn, ctx)
        if role == "CV/ML Agent" and r["status"] == "PASS":
            ctx["drop_pct"] = r["output"]["drop_pct"]
        if role == "Observation Agent":
            r["input"] = {"drop_pct": ctx.get("drop_pct")}
        log.append(r)
    return {"piece": "P1 Kuwait refinery", "client": "Kuwait refinery (archetype)", "label": "simulated deployment", "metrics": {"days": ctx["n_days"], "valid_solar": ctx["valid_solar"], "missing_solar": ctx["missing_solar"], "min_solar": ctx["min_solar"], "max_solar": ctx["max_solar"], "drop_pct": ctx["drop_pct"]}, "agents": log}


if __name__ == "__main__":
    p = run_power()
    json.dump(p, open("agent_log_p1.json", "w"), indent=1)
    print(p["piece"], p["metrics"], sum(a["status"] == "PASS" for a in p["agents"]), "/", len(p["agents"]))
