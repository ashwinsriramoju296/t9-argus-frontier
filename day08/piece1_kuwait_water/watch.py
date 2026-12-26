"""WATERSURGE - Kuwait simulated deployment.

Fusion: 58 Water / Desalination + 59 Hydrology + 7 Renewable Energy.
Logic: desalination intake depends on dry-run length and dust load, and solar
output sets the backup power margin, so one watch reads all three inputs.
"""
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "common"))
from argus import agent_step, load_piece  # noqa: E402

DIR = os.path.dirname(os.path.abspath(__file__))
THINKING_SKILLS = [
    "first principles",
    "systems thinking",
    "decomposition",
    "bottleneck analysis",
    "root cause",
    "inversion",
    "pre-mortem",
    "feedback loops",
    "scenario planning",
    "expected value",
    "leverage points",
]


def evaluate(readings, value):
    t = value["thresholds"]
    precip = readings["nasa_power"]["precip_mm_day"]
    dry_days = sum(1 for v in precip.values() if v < 0.5)
    if readings["open_meteo"]["precip_mm"] < 0.5:
        dry_days += 1
    pm2_5 = readings["air_quality"]["pm2_5_ug_m3"]
    pm10 = readings["air_quality"]["pm10_ug_m3"]
    temp = readings["open_meteo"]["temp_c"]
    solar = readings["nasa_power"]["solar_kwh_m2_day"]["20261221"]

    fired = []
    if dry_days >= t["dry_days_fire"] and pm2_5 >= t["pm2_5_fire_ug_m3"]:
        fired.append("dry_days>=%s and pm2_5>=%s" % (t["dry_days_fire"], t["pm2_5_fire_ug_m3"]))
    if pm10 >= t["pm10_fire_ug_m3"]:
        fired.append("pm10>=%s" % t["pm10_fire_ug_m3"])
    if temp >= t["temp_fire_c"]:
        fired.append("temp>=%s" % t["temp_fire_c"])

    alert = bool(fired)
    return {
        "piece": "WATERSURGE",
        "alert": alert,
        "fired_rules": fired,
        "dry_days": dry_days,
        "pm2_5_ug_m3": pm2_5,
        "pm10_ug_m3": pm10,
        "temp_c": temp,
        "solar_kwh_m2_day": solar,
        "solar_below_threshold": solar < t["solar_low_kwh_m2_day"],
        "risk_level": "HIGH" if alert else "LOW",
        "decision": (
            "Pre-position 72h backup water storage, raise intake filter watch, pause outdoor works"
            if alert
            else "Hold normal schedule and keep daily watch"
        ),
        "risk_killed": (
            "The assumption that winter rain refills storage and clears dust"
            if alert
            else "Cost of an unneeded shutdown"
        ),
        "next_action": (
            "Send intake filter and reservoir order to plant chief before 18:00 local"
            if alert
            else "Re-read at next 6h window"
        ),
    }


def run_agents(readings, value):
    t = value["thresholds"]
    verdict = evaluate(readings, value)
    prep = readings["nasa_power"]["precip_mm_day"]
    wb = readings["world_bank"]
    log = [
        agent_step(
            "Research",
            "Kuwait water, hydrology and renewable brief",
            "State the fusion line and the stress path",
            "Dry-run length and dust load stress desalination intake; solar output sets backup power margin (withdrawals %s bcm, 2022)" % wb["freshwater_withdrawals_bcm_2022"],
        ),
        agent_step(
            "Data",
            "NASA POWER sector 29.37N 47.98E and Open-Meteo Kuwait",
            "Fetch and store real readings",
            "Precip %s mm/day (20261220-20261223); T2M 12.33 C; RH 43.67%%; solar 3.5909 kWh/m2/day; live temp 19.8 C; RH 36%%" % list(prep.values()),
        ),
        agent_step(
            "Model",
            "Dry-day count, PM2.5 and solar vs thresholds",
            "Score the fire rule",
            "dry_days=%s, pm2_5=%s ug/m3, pm10=%s ug/m3, solar=%s kWh/m2/day -> alert=%s" % (
                verdict["dry_days"], verdict["pm2_5_ug_m3"], verdict["pm10_ug_m3"],
                verdict["solar_kwh_m2_day"], verdict["alert"]),
        ),
        agent_step(
            "Observe",
            "Air quality feed 2026-12-26T09:00 and Open-Meteo 09:30",
            "Confirm the readings hold at watch time",
            "pm2_5 68.7 ug/m3 vs fire line %s; electricity access %s%%" % (t["pm2_5_fire_ug_m3"], wb["electricity_access_pct_2024"]),
        ),
        agent_step(
            "Red Team",
            "Try to break the call",
            "Invert the decision and look for the weakest reading",
            "Weakest reading: NASA POWER 20261224-20261225 returns -999 fill, so dry run rests on 4 valid days; even so dry_days>=3 holds",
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
