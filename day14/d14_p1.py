"""Piece 1: Kuwait port and offshore marine wave gate. Simulated deployment."""
import os
import d14_core as C
from d14_val1 import P1
LIVE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "live")


def read(meta):
    m = C.read_json(os.path.join(LIVE, "kwt_marine.json"))["hourly"]
    rows = [{"ts": ts, "wave": m["wave_height"][i],
             "period": m["wave_period"][i], "swell": m["swell_wave_height"][i]}
            for i, ts in enumerate(m["time"]) if ts.startswith(C.DATE)]
    return {"piece": P1["piece"], "label": P1["label"], "date": C.DATE,
            "source": {"marine": dict(meta["sources"]["kwt_marine"])},
            "rows": rows, "fetched_utc": meta["pull_utc"]}


def evaluate(r, w):
    rows = r["rows"]
    al = [x for x in rows if (x["wave"] or 0) >= 0.4 or (x["swell"] or 0) >= 0.35]
    pw = max(rows, key=lambda x: x["wave"] or 0)
    ps = max(rows, key=lambda x: x["swell"] or 0)
    return {"piece": w["piece"], "hours": len(rows), "gate_hours": len(al), "alert": bool(al),
            "first": al[0]["ts"] if al else "none", "last": al[-1]["ts"] if al else "none",
            "peak_wave": pw["wave"], "peak_wave_hour": pw["ts"],
            "peak_swell": ps["swell"], "peak_swell_hour": ps["ts"],
            "wave_min": min((x["wave"] or 0) for x in rows), "wave_max": pw["wave"],
            "swell_min": min((x["swell"] or 0) for x in rows), "swell_max": ps["swell"],
            "threshold_wave": 0.4, "threshold_swell": 0.35, "unit": "wave height and swell m",
            "insight": ("Wave and swell, not wind alone, gate the offshore lift: %d hours cross the line on %s UTC, wave peaks at %s m at %s, swell at %s m." % (len(al), C.DATE, pw["wave"], pw["ts"], ps["swell"])),
            "decision": ("Hold offshore lifts and cap low-margin berth moves in the %d flagged hours, %s to %s UTC; keep the normal schedule outside them." % (len(al), al[0]["ts"], al[-1]["ts"]) if al else "No gate hours flagged; keep the normal schedule and daily poll."),
            "risk_killed": "A weather-aborted offshore lift that drops a SCADA telemetry link from the oil field",
            "sub_service_id": w["sub_service_id"], "roi": w["roi"], "outreach": w["outreach"],
            "next_deployment": w["next_deployment"]}
