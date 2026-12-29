import sys, subprocess, sqlite3, tempfile, os, collections
sys.path.insert(0, "/home/claude/dsai"); from qs import Q, TOPICS
bad = 0
for n, q in enumerate(Q, 1):
    if q["code"]:
        exp = q["out"] or q["opts"][0]
        if q["lang"] == "sql":
            db = sqlite3.connect(":memory:"); db.executescript(q["setup"])
            got = str(db.execute(q["code"]).fetchall())
        else:
            d = tempfile.mkdtemp()
            r = subprocess.run([sys.executable, "-W", "ignore", "-c", q["code"]], cwd=d, capture_output=True, text=True, timeout=120)
            got = r.stdout.strip() if r.returncode == 0 else "ERR " + r.stderr[-300:]
        if got != exp: bad += 1; print(f"#{n} T{q['t']} got {got!r} want {exp!r}")
    o = q["opts"]
    if len(o) != 4 or len(set(o)) != 4: bad += 1; print(f"#{n} options problem")
    if len(o[0]) > max(len(x) for x in o[1:]): print(f"#{n} correct is LONGEST: {len(o[0])} vs {max(len(x) for x in o[1:])}")
c = collections.Counter((q["t"], q["lvl"]) for q in Q)
assert all(c[(t, l)] == 2 for t in range(1, 11) for l in ("Easy", "Medium", "Hard")), c
print(len(Q), "questions,", sum(1 for q in Q if q["code"]), "code questions,", bad, "problems")
