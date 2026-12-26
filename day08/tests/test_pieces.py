import json
import os

import pytest

from conftest import P1, P2, P3, ROOT

from common.argus import check_agent_log, load_json, load_piece

PIECES = [
    (P1, "piece1_kuwait_water", "WATERSURGE", True, "HIGH", "KWD"),
    (P2, "piece2_bahrain_offshore", "SEAWATCH", False, "LOW", "BHD"),
    (P3, "piece3_monaco_yacht", "YARDMARGIN", False, "LOW", "EUR"),
]


@pytest.mark.parametrize("mod,folder,piece,alert,risk,currency", PIECES)
def test_alert_matches_live_readings(mod, folder, piece, alert, risk, currency):
    readings, value = load_piece(os.path.join(ROOT, folder))
    log, verdict = mod.run_agents(readings, value)
    assert verdict["piece"] == piece
    assert verdict["alert"] is alert
    assert verdict["risk_level"] == risk
    assert value["currency"] == currency
    if alert:
        assert verdict["fired_rules"]
    else:
        assert verdict["fired_rules"] == []


@pytest.mark.parametrize("mod,folder,piece,alert,risk,currency", PIECES)
def test_agent_log_has_minimum_roles(mod, folder, piece, alert, risk, currency):
    readings, value = load_piece(os.path.join(ROOT, folder))
    log, verdict = mod.run_agents(readings, value)
    check = check_agent_log(log)
    assert check["ok"] is True
    assert check["count"] == 6
    for entry in log:
        assert set(entry) == {"role", "input", "action", "output", "status"}
        assert all(str(v).strip() for v in entry.values())
    assert "Risk killed:" in log[-1]["output"]
    assert "Next action:" in log[-1]["output"]


@pytest.mark.parametrize("mod,folder,piece,alert,risk,currency", PIECES)
def test_at_least_ten_thinking_skills(mod, folder, piece, alert, risk, currency):
    skills = mod.THINKING_SKILLS
    assert len(skills) >= 10
    assert len(set(skills)) == len(skills)


@pytest.mark.parametrize("mod,folder,piece,alert,risk,currency", PIECES)
def test_deploy_shape_files(mod, folder, piece, alert, risk, currency):
    base = os.path.join(ROOT, folder)
    for name in ("Dockerfile", "grafana.json", "schema.json", "value.json", "readings.json"):
        assert os.path.isfile(os.path.join(base, name)), name
    with open(os.path.join(base, "Dockerfile"), encoding="utf-8") as f:
        docker = f.read()
    assert "FROM python" in docker
    assert "simulated deployment" in docker
    grafana = load_json(os.path.join(base, "grafana.json"))
    assert grafana["uid"].startswith("argus-d08-")
    assert len(grafana["panels"]) >= 4
    schema = load_json(os.path.join(base, "schema.json"))
    assert schema["properties"]["label"]["const"] == "simulated deployment"
    assert schema["properties"]["piece"]["const"] == piece


@pytest.mark.parametrize("mod,folder,piece,alert,risk,currency", PIECES)
def test_value_json_has_money_in_local_currency(mod, folder, piece, alert, risk, currency):
    value = load_json(os.path.join(ROOT, folder, "value.json"))
    money = value["money"]
    assert money["buyer_archetype"]
    assert ("price_%s_per_year" % currency.lower()) in money
    assert money["price_usd_per_year"] > 0
    assert value["thresholds"]


def test_agents_log_files_match_code():
    for mod, folder, *_ in PIECES:
        readings, value = load_piece(os.path.join(ROOT, folder))
        log, verdict = mod.run_agents(readings, value)
        saved = load_json(os.path.join(ROOT, folder, "agents_log.json"))
        assert saved == log
        saved_verdict = load_json(os.path.join(ROOT, folder, "verdict.json"))
        assert saved_verdict == verdict


def test_run_logs_exist_and_name_live_sources():
    for _, folder, piece, *_ in PIECES:
        with open(os.path.join(ROOT, folder, "run_log.md"), encoding="utf-8") as f:
            text = f.read()
        assert "simulated deployment" in text
        assert "2026-12-26" in text
        assert "NASA POWER" in text or "Open-Meteo" in text or "Frankfurter" in text
