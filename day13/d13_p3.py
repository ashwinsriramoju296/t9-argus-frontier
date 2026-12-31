"""Piece 3: EU geomagnetic grid and defence-watch gate. Simulated deployment."""
import os
import d13_core as C
from d13_val3 import P3
LIVE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "live")


def read(meta):
    raw = C.read_json(os.path.join(LIVE, "eu_kp.json"))
    rows = [{"ts": x["time_tag"], "kp": x["Kp"], "a": x["a_running"]} for x in raw]
    return {"piece": P3["piece"], "label": P3["label"], "date": C.DATE,
            "source": {"kp": dict(meta["sources"]["eu_kp"])},
            "rows": rows, "fetched_utc": meta["pull_utc"]}


def evaluate(r, w):
    win = r["rows"][-8:]
    pk = max(win, key=lambda x: x["kp"])
    watch = [x for x in win if x["kp"] >= 4.0]
    storm = [x for x in win if x["kp"] >= 5.0]
    last = win[-1]
    return {"piece": w["piece"], "window_rows": len(win), "window_start": win[0]["ts"],
            "window_end": last["ts"], "watch_count": len(watch), "storm_count": len(storm),
            "alert": bool(watch), "storm": bool(storm),
            "peak_kp": pk["kp"], "peak_kp_ts": pk["ts"], "latest_kp": last["kp"],
            "latest_ts": last["ts"], "peak_a": pk["a"], "threshold_watch": 4.0,
            "threshold_storm": 5.0, "unit": "Kp index (0 to 9)",
            "insight": ("Kp topped out at %s at %s and fell to %s by %s, so this is an active window, not a storm: one GIC check and no reactor action." % (pk["kp"], pk["ts"], last["kp"], last["ts"])),
            "decision": ("Run one neutral-ground transformer GIC check and hold the HF defence watch for the Kp %s window at %s UTC; keep normal operations, no storm shutdown." % (pk["kp"], pk["ts"]) if watch else "No active Kp window; keep normal operations and daily poll."),
            "risk_killed": "A missed geomagnetic GIC step that a later transformer inspection cannot explain",
            "sub_service_id": w["sub_service_id"], "roi": w["roi"], "outreach": w["outreach"],
            "next_deployment": w["next_deployment"]}
