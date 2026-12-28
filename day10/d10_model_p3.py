"""EU-RAIL-RECOVERY-GATE model. Simulated deployment."""
SKILLS = ["First Principles", "Systems", "Decomposition", "Constraint", "Trade-off",
          "Base rates", "Sensitivity analysis", "Pre-mortem", "Scenario planning",
          "Expected value", "Leverage points", "Signal to noise"]
FUSION = "Rail / Transport + Energy / Utilities + Real Estate / Infrastructure"


def evaluate(readings, value):
    t = value["thresholds"]
    q, base = value["quarter"], value["baseline_quarter"]
    rows = {}
    for code in value["countries"]:
        c = readings["countries"][code]
        ths, ths_b = c["THS_PAS"][q], c["THS_PAS"][base]
        pkm, pkm_b = c["MIO_PKM"][q], c["MIO_PKM"][base]
        ths_r = round(ths / ths_b, 4) if ths and ths_b else None
        pkm_r = round(pkm / pkm_b, 4) if pkm and pkm_b else None
        rows[code] = {"ths_pas": ths, "ths_pas_base": ths_b, "ths_ratio": ths_r,
                      "mio_pkm": pkm, "mio_pkm_base": pkm_b, "pkm_ratio": pkm_r,
                      "recovered": bool(ths_r and pkm_r
                                        and ths_r >= t["recovery_min"]
                                        and pkm_r >= t["recovery_min"]),
                      "strong": bool(ths_r and pkm_r
                                     and ths_r >= t["strong_min"]
                                     and pkm_r >= t["strong_min"])}
    alerts = [k for k, v in rows.items() if not v["recovered"]]
    rec = len(rows) - len(alerts)
    strong = sum(1 for v in rows.values() if v["strong"])
    ratios_t = [v["ths_ratio"] for v in rows.values() if v["ths_ratio"]]
    ratios_p = [v["pkm_ratio"] for v in rows.values() if v["pkm_ratio"]]
    return {
        "piece": "EU-RAIL-RECOVERY-GATE", "quarter": q, "baseline_quarter": base,
        "countries": rows, "country_count": len(rows), "recovered_count": rec,
        "strong_count": strong, "alerts": alerts, "alert": bool(alerts),
        "min_ths_ratio": min(ratios_t) if ratios_t else None,
        "min_pkm_ratio": min(ratios_p) if ratios_p else None,
        "max_ths_ratio": max(ratios_t) if ratios_t else None,
        "thresholds": t, "risk_level": "HIGH" if alerts else "LOW",
        "decision": ("Hold expansion in %s and flag weak corridors for review" % alerts
                     if alerts else "Release %s expansion budget; %s of %s markets at strong "
                     "recovery" % (strong, strong, len(rows))),
        "risk_killed": ("Capacity spend aimed at a corridor still below 2019 baseline"
                        if alerts else "Stalled investment after rail demand has recovered"),
        "next_deployment": "Kuwait berth gate next cycle",
    }
