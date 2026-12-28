"""Build per-piece readings from the raw live files fetched today."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import d10_common as C  # noqa: E402
from d10_sources import KEEP_QUARTERS, SOURCES  # noqa: E402

LIVE = os.path.join(HERE, "live")
DAY = "2026-12-28"


def src(key, meta):
    s = dict(SOURCES[key])
    s["row_count"] = meta[key]["rows"]
    s["pull_utc"] = meta["pull_utc"]
    return s


def day_slice(h, day):
    return [i for i, ts in enumerate(h["time"]) if ts.startswith(day)]


def build_readings(meta):
    rd = lambda n: C.read_json(os.path.join(LIVE, n))
    mar, wind, aq, rail = (rd("kwt_marine.json"), rd("kwt_wind.json"),
                           rd("bhr_aq.json"), rd("eu_rail.json"))
    mh, wh, ah = mar["hourly"], wind["hourly"], aq["hourly"]
    mi, wi, ai = day_slice(mh, DAY), day_slice(wh, DAY), day_slice(ah, DAY)
    p1 = {
        "piece": "KWT-PORT-BERTH-GATE", "country": "Kuwait",
        "industry": "Ports / Logistics", "label": "simulated deployment", "date": DAY,
        "source": {"marine": src("kwt_marine", meta), "wind": src("kwt_wind", meta)},
        "marine": {"time": [mh["time"][i] for i in mi],
                   "wave_m": [mh["wave_height"][i] for i in mi]},
        "wind": {"time": [wh["time"][i] for i in wi],
                 "speed_kmh": [wh["wind_speed_10m"][i] for i in wi],
                 "gust_kmh": [wh["wind_gusts_10m"][i] for i in wi]},
        "row_count": {"marine": meta["kwt_marine"]["rows"], "wind": meta["kwt_wind"]["rows"]},
        "fetched_utc": meta["pull_utc"],
    }
    p2 = {
        "piece": "BHR-DUST-SITE-GATE", "country": "Bahrain",
        "industry": "Construction / Engineering", "label": "simulated deployment",
        "date": DAY, "source": {"air": src("bhr_aq", meta)},
        "air": {"time": [ah["time"][i] for i in ai],
                "pm2_5": [ah["pm2_5"][i] for i in ai],
                "pm10": [ah["pm10"][i] for i in ai],
                "dust": [ah["dust"][i] for i in ai]},
        "row_count": {"air": meta["bhr_aq"]["rows"]}, "fetched_utc": meta["pull_utc"],
    }
    geo = rail["dimension"]["geo"]["category"]["index"]
    unit = rail["dimension"]["unit"]["category"]["index"]
    tm = rail["dimension"]["time"]["category"]["index"]
    inv_t = {v: k for k, v in tm.items()}
    n_g, n_t = len(geo), len(tm)
    rows = {}
    for code, g in geo.items():
        q = {}
        for uname, ui in unit.items():
            vals = {}
            for t in range(n_t):
                if inv_t[t] in KEEP_QUARTERS:
                    v = rail["value"].get(str((ui * n_g + g) * n_t + t))
                    if v is not None:
                        vals[inv_t[t]] = v
            q[uname] = vals
        rows[code] = q
    p3 = {
        "piece": "EU-RAIL-RECOVERY-GATE", "country": "EU",
        "industry": "Rail / Transport", "label": "simulated deployment",
        "source": {"rail": src("eu_rail", meta)},
        "dataset_updated": meta["eu_rail"]["updated"], "dataset_label": meta["eu_rail"]["dataset"],
        "countries": rows, "row_count": {"quarters": meta["eu_rail"]["rows"]},
        "fetched_utc": meta["pull_utc"],
    }
    return {"p1": p1, "p2": p2, "p3": p3}
