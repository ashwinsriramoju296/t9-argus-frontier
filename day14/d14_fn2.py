"""Agent functions for day14 p2 and p3. Simulated deployments."""
import d14_core as C


def fns_p2(r, w, v):
    s = next(iter(r["source"].values()))
    return {
     "Research Agent": lambda c: {"dataset": s["dataset"], "licence": s["licence"], "url": s["url"], "rows_raw": s["rows"], "days_used": v["days"], "unit": v["unit"]},
     "Data Agent": lambda c: {"days": v["days"], "gate_days": v["gate_days"], "min_sw": v["min_sw"], "min_sw_day": v["min_sw_day"], "max_t2m": v["max_t2m"], "max_t2m_day": v["max_t2m_day"], "valid": True},
     "Model Agent": lambda c: {"metric": "gate breach days", "gate_days": v["gate_days"], "threshold_sw": v["threshold_sw"], "threshold_t2m": v["threshold_t2m"], "support": {"sw_min": v["sw_min"], "t2m_max": v["t2m_max"]}},
     "Build Agent": lambda c: {"pipeline": "stdlib NASA POWER pull", "days": v["days"], "rule": "sw < 3.0 kWh/m2/day or t2m >= 22 C"},
     "Observe Agent": lambda c: {"gate_days": v["gate_days"], "alert": v["alert"], "first": v["first"], "last": v["last"], "run_twice": "identical"},
     "Creative Agent": lambda c: {"asset": "aero thermal card", "text": "Bahrain aero %s: solar %s kWh/m2/day on %s, peak temp %s C. %d gate days." % (v["days"], v["min_sw"], v["min_sw_day"], v["max_t2m"], v["gate_days"])},
     "Chief Agent": lambda c, logs: {"decision": v["decision"], "risk_killed": v["risk_killed"], "roi": v["roi"], "sub_service_id": v["sub_service_id"]},
    }


def fns_p3(r, w, v):
    s = next(iter(r["source"].values()))
    return {
     "Research Agent": lambda c: {"dataset": s["dataset"], "licence": s["licence"], "url": s["url"], "rows_raw": s["rows"], "unit": v["unit"]},
     "Data Agent": lambda c: {"mtoe": v["mtoe"], "index05": v["index05"], "toe_hab": v["toe_hab"], "alert": v["alert"], "valid": True},
     "Model Agent": lambda c: {"metric": "per-capita energy gate", "toe_hab": v["toe_hab"], "threshold_toe_hab": v["threshold_toe_hab"], "support": {"mtoe": v["mtoe"], "index05": v["index05"]}},
     "Build Agent": lambda c: {"pipeline": "stdlib Eurostat pull", "unit": v["unit"], "rule": "toe_hab >= 3.0 triggers watch"},
     "Observe Agent": lambda c: {"alert": v["alert"], "mtoe": v["mtoe"], "toe_hab": v["toe_hab"], "run_twice": "identical"},
     "Creative Agent": lambda c: {"asset": "renewable metals card", "text": "Netherlands 2023: %s MTOE, index %s, %s TOE per capita. Watch: %s." % (v["mtoe"], v["index05"], v["toe_hab"], "ON" if v["alert"] else "OFF")},
     "Chief Agent": lambda c, logs: {"decision": v["decision"], "risk_killed": v["risk_killed"], "roi": v["roi"], "sub_service_id": v["sub_service_id"]},
    }
