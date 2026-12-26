import importlib.util
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)


def load_module(name, rel_path):
    full = os.path.join(ROOT, rel_path)
    spec = importlib.util.spec_from_file_location(name, full)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


P1 = load_module("watch_p1", "piece1_kuwait_water/watch.py")
P2 = load_module("watch_p2", "piece2_bahrain_offshore/watch.py")
P3 = load_module("watch_p3", "piece3_monaco_yacht/watch.py")
