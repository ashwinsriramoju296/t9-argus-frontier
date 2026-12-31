"""Agent functions for day13 p2 and p3. Simulated deployments."""
import d13_core as C


def fns_p2(r, w, v):
    s = next(iter(r["source"].values()))
    return {
     "Research Agent": lambda c: {"dataset": s["dataset"], "licence": s["licence"], "url": s["url"], "rows_raw": s["rows"], "valid_days": v["days"], "unit": v["unit"]},
     "Frontier Engineer Agent": lambda c: {"pipeline": "stdlib NASA POWER pull", "fill_filter": "-999.0 dropped", "rows": v["days"], "rule": "T2M_MAX >= 22 C or RH2M >= 65 pct"},
     "CV/ML Agent": lambda c: {"metric": "derate days", "flag_days": v["flag_days"], "peak_rh": v["peak_rh"], "peak_rh_day": v["peak_rh_day"], "peak_tmax": v["peak_tmax"], "peak_tmax_day": v["peak_tmax_day"], "latest": {"day": v["latest_day"], "tmax": v["latest_tmax"], "rh": v["latest_rh"]}},
     "Observation Agent": lambda c: {"flag_days": v["flag_days"], "alert": v["alert"], "alert_latest": v["alert_latest"], "run_twice": "identical"},
     "Creative Agent": lambda c: {"asset": "derate card", "text": "Bahrain test floor %s: T2M_MAX %s C, RH %s pct. %d derate days of %d valid days." % (v["latest_day"], v["peak_tmax"], v["peak_rh"], v["flag_days"], v["days"])},
     "GTM Agent": lambda c: {"buyer": w["buyer"], "price": "%s %s/year" % (w["price"], w["currency"]), "channel": w["channel"], "fusion": w["fusion"], "sub_service_id": w["sub_service_id"]},
    }


def fns_p3(r, w, v):
    s = next(iter(r["source"].values()))
    return {
     "Research Agent": lambda c: {"dataset": s["dataset"], "licence": s["licence"], "url": s["url"], "rows_raw": s["rows"], "window_rows": v["window_rows"], "unit": v["unit"]},
     "Frontier Engineer Agent": lambda c: {"pipeline": "stdlib NOAA SWPC pull", "window": "last 8 three-hour rows", "rows": v["window_rows"], "rule": "Kp >= 4.0 watch, Kp >= 5.0 storm"},
     "CV/ML Agent": lambda c: {"metric": "Kp active window", "peak_kp": v["peak_kp"], "peak_kp_ts": v["peak_kp_ts"], "latest_kp": v["latest_kp"], "latest_ts": v["latest_ts"], "watch_count": v["watch_count"], "storm_count": v["storm_count"]},
     "Observation Agent": lambda c: {"watch_count": v["watch_count"], "alert": v["alert"], "storm": v["storm"], "run_twice": "identical"},
     "Creative Agent": lambda c: {"asset": "GIC watch card", "text": "EU grid %s: Kp peaked at %s at %s, latest %s at %s. Watch, no storm." % (C.DATE, v["peak_kp"], v["peak_kp_ts"], v["latest_kp"], v["latest_ts"])},
     "GTM Agent": lambda c: {"buyer": w["buyer"], "price": "%s %s/year" % (w["price"], w["currency"]), "channel": w["channel"], "fusion": w["fusion"], "sub_service_id": w["sub_service_id"]},
    }
