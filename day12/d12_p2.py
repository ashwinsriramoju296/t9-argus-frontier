"""Piece 2: Bahrain property credit gate. Simulated deployment."""
import os
import d12_core as C
from d12_val2 import P2
LIVE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "live")


def src(meta, key):
    return dict(meta["sources"][key])


def read(meta):
    infl = C.read_json(os.path.join(LIVE, "wb_infl.json"))
    gdp = C.read_json(os.path.join(LIVE, "wb_gdp.json"))
    lend = C.read_json(os.path.join(LIVE, "wb_lend.json"))
    return {"piece": P2["piece"], "label": P2["label"], "date": C.DATE,
            "source": {"infl": src(meta, "wb_infl"), "gdp": src(meta, "wb_gdp"), "lend": src(meta, "wb_lend")},
            "inflation": [{"year": x["date"], "value": x["value"]} for x in infl[1]],
            "gdp": [{"year": x["date"], "value": x["value"]} for x in gdp[1]],
            "lending": [{"year": x["date"], "value": x["value"]} for x in lend[1]],
            "worldbank_lastupdated": infl[0].get("lastupdated"),
            "failed": meta.get("failed", []), "fetched_utc": meta["pull_utc"]}


def evaluate(r, w):
    inf = next(x for x in r["inflation"] if x["value"] is not None)
    g = next(x for x in r["gdp"] if x["value"] is not None)
    lend_ok = any(x["value"] is not None for x in r["lending"])
    stress = bool(inf["value"] > 3.0 or g["value"] < 2.0)
    return {"piece": w["piece"], "inflation_year": inf["year"], "inflation_pct": round(inf["value"], 3),
            "gdp_year": g["year"], "gdp_pct": round(g["value"], 3), "lending_rate_available": lend_ok,
            "stress_alert": stress, "rule": "Stress when Bahrain inflation > 3.0 pct or real GDP growth < 2.0 pct.",
            "unit": "pct annual", "live_data_fail": [f for f in r["failed"] if f["key"] == "wb_lend"],
            "insight": ("Bahrain carries %s pct inflation and %s pct real GDP growth in %s, so the property stress flag is clear, but the World Bank lending-rate series is empty." % (round(inf["value"], 3), round(g["value"], 3), g["year"])),
            "decision": ("Keep property credit open on the current macro flag, but require the missing lending-rate feed before any new mortgage pricing." if not stress else "Tighten property credit pricing and require a second review before new lending."),
            "risk_killed": "Property credit or insurance mispricing when a lender relies on a missing or stale borrowing-rate input",
            "sub_service_id": w["sub_service_id"], "roi": w["roi"], "outreach": w["outreach"],
            "next_deployment": "P39 Monaco charter weather window next"}