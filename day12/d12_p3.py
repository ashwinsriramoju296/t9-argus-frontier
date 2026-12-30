"""Piece 3: Monaco charter weather window. Simulated deployment."""
import os
import d12_core as C
from d12_val3 import P3
LIVE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "live")


def src(meta, key):
    return dict(meta["sources"][key])


def read(meta):
    mar = C.read_json(os.path.join(LIVE, "mon_marine.json"))["hourly"]
    wx = C.read_json(os.path.join(LIVE, "mon_wx.json"))["hourly"]
    rows = []
    for i, ts in enumerate(mar["time"]):
        if ts[:10] in (C.DATE, "2026-12-31"):
            rows.append({"ts": ts, "wave": mar["wave_height"][i], "period": mar["wave_period"][i],
                         "ws": wx["wind_speed_10m"][i], "gust": wx["wind_gusts_10m"][i],
                         "t": wx["temperature_2m"][i], "rain": wx["precipitation"][i]})
    return {"piece": P3["piece"], "label": P3["label"], "date": C.DATE,
            "source": {"marine": src(meta, "mon_marine"), "wx": src(meta, "mon_wx"), "fx": src(meta, "fx")},
            "rows": rows, "fx": C.read_json(os.path.join(LIVE, "fx.json")), "fetched_utc": meta["pull_utc"]}


def evaluate(r, w):
    rows = r["rows"]
    op = [x for x in rows if x["wave"] <= 0.40 and x["gust"] <= 25.0 and x["rain"] == 0.0]
    cl = [x for x in rows if x not in op]
    pk = max(rows, key=lambda x: x["wave"])
    mg = max(rows, key=lambda x: x["gust"])
    fx = r["fx"]["rates"]["CHF"]
    return {"piece": w["piece"], "hours": len(rows), "open_hours": len(op), "closed_count": len(cl),
            "alert": bool(cl), "window_start": rows[0]["ts"], "window_end": rows[-1]["ts"],
            "first_closed": cl[0]["ts"] if cl else "none", "last_closed": cl[-1]["ts"] if cl else "none",
            "peak_wave": pk["wave"], "peak_wave_hour": pk["ts"], "max_gust": mg["gust"],
            "max_gust_hour": mg["ts"], "fx_date": r["fx"]["date"], "eur_chf": fx,
            "threshold_wave": 0.40, "threshold_gust": 25.0,
            "unit": "wave m, gust km/h, rain mm, CHF per EUR",
            "insight": ("The Monaco charter window is open on %d of %d hours from %s to %s and closes at %s when waves reach %s m and gusts reach %s km/h." % (len(op), len(rows), rows[0]["ts"], rows[-1]["ts"], cl[0]["ts"] if cl else "never", pk["wave"], mg["gust"])),
            "decision": ("Book charters and concierge trips in the open hours and hold departures after %s UTC; re-check the forecast each morning." % (cl[0]["ts"] if cl else "none")),
            "risk_killed": "Yacht charter departure into rising sea and wind with an insurance exclusion for an ignored forecast",
            "sub_service_id": w["sub_service_id"], "roi": w["roi"], "outreach": w["outreach"],
            "next_deployment": "P40 next day: choose a new high-value industry and country"}