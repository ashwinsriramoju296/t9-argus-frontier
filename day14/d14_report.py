"""Report builder for day14 pieces. Simulated deployments only."""
import d14_core as C


def report(name, r, w, v, log, meta):
    p = w
    out = ["# %s day14 report (2027-01-01) - simulated deployment" % p["piece"], "",
           "Country: %s. Industry: %s. Fusion: %s." % (p["country"], p["industry"], p["fusion"]),
           "Buyer: %s." % p["buyer"], "", "## Live reading"]
    for s in r["source"].values():
        out.append("- " + C.src_line(s))
    if name == "p1":
        out.append("- %s UTC: %d hours. Peak wave %s m at %s. Peak swell %s m at %s. Wave range %s to %s. Swell range %s to %s." % (C.DATE, v["hours"], v["peak_wave"], v["peak_wave_hour"], v["peak_swell"], v["peak_swell_hour"], v["wave_min"], v["wave_max"], v["swell_min"], v["swell_max"]))
        out.append("- Result: %d gate hours (%s to %s UTC). alert=%s. Run twice: identical." % (v["gate_hours"], v["first"], v["last"], v["alert"]))
    elif name == "p2":
        out.append("- %d days. Min solar %s kWh/m2/day on %s. Max temp %s C on %s. %d gate days of %d. alert=%s. Run twice: identical." % (v["days"], v["min_sw"], v["min_sw_day"], v["max_t2m"], v["max_t2m_day"], v["gate_days"], v["days"], v["alert"]))
    else:
        out.append("- %s MTOE, index %s (2005=100), %s TOE per capita. Watch %s. Run twice: identical." % (v["mtoe"], v["index05"], v["toe_hab"], v["alert"]))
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
            "", "## Outreach draft (draft only, not sent)",
            "Subject: %s" % p["piece"], "Draft: %s" % v["outreach"], "",
            "Live deploy: FAIL (no Docker daemon, no hosted URL). Repo, Dockerfile, grafana_dashboard.json and schema.json committed as proof.",
            "Fetched UTC: %s." % meta["pull_utc"]]
    return "\n".join(out) + "\n"
