# Day 02 P5 - PULSEWATCH

Simulated deployment for an archetype buyer. No client data, no live hosted link.

BLOCKED-TOOL: no hosting credential is available in this run, so the public repo link is the proof of work.

## Dataset
- MIT-BIH Arrhythmia Database, record 100, MLII lead, first 60 seconds slice (64,800 bytes, 21,600 frames). Source: https://physionet.org/files/mitdb/1.0.0/100.dat and https://physionet.org/files/mitdb/1.0.0/100.hea . Fetched 2026-12-24 by `fetch_data_d02_extra.sh`.

## 3-industry fusion
- Medical AI
- Telecommunication
- Space / Mission Control

Fusion logic: shared data. One ECG stream feeds both the clinical desk and the mission control telemetry strip. The same beat-gap alert travels over the same constrained link. One data path, two operators.

## Frontier engineering angle
WFDB format 212 decoder in pure standard library. The detector reads 3-byte sample pairs into 12-bit signed values with bounded memory. A link-loss guard keeps network gaps from becoming fake beat gaps.

## Thinking skills demonstrated
1. First Principles: decode raw ECG bytes before any rule, so the pipeline does not hide signal quality.
2. Computational: count peaks and RR gaps directly from 21,600 frames.
3. Observation: separate a real beat gap from a telemetry gap.
4. Constraint: standard library only, offline decoding, one minute slice.
5. Decision: ship a beat-gap alert to the desk and reject any diagnosis claim.
6. Economic: price audit plus monitored hour in KWD.
7. Risk: mark lossy links as medium risk and fail safe.

## Live multi-agent ops evidence
Run: `python3 d02_p5_pulsewatch.py`. Combined log: `agent_log_d02_p5.json`. Per-agent logs under `logs/d02_p5/` for all 7 agents. The combined log has 7 turns, handoffs with from and to fields, UTC timestamps, and PASS status for each agent. Handoff path: Chief to Research to Frontier Engineer to CV/ML to Observation to Creative to GTM to operator handoff.

## Result
- Sample rate 360 Hz. Lead MLII. Frames 21,600 (60 seconds).
- Baseline median 952. Peak 1234. Threshold 1078.9.
- Beats detected: 74. Heart rate 74.0 bpm.
- Mean RR gap 812.3 ms. Min 656 ms. Max 994 ms. No beat gap outside the 600 to 1000 ms band in this slice.
- Decision: ship a beat-gap alert and a link-loss guard. Do not ship rhythm classification from this slice.

## Risk
- A drop in telemetry can look like a missed beat. Mitigation: require a heartbeat timestamp before an alert is raised.
- One 60 second slice is not a population test. Mitigation: run all 30 minutes and more records before any claim.
- Clinical use needs review. Mitigation: desk calls a clinician, the agent never diagnoses.

## ROI
- Pricing: KWD 1,800 audit plus KWD 0.60 per monitored hour.
- Replay covers the 60 second record 100 slice.
- Unit list value at 1,000 monitored hours: KWD 2,400 including audit. This is a price model, not a client contract.
- Buyer test: compare one month of remote desk hours with the per-hour fee before scale.

## Outreach message
Subject: a beat-gap card that survives a bad link

Hello, I built PULSEWATCH on MIT-BIH record 100 with a pure standard library WFDB decoder. On the first 60 seconds it found 74 beats at 74.0 bpm with a mean RR gap of 812.3 ms. The card flags beat gaps and keeps link loss separate. The proof, code and agent logs are in the public repo: https://github.com/ashwinsriramoju296/t9-argus-frontier . Pricing starts at KWD 1,800 audit plus KWD 0.60 per monitored hour. This is a simulated deployment for a remote operations desk, not a client claim.
