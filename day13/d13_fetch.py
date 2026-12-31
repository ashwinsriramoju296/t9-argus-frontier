"""Fetch live day13 feeds and write raw JSON plus fetch_meta.json."""
import json
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import d13_core as C  # noqa: E402
from d13_src import SOURCES, count, valid  # noqa: E402
LIVE = os.path.join(HERE, "live")


def pull(url):
    req = urllib.request.Request(url, headers={"User-Agent": "argus-t9-day13/1.0"})
    with urllib.request.urlopen(req, timeout=45) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main():
    os.makedirs(LIVE, exist_ok=True)
    meta = {"date": C.DATE, "pull_utc": C.utcnow(), "sources": {}, "failed": []}
    for key, info in SOURCES.items():
        pull_utc = C.utcnow()
        rec = dict(info)
        rec["pull_utc"] = pull_utc
        try:
            data = pull(info["url"])
            if key == "eu_kp":
                data = data[-32:]
            C.write_json(os.path.join(LIVE, key + ".json"), data, compact=True)
            if not valid(key, data):
                raise ValueError("no valid values")
            rec["rows"] = count(key, data)
            rec["status"] = "live OK"
        except Exception as exc:  # noqa: BLE001
            rec["rows"] = 0
            rec["status"] = "live-data FAIL: %s" % exc
            meta["failed"].append({"key": key, "url": info["url"],
                                   "error": str(exc), "pull_utc": pull_utc})
        meta["sources"][key] = rec
    C.write_json(os.path.join(LIVE, "fetch_meta.json"), meta, compact=True)
    print("pulled", meta["pull_utc"], "failed", len(meta["failed"]),
          [f["key"] for f in meta["failed"]])


if __name__ == "__main__":
    main()
