"""Shared checks for new ARGUS pieces. Stdlib only."""
import json
import os

INDUSTRIES = ['Oil', 'Shipping / Ports', 'Aircraft MRO', 'Aerospace', 'Telecommunication', 'Space / Mission Control', 'Yachts', 'Resorts', 'Hotels', 'Fashion', 'Retail', 'Medical AI', 'Energy Storage / Transmission', 'Travel / Tourism', 'Restaurants', 'Surveillance / Flight Tracking', 'UAV / Drone', 'Defence Electronics', 'Petrol', 'Offshore', 'Gas / LNG', 'Mining', 'Metals / Critical Minerals', 'Renewable Energy', 'Nuclear', 'Marine / Cruise', 'Yacht / Car-Yacht Dealing', 'Deep Sea', 'Hotel', 'Islands', 'Mansion', 'Race Tracks / F1', 'Production Houses', 'Textile', 'Civil Architecture / Engineering', 'Manufacturing', 'Automotive / EV', 'Aircraft Design / CAD', 'Aerodynamics / CFD', 'Aviation Communication', 'Air Traffic Management', 'UAV / Drone / Robotics', 'Cockpit Avionics', 'Earth Observation / GIS', 'Cosmic Radiation', 'Radar Systems', 'Satellite Communications', '5G / Open RAN', 'System on Chip (SoC)', 'Hardware / IoT / VLSI / Chip Design', 'Mobile / Edge AI', 'Spatial Digital Twins', 'Agentic AI / Multi-Agent', 'Observability / Security', 'Computer Vision', 'GenAI', 'ML Engineering', 'AI Safety', 'B2B Micro-SaaS', 'E-Commerce', 'Transmedia / EdTech', 'Growth / Revenue Analytics', 'Bioinformatics / Genomics', 'Bio Instrumentation', 'Water / Desalination', 'Hydrology']
SKILLS = ["First Principles", "Computational", "Observation", "Constraint",
          "Decision", "Economic", "Risk", "Systems", "Abstraction", "Trade-off"]
ROLES = ["Chief Agent", "Research Agent", "Frontier Engineer Agent", "CV/ML Agent",
         "Observation Agent", "Creative Agent", "GTM Agent"]


def slug(role):
    return role.lower().replace("/", "_").replace(" ", "_")


def check_logs(here, piece):
    combined_path = os.path.join(here, "agent_log_%s.json" % piece)
    assert os.path.isfile(combined_path), "missing combined log %s" % combined_path
    with open(combined_path, encoding="utf-8") as fh:
        data = json.load(fh)
    agents = data["agents"]
    assert len(agents) >= 5, "need at least 5 named agents"
    assert [a["agent"] for a in agents] == ROLES, "agent roles mismatch"
    assert data["turns"] == len(agents), "turn count mismatch"
    prev_ts = ""
    for i, a in enumerate(agents):
        assert a["status"] == "PASS", "agent failed: %s" % a["agent"]
        assert a["turn"] == i + 1, "turn order mismatch"
        assert a["timestamp"] and a["timestamp"] >= prev_ts, "timestamp not ordered"
        prev_ts = a["timestamp"]
        assert a["handoff_to"], "missing handoff_to"
        assert a["handoff_from"], "missing handoff_from"
        if i > 0:
            assert a["handoff_from"] == agents[i - 1]["agent"], "handoff chain broken"
        per = os.path.join(here, "logs", piece, slug(a["agent"]) + ".json")
        assert os.path.isfile(per), "missing per-agent log %s" % per
        with open(per, encoding="utf-8") as fh:
            pdata = json.load(fh)
        assert pdata["entries"], "empty per-agent log"
        assert pdata["entries"][0]["timestamp"] == a["timestamp"], "per-agent timestamp mismatch"
        assert pdata["entries"][0]["handoff_to"] == a["handoff_to"], "per-agent handoff mismatch"
    assert len(set(a["agent"] for a in agents)) == len(agents), "duplicate agent names"
    return data


def check_report(path, industries, currency, dataset, skill_count=7):
    with open(path, encoding="utf-8") as fh:
        text = fh.read()
    assert "\u2014" not in text, "em dash found in %s" % path
    assert text.count("BLOCKED-TOOL") == 1, "BLOCKED-TOOL must appear once in %s" % path
    for name in ["Result", "Risk", "ROI", "Outreach"]:
        assert name in text, "missing %s section" % name
    for ind in industries:
        assert ind in INDUSTRIES, "industry not on locked list: %s" % ind
        assert ind in text, "industry missing from report: %s" % ind
    assert text.count("Fusion logic") >= 1, "missing fusion logic"
    found = [s for s in SKILLS if s in text]
    assert len(found) >= skill_count, "need %d thinking skills, found %s" % (skill_count, found)
    assert currency in text, "currency missing: %s" % currency
    assert dataset in text, "dataset citation missing: %s" % dataset
    return text


def check_no_em_dash(paths):
    for p in paths:
        with open(p, "rb") as fh:
            raw = fh.read().decode("utf-8", errors="ignore")
        assert "\u2014" not in raw, "em dash found in %s" % p
