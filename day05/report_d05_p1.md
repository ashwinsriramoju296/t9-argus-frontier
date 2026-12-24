# Day 05 P1 - EVIDENCEGATE

Simulated deployment for an archetype buyer. No client data, no live hosted link.

BLOCKED-TOOL: no hosting credential is available in this run, so the public repo link is the proof of work.

## Dataset
- PubMedQA expert-labeled PQA-L test split, `ori_pqal.json` and `test_ground_truth.json`. 1,000 labeled records in the source, 500 official test IDs. Source: https://github.com/pubmedqa/pubmedqa . Fetched 2026-12-24 by `fetch_data_d05.sh`.

## 3-industry fusion
- Medical AI
- Hotels
- Travel / Tourism

Fusion logic: shared buyer. A hotel group and travel health desk buys one evidence gate for guest questions and travel partner questions. One cited abstract library serves both channels. One buyer, one abstain rule, two guest touch points.

## Frontier engineering angle
ID-locked evaluation. The pipeline joins only the 500 official test IDs from the ground truth file, so no training rows leak into the score. The gate returns an evidence card or an abstain, never an uncited answer.

## Thinking skills demonstrated
1. First Principles: an answer without a cited context is not evidence.
2. Computational: score majority baseline and keyword rule on the 500 official test IDs.
3. Observation: compare the keyword rule with the majority label before shipping.
4. Constraint: no model call, no training leakage, standard library only.
5. Decision: reject an answer engine, ship evidence retrieval with abstain.
6. Economic: price audit plus per-question fee in EUR.
7. Risk: confident wrong answers are the main harm, so abstain is a feature.

## Live multi-agent ops evidence
Run: `python3 d05_p1_evidencegate.py`. Combined log: `agent_log_d05_p1.json`. Per-agent logs under `logs/` for all 7 agents. The combined log has 7 turns, 7 handoffs, UTC timestamps and PASS status for each agent.

## Result
- Official test IDs: 500. Labels: yes 276, no 169, maybe 55.
- Majority label yes earns 55.2 percent accuracy.
- Simple keyword rule earns 50.8 percent accuracy, below the majority baseline.
- Mean contexts per question: 3.38.
- Decision: do not ship an answer engine. Ship an evidence card that shows the abstract, the label distribution and an abstain reason. The rule result is a documented negative finding.

## Risk
- A health answer can cause harm if wrong. Mitigation: show source context and abstain when evidence is weak.
- PubMedQA is a research benchmark. Mitigation: pilot under clinical review before any guest-facing use.
- Desk staff may skip the context. Mitigation: design the card so the answer label cannot be read without the abstract.

## ROI
- Pricing: EUR 2,400 audit plus EUR 0.10 per question.
- Replay value on 500 official test questions: EUR 2,400 plus EUR 50, total EUR 2,450 at list price. This is a price model, not a client contract.
- Buyer test: time saved on one week of travel health questions against the audit fee and per-question fee.

## Outreach message
Subject: an evidence gate that abstains instead of guessing

Hello, I built EVIDENCEGATE on the PubMedQA expert-labeled test split. On the 500 official test IDs the majority label reaches 55.2 percent accuracy, while a simple keyword rule reaches 50.8 percent, so the proof rejects a cheap answer engine. I shipped an evidence card with an abstain path instead. Code, fetch script and agent logs are in the public repo: https://github.com/ashwinsriramoju296/t9-argus-frontier . Pricing starts at EUR 2,400 audit plus EUR 0.10 per question. This is a simulated deployment, not a client claim.
