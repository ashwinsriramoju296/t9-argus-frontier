# Day 05 P2 - BOOKGUARD

Simulated deployment for an archetype buyer. No client data, no live hosted link.

BLOCKED-TOOL: no hosting credential is available in this run, so the public repo link is the proof of work.

## Dataset
- Kaggle Hotel Booking Demand, 119,390 bookings. Source: https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand . Public copy used for fetch: https://raw.githubusercontent.com/rfordatascience/tidytuesday/master/data/2020/2020-02-11/hotels.csv . Fetched 2026-12-24 by `fetch_data_d05.sh`.

## 3-industry fusion
- Hotels
- Resorts
- Travel / Tourism

Fusion logic: shared revenue. One cancellation review queue protects occupancy for city hotels, resorts and travel partners who hold room blocks. One deposit and lead-time rule serves all three room channels. One revenue desk, one queue.

## Frontier engineering angle
Occupancy-safe review queue. Guest identity is masked before scoring. The card tells the desk to confirm arrival and never to resell a room, which limits the harm of a false positive.

## Thinking skills demonstrated
1. First Principles: a cancellation flag is a review trigger, not a room inventory release.
2. Computational: compute cancellation rate and rule precision on 119,390 bookings.
3. Observation: compare city hotel and resort cancellation rates before a single rule.
4. Constraint: no personal guest data, no overbooking action, standard library only.
5. Decision: ship a non-refund long-lead review queue and reject automatic room resale.
6. Economic: price audit plus per-booking fee in EUR.
7. Risk: a false positive can lose a guest, so the action is a call, not a cancel.

## Live multi-agent ops evidence
Run: `python3 d05_p2_bookguard.py`. Combined log: `agent_log_d05_p2.json`. Per-agent logs under `logs/` for all 7 agents. The combined log has 7 turns, 7 handoffs, UTC timestamps and PASS status for each agent.

## Result
- Bookings 119,390. Canceled 44,224, rate 37.04 percent.
- Rule: Non Refund deposit and lead time above 90 days.
- Flagged 11,566. Precision 99.5 percent. Recall 26.0 percent. Accuracy 72.6 percent.
- Decision: send the 11,566 flagged bookings to a confirmation call queue. The high precision fits a small desk. Do not auto-cancel or resell rooms because recall is only 26.0 percent.

## Risk
- Low recall misses most cancellations. Mitigation: keep the rule as a narrow review queue and add more signals later.
- A confirmation call can annoy a good guest. Mitigation: offer arrival support, not an accusation.
- Room resale on a false positive is costly. Mitigation: hard block any resale action from the card.

## ROI
- Pricing: EUR 3,500 audit plus EUR 0.02 per booking scored.
- Replay value on 119,390 bookings: EUR 3,500 plus EUR 2,387.80, total EUR 5,887.80 at list price. This is a price model, not a client contract.
- Buyer test: one month of confirmation calls against the fee and saved room revenue.

## Outreach message
Subject: a high-precision cancellation review queue for city hotels and resorts

Hello, I built BOOKGUARD on the Kaggle Hotel Booking Demand dataset. On 119,390 bookings the cancel rate was 37.04 percent. A Non Refund and long lead-time rule flagged 11,566 bookings at 99.5 percent precision and 26.0 percent recall, so it is a confirmation call queue, not an overbooking tool. Code, fetch script and agent logs are in the public repo: https://github.com/ashwinsriramoju296/t9-argus-frontier . Pricing starts at EUR 3,500 audit plus EUR 0.02 per booking scored. This is a simulated deployment, not a client claim.
