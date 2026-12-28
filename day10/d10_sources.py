"""Real public sources for day10, pulled 2026-12-28 UTC. No invented URL."""
KWT_MAR_URL = ("https://marine-api.open-meteo.com/v1/marine?latitude=29.36&longitude=47.94"
               "&hourly=wave_height,wave_period,wave_direction&past_days=2&forecast_days=1"
               "&timezone=UTC")
KWT_WIND_URL = ("https://api.open-meteo.com/v1/forecast?latitude=29.36&longitude=47.94"
                "&hourly=wind_speed_10m,wind_gusts_10m&past_days=2&forecast_days=1"
                "&timezone=UTC")
BHR_AQ_URL = ("https://air-quality-api.open-meteo.com/v1/air-quality?latitude=26.23"
              "&longitude=50.59&hourly=pm2_5,pm10,dust&past_days=2&forecast_days=1"
              "&timezone=UTC")
EU_RAIL_URL = ("https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/"
               "rail_pa_quartal?format=JSON&lang=EN")

KEEP_QUARTERS = ("2019-Q2", "2025-Q2", "2026-Q2")

SOURCES = {
    "kwt_marine": {"dataset": "Open-Meteo marine API, Shuwaikh Kuwait coast 29.36N 47.94E",
                   "licence": "CC BY 4.0 (Open-Meteo)", "url": KWT_MAR_URL},
    "kwt_wind": {"dataset": "Open-Meteo forecast API, Shuwaikh Kuwait coast 29.36N 47.94E",
                 "licence": "CC BY 4.0 (Open-Meteo)", "url": KWT_WIND_URL},
    "bhr_aq": {"dataset": "Open-Meteo air-quality API, Manama Bahrain 26.23N 50.59E",
               "licence": "CC BY 4.0 (Open-Meteo)", "url": BHR_AQ_URL},
    "eu_rail": {"dataset": "Eurostat rail_pa_quartal, passengers transported, EU countries",
                "licence": "Eurostat reuse policy (CC BY 4.0)", "url": EU_RAIL_URL},
}
