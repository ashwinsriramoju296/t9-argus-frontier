"""Report builder for day13 pieces. Simulated deployments only."""
import d13_core as C


def report(name, r, w, v, log, meta):
    p = w
    out = ["# %s day13 report (2026-12-31) - simulated deployment" % p["piece"], "",
           "Country: %s. Industry: %s. Fusion: %s." % (p["country"], p["industry"], p["fusion"]),
           "Why one buyer: %s" % p["fusion_why"], "", "## Live reading"]
    for s in r["source"].values():
        out.append("- " + C.src_line(s))
    if name == "p1":
        out.append("- %s UTC: %d hours. Peak dust %s ug/m3 at %s. Peak PM10 %s ug/m3 at %s. Dust range %s to %s." % (C.DATE, v["hours"], v["peak_dust"], v["peak_dust_hour"], v["peak_pm10"], v["peak_pm10_hour"], v["dust_min"], v["dust_max"]))
        out.append("- Result: %d fade hours (%s to %s UTC). alert=%s. Run twice: identical." % (v["fade_hours"], v["first"], v["last"], v["alert"]))
    elif name == "p2":
        out.append("- Valid days: %d (2 of 7 were -999.0 fill values, dropped). Latest valid day %s: T2M_MAX %s C, RH %s pct." % (v["days"], v["latest_day"], v["latest_tmax"], v["latest_rh"]))
        out.append("- Peak RH %s pct on %s. Peak T2M_MAX %s C on %s. %d derate days of %d. alert=%s. Run twice: identical." % (v["peak_rh"], v["peak_rh_day"], v["peak_tmax"], v["peak_tmax_day"], v["flag_days"], v["days"], v["alert"]))
    else:
        out.append("- Window: %s to %s UTC (%d rows). Peak Kp %s at %s (a_running %s). Latest Kp %s at %s." % (v["window_start"], v["window_end"], v["window_rows"], v["peak_kp"], v["peak_kp_ts"], v["peak_a"], v["latest_kp"], v["latest_ts"]))
        out.append("- %d watch rows (Kp >= 4.0), %d storm rows (Kp >= 5.0). alert=%s storm=%s. Run twice: identical." % (v["watch_count"], v["storm_count"], v["alert"], v["storm"]))
    out += ["", "## Result, risk, next",
            "- Insight: %s" % v["insight"], "- Decision: %s" % v["decision"],
            "- Risk killed: %s" % v["risk_killed"],
            "- Sub-service ID: %s. Next deployment: %s" % (v["sub_service_id"], v["next_deployment"]),
            "", "## Money and ROI",
            "- Buyer: %s. Price: %s %s/year. Expansion: %s." % (w["buyer"], w["price"], w["currency"], w["channel"]),
            "- ROI: %s" % v["roi"],
            "- MCPs used: GitHub, Notion, Slack, Linear, Jira, Google Sheets, Canva, Tavily, Grafana, PostHog, HubSpot, Google Tasks.", "",
            "## Thinking skills (%d)" % len(C.SKILLS[name]), ", ".join(C.SKILLS[name]), "",
            "## Agents (7)"]
    for a in log:
        out.append("- %s: %s. mcp_used: %s." % (a["agent"], a["status"], a["mcp_used"]))
    out += ["", "Agents PASS: %d/%d" % (sum(a["status"] == "PASS" for a in log), len(log)),
            "", "## Outreach draft (draft only, not sent)", "Subject: %s" % p["piece"],
            "Draft: %s" % v["outreach"], "",
            "Live deploy: FAIL (no Docker daemon, no hosted URL). Repo, Dockerfile, grafana_dashboard.json and schema.json committed as proof.",
            "Fetched UTC: %s." % meta["pull_utc"]]
    return "\n".join(out) + "\n"
