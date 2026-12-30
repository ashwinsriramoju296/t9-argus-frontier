"""Pull live public feeds for day12, 2026-12-30 UTC. Stdlib only. Never invent a number."""
import json
import os
import sys
import urllib.request
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import d12_core as C  # noqa: E402
from d12_src import SOURCES, ROWS  # noqa: E402
LIVE = os.path.join(HERE, "live")
UA = {"User-Agent": "ARGUS-T9-day12/1.0"}


def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=25) as r:
        return json.loads(r.read())


def main():
    os.makedirs(LIVE, exist_ok=True)
    pull = C.utcnow()
    meta = {"pull_utc": pull, "date": C.DATE, "sources": {}, "failed": []}
    for key, info in SOURCES.items():
        rec = dict(info)
        rec["pull_utc"] = pull
        try:
            data = get(info["url"])
            if key == "mon_wx":
                data = {"hourly": data["hourly"]}
            C.write_json(os.path.join(LIVE, key + ".json"), data, compact=True)
            rec["rows"] = ROWS[key](data)
            rec["status"] = "HTTP 200"
            if key == "wb_lend":
                vals = [x["value"] for x in data[1]]
                if not any(v is not None for v in vals):
                    rec["status"] = "live-data FAIL: HTTP 200 but all values null"
                    meta["failed"].append({"key": key, "url": info["url"],
                                           "error": "all values null", "pull_utc": pull})
            meta["sources"][key] = rec
        except Exception as exc:  # noqa: BLE001
            rec["rows"] = 0
            rec["status"] = "live-data FAIL: %s" % exc
            meta["sources"][key] = rec
            meta["failed"].append({"key": key, "url": info["url"],
                                   "error": str(exc), "pull_utc": pull})
    C.write_json(os.path.join(LIVE, "fetch_meta.json"), meta, compact=True)
    print("pulled", pull, "failed", len(meta["failed"]), [f["key"] for f in meta["failed"]])


if __name__ == "__main__":
    main()
