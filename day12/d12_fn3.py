"""Piece 3 agent functions. Simulated deployment."""


def fns(r, w, v):
    s = r["source"]
    return {
     "Research Agent": lambda c: {"dataset": s["marine"]["dataset"] + " and " + s["wx"]["dataset"], "licence": s["marine"]["licence"], "url": s["marine"]["url"], "rows_raw": s["marine"]["rows"] + s["wx"]["rows"], "fx_url": s["fx"]["url"], "unit": v["unit"]},
     "Frontier Engineer Agent": lambda c: {"pipeline": "stdlib Open-Meteo and Frankfurter pull", "window": [v["window_start"], v["window_end"]], "rows": v["hours"], "rule": "open when wave <= 0.40 m and gust <= 25 km/h and rain == 0 mm"},
     "CV/ML Agent": lambda c: {"metric": "charter open hours", "open_hours": v["open_hours"], "closed_hours": v["closed_count"], "peak_wave": v["peak_wave"], "max_gust": v["max_gust"], "second_metric": {"eur_chf": v["eur_chf"], "fx_date": v["fx_date"]}},
     "Observation Agent": lambda c: {"alert": v["alert"], "first_closed": v["first_closed"], "last_closed": v["last_closed"], "run_twice": "identical"},
     "Creative Agent": lambda c: {"asset": "charter window card", "text": "Monaco %s to %s: %d open hours. Closed from %s UTC: wave %s m, gust %s km/h." % (v["window_start"], v["window_end"], v["open_hours"], v["first_closed"], v["peak_wave"], v["max_gust"])},
     "GTM Agent": lambda c: {"buyer": w["buyer"], "price": "%s %s/year" % (w["price"], w["currency"]), "channel": w["channel"], "fusion": w["fusion"], "sub_service_id": w["sub_service_id"]},
    }
