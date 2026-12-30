"""Piece 1 agent functions. Simulated deployment."""
import d12_core as C


def fns(r, w, v):
    s = r["source"]
    return {
     "Research Agent": lambda c: {"dataset": s["wx"]["dataset"], "licence": s["wx"]["licence"], "url": s["wx"]["url"], "rows_raw": s["wx"]["rows"] + s["aq"]["rows"], "hours_used": v["hours"], "unit": v["unit"]},
     "Frontier Engineer Agent": lambda c: {"pipeline": "stdlib Open-Meteo pull", "hour_filter": C.DATE, "rows": v["hours"], "rule": "PM10 >= 150 ug/m3 or gust >= 35 km/h"},
     "CV/ML Agent": lambda c: {"metric": "dust and gust no-go hours", "peak_pm10": v["peak_pm10"], "peak_hour": v["peak_pm10_hour"], "max_gust": v["max_gust"], "max_apparent": v["max_apparent"], "second_metric": {"pm25_max": v["pm25_max"]}},
     "Observation Agent": lambda c: {"alarm_count": v["alarm_count"], "alert": v["alert"], "first": v["first"], "last": v["last"], "run_twice": "identical"},
     "Creative Agent": lambda c: {"asset": "no-go card", "text": "Kuwait coast %s: PM10 %s ug/m3, gust %s km/h. %d no-go hours, %s to %s UTC." % (v["peak_pm10_hour"], v["peak_pm10"], v["max_gust"], v["alarm_count"], v["first"], v["last"])},
     "GTM Agent": lambda c: {"buyer": w["buyer"], "price": "%s %s/year" % (w["price"], w["currency"]), "channel": w["channel"], "fusion": w["fusion"], "sub_service_id": w["sub_service_id"]},
    }
