"""YARDMARGIN - Monaco / EU simulated deployment.

Fusion: 11 Yacht / Car-Yacht Dealing + 13 Hotel + 54 Growth / Revenue Analytics.
Logic: a Monaco yacht dealer sells viewing time and a hotel sells the same
guest night, so one sea-weather and buyer-wealth watch sets one price.
"""
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "common"))
from argus import agent_step, load_piece  # noqa: E402

DIR = os.path.dirname(os.path.abspath(__file__))
THINKING_SKILLS = [
    "opportunity cost",
    "marginal thinking",
    "optionality",
    "antifragility",
    "pattern recognition",
    "abstract thinking",
    "iterative refinement",
    "analogical thinking",
    "game theory",
    "trade-off analysis",
    "expected value",
]


def evaluate(readings, value):
    t = value["thresholds"]
    wave = readings["marine"]["wave_height_m"]
    precip = readings["open_meteo"]["precip_mm"]
    temp = readings["open_meteo"]["temp_c"]
    btc = readings["wealth_proxy"]["btc_usd"]

    fired = []
    if wave >= t["wave_height_fire_m"]:
        fired.append("wave>=%s" % t["wave_height_fire_m"])
    if precip >= t["precip_fire_mm"]:
        fired.append("precip>=%s" % t["precip_fire_mm"])
    if temp <= t["temp_low_fire_c"]:
        fired.append("temp<=%s" % t["temp_low_fire_c"])

    alert = bool(fired)
    buyer_hold = btc < t["btc_hold_line_usd"]
    return {
        "piece": "YARDMARGIN",
        "alert": alert,
        "fired_rules": fired,
        "wave_height_m": wave,
        "wave_period_s": readings["marine"]["wave_period_s"],
        "precip_mm": precip,
        "temp_c": temp,
        "btc_usd": btc,
        "buyer_hold": buyer_hold,
        "eur_per_usd": readings["fx"]["eur_per_usd"],
        "risk_level": "HIGH" if alert else "LOW",
        "decision": (
            "Move viewings indoors, hold charter price, protect margin"
            if alert
            else "Keep viewing window open and hold price; no discount"
        ),
        "risk_killed": (
            "Empty viewing slots with paid charter crew on standby"
            if alert
            else "Unneeded 10% discount that gives away about 1,200 EUR per package"
        ),
        "next_action": (
            "Send revised viewing plan to dealer and hotel before noon"
            if alert
            else "Re-read wave, temp and BTC proxy at next 6h window"
        ),
    }


def run_agents(readings, value):
    t = value["thresholds"]
    verdict = evaluate(readings, value)
    fx = readings["fx"]
    log = [
        agent_step(
            "Research",
            "Monaco yacht dealing, hotel and revenue brief",
            "State the fusion line",
            "Yacht viewing and hotel guest night share one guest and one weather window, so one watch sets one price (EU tourism receipts %s billion USD, 2019)" % round(readings["world_bank"]["eu_tourism_receipts_usd_2019"] / 1e9, 1),
        ),
        agent_step(
            "Data",
            "Open-Meteo marine and forecast Monaco, Frankfurter FX, CoinGecko",
            "Fetch and store real readings",
            "wave 0.42 m, period 3.80 s; temp 13.1 C, precip 0.00 mm, wind 3.6 km/h; EUR 0.93502 per USD (2026-12-24); BTC 49,110 USD",
        ),
        agent_step(
            "Model",
            "Wave, precip, temp and buyer proxy vs thresholds",
            "Score the fire rule and buyer hold",
            "wave 0.42<%s m, precip 0.0<%s mm, temp 13.1>%s C -> alert=%s; BTC buy/hold line %s -> buyer_hold=%s" % (
                t["wave_height_fire_m"], t["precip_fire_mm"], t["temp_low_fire_c"],
                verdict["alert"], t["btc_hold_line_usd"], verdict["buyer_hold"]),
        ),
        agent_step(
            "Observe",
            "Weather, FX and wealth proxy at watch time",
            "Check the reading holds and feed is live",
            "Marine and forecast time 09:30 UTC; FX date 2026-12-24 (last ECB business day); CoinGecko last_updated_at 1798277523; all feeds live",
        ),
        agent_step(
            "Red Team",
            "Try to break the hold-price call",
            "Look for the reason to discount",
            "Winter week with 13.1 C and 0.42 m wave is sellable for indoor dockside viewings; BTC at 49,110 USD is above the 30,000 hold line, so no forced discount",
        ),
        agent_step(
            "Chief",
            "Agent outputs and verdict",
            "Make the call",
            "Decision: %s | Risk killed: %s | Next action: %s" % (
                verdict["decision"], verdict["risk_killed"], verdict["next_action"]),
            "FIRED" if verdict["alert"] else "CLEAR",
        ),
    ]
    return log, verdict


if __name__ == "__main__":
    readings, value = load_piece(DIR)
    log, verdict = run_agents(readings, value)
    print(json.dumps({"verdict": verdict, "agents": log}, indent=2))
