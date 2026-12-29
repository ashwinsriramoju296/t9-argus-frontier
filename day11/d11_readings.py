"""Build per-piece readings from the raw live files fetched today."""
import csv
import os
import sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import d11_common as C  # noqa: E402
import d11_eurostat  # noqa: E402
from d11_sources import SOURCES  # noqa: E402
LIVE = os.path.join(HERE, "live")
DAY = "2026-12-29"

def src(key, meta):
    s = dict(SOURCES[key])
    s["row_count"] = meta[key]["rows"]
    s["pull_utc"] = meta["pull_utc"]
    return s

def build_readings(meta):
    rd = lambda n: C.read_json(os.path.join(LIVE, n))
    par = rd("nasa_kwt.json")["properties"]["parameter"]
    rows = []
    for ts in sorted(par["T2M"]):
        t, rh, ws, ps = par["T2M"][ts], par["RH2M"][ts], par["WS2M"][ts], par["PS"][ts]
        if min(t, rh, ws, ps) > -900:
            rows.append({"ts": ts, "t": t, "rh": rh, "ws": ws, "ps": ps})
    p1 = {"piece": "KWT-COAST-RADAR-DUCT", "label": "simulated deployment", "date": DAY,
          "source": {"nasa": src("nasa_kwt", meta)},
          "rows": rows, "valid_hours": len(rows), "raw_rows": meta["nasa_kwt"]["rows"],
          "fetched_utc": meta["pull_utc"]}
    om = rd("bhr_manama.json")["daily"]
    days = [{"date": om["time"][i], "tmax": om["temperature_2m_max"][i]}
            for i in range(len(om["time"]))]
    with open(os.path.join(LIVE, "ai4i2020.csv"), encoding="utf-8-sig") as fh:
        raw = list(csv.DictReader(fh))
    col = lambda k: [float(r[k]) for r in raw]
    uci = {"air": col("Air temperature [K]"), "proc": col("Process temperature [K]"),
           "rpm": col("Rotational speed [rpm]"),
           "fail": [int(r["Machine failure"]) for r in raw],
           "hdf": [int(r["HDF"]) for r in raw]}
    p2 = {"piece": "BHR-EDGE-THERMAL-RISK", "label": "simulated deployment", "date": DAY,
          "source": {"om": src("bhr_manama", meta), "uci": src("uci_ai4i", meta)},
          "days": days, "uci": uci, "uci_rows": len(raw), "fetched_utc": meta["pull_utc"]}
    nuc, tot, seen = [], [], set()
    with open(os.path.join(LIVE, "ember_lower.csv"), encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            if r["ISO 3 code"] != "FRA" or r["Date"] < "2025-01-01":
                continue
            if r["Electricity source"] not in ("Nuclear", "Total generation"):
                continue
            seen.add(r["Date"])
            f = lambda k: float(r[k] or 0)
            it = {"date": r["Date"], "gen_twh": f("Generation (TWh)"),
                  "yoy_pct": f("Generation YoY change (%)"),
                  "share_pct": f("Share of generation (%)"),
                  "intensity": f("Emissions intensity (gCO2e/kWh)"),
                  "emissions_mt": f("Emissions (MtCO2e)")}
            (nuc if r["Electricity source"] == "Nuclear" else tot).append(it)
    eu = d11_eurostat.load(os.path.join(LIVE, "eurostat_nrg_cb_pem.json"))
    p3 = {"piece": "EU-NUCLEAR-CARBON-BOARD", "label": "simulated deployment", "date": DAY,
          "source": {"ember": src("eu_nuclear", meta)}, "nuclear": nuc, "total": tot,
          "months": len(seen), "fetched_utc": meta["pull_utc"], "eurostat": eu,
          "attempts": meta.get("attempts", {}), "ember_meta": meta.get("eu_nuclear", {})}
    return {"p1": p1, "p2": p2, "p3": p3}
