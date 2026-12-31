"""Piece 1: Kuwait oil-field satellite dust fade-margin gate. Simulated deployment."""
import os
import d13_core as C
from d13_val1 import P1
LIVE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "live")


def read(meta):
    aq = C.read_json(os.path.join(LIVE, "kwt_aq.json"))["hourly"]
    rows = [{"ts": ts, "dust": aq["dust"][i], "pm10": aq["pm10"][i], "pm25": aq["pm2_5"][i]}
            for i, ts in enumerate(aq["time"]) if ts.startswith(C.DATE)]
    return {"piece": P1["piece"], "label": P1["label"], "date": C.DATE,
            "source": {"aq": dict(meta["sources"]["kwt_aq"])},
            "rows": rows, "fetched_utc": meta["pull_utc"]}


def evaluate(r, w):
    rows = r["rows"]
    al = [x for x in rows if x["dust"] >= 200.0 or x["pm10"] >= 150.0]
    pd = max(rows, key=lambda x: x["dust"])
    pp = max(rows, key=lambda x: x["pm10"])
    return {"piece": w["piece"], "hours": len(rows), "fade_hours": len(al), "alert": bool(al),
            "first": al[0]["ts"] if al else "none", "last": al[-1]["ts"] if al else "none",
            "peak_dust": pd["dust"], "peak_dust_hour": pd["ts"],
            "peak_pm10": pp["pm10"], "peak_pm10_hour": pp["ts"],
            "dust_min": min(x["dust"] for x in rows), "dust_max": pd["dust"],
            "pm10_min": min(x["pm10"] for x in rows), "pm10_max": pp["pm10"],
            "threshold_dust": 200.0, "threshold_pm10": 150.0, "unit": "dust and PM10 ug/m3",
            "insight": ("Dust fade, not rain, sets the VSAT margin: %d hours cross the line on %s UTC and dust peaks at %s ug/m3 at %s, with PM10 at %s ug/m3." % (len(al), C.DATE, pd["dust"], pd["ts"], pp["pm10"])),
            "decision": ("Switch field VSAT traffic to the backup transponder and cap low-margin links in the %d flagged hours, %s to %s UTC; keep the normal schedule outside them." % (len(al), al[0]["ts"], al[-1]["ts"]) if al else "No fade hours flagged; keep the normal schedule and daily poll."),
            "risk_killed": "A satellite link drop during a dust storm that cuts SCADA telemetry from the oil field",
            "sub_service_id": w["sub_service_id"], "roi": w["roi"], "outreach": w["outreach"],
            "next_deployment": w["next_deployment"]}
