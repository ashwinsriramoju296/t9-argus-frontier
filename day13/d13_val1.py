"""Piece 1 config: Kuwait satellite dust fade-margin gate."""
P1 = {
 "piece": "KWT-SATCOM-DUST-MARGIN", "label": "simulated deployment",
 "country": "Kuwait", "industry": "SatCom",
 "fusion": "SatCom + Oil + Telecom", "currency": "KWD", "price": 4600,
 "fusion_why": "The field telecom operator keeps oil-field SCADA on satellite, the oil control room on the same link and the telecom SLA on the same dashboard.",
 "buyer": "VSAT network operations lead at a Kuwait oil-field communications operator (archetype)",
 "channel": "Kuwait energy telecom forum briefing, then a direct note to the operator NOC desk",
 "roi": "Payback if one avoided VSAT outage and one avoided SLA credit during a dust event save more than 4600 KWD/year (stated assumption).",
 "outreach": "Lead with today's dust: 13 hours cross the fade line and dust peaks at 478 ug/m3 at 22:00 UTC. Offer a two-week pilot on the operator's VSAT telemetry log.",
 "sub_service_id": "ARGUS-SS-P40", "next_deployment": "P41 Bahrain SoC thermal yield gate next",
}
