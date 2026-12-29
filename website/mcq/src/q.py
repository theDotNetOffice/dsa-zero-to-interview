import sys, importlib; sys.path.insert(0, "/home/claude/mcq")
import base
for m in ["q1", "q2", "q3", "q4", "q5"]:
    try: importlib.import_module(m)
    except ModuleNotFoundError as e:
        if e.name != m: raise
Q = base.Q
