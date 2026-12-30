"""Live source list for day12. Real public URLs only."""
SOURCES = {
 "kwt_wx": {"url": "https://api.open-meteo.com/v1/forecast?latitude=29.36&longitude=47.94&hourly=temperature_2m,apparent_temperature,relative_humidity_2m,wind_speed_10m,wind_gusts_10m&past_days=1&forecast_days=1&timezone=UTC",
            "dataset": "Open-Meteo forecast API, Kuwait coast 29.36N 47.94E", "licence": "CC BY 4.0 (Open-Meteo)", "unit": "C, pct, km/h"},
 "kwt_aq": {"url": "https://air-quality-api.open-meteo.com/v1/air-quality?latitude=29.36&longitude=47.94&hourly=pm10,pm2_5&past_days=1&forecast_days=1&timezone=UTC",
            "dataset": "Open-Meteo air-quality API, Kuwait coast 29.36N 47.94E", "licence": "CC BY 4.0 (Open-Meteo)", "unit": "ug/m3"},
 "wb_infl": {"url": "https://api.worldbank.org/v2/country/BHR/indicator/FP.CPI.TOTL.ZG?format=json&per_page=5",
             "dataset": "World Bank indicator FP.CPI.TOTL.ZG, Bahrain inflation", "licence": "CC BY 4.0 (World Bank)", "unit": "pct annual"},
 "wb_gdp": {"url": "https://api.worldbank.org/v2/country/BHR/indicator/NY.GDP.MKTP.KD.ZG?format=json&per_page=5",
            "dataset": "World Bank indicator NY.GDP.MKTP.KD.ZG, Bahrain real GDP growth", "licence": "CC BY 4.0 (World Bank)", "unit": "pct annual"},
 "wb_lend": {"url": "https://api.worldbank.org/v2/country/BHR/indicator/FR.INR.LEND?format=json&per_page=5",
             "dataset": "World Bank indicator FR.INR.LEND, Bahrain lending rate", "licence": "CC BY 4.0 (World Bank)", "unit": "pct annual"},
 "mon_marine": {"url": "https://marine-api.open-meteo.com/v1/marine?latitude=43.74&longitude=7.43&hourly=wave_height,wave_period,wave_direction&past_days=1&forecast_days=2&timezone=UTC",
                "dataset": "Open-Meteo marine API, Monaco 43.74N 7.43E", "licence": "CC BY 4.0 (Open-Meteo)", "unit": "m, s, degree"},
 "mon_wx": {"url": "https://api.open-meteo.com/v1/forecast?latitude=43.74&longitude=7.43&hourly=wind_speed_10m,wind_gusts_10m,temperature_2m,precipitation&past_days=1&forecast_days=2&timezone=UTC",
            "dataset": "Open-Meteo forecast API, Monaco 43.74N 7.43E", "licence": "CC BY 4.0 (Open-Meteo)", "unit": "km/h, C, mm"},
 "fx": {"url": "https://api.frankfurter.dev/v1/latest?base=EUR&symbols=CHF",
        "dataset": "Frankfurter FX reference rates, EUR base", "licence": "Frankfurter open data (ECB reference)", "unit": "CHF per EUR"},
}
ROWS = {"kwt_wx": lambda d: len(d["hourly"]["time"]), "kwt_aq": lambda d: len(d["hourly"]["time"]),
        "wb_infl": lambda d: len(d[1]), "wb_gdp": lambda d: len(d[1]), "wb_lend": lambda d: len(d[1]),
        "mon_marine": lambda d: len(d["hourly"]["time"]), "mon_wx": lambda d: len(d["hourly"]["time"]),
        "fx": lambda d: len(d["rates"])}
