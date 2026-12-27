"""KWT-SATCOM-LINK model. Kuwait satcom link budget and interference watch.

Simulated deployment.
"""
import math

SKILLS = ["First Principles", "Systems", "Decomposition", "Constraint", "Trade-off",
          "Bottleneck analysis", "Pre-mortem", "Scenario planning", "Expected value",
          "Signal to noise", "Margin of safety"]


def evaluate(readings, value):
    t = value["thresholds"]
    l = readings["link"]
    sw = readings["space_weather"]
    w = readings["weather"]
    lam = 299792458.0 / (l["freq_ghz"] * 1e9)
    fspl = 20 * math.log10(4 * math.pi * l["slant_km"] * 1000 / lam)
    gain = 10 * math.log10(l["dish_eff"] * (math.pi * l["dish_m"] / lam) ** 2)
    gt = gain - 10 * math.log10(l["tsys_k"])
    cn0 = l["eirp_dbw"] - fspl + gt + 228.6
    cn = cn0 - 10 * math.log10(l["rb_mbps"] * 1e6)
    fade = round(min(t["fade_cap_db"], t["rain_db_per_mm_h"] * max(w["precip_mm"], 0.0)), 2)
    interf = round(max(0.0, sw["kp"] - (t["kp_fire"] - 1.0)) * t["interference_db_per_kp"], 2)
    margin = round(cn - t["required_cn_db"] - fade - interf, 2)
    fired = []
    if margin < t["margin_fire_db"]:
        fired.append("margin_db<%s" % t["margin_fire_db"])
    if sw["kp"] >= t["kp_fire"]:
        fired.append("kp>=%s" % t["kp_fire"])
    if w["precip_mm"] >= t["precip_fire_mm"]:
        fired.append("precip_mm>=%s" % t["precip_fire_mm"])
    alert = bool(fired)
    return {
        "piece": "KWT-SATCOM-LINK", "alert": alert, "fired_rules": fired,
        "lambda_m": round(lam, 6), "fspl_db": round(fspl, 2),
        "antenna_gain_dbi": round(gain, 2), "gt_db_k": round(gt, 2),
        "cn0_db_hz": round(cn0, 2), "cn_db": round(cn, 2),
        "rain_fade_db": fade, "interference_db": interf, "margin_db": margin,
        "kp": sw["kp"], "kp_latest_time": sw["latest_time"],
        "precip_mm": w["precip_mm"], "rh_pct": w["rh_pct"],
        "risk_level": "HIGH" if alert else "LOW",
        "decision": ("Raise link floor and move trunk to backup beam" if alert
                     else "Hold nominal Ku-band trunk and keep Kp + weather watch"),
        "risk_killed": ("Dropped 10 Mbps trunk during an interference or rain fade" if alert
                        else "False-alarm capacity cut on a quiet link"),
        "operator_action_if_crossed": ("Step down to QPSK 1/2, add +3 dB uplink, move trunk "
                                       "to backup beam, log Kp and time to spectrum office"),
        "next_deployment": "Bahrain bio instrument batch-gate watch",
    }
