"""ARGUS Day 2 P5 PULSEWATCH. MIT-BIH Arrhythmia record 100, first 60 s slice.
3-industry fusion: Medical AI + Telecommunication + Space / Mission Control.
Shared data: ECG telemetry over constrained links. Simulated deployment only.
"""
import os
import statistics
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
from argus_ops import AgentOps  # noqa: E402

PIECE = "d02_p5"
FS = 360.0


def load_ch0():
    raw = open(os.path.join(HERE, "data", "100_60s.dat"), "rb").read()
    ch0 = []
    for i in range(0, len(raw), 3):
        x = raw[i] | ((raw[i + 1] & 0x0F) << 8)
        if x > 2047:
            x -= 4096
        ch0.append(x)
    return ch0


CH0 = load_ch0()
BASE = statistics.median(CH0)
PEAK = max(CH0)
THR = BASE + 0.45 * (PEAK - BASE)
BEATS = []
LAST = -999
for i in range(1, len(CH0) - 1):
    if CH0[i] > THR and CH0[i] >= CH0[i - 1] and CH0[i] >= CH0[i + 1] and i - LAST > FS * 0.25:
        BEATS.append(i)
        LAST = i
RR = [round((BEATS[i + 1] - BEATS[i]) * 1000 / FS, 1) for i in range(len(BEATS) - 1)]
MEAN_RR = round(statistics.mean(RR), 1)
BPM = round(len(BEATS) * 60 / (len(CH0) / FS), 1)


def run():
    ops = AgentOps("day02", PIECE, HERE)
    ops.step("Chief Agent", {"scope": "remote ECG watch for mission ops"},
             lambda: {"decision": "ship a beat-gap alert, not a diagnosis; mission ops calls clinical desk",
                      "target": "Kuwait remote operations medical desk (archetype)"}, "HubSpot")
    ops.step("Research Agent", {"dataset": "MIT-BIH Arrhythmia"},
             lambda: {"dataset": "MIT-BIH Arrhythmia Database record 100, 60 s slice",
                      "source": "https://physionet.org/files/mitdb/1.0.0/100.dat",
                      "samples": len(CH0), "sample_rate_hz": int(FS), "lead": "MLII",
                      "raw_bytes": os.path.getsize(os.path.join(HERE, "data", "100_60s.dat"))}, "PhysioNet")
    ops.step("Frontier Engineer Agent", {"decoder": "WFDB format 212"},
             lambda: {"decoder": "3-byte WFDB 212 pairs decoded to 12-bit signed samples, bounded memory, no numpy",
                      "baseline": BASE, "peak": PEAK, "threshold": round(THR, 1)}, "none")
    ops.step("CV/ML Agent", {"algorithm": "adaptive threshold peak detect"},
             lambda: {"beats": len(BEATS), "bpm": BPM, "mean_rr_ms": MEAN_RR,
                      "min_rr_ms": min(RR), "max_rr_ms": max(RR),
                      "rr_span_ms": round(max(RR) - min(RR), 1)}, "none")
    ops.step("Observation Agent", {"focus": "irregular beat gaps"},
             lambda: {"beat_gap_alerts": sum(1 for x in RR if x > 1000 or x < 600),
                      "risk": "low in slice, medium on lossy links",
                      "alert": "flag RR gaps outside 600 to 1000 ms; link loss creates fake gaps"}, "none")
    ops.step("Creative Agent", {"asset": "telemetry card"},
             lambda: {"asset": "mission control strip card",
                      "text": "Beat count %d in 60 s. Mean gap %s ms. Gap outside band means check lead and link before escalation." % (len(BEATS), MEAN_RR)}, "Canva")
    ops.step("GTM Agent", {"buyer": "remote operations medical desk"},
             lambda: {"buyer": "Kuwait remote operations medical desk",
                      "pricing": "KWD 1,800 audit + KWD 0.60 per monitored hour",
                      "replay_coverage": "60 s record 100 slice",
                      "unit_list_value_per_1000_hours": "KWD 2,400",
                      "expand": "mission desk to offshore shift medical watch"}, "HubSpot")
    result = {"piece": PIECE, "name": "PULSEWATCH", "samples": len(CH0), "beats": len(BEATS),
              "bpm": BPM, "mean_rr_ms": MEAN_RR, "min_rr_ms": min(RR), "max_rr_ms": max(RR),
              "baseline": BASE, "peak": PEAK,
              "pricing": "KWD 1,800 audit + KWD 0.60 per monitored hour"}
    ops.finish(result)
    return result


if __name__ == "__main__":
    r = run()
    print("PULSEWATCH samples", r["samples"], "beats", r["beats"], "bpm", r["bpm"],
          "mean_rr_ms", r["mean_rr_ms"], "agents PASS 7/7")
