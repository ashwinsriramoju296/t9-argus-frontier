# Day 04 P3 - LINKCHURN

Simulated deployment for an archetype buyer. No client data, no live hosted link.

BLOCKED-TOOL: no hosting credential is available in this run, so the public repo link is the proof of work.

## Dataset
- IBM Telco Customer Churn, `Telco-Customer-Churn.csv`. 7,043 customers, 1,869 churned. Source: https://raw.githubusercontent.com/IBM/telco-customer-churn-on-icp4d/master/data/Telco-Customer-Churn.csv . Fetched 2026-12-24 by `fetch_data_d04.sh`.

## 3-industry fusion
- Telecommunication
- UAV / Drone
- Surveillance / Flight Tracking

Fusion logic: shared revenue. A connectivity operations head sells consumer plans and drone link plans from one retention desk. One contract and tenure card protects both account types. One subscriber base, one offer queue, two link products.

## Frontier engineering angle
PII-free card builder. The customer ID is dropped before scoring. The rule uses contract, tenure and monthly charge only, so the card can travel to a partner desk without customer identity.

## Thinking skills demonstrated
1. First Principles: a churn card needs a trigger, a reason and an offer, not a black box score.
2. Computational: count churn and rule flags on 7,043 customers.
3. Observation: check recall and missed churners before calling it a forecast.
4. Constraint: no PII, no model service, standard library only.
5. Decision: ship a retention offer queue, reject cancellation forecasting.
6. Economic: price audit plus per-subscriber monthly fee in BHD.
7. Risk: missed churners are high, so pair the card with a human offer.

## Live multi-agent ops evidence
Run: `python3 d04_p3_linkchurn.py`. Combined log: `agent_log_d04_p3.json`. Per-agent logs under `logs/` for all 7 agents. The combined log has 7 turns, 7 handoffs, UTC timestamps and PASS status for each agent.

## Result
- Customers 7,043. Churned 1,869, churn rate 26.54 percent.
- Contract churn: month-to-month 42.7 percent, one year 11.3 percent, two year 2.8 percent.
- Rule: month-to-month and tenure 12 months or less and monthly charge 70 or more.
- Flagged 860. Precision 69.2 percent. Recall 31.8 percent. Accuracy 78.1 percent.
- Decision: send the 860 customers to a human retention queue with a one-year plan and a drone link review. Do not use the rule as a cancellation forecast.

## Risk
- Recall is low, so 68.2 percent of churners stay unflagged. Mitigation: combine with inbound cancel reasons.
- Offer cost can exceed saved revenue. Mitigation: cap the offer and measure save rate per cohort.
- Consumer data is sensitive. Mitigation: drop customer ID and keep only the three rule fields.

## ROI
- Pricing: BHD 1,600 audit plus BHD 0.35 per subscriber per month.
- Month one list value on 7,043 dataset subscribers: BHD 1,600 plus BHD 2,465.05, total BHD 4,065.05. This is a price model, not a client contract.
- Buyer test: one retained cohort against the offer cost and monthly fee before scale.

## Outreach message
Subject: a PII-free retention card for consumer and drone link accounts

Hello, I built LINKCHURN on the IBM Telco Customer Churn dataset. On 7,043 customers the churn rate was 26.54 percent, and month-to-month contracts churned at 42.7 percent. A simple contract and tenure rule flagged 860 customers at 69.2 percent precision and 31.8 percent recall, so it is an offer queue, not a forecast. Code, fetch script and agent logs are in the public repo: https://github.com/ashwinsriramoju296/t9-argus-frontier . Pricing starts at BHD 1,600 audit plus BHD 0.35 per subscriber per month. This is a simulated deployment, not a client claim.
