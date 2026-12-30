"""Run 7 agents per piece twice, write logs, verdicts and reports."""
import os
import sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import d12_core as C  # noqa: E402
import d12_p1  # noqa: E402
import d12_p2  # noqa: E402
import d12_p3  # noqa: E402
import d12_fn1  # noqa: E402
import d12_fn2  # noqa: E402
import d12_fn3  # noqa: E402
import d12_report  # noqa: E402
from d12_val1 import P1  # noqa: E402
from d12_val2 import P2  # noqa: E402
from d12_val3 import P3  # noqa: E402
LIVE = os.path.join(HERE, "live")
LOGS = os.path.join(HERE, "logs")
MODS = {"p1": d12_p1, "p2": d12_p2, "p3": d12_p3}
FNS = {"p1": d12_fn1.fns, "p2": d12_fn2.fns, "p3": d12_fn3.fns}
VAL = {"p1": P1, "p2": P2, "p3": P3}
KEYS = {"Chief Agent": "chief", "Research Agent": "research", "Frontier Engineer Agent": "frontier",
        "CV/ML Agent": "cvml", "Observation Agent": "observation", "Creative Agent": "creative",
        "GTM Agent": "gtm"}


def run_piece(name, r, w, evaluate):
    v = evaluate(r, w)
    fns = FNS[name](r, w, v)
    fns["Chief Agent"] = lambda c, logs: {"decision": v["decision"], "risk_killed": v["risk_killed"],
        "sub_service_id": v["sub_service_id"], "insight": v["insight"], "roi": v["roi"],
        "outreach": v["outreach"], "logs_read": len(logs),
        "all_pass": all(a["status"] == "PASS" for a in logs)}
    ctx = {"inputs": {role: {"piece": r["piece"], "date": C.DATE} for role in C.ROLES[1:]}}
    return C.run_agents(fns, ctx), v


def main():
    meta = C.read_json(os.path.join(LIVE, "fetch_meta.json"))
    for name in ("p1", "p2", "p3"):
        mod = MODS[name]
        r, w = mod.read(meta), VAL[name]
        log, v = run_piece(name, r, w, mod.evaluate)
        log2, v2 = run_piece(name, r, w, mod.evaluate)
        if log != log2 or v != v2:
            raise RuntimeError("%s run twice differed" % name)
        slim = [{"agent": a["agent"], "status": a["status"], "mcp_used": a["mcp_used"],
                 "output": a["output"]} for a in log]
        C.write_json(os.path.join(HERE, "agent_log_%s.json" % name), slim, compact=True)
        os.makedirs(LOGS, exist_ok=True)
        for a in log:
            C.write_json(os.path.join(LOGS, "%s_%s.json" % (name, KEYS[a["agent"]])),
                         {"piece": r["piece"], "date": C.DATE, "label": "simulated deployment",
                          "agent": a["agent"], "step": a}, compact=True)
        C.write_json(os.path.join(HERE, "verdict_%s.json" % name), v, compact=True)
        os.makedirs(os.path.join(HERE, "reports"), exist_ok=True)
        with open(os.path.join(HERE, "reports", "d12_report_%s.md" % name), "w", encoding="utf-8") as fh:
            fh.write(d12_report.report(name, r, w, v, log, meta))
        print(name, r["piece"], "agents", sum(a["status"] == "PASS" for a in log), "/", len(log),
              "alert", v.get("alert", v.get("stress_alert")))


if __name__ == "__main__":
    main()
