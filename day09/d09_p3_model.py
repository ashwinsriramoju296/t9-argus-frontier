"""MON-MARINE-WINDOW model. Monaco marine operating-window watch.

Simulated deployment. Null wave falls back to wind-only gate, marked DEGRADED.
"""
SKILLS = ["First Principles", "Systems", "Decomposition", "Constraint", "Trade-off",
          "Optionality", "Scenario planning", "Pre-mortem", "Base rates",
          "Expected value", "Margin of safety"]


def evaluate(readings, value):
    t = value["thresholds"]
    date = value["date"]
    mar, wind = readings["marine"], readings["wind"]
    widx = {ts: i for i, ts in enumerate(wind["time"])}
    open_h, blocked_h, gap_h, fallback_h = [], [], [], []
    for i, ts in enumerate(mar["time"]):
        if not ts.startswith(date):
            continue
        h = ts[11:16]
        wave, swell = mar["wave_m"][i], mar["swell_m"][i]
        j = widx.get(ts)
        w = wind["speed_kmh"][j] if j is not None else None
        g = wind["gust_kmh"][j] if j is not None else None
        ok_wind = (w is not None and g is not None
                   and w <= t["wind_open_max_kmh"] and g <= t["gust_open_max_kmh"])
        if wave is None or swell is None:
            gap_h.append(h)
            if ok_wind:
                open_h.append(h)
                fallback_h.append(h)
            else:
                blocked_h.append(h)
            continue
        if wave <= t["wave_open_max_m"] and swell <= t["swell_open_max_m"] and ok_wind:
            open_h.append(h)
        else:
            blocked_h.append(h)
    mode = ("DEGRADED-FALLBACK" if fallback_h else "DEGRADED-NO-GO") if gap_h else "NORMAL"
    best = ("09:00 to 11:00 UTC" if all(x in open_h for x in ("09:00", "10:00", "11:00"))
            else (open_h[0] if open_h else "none"))
    return {
        "piece": "MON-MARINE-WINDOW", "date": date, "window_open": bool(open_h),
        "mode": mode, "open_hours": open_h, "blocked_hours": blocked_h,
        "gap_hours": gap_h, "fallback_hours": fallback_h,
        "window_text": "%s to %s UTC" % (open_h[0], open_h[-1]) if open_h else "none",
        "best_hours": best,
        "reason": "wave <= %s m, swell <= %s m, wind <= %s km/h, gust <= %s km/h" % (
            t["wave_open_max_m"], t["swell_open_max_m"],
            t["wind_open_max_kmh"], t["gust_open_max_kmh"]),
        "fallback_rule": ("if marine wave is null: reopen only on wind-only gate "
                          "(wind <= %s km/h, gust <= %s km/h) and mark DEGRADED; "
                          "if wind is null too, hold" % (
                              t["wind_open_max_kmh"], t["gust_open_max_kmh"])),
        "thresholds": t, "risk_level": "LOW" if open_h else "HIGH",
        "decision": ("Run marine ops inside %s window; no-go outside%s" % (
            open_h[0] + " to " + open_h[-1], " (fallback active)" if fallback_h else "")
            if open_h else "Hold all marine ops today"),
        "risk_killed": ("Crew and vessel sent to sea outside a safe wave and wind window"
                        if open_h else "Crew risk in a closed window"),
        "next_deployment": "Kuwait satcom link-budget watch next cycle",
    }
