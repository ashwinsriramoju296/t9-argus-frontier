"""Build readings, run 7 agents per piece, write JSON outputs and reports."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import d10_common as C  # noqa: E402
import d10_readings  # noqa: E402
import d10_report_p1  # noqa: E402
import d10_report_p2  # noqa: E402
import d10_report_p3  # noqa: E402
import d10_run_p1  # noqa: E402
import d10_run_p2  # noqa: E402
import d10_run_p3  # noqa: E402
import d10_summary  # noqa: E402
from d10_model_p1 import SKILLS as SKILLS_P1  # noqa: E402
from d10_model_p2 import SKILLS as SKILLS_P2  # noqa: E402
from d10_model_p3 import SKILLS as SKILLS_P3  # noqa: E402

OUT = os.path.join(HERE, "out")
MODS = (("p1", d10_run_p1.run, SKILLS_P1), ("p2", d10_run_p2.run, SKILLS_P2),
        ("p3", d10_run_p3.run, SKILLS_P3))


def build_all():
    os.makedirs(OUT, exist_ok=True)
    meta = C.read_json(os.path.join(HERE, "live", "fetch_meta.json"))
    pieces = d10_readings.build_readings(meta)
    results = {}
    for name, run, skills in MODS:
        readings = pieces[name]
        value = C.read_json(os.path.join(HERE, "d10_value_%s.json" % name))
        log, verdict = run(readings, value)
        readings.pop("_v", None)
        C.write_compact(os.path.join(OUT, "d10_readings_%s.json" % name), readings)
        C.write_compact(os.path.join(OUT, "d10_agents_%s.json" % name), log)
        C.write_compact(os.path.join(OUT, "d10_verdict_%s.json" % name), verdict)
        C.write_compact(os.path.join(HERE, "agent_log_%s.json" % name), log)
        results[name] = {"readings": readings, "value": value, "log": log,
                         "verdict": verdict, "skills": skills}
    root = os.path.dirname(HERE)
    for mod in (d10_report_p1, d10_report_p2, d10_report_p3):
        mod.write(results[mod.__name__[-2:]], meta, root, HERE, C.put, C.src_line)
    d10_summary.write(results, meta, root, HERE, C.put, C.src_line)
    return results


if __name__ == "__main__":
    res = build_all()
    for name, r in res.items():
        log = r["log"]
        passed = sum(a["status"] == "PASS" for a in log)
        print(name, r["verdict"]["piece"], "agents", passed, "/", len(log))
