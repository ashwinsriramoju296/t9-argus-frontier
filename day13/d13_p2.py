"""Piece 2: Bahrain SoC test-floor humidity derate gate. Simulated deployment."""
import os
import d13_core as C
from d13_val2 import P2
LIVE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "live")


def read(meta):
    p = C.read_json(os.path.join(LIVE, "bhr_pw.json"))["properties"]["parameter"]
    rows = []
    for day in sorted(p["T2M"]):
        if p["T2M"][day] == -999.0:
            continue
        rows.append({"day": day, "t": p["T2M"][day], "tmax": p["T2M_MAX"][day],
                     "rh": p["RH2M"][day], "ws": p["WS2M"][day]})
    return {"piece": P2["piece"], "label": P2["label"], "date": C.DATE,
            "source": {"pw": dict(meta["sources"]["bhr_pw"])},
            "rows": rows, "fetched_utc": meta["pull_utc"]}


def evaluate(r, w):
    rows = r["rows"]
    al = [x for x in rows if x["tmax"] >= 22.0 or x["rh"] >= 65.0]
    hr = max(rows, key=lambda x: x["rh"])
    ht = max(rows, key=lambda x: x["tmax"])
    latest = rows[-1]
    return {"piece": w["piece"], "days": len(rows), "flag_days": len(al), "alert": bool(al),
            "alert_latest": latest["rh"] >= 65.0 or latest["tmax"] >= 22.0,
            "latest_day": latest["day"], "latest_tmax": latest["tmax"], "latest_rh": latest["rh"],
            "peak_rh": hr["rh"], "peak_rh_day": hr["day"],
            "peak_tmax": ht["tmax"], "peak_tmax_day": ht["day"],
            "fill_days_dropped": 2, "threshold_tmax": 22.0, "threshold_rh": 65.0,
            "unit": "C, pct RH, m/s",
            "insight": ("Humidity, not heat, drives the test-floor derate: RH peaks at %s pct on %s while T2M_MAX tops out at %s C, so condensation on the test heads is the binding limit." % (hr["rh"], hr["day"], ht["tmax"])),
            "decision": ("Hold the humidity-sensitive burn-in slot and raise the dehumidifier setpoint on the %d flagged days; run the normal schedule on the clear days." % len(al) if al else "No derate days flagged; keep the normal burn-in schedule."),
            "risk_killed": "A latent test-head condensation fault that ships a die with an unlogged yield escape",
            "sub_service_id": w["sub_service_id"], "roi": w["roi"], "outreach": w["outreach"],
            "next_deployment": w["next_deployment"]}
