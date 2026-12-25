# Day 06 P1 - CHARTERJET

Simulated deployment for an archetype buyer. No client data, no live hosted link.

BLOCKED-TOOL: no hosting credential is available in this run, so the public repo link is the proof of work.

## Dataset
- Jonty/airline-route-data, file airline_routes.json, KWI entry. 98 destinations, 173 carrier entries. Derived from OpenFlights airport and route data (Open Database License 1.0). Fetched 2026-12-25 by fetch_data_d06.sh.

## 3-industry fusion
- Aerospace
- Oil
- Surveillance / Flight Tracking

Fusion logic: shared data. One Kuwait flight feed serves charter dispatch, fuel planning for the oil sector buyer and flight tracking for the surveillance desk. One route table, three desks, one crew rest rule.

## Frontier engineering angle
Duty minutes are flight minutes plus 45 minutes turnaround. A leg is flagged when duty exceeds 600 minutes or only one carrier serves the destination. The rule is readable out loud and needs no model.

## Thinking skills demonstrated
1. First Principles: a crew cannot rest in the air.
2. Computational: compute duty minutes for all 98 destinations.
3. Observation: 56 of 98 legs have a single carrier.
4. Constraint: standard library only, no model call.
5. Decision: ship a crew rest broker, not a full optimizer.
6. Economic: price per aircraft per month in KWD.
7. Risk: single-carrier legs are the disruption driver.
8. Systems: one route feed feeds three desks.
9. Abstraction: collapse flights to leg-level duty.
10. Trade-off: flag count versus false alarms.

## Live multi-agent ops evidence
Run: python3 d06_p1_charterjet.py. Combined log: agent_log_d06_p1.json. Per-agent logs under logs/d06_p1/ for all 7 agents. 7 turns, 7 handoffs, UTC timestamps, PASS status for each agent.

## Result
- Destinations from KWI: 98. Carrier entries: 173.
- Single-carrier legs: 56 (57.1 percent).
- Long-haul legs of 300 minutes or more: 33.
- Crew rest flags (duty over 600 minutes): 2.
- Longest flight: 800 minutes. Total network distance: 253,885 km.
- Decision: build a crew rest broker that flags long duties and single-carrier legs.

## Risk
- Single-carrier legs break when that carrier cancels. Mitigation: flag them for backup planning.
- Duty rule is a proxy, not a legal crew rest regulation. Mitigation: pilot under the operator's own duty rules.
- Route data is a snapshot. Mitigation: re-fetch weekly.

## ROI
- Pricing: KWD 2,200 audit plus KWD 180 per aircraft per month.
- Replay value on a 6-aircraft fleet: KWD 2,200 plus KWD 1,080, total KWD 3,280 at list price. This is a price model, not a client contract.

## Outreach message
Subject: a crew rest broker that flags the two legs that break a charter day

Hello, I built CHARTERJET on the KWI route feed. Of 98 destinations, 56 have a single carrier and 2 push crew duty past 600 minutes. The broker flags both. Code, fetch script and agent logs are in the public repo: https://github.com/ashwinsriramoju296/t9-argus-frontier . Pricing starts at KWD 2,200 audit plus KWD 180 per aircraft per month. This is a simulated deployment, not a client claim.