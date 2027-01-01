"""Live sources for day 14. Real public URLs only. Avoids day13 datasets
(Open-Meteo air-quality dust Kuwait, NASA POWER T2M/RH Bahrain, NOAA SWPC Kp EU)."""
SOURCES = {
 "kwt_marine": {
  "url": "https://marine-api.open-meteo.com/v1/marine?latitude=29.3759&longitude=47.9774&hourly=wave_height,wave_period,swell_wave_height&past_days=1&forecast_days=1&timezone=UTC",
  "dataset": "Open-Meteo marine API, Kuwait City coast 29.3759N 47.9774E",
  "licence": "CC BY 4.0 (Open-Meteo)", "unit": "m, s", "key": "kwt_marine"},
 "bhr_power": {
  "url": "https://power.larc.nasa.gov/api/temporal/daily/point?parameters=ALLSKY_SFC_SW_DWN,T2M&community=RE&longitude=50.51&latitude=26.03&start=20261225&end=20261231&format=JSON",
  "dataset": "NASA POWER daily API, Bahrain 26.03N 50.51E, all-sky surface shortwave",
  "licence": "NASA POWER open data (CC BY 4.0)", "unit": "kWh/m2/day, C", "key": "bhr_power"},
 "eu_eurostat": {
  "url": "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/sdg_07_10?format=JSON&lang=EN&geo=NL&time=2023",
  "dataset": "Eurostat sdg_07_10 primary energy consumption, Netherlands 2023",
  "licence": "Eurostat (free re-use with attribution)", "unit": "MTOE, index, TOE per capita", "key": "eu_eurostat"},
}


def count(key, data):
    if key == "kwt_marine":
        return sum(1 for v in data["hourly"]["wave_height"] if v is not None)
    if key == "bhr_power":
        p = data["properties"]["parameter"]["ALLSKY_SFC_SW_DWN"]
        return sum(1 for v in p.values() if v != -999.0)
    if key == "eu_eurostat":
        return len(data.get("value", {}))
    raise KeyError(key)


def valid(key, data):
    return count(key, data) > 0
