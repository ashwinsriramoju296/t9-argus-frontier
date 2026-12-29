"""Eurostat nrg_cb_pem cross-check for France nuclear, monthly GWh and share pct."""
import json

def load(path):
    with open(path, encoding="utf-8") as fh:
        d = json.load(fh)
    si = d["dimension"]["siec"]["category"]["index"]
    un = d["dimension"]["unit"]["category"]["index"]
    ti = d["dimension"]["time"]["category"]["index"]
    inv = {v: k for k, v in ti.items()}
    nt = len(ti)
    def get(code, unit, t):
        return d["value"].get(str((si[code] * len(un) + un[unit]) * nt + t))
    t = nt - 1
    return {
        "dataset": d.get("label"), "updated": d.get("updated"), "month": inv[t],
        "nuclear_twh": round((get("N9000", "GWH", t) or 0) / 1000.0, 3),
        "share_pct": round(get("N9000", "PC", t) or 0, 3),
        "total_twh": round((get("TOTAL", "GWH", t) or 0) / 1000.0, 3),
        "prev_nuclear_twh": round((get("N9000", "GWH", t - 1) or 0) / 1000.0, 3),
        "months": nt,
    }
