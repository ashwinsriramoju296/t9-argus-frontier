"""Agent functions for day14 pieces (shared + p1). Simulated deployments."""
import d14_core as C
import d14_fn2


def fns(name, r, w, v):
    if name == "p2":
        return d14_fn2.fns_p2(r, w, v)
    if name == "p3":
        return d14_fn2.fns_p3(r, w, v)
    s = next(iter(r["source"].values()))
    return {
     "Research Agent": lambda c: {"dataset": s["dataset"], "licence": s["licence"], "url": s["url"], "rows_raw": s["rows"], "hours_used": v["hours"], "unit": v["unit"]},
     "Data Agent": lambda c: {"rows": v["hours"], "gate_hours": v["gate_hours"], "peak_wave": v["peak_wave"], "peak_wave_hour": v["peak_wave_hour"], "peak_swell": v["peak_swell"], "peak_swell_hour": v["peak_swell_hour"], "valid": True},
     "Model Agent": lambda c: {"metric": "gate breach hours", "gate_hours": v["gate_hours"], "threshold_wave": v["threshold_wave"], "threshold_swell": v["threshold_swell"], "support": {"wave_min": v["wave_min"], "swell_min": v["swell_min"]}},
     "Build Agent": lambda c: {"pipeline": "stdlib Open-Meteo marine pull", "day_filter": C.DATE, "rows": v["hours"], "rule": "wave >= 1.2 m or swell >= 0.9 m"},
     "Observe Agent": lambda c: {"gate_hours": v["gate_hours"], "alert": v["alert"], "first": v["first"], "last": v["last"], "run_twice": "identical"},
     "Creative Agent": lambda c: {"asset": "wave gate card", "text": "Kuwait port %s: wave %s m at %s, swell %s m. %d gate hours, %s to %s UTC." % (C.DATE, v["peak_wave"], v["peak_wave_hour"], v["peak_swell"], v["gate_hours"], v["first"], v["last"])},
     "Chief Agent": lambda c, logs: {"decision": v["decision"], "risk_killed": v["risk_killed"], "roi": v["roi"], "sub_service_id": v["sub_service_id"]},
    }
