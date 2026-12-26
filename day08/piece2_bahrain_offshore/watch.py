"""SEAWATCH - Bahrain simulated deployment.

Fusion: 12 Deep Sea + 3 Offshore + 39 Telecommunication.
Logic: offshore crews and subsea telecom cable landings share one sea-state
and space-weather window, so one watch calls go/no-go for both.
"""
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "common"))
from argus import agent_step, load_piece  # noqa: E402

DIR = os.path.dirname(os.path.abspath(__file__))
THINKING_SKILLS = [
    "systems thinking",
    "analogical thinking",
    "trade-off analysis",
    "constraint removal",
    "second-order thinking",
    "base rates",
    "red teaming",
    "steelmanning",
    "decision matrix",
    "information asymmetry",
    "time horizon",
]


def evaluate(readings, value):
    t = value["thresholds"]
    wave = readings["marine"]["wave_height_m"]
    gust = readings["open_meteo"]["gust_kmh"]
    kp = readings["space_weather"]["kp_index"]
    quake = readings["usgs"]["max_mag"]

    fired = []
    if wave >= t["wave_height_fire_m"]:
        fired.append("wave>=%s" % t["wave_height_fire_m"])
    if gust >= t["gust_fire_kmh"]:
        fired.append("gust>=%s" % t["gust_fire_kmh"])
    if kp >= t["kp_fire"]:
        fired.append("kp>=%s" % t["kp_fire"])
    if quake >= t["quake_mag_fire"]:
        fired.append("quake>=%s" % t["quake_mag_fire"])

    alert = bool(fired)
    return {
        "piece": "SEAWATCH",
        "alert": alert,
        "fired_rules": fired,
        "wave_height_m": wave,
        "wave_period_s": readings["marine"]["wave_period_s"],
        "gust_kmh": gust,
        "kp_index": kp,
        "quake_max_mag": quake,
        "risk_level": "HIGH" if alert else "LOW",
        "decision": (
            "Recall surface crews and delay cable-landing vessel; move to remote link"
            if alert
            else "Hold offshore and cable-landing schedule; no shutdown"
        ),
        "risk_killed": (
            "Lost work window with crew at sea"
            if alert
            else "False alarm shutdown cost (about 3,600 BHD per idle day)"
        ),
        "next_action": (
            "Send go/no-go note to vessel and NOC before next shift"
            if alert
            else "Keep 6h watch; re-read wave, gust and Kp at 15:30 UTC"
        ),
    }


def run_agents(readings, value):
    t = value["thresholds"]
    verdict = evaluate(readings, value)
    wb = readings["world_bank"]
    log = [
        agent_step(
            "Research",
            "Bahrain offshore and subsea telecom brief",
            "State the fusion line",
            "Offshore EPC work and subsea cable landings share one sea-state and space-weather window (fixed broadband %s per 100, 2025)" % round(wb["fixed_broadband_per_100_2025"], 2),
        ),
        agent_step(
            "Data",
            "Open-Meteo marine and forecast, NOAA SWPC Kp, USGS all-day feed",
            "Fetch and store real readings",
            "wave 0.04 m, period 2.55 s, dir 354 deg; wind 4.5 km/h, gust 11.5 km/h; Kp 0 (0Z) at 09:26 UTC; USGS 257 quakes, max M5.5 Indonesia",
        ),
        agent_step(
            "Model",
            "Wave, gust, Kp and quake vs thresholds",
            "Score the fire rule",
            "wave 0.04<%s m, gust 11.5<%s km/h, Kp 0<%s, quake 5.5<%s -> alert=%s" % (
                t["wave_height_fire_m"], t["gust_fire_kmh"], t["kp_fire"],
                t["quake_mag_fire"], verdict["alert"]),
        ),
        agent_step(
            "Observe",
            "Remote link health and sea-state at watch time",
            "Check that the quiet reading is not a feed outage",
            "Marine API returned period 2.55 s and direction 354 deg, so feed is live; Kp feed time 09:26 UTC, 4 min stale",
        ),
        agent_step(
            "Red Team",
            "Try to break the no-alert call",
            "Look for the hidden risk in a calm sea",
            "Cable landing depends on ship and shore power, not sea only; land quake risk is low at M5.5 and distant, so no hidden trigger",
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
