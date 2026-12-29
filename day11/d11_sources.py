"""Real public sources for day11, pulled 2026-12-29 UTC. No invented URL."""
NASA_URL = ("https://power.larc.nasa.gov/api/temporal/hourly/point?parameters=T2M,RH2M,WS2M,PS"
            "&community=RE&longitude=47.9&latitude=29.0&start=20261222&end=20261228"
            "&format=JSON&time-standard=UTC")
OM_URL = ("https://archive-api.open-meteo.com/v1/archive?latitude=26.23&longitude=50.59"
          "&start_date=2026-11-29&end_date=2026-12-28"
          "&daily=temperature_2m_max,temperature_2m_min,temperature_2m_mean&timezone=Asia%2FBahrain")
UCI_URL = ("https://archive.ics.uci.edu/static/public/601/"
           "ai4i+2020+predictive+maintenance+dataset.zip")
EMBER_BAD = "https://files.ember-energy.org/tools/ember-electricity-data.csv"
EMBER_URL = ("https://files.ember-energy.org/public-downloads/generation/outputs/"
             "release_generation_monthly_lower.csv")
EUROSTAT_URL = ("https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/"
                "nrg_cb_pem?format=JSON&lang=EN&geo=FR")
SOURCES = {
    "nasa_kwt": {"dataset": "NASA POWER hourly point API, Kuwait coast 29.0N 47.9E",
                 "licence": "NASA POWER data, public open access",
                 "url": NASA_URL},
    "bhr_manama": {"dataset": "Open-Meteo archive API, Manama Bahrain 26.23N 50.59E",
                   "licence": "CC BY 4.0 (Open-Meteo)", "url": OM_URL},
    "uci_ai4i": {"dataset": "UCI AI4I 2020 Predictive Maintenance dataset, id 601",
                 "licence": "CC BY 4.0 (UCI Machine Learning Repository)",
                 "url": UCI_URL},
    "eu_nuclear": {"dataset": "Ember monthly electricity data, Europe monthly CSV, France",
                   "licence": "CC BY 4.0 (Ember)", "url": EMBER_URL},
}
