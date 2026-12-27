"""Fetch real public feeds today, store raw JSON, then rebuild outputs. Stdlib only."""
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import d09_common as C  # noqa: E402
from d09_sources import BHR_URL, KP_URL, KWT_URL, MAR_URL, MON_WX_URL  # noqa: E402

LIVE = os.path.join(HERE, "live")


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "ARGUS-T9-day09/1.0"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return C.json.loads(resp.read().decode("utf-8"))


def fetch_all():
    os.makedirs(LIVE, exist_ok=True)
    meta = {"pull_utc": C.utcnow()}
    kp = get(KP_URL)
    meta["kp"] = {"rows": len(kp), "stored_rows": 16}
    C.write_compact(os.path.join(LIVE, "noaa_kp.json"), kp[-16:])
    kwt = get(KWT_URL)
    meta["kwt_wx"] = {"rows": len(kwt["hourly"]["time"])}
    C.write_compact(os.path.join(LIVE, "kwt_wx.json"), kwt)
    bhr = get(BHR_URL)
    meta["bhr_wx"] = {"rows": len(bhr["hourly"]["time"])}
    C.write_compact(os.path.join(LIVE, "bhr_wx.json"), bhr)
    mar = get(MAR_URL)
    meta["mon_marine"] = {"rows": len(mar["hourly"]["time"])}
    C.write_compact(os.path.join(LIVE, "mon_marine.json"), mar)
    mwx = get(MON_WX_URL)
    meta["mon_wx"] = {"rows": len(mwx["hourly"]["time"])}
    C.write_compact(os.path.join(LIVE, "mon_wx.json"), mwx)
    meta["pulled_utc"] = C.utcnow()
    C.write_compact(os.path.join(LIVE, "fetch_meta.json"), meta)
    import d09_build
    d09_build.build_all()
    return meta


if __name__ == "__main__":
    m = fetch_all()
    print("pulled", m["pull_utc"], {k: v for k, v in m.items() if isinstance(v, dict) and "rows" in v})
