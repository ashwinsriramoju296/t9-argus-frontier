"""Fetch live data for day14. Writes live/*.json and live/fetch_meta.json."""
import datetime
import json
import os
import urllib.request
import d14_src as S

LIVE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "live")
os.makedirs(LIVE, exist_ok=True)


def fetch_one(key, url):
    req = urllib.request.Request(url, headers={"User-Agent": "argus/1.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        raw = r.read()
    data = json.loads(raw)
    out = os.path.join(LIVE, key + ".json")
    with open(out, "w", encoding="utf-8") as fh:
        json.dump(data, fh, indent=1, ensure_ascii=False)
    n = S.count(key, data)
    ok = S.valid(key, data)
    return {"key": key, "url": url, "rows": n, "valid": ok, "path": "live/%s.json" % key}


def main():
    pull_utc = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    meta = {"pull_utc": pull_utc, "date": "2027-01-01", "sources": {}, "failed": []}
    for k, info in S.SOURCES.items():
        try:
            res = fetch_one(k, info["url"])
            meta["sources"][k] = {"dataset": info["dataset"], "licence": info["licence"],
                                 "unit": info["unit"], "url": info["url"],
                                 "rows": res["rows"], "valid": res["valid"],
                                 "pull_utc": pull_utc, "status": "OK" if res["valid"] else "FAIL",
                                 "path": res["path"]}
        except Exception as exc:  # noqa: BLE001
            meta["sources"][k] = {"dataset": info["dataset"], "licence": info["licence"],
                                 "unit": info["unit"], "url": info["url"],
                                 "rows": 0, "valid": False, "pull_utc": pull_utc,
                                 "status": "FAIL", "error": str(exc)}
    with open(os.path.join(LIVE, "fetch_meta.json"), "w", encoding="utf-8") as fh:
        json.dump(meta, fh, indent=1, ensure_ascii=False)
    print("pull_utc", pull_utc)
    for k, v in meta["sources"].items():
        print(k, "valid=", v["valid"], "rows=", v["rows"], v.get("error", ""))
    return meta


if __name__ == "__main__":
    main()
