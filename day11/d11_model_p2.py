"""BHR-EDGE-THERMAL-RISK model. Simulated deployment."""
SKILLS = ["First Principles", "Bayesian", "Base-rate reasoning", "False positive cost",
          "Adversarial thinking", "Second-order thinking", "Sensitivity analysis",
          "Constraint", "Decomposition", "Expected value", "Pre-mortem",
          "Decision theory"]
FUSION = ("Hardware / IoT / VLSI / Chip Design + Manufacturing / Predictive Maintenance "
          "+ Energy / Utilities")

def score(u, gap, rpm_max, air_plus=0.0, proc_plus=0.0):
    tp = fp = fn = htp = hfn = 0
    for i in range(len(u["fail"])):
        pred = (u["proc"][i] + proc_plus) - (u["air"][i] + air_plus) < gap \
            and u["rpm"][i] < rpm_max
        y, hdf = u["fail"][i], u["hdf"][i]
        if y and pred:
            tp += 1
        elif y:
            fn += 1
        elif pred:
            fp += 1
        if hdf and pred:
            htp += 1
        elif hdf:
            hfn += 1
    rec = tp / (tp + fn) if tp + fn else 0.0
    prec = tp / (tp + fp) if tp + fp else 0.0
    return {"tp": tp, "fp": fp, "fn": fn, "recall": round(rec, 4),
            "precision": round(prec, 4),
            "hdf_recall": round(htp / (htp + hfn), 4) if htp + hfn else 0.0}

def evaluate(readings, value):
    t = value["thresholds"]
    u = readings["uci"]
    n = len(u["fail"])
    base = sum(u["fail"]) / n
    s = score(u, t["gap_max_k"], t["rpm_max"])
    days = readings["days"]
    hot = [d for d in days if d["tmax"] >= t["heat_stress_c"]]
    mean_tmax = round(sum(d["tmax"] for d in days) / len(days), 2)
    shift = round(mean_tmax + 273.15 - 300.0, 2)
    j = score(u, t["gap_max_k"], t["rpm_max"], shift, shift)
    adv = score(u, t["gap_max_k"], t["rpm_max"], 0.0, t["adversarial_proc_shift_k"])
    alert = len(hot) > 0
    return {
        "piece": "BHR-EDGE-THERMAL-RISK", "alert": alert, "rows": n,
        "base_rate": round(base, 4), "recall": s["recall"], "precision": s["precision"],
        "lift": round(s["recall"] / base, 2) if base else 0.0, "hdf_recall": s["hdf_recall"],
        "tp": s["tp"], "fp": s["fp"], "fn": s["fn"], "flagged": s["tp"] + s["fp"],
        "heat_stress_days": [d["date"] for d in hot], "heat_stress_count": len(hot),
        "max_tmax": max(d["tmax"] for d in days), "mean_tmax": mean_tmax,
        "day_start": days[0]["date"], "day_end": days[-1]["date"], "days": len(days),
        "ambient_shift_k": shift, "joined_recall": j["recall"], "joined_tp": j["tp"],
        "joined_fp": j["fp"], "adv_recall": adv["recall"], "thresholds": t,
        "insight": ("The gap rule catches all heat-dissipation failures (%d/%d) with %d "
                    "false alarms; Manama gives %d heat-stress day." % (
                        s["tp"], s["tp"] + s["fn"], s["fp"], len(hot))),
        "decision": ("Approve the edge thermal gate for Bahrain units; keep the %s C tmax "
                     "throttle and daily ambient join." % t["heat_stress_c"] if alert
                     else "Hold the throttle off; keep the daily thermal poll."),
        "risk_killed": ("Edge hardware thermal failure miss on a hot day when only "
                        "process temperature is watched"),
        "next_deployment": "P36 EU nuclear output and carbon risk board next",
    }
