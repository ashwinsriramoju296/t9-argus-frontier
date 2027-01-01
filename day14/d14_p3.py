"""Piece 3: EU renewable energy, metals and manufacturing gate. Simulated deployment."""
import os
import d14_core as C
from d14_val3 import P3
LIVE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "live")


def read(meta):
    d = C.read_json(os.path.join(LIVE, "eu_eurostat.json"))
    units = d["dimension"]["unit"]["category"]["label"]
    # map index -> unit code
    unit_keys = list(d["dimension"]["unit"]["category"]["index"].keys())
    # value dict keys are flat indices; build unit->value
    vals = {}
    for idx, v in d["value"].items():
        # idx is str of flat position; with one freq/geo/time, idx == unit position
        try:
            ui = int(idx)
            code = unit_keys[ui]
            vals[code] = v
        except (ValueError, IndexError):
            pass
    rows = [{"unit_code": c, "unit_label": units[c], "value": vals.get(c)} for c in unit_keys]
    return {"piece": P3["piece"], "label": P3["label"], "date": C.DATE,
            "source": {"eurostat": dict(meta["sources"]["eu_eurostat"])},
            "rows": rows, "fetched_utc": meta["pull_utc"],
            "mtoe": vals.get("MTOE"), "index05": vals.get("I05"),
            "toe_hab": vals.get("TOE_HAB")}


def evaluate(r, w):
    mtoe = r["mtoe"]; idx = r["index05"]; toe = r["toe_hab"]
    # gate: if per-capita consumption (TOE_HAB) >= 3.0 -> flag
    alert = toe is not None and toe >= 3.0
    return {"piece": w["piece"], "rows": len(r["rows"]), "gate_flag": alert, "alert": alert,
            "mtoe": mtoe, "index05": idx, "toe_hab": toe,
            "first": "2023" if alert else "none", "last": "2023" if alert else "none",
            "threshold_toe_hab": 3.0, "unit": "MTOE, index 2005=100, TOE per capita",
            "insight": ("Netherlands primary energy %s MTOE in 2023 (index %s vs 2005, %s TOE per capita): %s" % (mtoe, idx, toe, "per-capita load at or above the 3.0 watch line" if alert else "per-capita load below the 3.0 watch line")),
            "decision": ("Hold the renewable build-out and metals buy at the current pace and re-check per-capita consumption before adding factory load." if alert else "Proceed with the planned renewable build-out and metals buy; keep the per-capita watch."),
            "risk_killed": "A metals shortfall stop from a misread energy trend",
            "sub_service_id": w["sub_service_id"], "roi": w["roi"], "outreach": w["outreach"],
            "next_deployment": w["next_deployment"]}
