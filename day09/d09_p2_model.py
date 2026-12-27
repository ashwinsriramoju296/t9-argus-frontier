"""BHR-BIO-BATCH-GATE model. Bahrain instrument batch-gate watch.

Simulated deployment.
"""
SKILLS = ["First Principles", "Systems", "Decomposition", "Constraint", "Trade-off",
          "Base rates", "Root cause", "Pre-mortem", "Scenario planning",
          "Expected value", "Leverage points"]


def evaluate(readings, value):
    t = value["thresholds"]
    rows = readings["rows"]
    n = len(rows["time"])
    flagged, by_temp, by_rh = [], 0, 0
    for i in range(n):
        hi_t = rows["temperature_c"][i] > t["temp_max_c"]
        hi_rh = rows["rh_pct"][i] > t["rh_max_pct"]
        by_temp += int(hi_t)
        by_rh += int(hi_rh)
        if hi_t or hi_rh:
            flagged.append(rows["time"][i])
    rate = round(100.0 * len(flagged) / n, 1) if n else 0.0
    hold = rate > t["flag_rate_fire_pct"]
    return {
        "piece": "BHR-BIO-BATCH-GATE", "alert": bool(hold), "row_count": n,
        "flagged_rows": len(flagged), "flag_rate_pct": rate,
        "by_temp": by_temp, "by_rh": by_rh,
        "first_flagged": flagged[0] if flagged else None,
        "last_flagged": flagged[-1] if flagged else None,
        "max_rh_pct": max(rows["rh_pct"]), "min_temp_c": min(rows["temperature_c"]),
        "max_temp_c": max(rows["temperature_c"]),
        "max_gust_kmh": max(rows["gust_kmh"]),
        "thresholds": {"temp_max_c": t["temp_max_c"], "rh_max_pct": t["rh_max_pct"],
                       "flag_rate_fire_pct": t["flag_rate_fire_pct"]},
        "risk_level": "HIGH" if hold else "LOW",
        "decision": ("Hold the %s flagged batch hours and release only clean hours; "
                     "start desiccant and QC check" % len(flagged) if hold
                     else "Release all batch hours; keep daily humidity gate"),
        "risk_killed": ("Moisture-driven assay drift in stored reagent batches" if hold
                        else "Unneeded batch hold cost"),
        "next_deployment": "Monaco marine operating-window watch",
    }
