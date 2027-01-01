"""Piece 2: Bahrain aerospace solar irradiance and thermal gate. Simulated deployment."""
import os
import d14_core as C
from d14_val2 import P2
LIVE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "live")


def read(meta):
    d = C.read_json(os.path.join(LIVE, "bhr_power.json"))
    p = d["properties"]["parameter"]
    rows = []
    for day in sorted(p["ALLSKY_SFC_SW_DWN"].keys()):
        sw = p["ALLSKY_SFC_SW_DWN"][day]; t2m = p["T2M"][day]
        if sw == -999.0 or t2m == -999.0:
            continue
        rows.append({"date": day, "sw": sw, "t2m": t2m})
    return {"piece": P2["piece"], "label": P2["label"], "date": C.DATE,
            "source": {"power": dict(meta["sources"]["bhr_power"])},
            "rows": rows, "fetched_utc": meta["pull_utc"]}


def evaluate(r, w):
    rows = r["rows"]
    al = [x for x in rows if (x["sw"] or 0) < 3.4 or (x["t2m"] or 0) >= 18.5]
    psw = min(rows, key=lambda x: x["sw"] or 99)
    pt = max(rows, key=lambda x: x["t2m"] or 0)
    return {"piece": w["piece"], "days": len(rows), "gate_days": len(al), "alert": bool(al),
            "first": al[0]["date"] if al else "none", "last": al[-1]["date"] if al else "none",
            "min_sw": psw["sw"], "min_sw_day": psw["date"],
            "max_t2m": pt["t2m"], "max_t2m_day": pt["date"],
            "sw_min": psw["sw"], "sw_max": max(x["sw"] or 0 for x in rows),
            "t2m_min": min(x["t2m"] or 0 for x in rows), "t2m_max": pt["t2m"],
            "threshold_sw": 3.4, "threshold_t2m": 18.5, "unit": "kWh/m2/day, C",
            "insight": ("Solar irradiance, not air temp alone, gates the composite cure: %d of %d days fall below 3.0 kWh/m2/day or above 22 C, low point %s kWh/m2/day on %s." % (len(al), len(rows), psw["sw"], psw["date"])),
            "decision": ("Move composite layup and outdoor test windows to the %d flagged days' indoor slots, %s to %s; keep the normal plan on the remaining days." % (len(al), al[0]["date"], al[-1]["date"]) if al else "No gate days flagged; keep the normal plan and daily poll."),
            "risk_killed": "A scrapped composite layup cycle from a low-irradiance cure day",
            "sub_service_id": w["sub_service_id"], "roi": w["roi"], "outreach": w["outreach"],
            "next_deployment": w["next_deployment"]}
