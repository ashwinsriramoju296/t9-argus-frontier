"""KWT-COAST-RADAR-DUCT model. Simulated deployment."""
import math
SKILLS = ["First Principles", "Systems", "Decomposition", "Constraint", "Trade-off",
          "Bottleneck analysis", "Pre-mortem", "Scenario planning", "Expected value",
          "Signal to noise", "Margin of safety", "Optionality"]
FUSION = "Radar Systems + Defense / Aerospace + Meteorology / Weather"

def index(t, rh, ws, ps_kpa):
    tk = t + 273.15
    e = (rh / 100.0) * 6.112 * math.exp(17.67 * t / (t + 243.5))
    n = 77.6 * (ps_kpa * 10.0 / tk) + 3.73e5 * e / (tk * tk)
    dri = (0.6 * max(0.0, (n - 300.0) / 30.0) + 0.4 * max(0.0, (rh - 75.0) / 15.0)
           + 0.4 * max(0.0, (4.0 - ws) / 3.0))
    return n, dri

def fmt(ts):
    return "%s-%s-%sT%s:00" % (ts[:4], ts[4:6], ts[6:8], ts[8:10])

def count_alarms(rows, thr, rh_shift=0.0):
    out = []
    for r in rows:
        rh = min(100.0, max(0.0, r["rh"] + rh_shift))
        if index(r["t"], rh, r["ws"], r["ps"])[1] >= thr:
            out.append(r["ts"])
    return out

def evaluate(readings, value):
    t = value["thresholds"]
    sc = []
    for r in readings["rows"]:
        n, dri = index(r["t"], r["rh"], r["ws"], r["ps"])
        sc.append({"ts": r["ts"], "n": round(n, 2), "dri": round(dri, 3), "raw": dri,
                   "t": r["t"], "rh": r["rh"], "ws": r["ws"]})
    al = [s for s in sc if s["raw"] >= t["dri_alarm"]]
    pk = max(sc, key=lambda s: s["raw"])
    sup = [s for s in sc if s["n"] >= t["n_super_refractive"]]
    h = len(sc) // 2
    drift = round(sum(s["dri"] for s in sc[h:]) / len(sc[h:])
                  - sum(s["dri"] for s in sc[:h]) / len(sc[:h]), 3)
    sens = count_alarms(readings["rows"], t["dri_alarm"], -10.0)
    first = fmt(al[0]["ts"]) if al else "none"
    last = fmt(al[-1]["ts"]) if al else "none"
    alert = bool(al)
    return {
        "piece": "KWT-COAST-RADAR-DUCT", "alert": alert, "alarm_count": len(al),
        "first": first, "last": last, "peak": fmt(pk["ts"]), "peak_n": pk["n"],
        "peak_dri": pk["dri"], "peak_t": pk["t"], "peak_rh": pk["rh"], "peak_ws": pk["ws"],
        "hours": len(sc), "start": fmt(sc[0]["ts"]), "end": fmt(sc[-1]["ts"]),
        "min_n": min(s["n"] for s in sc), "max_n": max(s["n"] for s in sc),
        "super_refractive_hours": len(sup), "drift": drift,
        "rh_minus10_alarms": len(sens), "thresholds": t,
        "insight": ("Ducting is one %d-hour cool, humid, low-wind night (RH %s pct, WS %s "
                    "m/s, N %s), not a week-long risk." % (len(al), pk["rh"], pk["ws"],
                                                           pk["n"])),
        "decision": ("Issue ducting watch %s to %s UTC and keep manual low-altitude track "
                     "confirmation on." % (first, last) if alert
                     else "No ducting watch; keep the daily poll."),
        "risk_killed": ("Low-altitude radar false tracks or missed targets on a ducting "
                        "night" if alert else "Alarm fatigue from a no-risk week"),
        "next_deployment": "P35 Bahrain edge hardware thermal risk gate next",
    }
