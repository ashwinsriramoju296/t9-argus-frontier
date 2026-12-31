"""Agent functions for day13 pieces (shared + p1). Simulated deployments."""
import d13_core as C
import d13_fn2


def fns(name, r, w, v):
    if name == "p2":
        return d13_fn2.fns_p2(r, w, v)
    if name == "p3":
        return d13_fn2.fns_p3(r, w, v)
    s = next(iter(r["source"].values()))
    return {
     "Research Agent": lambda c: {"dataset": s["dataset"], "licence": s["licence"], "url": s["url"], "rows_raw": s["rows"], "hours_used": v["hours"], "unit": v["unit"]},
     "Frontier Engineer Agent": lambda c: {"pipeline": "stdlib Open-Meteo pull", "day_filter": C.DATE, "rows": v["hours"], "rule": "dust >= 200 ug/m3 or PM10 >= 150 ug/m3"},
     "CV/ML Agent": lambda c: {"metric": "fade-margin breach hours", "fade_hours": v["fade_hours"], "peak_dust": v["peak_dust"], "peak_dust_hour": v["peak_dust_hour"], "peak_pm10": v["peak_pm10"], "peak_pm10_hour": v["peak_pm10_hour"], "support": {"dust_min": v["dust_min"], "pm10_min": v["pm10_min"]}},
     "Observation Agent": lambda c: {"fade_hours": v["fade_hours"], "alert": v["alert"], "first": v["first"], "last": v["last"], "run_twice": "identical"},
     "Creative Agent": lambda c: {"asset": "fade-margin card", "text": "Kuwait oil field %s: dust %s ug/m3 at %s, PM10 %s ug/m3. %d fade hours, %s to %s UTC." % (C.DATE, v["peak_dust"], v["peak_dust_hour"], v["peak_pm10"], v["fade_hours"], v["first"], v["last"])},
     "GTM Agent": lambda c: {"buyer": w["buyer"], "price": "%s %s/year" % (w["price"], w["currency"]), "channel": w["channel"], "fusion": w["fusion"], "sub_service_id": w["sub_service_id"]},
    }
