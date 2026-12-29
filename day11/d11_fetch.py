"""Pull live day11 feeds into day11/live, then build outputs and reports."""
import csv
import io
import json
import os
import sys
import urllib.error
import urllib.request
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import d11_common as C  # noqa: E402
import d11_sources as S  # noqa: E402

LIVE = os.path.join(HERE, "live")


def get(url, timeout=90):
    req = urllib.request.Request(url, headers={"User-Agent": "argus-d11/1.0"})
    with urllib.request.urlopen(req, timeout=timeout) as res:
        return res.read()


def probe(url):
    try:
        with urllib.request.urlopen(urllib.request.Request(
                url, headers={"User-Agent": "argus-d11/1.0"}), timeout=20) as res:
            return {"url": url, "status": "HTTP %s" % res.status}
    except urllib.error.HTTPError as exc:
        return {"url": url, "status": "HTTP %s %s" % (exc.code, exc.headers.get("content-type"))}
    except Exception as exc:  # noqa: BLE001
        return {"url": url, "status": "ERROR %s" % exc}


def fetch_all():
    os.makedirs(LIVE, exist_ok=True)
    meta = {"pull_utc": C.utcnow(), "attempts": {}}
    nasa = json.loads(get(S.NASA_URL).decode("utf-8"))
    par = nasa["properties"]["parameter"]
    meta["nasa_kwt"] = {"rows": len(par["T2M"]),
                        "valid": sum(1 for v in par["T2M"].values() if v > -900)}
    C.write_compact(os.path.join(LIVE, "nasa_kwt.json"), nasa)
    om = json.loads(get(S.OM_URL).decode("utf-8"))
    meta["bhr_manama"] = {"rows": len(om["daily"]["time"]),
                          "last_day": om["daily"]["time"][-1]}
    C.write_compact(os.path.join(LIVE, "bhr_manama.json"), om)
    blob = get(S.UCI_URL)
    with zipfile.ZipFile(io.BytesIO(blob)) as zf:
        name = [n for n in zf.namelist() if n.endswith(".csv")][0]
        rows = zf.read(name).decode("utf-8-sig")
    with open(os.path.join(LIVE, "ai4i2020.csv"), "w", encoding="utf-8") as fh:
        fh.write(rows)
    meta["uci_ai4i"] = {"rows": sum(1 for _ in csv.DictReader(rows.splitlines()))}
    bad = probe(S.EMBER_BAD)
    meta["attempts"]["ember_tools_path"] = bad
    body = get(S.EMBER_URL, timeout=120)
    with open(os.path.join(LIVE, "ember_lower.csv"), "wb") as fh:
        fh.write(body)
    meta["eu_nuclear"] = {"rows": body.count(b"\n") - 1,
                          "fallback_used": S.EMBER_URL, "failed_first": bad["status"]}
    eu = probe(S.EUROSTAT_URL)
    meta["attempts"]["eurostat_nrg_cb_pem"] = eu
    if eu["status"] == "HTTP 200":
        with open(os.path.join(LIVE, "eurostat_nrg_cb_pem.json"), "wb") as fh:
            fh.write(get(S.EUROSTAT_URL, timeout=60))
    meta["pulled_utc"] = C.utcnow()
    C.write_compact(os.path.join(LIVE, "fetch_meta.json"), meta)
    import d11_build
    d11_build.build_all()
    return meta


if __name__ == "__main__":
    m = fetch_all()
    print("pulled", m["pull_utc"], {k: v for k, v in m.items()
                                     if isinstance(v, dict) and "rows" in v})
    print("attempts", m["attempts"])
