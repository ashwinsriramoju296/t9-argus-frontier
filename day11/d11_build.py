"""Build readings, run 7 agents per piece twice, write outputs and reports."""
import os
import sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import d11_common as C  # noqa: E402
import d11_readings  # noqa: E402
import d11_report_p1  # noqa: E402
import d11_report_p2  # noqa: E402
import d11_report_p3  # noqa: E402
import d11_run_p1  # noqa: E402
import d11_run_p2  # noqa: E402
import d11_run_p3  # noqa: E402
import d11_summary  # noqa: E402
from d11_model_p1 import SKILLS as S1  # noqa: E402
from d11_model_p2 import SKILLS as S2  # noqa: E402
from d11_model_p3 import SKILLS as S3  # noqa: E402
OUT = os.path.join(HERE, "out")
MODS = (("p1", d11_run_p1.run, S1), ("p2", d11_run_p2.run, S2), ("p3", d11_run_p3.run, S3))

def build_all():
    os.makedirs(OUT, exist_ok=True)
    meta = C.read_json(os.path.join(HERE, "live", "fetch_meta.json"))
    pieces = d11_readings.build_readings(meta)
    results = {}
    for name, run, skills in MODS:
        readings = pieces[name]
        value = C.read_json(os.path.join(HERE, "d11_value_%s.json" % name))
        log, verdict = run(readings, value)
        readings.pop("_v", None)
        log2, verdict2 = run(pieces[name], value)
        readings.pop("_v", None)
        if log2 != log or verdict2 != verdict:
            raise RuntimeError("%s run twice differed" % name)
        C.write_compact(os.path.join(OUT, "d11_readings_%s.json" % name), readings)
        C.write_compact(os.path.join(OUT, "d11_agents_%s.json" % name), log)
        C.write_compact(os.path.join(OUT, "d11_verdict_%s.json" % name), verdict)
        C.write_compact(os.path.join(HERE, "agent_log_%s.json" % name), log)
        results[name] = {"readings": readings, "value": value, "log": log,
                         "verdict": verdict, "skills": skills}
    root = os.path.dirname(HERE)
    for mod in (d11_report_p1, d11_report_p2, d11_report_p3):
        mod.write(results[mod.__name__[-2:]], meta, root, HERE, C.put, C.src_line)
    d11_summary.write(results, meta, root, HERE, C.put, C.src_line)
    return results

if __name__ == "__main__":
    res = build_all()
    for name in ("p1", "p2", "p3"):
        r = res[name]
        log = r["log"]
        print(name, r["verdict"]["piece"], "agents", sum(a["status"] == "PASS" for a in log),
              "/", len(log))
        print("  reading:", r["verdict"].get("reading", ""))
        print("  result:", r["verdict"].get("result", ""))
