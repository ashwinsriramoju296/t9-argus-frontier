"""Piece 2 agent functions. Simulated deployment."""


def fns(r, w, v):
    s = r["source"]
    return {
     "Research Agent": lambda c: {"dataset": s["infl"]["dataset"] + " and " + s["gdp"]["dataset"], "licence": s["infl"]["licence"], "url": s["infl"]["url"], "rows_raw": s["infl"]["rows"] + s["gdp"]["rows"], "lending_status": s["lend"]["status"], "unit": v["unit"]},
     "Frontier Engineer Agent": lambda c: {"pipeline": "stdlib World Bank pull", "indicators": ["FP.CPI.TOTL.ZG", "NY.GDP.MKTP.KD.ZG", "FR.INR.LEND"], "lending_rows": s["lend"]["rows"], "rule": v["rule"]},
     "CV/ML Agent": lambda c: {"metric": "macro stress flag", "inflation_pct": v["inflation_pct"], "gdp_pct": v["gdp_pct"], "stress_alert": v["stress_alert"], "second_metric": {"lending_rate_available": v["lending_rate_available"]}},
     "Observation Agent": lambda c: {"alert": v["stress_alert"], "live_data_fail": v["live_data_fail"], "run_twice": "identical"},
     "Creative Agent": lambda c: {"asset": "credit one-pager", "text": "Bahrain %s: inflation %s pct, GDP growth %s pct. Stress alert %s." % (v["gdp_year"], v["inflation_pct"], v["gdp_pct"], v["stress_alert"])},
     "GTM Agent": lambda c: {"buyer": w["buyer"], "price": "%s %s/year" % (w["price"], w["currency"]), "channel": w["channel"], "fusion": w["fusion"], "sub_service_id": w["sub_service_id"]},
    }
