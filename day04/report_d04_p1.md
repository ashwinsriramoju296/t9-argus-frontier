# Day 04 P1 - TURBOTRIAGE

Simulated deployment for an archetype buyer. No client data, no live hosted link.

BLOCKED-TOOL: no hosting credential is available in this run, so the public repo link is the proof of work.

## Dataset
- NASA C-MAPSS FD001 turbofan run-to-failure simulation, `train_FD001.txt`. 100 engines, 20,631 rows, 21 sensors. Source: https://data.nasa.gov/dataset/cmapss-jet-engine-simulated-data . Fetched 2026-12-24 by `fetch_data_d04.sh`.

## 3-industry fusion
- Aircraft MRO
- Aerospace
- Defence Electronics

Fusion logic: shared buyer. A fleet maintenance command owns engines, airframes and defence electronics line items. One late-life alarm feeds the MRO work card and the electronics bench schedule. One buyer, one availability plan.

## Frontier engineering angle
Per-engine trajectory store with no shuffle across engines. A bounded 25-cycle local fit keeps memory small. The proof shows that a simple fleet prior beats a naive midlife trend, so the product alarms only near end of life.

## Thinking skills demonstrated
1. First Principles: treat each engine as an independent run-to-failure unit, never mix rows across engines.
2. Computational: compute fleet median life, prior error and trend error on 20,631 rows.
3. Observation: compare false alarms and missed late-life cases at the 80 percent life cut.
4. Constraint: no deep model, standard library only, one sensor trend.
5. Decision: ship late-life alarm and fleet prior, reject cycle-level RUL.
6. Economic: price audit plus per-engine annual fee in KWD.
7. Risk: a false alarm costs a slot; keep the alarm narrow.

## Live multi-agent ops evidence
Run: `python3 d04_p1_turbotriage.py`. Combined log: `agent_log_d04_p1.json`. Per-agent logs under `logs/` for all 7 agents. The combined log has 7 turns, 7 handoffs, UTC timestamps and PASS status for each agent.

## Result
- Engines 100, rows 20,631. Mean life 206.3 cycles. Median life 199 cycles. Min 128, max 362.
- Fleet median prior error at midlife: MAE 33.7 cycles.
- Sensor s9 linear trend at midlife: MAE 114.3 cycles, worse than the prior.
- Late alarm at 80 percent life cut, sensor s11 at 47.9 or above and rising: 7 flags, 6 true, 1 false, precision 85.7 percent.
- Decision: ship the late-life alarm and the fleet prior. Do not sell a cycle-level remaining life number.

## Risk
- Midlife trend extrapolation is unreliable. Mitigation: block cycle-level RUL claims in product copy.
- One false alarm in seven flags. Mitigation: alarm goes to a human planner, not to an automatic parts order.
- FD001 is a simulation. Mitigation: run a pilot against real MRO records before scale.

## ROI
- Pricing: KWD 2,800 audit plus KWD 450 per engine per year.
- Coverage list value on 100 dataset engines: KWD 2,800 plus KWD 45,000, total KWD 47,800 year one. This is a price model, not a client contract.
- Buyer test: compare one avoided late-life disruption against the annual per-engine fee. Record the buyer baseline first.

## Outreach message
Subject: a late-life engine alarm that beats a midlife trend

Hello, I built TURBOTRIAGE on the NASA C-MAPSS FD001 dataset. On 100 engines the fleet median prior had 33.7 cycles MAE at midlife, while a sensor trend had 114.3 cycles MAE, so the proof rejects cycle-level RUL. A narrow late-life alarm flagged 7 engines with 6 true and 1 false. Code, fetch script and agent logs are in the public repo: https://github.com/ashwinsriramoju296/t9-argus-frontier . Pricing starts at KWD 2,800 audit plus KWD 450 per engine per year. This is a simulated deployment, not a client claim.
