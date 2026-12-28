"""BHR-DUST-SITE-GATE model. Simulated deployment."""
SKILLS = ["First Principles", "Systems", "Decomposition", "Constraint", "Trade-off",
          "Base rates", "Root cause", "Pre-mortem", "Scenario planning",
          "Expected value", "Leverage points", "Margin of safety"]
FUSION = "Construction / Engineering + Facilities Management + Insurance / Risk"


def evaluate(readings, value):
    t = value["thresholds"]
    date = value["date"]
    air = readings["air"]
    flagged, by_pm10, by_dust = [], 0, 0
    for i, ts in enumerate(air["time"]):
        if not ts.startswith(date):
            continue
        pm10, dust = air["pm10"][i], air["dust"][i]
        hi_p = pm10 is not None and pm10 > t["pm10_fire_ugm3"]
        hi_d = dust is not None and dust > t["dust_fire_ugm3"]
        by_pm10 += int(hi_p)
        by_dust += int(hi_d)
        if hi_p or hi_d:
            flagged.append(ts)
    n = sum(1 for ts in air["time"] if ts.startswith(date))
    rate = round(100.0 * len(flagged) / n, 1) if n else 0.0
    hold = rate > t["flag_rate_fire_pct"]
    pm10s = [x for x in air["pm10"] if x is not None]
    dusts = [x for x in air["dust"] if x is not None]
    return {
        "piece": "BHR-DUST-SITE-GATE", "date": date, "alert": bool(hold), "row_count": n,
        "flagged_rows": len(flagged), "flag_rate_pct": rate, "by_pm10": by_pm10,
        "by_dust": by_dust, "first_flagged": flagged[0] if flagged else None,
        "last_flagged": flagged[-1] if flagged else None,
        "max_pm10": max(pm10s) if pm10s else None, "max_dust": max(dusts) if dusts else None,
        "max_pm2_5": max([x for x in air["pm2_5"] if x is not None]),
        "thresholds": {"pm10_fire_ugm3": t["pm10_fire_ugm3"],
                       "dust_fire_ugm3": t["dust_fire_ugm3"],
                       "flag_rate_fire_pct": t["flag_rate_fire_pct"]},
        "risk_level": "HIGH" if hold else "LOW",
        "decision": ("Hold outdoor works in the %s flagged hours; run dust control and "
                     "re-check each hour" % len(flagged) if hold
                     else "Run full shift; keep hourly dust gate"),
        "risk_killed": ("Worker exposure to a dust peak and rework from a stopped pour" if hold
                        else "Unneeded site stop cost"),
        "next_deployment": "EU rail recovery gate next",
    }
