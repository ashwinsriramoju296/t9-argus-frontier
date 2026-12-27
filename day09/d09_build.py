"""Build readings, run 7 agents per piece, write JSON outputs and reports."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import d09_common as C  # noqa: E402
import d09_report_p1  # noqa: E402
import d09_report_p2  # noqa: E402
import d09_report_p3  # noqa: E402
import d09_summary  # noqa: E402
import d09_p1_kuwait_satcom as P1  # noqa: E402
import d09_p2_bahrain_biobatch as P2  # noqa: E402
import d09_p3_monaco_marine as P3  # noqa: E402
import d09_readings  # noqa: E402

OUT = os.path.join(HERE, "out")


def build_all():
    os.makedirs(OUT, exist_ok=True)
    meta = C.read_json(os.path.join(HERE, "live", "fetch_meta.json"))
    pieces = d09_readings.build_readings(meta)
    results = {}
    for name, mod in (("p1", P1), ("p2", P2), ("p3", P3)):
        readings = pieces[name]
        value = C.read_json(os.path.join(HERE, "d09_value_%s.json" % name))
        log, verdict = mod.run(readings, value)
        readings.pop("_v", None)
        C.write_compact(os.path.join(OUT, "d09_readings_%s.json" % name), readings)
        C.write_compact(os.path.join(OUT, "d09_agents_%s.json" % name), log)
        C.write_compact(os.path.join(OUT, "d09_verdict_%s.json" % name), verdict)
        results[name] = {"readings": readings, "value": value, "log": log,
                         "verdict": verdict, "skills": mod.SKILLS}
    for mod in (d09_report_p1, d09_report_p2, d09_report_p3, d09_summary):
        mod.write(results, meta, os.path.dirname(HERE), HERE)
    return results


if __name__ == "__main__":
    res = build_all()
    for name, r in res.items():
        log = r["log"]
        passed = sum(a["status"] == "PASS" for a in log)
        print(name, r["verdict"]["piece"], "agents", passed, "/", len(log))
