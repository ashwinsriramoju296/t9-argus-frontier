"""Real public sources pulled on 2026-12-27 UTC. No invented URL."""
KP_URL = "https://services.swpc.noaa.gov/products/noaa-planetary-k-index.json"
KWT_URL = ("https://api.open-meteo.com/v1/forecast?latitude=29.37&longitude=47.98"
           "&current=temperature_2m,relative_humidity_2m,precipitation,cloud_cover,"
           "wind_speed_10m&hourly=precipitation&past_days=1&forecast_days=1&timezone=UTC")
BHR_URL = ("https://api.open-meteo.com/v1/forecast?latitude=26.23&longitude=50.59"
           "&hourly=temperature_2m,relative_humidity_2m,wind_gusts_10m"
           "&past_days=2&forecast_days=1&timezone=UTC")
MAR_URL = ("https://marine-api.open-meteo.com/v1/marine?latitude=43.73&longitude=7.42"
           "&hourly=wave_height,wave_period,swell_wave_height"
           "&past_days=1&forecast_days=1&timezone=UTC")
MON_WX_URL = ("https://api.open-meteo.com/v1/forecast?latitude=43.73&longitude=7.42"
              "&hourly=wind_speed_10m,wind_gusts_10m&past_days=1&forecast_days=1"
              "&timezone=UTC")

SOURCES = {
    "kp": {"dataset": "NOAA SWPC planetary K-index (3-hour), json product",
           "licence": "Public domain (US Government work, NOAA)",
           "url": KP_URL},
    "kwt_wx": {"dataset": "Open-Meteo forecast API, Kuwait point 29.37N 47.98E",
               "licence": "CC BY 4.0 (Open-Meteo)",
               "url": KWT_URL},
    "bhr_wx": {"dataset": "Open-Meteo forecast API, Manama Bahrain point 26.23N 50.59E",
               "licence": "CC BY 4.0 (Open-Meteo)",
               "url": BHR_URL},
    "mon_marine": {"dataset": "Open-Meteo marine API, Monaco point 43.73N 7.42E",
                   "licence": "CC BY 4.0 (Open-Meteo)",
                   "url": MAR_URL},
    "mon_wx": {"dataset": "Open-Meteo forecast API, Monaco point 43.73N 7.42E",
               "licence": "CC BY 4.0 (Open-Meteo)",
               "url": MON_WX_URL},
}
