# Day 02 P4 - HEARTDESK

Simulated deployment for an archetype buyer. No client data, no live hosted link.

BLOCKED-TOOL: no hosting credential is available in this run, so the public repo link is the proof of work.

## Dataset
- UCI Cleveland Heart Disease, `processed.cleveland.data`. 303 records, 139 positive and 164 negative. Source: https://archive.ics.uci.edu/ml/machine-learning-databases/heart-disease/processed.cleveland.data . Fetched 2026-12-24 by `fetch_data_d02_extra.sh`.

## 3-industry fusion
- Medical AI
- Hotels
- Travel / Tourism

Fusion logic: shared buyer. A hotel group guest health desk buys one triage card that serves hotel guests and travel partners on the same review queue. One buyer, one rule, two guest channels.

## Frontier engineering angle
Offline deterministic rule compiled into a one-page decision card. No model call at decision time. Missing fields stay visible. Human escalation stays mandatory.

## Thinking skills demonstrated
1. First Principles: strip guest triage to two measurable fields, age and peak heart rate or exercise chest pain.
2. Computational: count true and false flags directly on 303 records.
3. Observation: watch the missed positive cases, not only accuracy.
4. Constraint: offline rule, no diagnosis language, no guest identity needed.
5. Decision: recommend pilot as a triage card, reject use as a diagnosis tool.
6. Economic: price the audit and per-screen fee in BHD and show replay coverage.
7. Risk: report false negatives and keep clinician escalation.

## Live multi-agent ops evidence
Run: `python3 d02_p4_heartdesk.py`. Combined log: `agent_log_d02_p4.json`. Per-agent logs: `logs/d02_p4/chief_agent.json`, `logs/d02_p4/research_agent.json`, `logs/d02_p4/frontier_engineer_agent.json`, `logs/d02_p4/cv_ml_agent.json`, `logs/d02_p4/observation_agent.json`, `logs/d02_p4/creative_agent.json`, `logs/d02_p4/gtm_agent.json`. The combined log holds 7 turns, 7 handoffs with handoff_from and handoff_to, UTC timestamps, and PASS status for each agent.

## Result
- Records: 303. Positive cases: 139.
- Rule: age 55 or older and (peak heart rate 140 or lower or exercise chest pain).
- TP 65, FP 24, FN 74, TN 140. Precision 73.0 percent. Recall 46.8 percent. Accuracy 67.7 percent.
- Decision: ship a guest triage card that escalates to a clinician. Do not claim diagnosis. The 74 missed positives show the desk must keep a human review path.

## Risk
- False negatives are high for a health card. Mitigation: card text says escalate when in doubt and never clears a guest.
- Missing tokens exist in the source file. Mitigation: show blank fields, do not fill them with defaults.
- Travel health rules differ by country. Mitigation: pilot only under a local clinician review.

## ROI
- Pricing: BHD 2,200 audit plus BHD 0.35 per guest-night screen.
- Replay covers 303 Cleveland records at list price in BHD.
- Unit list value at 1,000 screens: BHD 2,550. This is a price model, not a client contract.
- Break-even test for the buyer: one avoided manual review shift per month should cover the audit fee. Measure that time study before scale.

## Outreach message
Subject: one guest triage card for your hotel and travel desk

Hello, I built HEARTDESK as a small proof on the public UCI Cleveland heart disease dataset. The card flags high-risk guests with two fields and keeps clinician escalation in view. It reached 73.0 percent precision and 46.8 percent recall on 303 records, so it is a triage aid, not a diagnosis. The proof and logs are in the public repo: https://github.com/ashwinsriramoju296/t9-argus-frontier . If useful, I can run a one-week offline replay on your desk workflow. Pricing starts at BHD 2,200 audit plus BHD 0.35 per guest-night screen. This is a simulated deployment, not a client claim.
