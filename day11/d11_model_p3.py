"""EU-NUCLEAR-CARBON-BOARD model. Simulated deployment."""
SKILLS = ["First Principles", "Systems", "Base-rate reasoning", "Trend analysis",
          "Constraint", "Regulatory thinking", "Carbon accounting", "Risk", "Decision",
          "Expected value", "Pre-mortem", "Scenario planning"]
FUSION = "Nuclear + Energy / Utilities + ESG / Carbon Accounting"

def evaluate(readings, value):
    t = value["thresholds"]
    nuc = [r for r in readings["nuclear"] if r["date"] >= t["window_start"]]
    tot = {r["date"]: r for r in readings["total"] if r["date"] >= t["window_start"]}
    latest = nuc[-1]
    trow = tot[latest["date"]]
    last12 = nuc[-12:]
    drops = [r for r in last12 if r["yoy_pct"] <= t["drop_yoy_pct"]]
    mean_gen = round(sum(r["gen_twh"] for r in last12) / len(last12), 3)
    mean_int = round(sum(tot[r["date"]]["intensity"] for r in last12) / len(last12), 2)
    worst = min(drops, key=lambda r: r["yoy_pct"]) if drops else {}
    alert = len(drops) >= 1 and latest["yoy_pct"] <= t["drop_yoy_pct"]
    eu = readings.get("eurostat", {})
    erow = next((r for r in nuc if r["date"] == eu.get("month", "") + "-01"), None)
    eudiff = (round((erow["gen_twh"] - eu["nuclear_twh"]) / eu["nuclear_twh"] * 100, 2)
              if erow and eu.get("nuclear_twh") else None)
    return {
        "piece": "EU-NUCLEAR-CARBON-BOARD", "alert": alert, "country": "France",
        "first_month": nuc[0]["date"], "months": len(nuc),
        "latest_month": latest["date"], "latest_gen_twh": latest["gen_twh"],
        "latest_share_pct": latest["share_pct"], "latest_yoy_pct": latest["yoy_pct"],
        "drop_months": [r["date"][:7] for r in drops], "drop_count": len(drops),
        "drop_detail": ["%s %s pct" % (r["date"][:7], r["yoy_pct"]) for r in drops],
        "worst_month": worst.get("date", "")[:7], "worst_yoy_pct": worst.get("yoy_pct"),
        "total_gen_twh": trow["gen_twh"], "total_yoy_pct": trow["yoy_pct"],
        "total_intensity": trow["intensity"], "total_emissions_mt": trow["emissions_mt"],
        "mean12_gen_twh": mean_gen, "mean12_intensity": mean_int,
        "eu_month": eu.get("month"), "eu_nuclear_twh": eu.get("nuclear_twh"),
        "eu_share_pct": eu.get("share_pct"), "eu_total_twh": eu.get("total_twh"),
        "eu_updated": eu.get("updated"), "ember_eu_diff_pct": eudiff, "thresholds": t,
        "insight": ("Nuclear share held near %s pct while output fell %s pct YoY for %d "
                    "straight months; share hides the volume drop." % (
                        round(latest["share_pct"]), abs(latest["yoy_pct"]), len(drops))),
        "decision": ("Issue a nuclear output-drop watch for France: %d consecutive YoY "
                     "drop months (worst %s pct in %s); keep the carbon intensity panel "
                     "on and recheck next Ember release." % (
                         len(drops), worst.get("yoy_pct"), worst.get("date", "")[:7])
                     if alert else "No output-drop watch for France this month."),
        "risk_killed": ("Hidden nuclear output slide missed while the share number looked "
                        "normal" if alert else "False alarm on a stable nuclear month"),
        "next_deployment": "P37 next day: choose a new high-value industry and country",
    }
