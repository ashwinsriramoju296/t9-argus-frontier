"""Build per-piece readings from the raw live files fetched today."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import d09_common as C  # noqa: E402
from d09_sources import SOURCES  # noqa: E402

LIVE = os.path.join(HERE, "live")


def src(key, meta):
    s = dict(SOURCES[key])
    s["row_count"] = meta[key]["rows"]
    s["pull_utc"] = meta["pull_utc"]
    return s


def build_readings(meta):
    rd = lambda n: C.read_json(os.path.join(LIVE, n))
    kp, kwt, bhr = rd("noaa_kp.json"), rd("kwt_wx.json"), rd("bhr_wx.json")
    mar, mwx = rd("mon_marine.json"), rd("mon_wx.json")
    c = kwt["current"]
    p1 = {
        "piece": "KWT-SATCOM-LINK", "country": "Kuwait",
        "industry": "Radar Systems / Satellite Communications",
        "label": "simulated deployment",
        "source": {"space_weather": src("kp", meta), "weather": src("kwt_wx", meta)},
        "space_weather": {
            "feed_rows": meta["kp"]["rows"], "stored_rows": len(kp),
            "latest_time": kp[-1]["time_tag"], "kp": kp[-1]["Kp"],
            "a_running": kp[-1]["a_running"],
            "max_kp_24h": max(r["Kp"] for r in kp[-8:])},
        "weather": {
            "time": c["time"], "temperature_c": c["temperature_2m"],
            "rh_pct": c["relative_humidity_2m"], "precip_mm": c["precipitation"],
            "cloud_pct": c["cloud_cover"], "wind_kmh": c["wind_speed_10m"],
            "precip_24h_mm": round(sum(kwt["hourly"]["precipitation"][-24:]), 2),
            "hourly_rows": meta["kwt_wx"]["rows"]},
        "link": {"freq_ghz": 12.5, "dish_m": 1.2, "dish_eff": 0.6,
                 "slant_km": 38000.0, "eirp_dbw": 50.0, "tsys_k": 150.0,
                 "rb_mbps": 10.0},
    }
    bh = bhr["hourly"]
    p2 = {
        "piece": "BHR-BIO-BATCH-GATE", "country": "Bahrain",
        "industry": "Bio Instrumentation / Manufacturing",
        "label": "simulated deployment",
        "source": {"weather": src("bhr_wx", meta)},
        "rows": {"time": bh["time"], "temperature_c": bh["temperature_2m"],
                 "rh_pct": bh["relative_humidity_2m"],
                 "gust_kmh": bh["wind_gusts_10m"]},
        "row_count": meta["bhr_wx"]["rows"], "fetched_utc": meta["pull_utc"],
    }
    mh, wh, day = mar["hourly"], mwx["hourly"], "2026-12-27"
    mi = [i for i, ts in enumerate(mh["time"]) if ts.startswith(day)]
    wi = [i for i, ts in enumerate(wh["time"]) if ts.startswith(day)]
    p3 = {
        "piece": "MON-MARINE-WINDOW", "country": "Monaco",
        "industry": "Yacht / Deep Sea", "label": "simulated deployment",
        "source": {"marine": src("mon_marine", meta), "wind": src("mon_wx", meta)},
        "date": day, "stored_slice": "2026-12-27 hours only",
        "marine": {"time": [mh["time"][i] for i in mi],
                   "wave_m": [mh["wave_height"][i] for i in mi],
                   "swell_m": [mh["swell_wave_height"][i] for i in mi]},
        "wind": {"time": [wh["time"][i] for i in wi],
                 "speed_kmh": [wh["wind_speed_10m"][i] for i in wi],
                 "gust_kmh": [wh["wind_gusts_10m"][i] for i in wi]},
        "row_count": {"marine": meta["mon_marine"]["rows"],
                      "wind": meta["mon_wx"]["rows"]},
        "fetched_utc": meta["pull_utc"],
    }
    return {"p1": p1, "p2": p2, "p3": p3}
