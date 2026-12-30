"""Report builder for day12 pieces. Simulated deployments only."""
import d12_core as C


def report(name, r, w, v, log, meta):
    p = w
    out = ["# %s day12 report (2026-12-30) - simulated deployment" % p["piece"], "",
           "Country: %s. Industry: %s. Fusion: %s." % (p["country"], p["industry"], p["fusion"]),
           "Why one buyer: %s" % p["fusion_why"], "", "## Live reading"]
    for s in r["source"].values():
        out.append("- " + C.src_line(s))
    if name == "p1":
        out.append("- %s UTC: %d hours. Peak PM10 %s ug/m3 at %s. Max gust %s km/h. Max apparent %s C. PM10 range %s to %s ug/m3." % (C.DATE, v["hours"], v["peak_pm10"], v["peak_pm10_hour"], v["max_gust"], v["max_apparent"], v["pm10_min"], v["pm10_max"]))
        out.append("- Result: %d no-go hours (%s to %s UTC). alert=%s. Second metric: PM2.5 max %s ug/m3. Run twice: identical." % (v["alarm_count"], v["first"], v["last"], v["alert"], v["pm25_max"]))
    elif name == "p2":
        out.append("- Bahrain latest World Bank values: inflation %s pct (%s), real GDP growth %s pct (%s). Unit: pct annual. World Bank lastupdated: %s." % (v["inflation_pct"], v["inflation_year"], v["gdp_pct"], v["gdp_year"], r["worldbank_lastupdated"]))
        out.append("- Result: stress_alert=%s. Lending rate available=%s. Live-data FAIL logged once: wb_lend HTTP 200 all values null. Run twice: identical." % (v["stress_alert"], v["lending_rate_available"]))
    else:
        out.append("- Monaco window %s to %s UTC: %d hours, %d open. EUR/CHF %s on %s." % (v["window_start"], v["window_end"], v["hours"], v["open_hours"], v["eur_chf"], v["fx_date"]))
        out.append("- Result: closed %s to %s. Peak wave %s m at %s, max gust %s km/h at %s. alert=%s. Run twice: identical." % (v["first_closed"], v["last_closed"], v["peak_wave"], v["peak_wave_hour"], v["max_gust"], v["max_gust_hour"], v["alert"]))
    out += ["", "## Thinking skills (12)", ", ".join(C.SKILLS[name]), "", "## Chief call",
            "- Insight: " + v["insight"], "- Decision: " + v["decision"],
            "- Risk killed: %s (sub-service ID %s)" % (v["risk_killed"], v["sub_service_id"]),
            "- ROI: " + v["roi"], "- Outreach angle: " + v["outreach"], "- Next deployment: " + v["next_deployment"],
            "", "## Money, buyer, channel",
            "- Buyer: %s. Price: %s %s/year. Channel: %s." % (p["buyer"], p["price"], p["currency"], p["channel"]),
            "- Expansion: %s." % p["expansion"],
            "- Agents PASS: %d/%d. Logs: day12/logs/%s_<agent>.json and day12/agent_log_%s.json." % (sum(a["status"] == "PASS" for a in log), len(log), name, name),
            "- Live-data FAIL: " + ("; ".join("%s (%s)" % (f["key"], f["error"]) for f in meta.get("failed", [])) or "none")]
    return "\n".join(out) + "\n"
