import subprocess, os, sys, json, glob, tempfile, importlib.util
from concurrent.futures import ThreadPoolExecutor

spec = importlib.util.spec_from_file_location("q", sys.argv[1] if len(sys.argv) > 1 else "/home/claude/mcq/q.py")
qm = importlib.util.module_from_spec(spec); spec.loader.exec_module(qm)
Q = qm.Q
REF = glob.glob("/usr/lib/dotnet/packs/Microsoft.NETCore.App.Ref/*/ref/net*/*.dll")
CSC = glob.glob("/usr/lib/dotnet/sdk/*/Roslyn/bincore/csc.dll")[0]
RTC = json.dumps({"runtimeOptions": {"tfm": "net10.0", "framework": {"name": "Microsoft.NETCore.App", "version": "10.0.0"}}})

def run(lang, code):
    d = tempfile.mkdtemp(dir="/tmp")
    try:
        if lang == "py":
            open(f"{d}/m.py", "w").write(code)
            r = subprocess.run(["python3", f"{d}/m.py"], capture_output=True, text=True, timeout=30)
        elif lang == "cpp":
            open(f"{d}/m.cpp", "w").write(code)
            c = subprocess.run(["g++", "-std=c++17", "-O1", "-o", f"{d}/m", f"{d}/m.cpp"], capture_output=True, text=True)
            if c.returncode: return "COMPILE: " + c.stderr[:600]
            r = subprocess.run([f"{d}/m"], capture_output=True, text=True, timeout=30)
        elif lang == "java":
            open(f"{d}/Main.java", "w").write(code)
            c = subprocess.run(["javac", "-d", d, f"{d}/Main.java"], capture_output=True, text=True)
            if c.returncode: return "COMPILE: " + c.stderr[:600]
            r = subprocess.run(["java", "-cp", d, "Main"], capture_output=True, text=True, timeout=30)
        elif lang == "cs":
            open(f"{d}/p.cs", "w").write(code)
            c = subprocess.run(["dotnet", CSC, "-nologo", "-nullable-", f"-out:{d}/p.dll"] + [f"-r:{x}" for x in REF] + [f"{d}/p.cs"], capture_output=True, text=True)
            if c.returncode: return "COMPILE: " + c.stdout[:600]
            open(f"{d}/p.runtimeconfig.json", "w").write(RTC)
            r = subprocess.run(["dotnet", f"{d}/p.dll"], capture_output=True, text=True, timeout=30)
        return r.stdout.strip() if r.returncode == 0 else "RUNTIME: " + r.stderr[:400]
    finally:
        subprocess.run(["rm", "-rf", d])

jobs = [(i, l, q["code"][l]) for i, q in enumerate(Q) if q.get("code") for l in ("cs", "java", "py", "cpp")]
only = os.environ.get("ONLY")
if only: jobs = [j for j in jobs if str(j[0]) in only.split(",")]
with ThreadPoolExecutor(8) as ex:
    res = list(ex.map(lambda j: (j[0], j[1], run(j[1], j[2])), jobs))
bad = 0
for i, l, out in res:
    q = Q[i]
    if out != q["expect"]:
        bad += 1; print(f"#{i+1} [{q['topic']}] {l}: got {out!r} expected {q['expect']!r}")
for i, q in enumerate(Q):
    if q.get("code") and q["expect"] not in q["options"]: bad += 1; print(f"#{i+1} expect not in options")
    if len(set(q["options"])) != len(q["options"]): bad += 1; print(f"#{i+1} duplicate options")
print(f"{len(Q)} questions, {len(jobs)} programs run, {bad} problems")
