"""Piece 1: Kuwait offshore dust no-go gate. Simulated deployment."""
import os
import d12_core as C
from d12_val1 import P1
LIVE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "live")


def src(meta, key):
    return dict(meta["sources"][key])


def read(meta):
    wx = C.read_json(os.path.join(LIVE, "kwt_wx.json"))["hourly"]
    aq = C.read_json(os.path.join(LIVE, "kwt_aq.json"))["hourly"]
    rows = []
    for i, ts in enumerate(wx["time"]):
        if ts.startswith(C.DATE):
            rows.append({"ts": ts, "t": wx["temperature_2m"][i], "app": wx["apparent_temperature"][i],
                         "rh": wx["relative_humidity_2m"][i], "ws": wx["wind_speed_10m"][i],
                         "gust": wx["wind_gusts_10m"][i], "pm10": aq["pm10"][i], "pm25": aq["pm2_5"][i]})
    return {"piece": P1["piece"], "label": P1["label"], "date": C.DATE,
            "source": {"wx": src(meta, "kwt_wx"), "aq": src(meta, "kwt_aq")},
            "rows": rows, "fetched_utc": meta["pull_utc"]}


def evaluate(r, w):
    rows = r["rows"]
    al = [x for x in rows if x["pm10"] >= 150.0 or x["gust"] >= 35.0]
    pk = max(rows, key=lambda x: x["pm10"])
    mg = max(rows, key=lambda x: x["gust"])
    mt = max(rows, key=lambda x: x["app"])
    return {"piece": w["piece"], "hours": len(rows), "alarm_count": len(al), "alert": bool(al),
            "first": al[0]["ts"] if al else "none", "last": al[-1]["ts"] if al else "none",
            "peak_pm10": pk["pm10"], "peak_pm10_hour": pk["ts"], "max_gust": mg["gust"],
            "max_gust_hour": mg["ts"], "max_apparent": mt["app"], "max_apparent_hour": mt["ts"],
            "pm10_min": min(x["pm10"] for x in rows), "pm10_max": max(x["pm10"] for x in rows),
            "pm25_max": max(x["pm25"] for x in rows), "threshold_pm10": 150.0, "threshold_gust": 35.0,
            "unit": "PM10 ug/m3, gust km/h, apparent C",
            "insight": ("Dust, not heat, sets the no-go window: PM10 peaks at %s ug/m3 at %s while apparent temperature peaks at only %s C." % (pk["pm10"], pk["ts"], mt["app"])),
            "decision": ("Hold offshore crew transfer and dust-exposed work in the %d flagged hours, %s to %s UTC; keep the normal shift outside them." % (len(al), al[0]["ts"], al[-1]["ts"]) if al else "No no-go hours flagged; keep the normal shift and daily poll."),
            "risk_killed": "Offshore crew dust or heat exposure and a disputed insurance claim from an unflagged no-go hour",
            "sub_service_id": w["sub_service_id"], "roi": w["roi"], "outreach": w["outreach"],
            "next_deployment": "P38 Bahrain property credit gate next"}