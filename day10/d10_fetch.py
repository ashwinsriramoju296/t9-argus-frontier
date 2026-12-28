"""Fetch real public feeds today, store raw JSON, then rebuild outputs. Stdlib only."""
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import d10_common as C  # noqa: E402
from d10_sources import (BHR_AQ_URL, EU_RAIL_URL, KEEP_QUARTERS, KWT_MAR_URL,  # noqa: E402
                         KWT_WIND_URL)

LIVE = os.path.join(HERE, "live")


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "ARGUS-T9-day10/1.0"})
    with urllib.request.urlopen(req, timeout=40) as resp:
        return C.json.loads(resp.read().decode("utf-8"))


def trim_rail(rail):
    """Keep the raw Eurostat subset used: 4 countries x 2 units x 3 quarters."""
    geo = rail["dimension"]["geo"]["category"]["index"]
    unit = rail["dimension"]["unit"]["category"]["index"]
    tm = rail["dimension"]["time"]["category"]["index"]
    inv_t = {v: k for k, v in tm.items()}
    n_g, n_t = len(geo), len(tm)
    keep = [tm[k] for k in KEEP_QUARTERS if k in tm]
    out = {"label": rail.get("label"), "updated": rail.get("updated"),
           "dimension": {"geo": {"category": {"index": {}}},
                         "unit": {"category": {"index": dict(unit)}},
                         "time": {"category": {"index": {k: i for i, k in enumerate(KEEP_QUARTERS)}}},
                         "original_time_count": n_t},
           "value": {}}
    n_k = len(keep)
    for new_g, code in enumerate(("DE", "FR", "ES", "IT")):
        g = geo[code]
        out["dimension"]["geo"]["category"]["index"][code] = new_g
        for uname, ui in unit.items():
            for new_t, t in enumerate(keep):
                v = rail["value"].get(str((ui * n_g + g) * n_t + t))
                if v is not None:
                    out["value"][str((ui * 4 + new_g) * n_k + new_t)] = v
    return out


def fetch_all():
    os.makedirs(LIVE, exist_ok=True)
    meta = {"pull_utc": C.utcnow()}
    mar = get(KWT_MAR_URL)
    meta["kwt_marine"] = {"rows": len(mar["hourly"]["time"])}
    C.write_compact(os.path.join(LIVE, "kwt_marine.json"), mar)
    wind = get(KWT_WIND_URL)
    meta["kwt_wind"] = {"rows": len(wind["hourly"]["time"])}
    C.write_compact(os.path.join(LIVE, "kwt_wind.json"), wind)
    aq = get(BHR_AQ_URL)
    meta["bhr_aq"] = {"rows": len(aq["hourly"]["time"])}
    C.write_compact(os.path.join(LIVE, "bhr_aq.json"), aq)
    rail = get(EU_RAIL_URL)
    meta["eu_rail"] = {"rows": len(rail["dimension"]["time"]["category"]["index"]),
                       "updated": rail.get("updated"), "dataset": rail.get("label")}
    C.write_compact(os.path.join(LIVE, "eu_rail.json"), trim_rail(rail))
    meta["pulled_utc"] = C.utcnow()
    C.write_compact(os.path.join(LIVE, "fetch_meta.json"), meta)
    import d10_build
    d10_build.build_all()
    return meta


if __name__ == "__main__":
    m = fetch_all()
    print("pulled", m["pull_utc"],
          {k: v for k, v in m.items() if isinstance(v, dict) and "rows" in v})
