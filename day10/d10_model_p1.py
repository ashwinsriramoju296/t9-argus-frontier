"""KWT-PORT-BERTH-GATE model. Simulated deployment."""
SKILLS = ["First Principles", "Systems", "Decomposition", "Constraint", "Trade-off",
          "Bottleneck analysis", "Pre-mortem", "Scenario planning", "Expected value",
          "Signal to noise", "Margin of safety", "Optionality"]
FUSION = "Ports / Logistics + Shipping / Maritime + Energy / Utilities"


def evaluate(readings, value):
    t = value["thresholds"]
    date = value["date"]
    mar, wind = readings["marine"], readings["wind"]
    widx = {ts: i for i, ts in enumerate(wind["time"])}
    open_h, blocked_h, gap_h, fb_h = [], [], [], []
    for i, ts in enumerate(mar["time"]):
        if not ts.startswith(date):
            continue
        h = ts[11:16]
        wave = mar["wave_m"][i]
        j = widx.get(ts)
        w = wind["speed_kmh"][j] if j is not None else None
        g = wind["gust_kmh"][j] if j is not None else None
        ok_wind = (w is not None and g is not None
                   and w <= t["wind_open_max_kmh"] and g <= t["gust_open_max_kmh"])
        if wave is None:
            gap_h.append(h)
            if ok_wind:
                open_h.append(h)
                fb_h.append(h)
            else:
                blocked_h.append(h)
            continue
        if wave <= t["wave_open_max_m"] and ok_wind:
            open_h.append(h)
        else:
            blocked_h.append(h)
    mode = ("DEGRADED-FALLBACK" if fb_h else "DEGRADED-NO-GO") if gap_h else "NORMAL"
    waves = [x for x in mar["wave_m"] if x is not None]
    w24 = [x for x in wind["speed_kmh"] if x is not None]
    gusts = [x for x in wind["gust_kmh"] if x is not None]
    return {
        "piece": "KWT-PORT-BERTH-GATE", "date": date, "berth_open": bool(open_h), "mode": mode,
        "open_hours": open_h, "blocked_hours": blocked_h, "gap_hours": gap_h,
        "fallback_hours": fb_h,
        "window_text": "%s to %s UTC" % (open_h[0], open_h[-1]) if open_h else "none",
        "max_wave_m": max(waves) if waves else None, "max_wind_kmh": max(w24) if w24 else None,
        "max_gust_kmh": max(gusts) if gusts else None,
        "reason": "wave <= %s m, wind <= %s km/h, gust <= %s km/h" % (
            t["wave_open_max_m"], t["wind_open_max_kmh"], t["gust_open_max_kmh"]),
        "fallback_rule": ("if wave is null: reopen only on wind gate and mark DEGRADED; "
                          "if wind is null too, hold"),
        "thresholds": t, "risk_level": "LOW" if open_h else "HIGH",
        "decision": ("Open berth window %s; hold outside%s" % (
            ("%s to %s" % (open_h[0], open_h[-1])) if open_h else "none",
            " (fallback active)" if fb_h else "") if open_h else "Hold all berth ops today"),
        "risk_killed": ("Cargo vessel sent to a berth in unsafe wave or wind"
                        if open_h else "Cargo risk in a closed berth window"),
        "next_deployment": "Bahrain dust site gate next",
    }
