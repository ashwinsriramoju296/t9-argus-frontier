"""Live source list for day13. Real public URLs only."""
SOURCES = {
 "kwt_aq": {
  "url": "https://air-quality-api.open-meteo.com/v1/air-quality?latitude=29.0&longitude=47.5&hourly=dust,pm10,pm2_5&past_days=1&forecast_days=1&timezone=UTC",
  "dataset": "Open-Meteo air-quality API, Kuwait oil field 29.0N 47.5E",
  "licence": "CC BY 4.0 (Open-Meteo)", "unit": "ug/m3"},
 "bhr_pw": {
  "url": "https://power.larc.nasa.gov/api/temporal/daily/point?parameters=T2M,T2M_MAX,RH2M,WS2M&community=RE&longitude=50.51&latitude=26.03&start=20261224&end=20261230&format=JSON",
  "dataset": "NASA POWER daily API, Bahrain 26.03N 50.51E",
  "licence": "NASA POWER open data (CC BY 4.0)", "unit": "C, pct, m/s"},
 "eu_kp": {
  "url": "https://services.swpc.noaa.gov/products/noaa-planetary-k-index.json",
  "dataset": "NOAA SWPC planetary K index, 3-hour",
  "licence": "US Government public domain (NOAA SWPC)", "unit": "Kp index"},
}


def count(key, data):
    if key == "kwt_aq":
        return len(data["hourly"]["time"])
    if key == "bhr_pw":
        p = data["properties"]["parameter"]["T2M"]
        return sum(1 for v in p.values() if v != -999.0)
    if key == "eu_kp":
        return len(data)
    raise KeyError(key)


def valid(key, data):
    if key == "bhr_pw":
        p = data["properties"]["parameter"]["T2M"]
        return any(v != -999.0 for v in p.values())
    return count(key, data) > 0
