import json, random, html, sys
sys.path.insert(0, "/home/claude/mcq")
import importlib.util
spec = importlib.util.spec_from_file_location("q", "q.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
Q = m.Q
LANGS = [("cs", "C#"), ("java", "Java"), ("py", "Python"), ("cpp", "C++")]
rng = random.Random(2027)
order = []
for i, q in enumerate(Q):
    idx = list(range(len(q["options"]))); rng.shuffle(idx)
    order.append(idx)
from collections import Counter
print("answer letters:", Counter("ABCD"[order[i].index(q["answer"])] for i, q in enumerate(Q)))
print("levels:", Counter(q["level"] for q in Q))
def quiz(lang):
    out = []
    for i, q in enumerate(Q):
        idx = order[i]
        d = {"q": f'{q["topic"]} · {q["level"]} — {q["q"]}', "options": [q["options"][k] for k in idx],
             "answer": idx.index(q["answer"]), "explanation": q["explanation"]}
        if q.get("code"): d["code"] = q["code"][lang]
        out.append(d)
    s = json.dumps({"questions": out}, ensure_ascii=False)
    return s.replace("&", "\\u0026").replace("<", "\\u003c").replace(">", "\\u003e")
blocks = []
for code, name in LANGS:
    blocks.append(f'''<div class="dno-ps-lang" data-lang="{code}"{'' if code == 'cs' else ' hidden'}>
<div class="dno-quiz" data-quiz-id="problem-solving-patterns-{code}" data-title="Problem Solving Patterns – {html.escape(name)} MCQ Test" data-minutes="90" data-pass="70" data-level="All levels">
<script type="application/json">{quiz(code)}</script>
</div>
</div>''')
topics = []
for q in Q:
    if q["topic"] not in topics: topics.append(q["topic"])
page = f'''<style>
.dno-ps-pick{{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin:18px 0 22px;padding:14px 16px;border:1px solid var(--dno-border,#e5e7eb);border-radius:14px;background:var(--dno-surface-2,#f8fafc)}}
.dno-ps-pick b{{margin-right:6px}}
.dno-ps-pick button{{font:inherit;font-weight:600;padding:8px 18px;border-radius:999px;border:1px solid var(--dno-border,#d1d5db);background:var(--dno-surface,#fff);color:inherit;cursor:pointer}}
.dno-ps-pick button[aria-pressed="true"]{{background:#0B1220;border-color:#0B1220;color:#fff}}
.dno-ps-topics{{display:flex;flex-wrap:wrap;gap:6px;padding:0;margin:10px 0 0;list-style:none}}
.dno-ps-topics li{{font-size:13px;padding:4px 10px;border-radius:999px;background:var(--dno-surface-2,#f1f5f9);border:1px solid var(--dno-border,#e5e7eb)}}
.dno-qz-code{{overflow-x:auto;font-size:13.5px;line-height:1.5;max-height:none}}
</style>
<p>This free practice test has <b>{len(Q)} of the most-asked coding interview questions</b> on problem-solving patterns, from easy to hard, all in one test. Most questions show a short program and ask what it prints, so you practise reading code the way interviewers expect. Every program was compiled and run in C#, Java, Python and C++, so the answers are exact.</p>
<p><b>Pick your language below.</b> Each question then shows its program in that language. Your score for each language is saved to your dashboard separately.</p>
<div class="dno-ps-pick" role="group" aria-label="Choose a programming language"><b>Language:</b>
{"".join(f'<button type="button" data-pick="{c}" aria-pressed="{str(c=="cs").lower()}">{html.escape(n)}</button>' for c, n in LANGS)}
</div>
{chr(10).join(blocks)}
<h2>What this test covers</h2>
<p>3 questions for each of the {len(topics)} patterns (one easy, one medium and one hard), {len(Q)} questions in total. Time limit 90 minutes, pass mark 70%.</p>
<ul class="dno-ps-topics">{"".join(f"<li>{html.escape(t)}</li>" for t in topics)}</ul>
<p>Want to learn a pattern first? Open the <a href="/p/practice.html">practice page</a> or the DSA playlist, then come back and take the test again.</p>
<script>
(function () {{
  var KEY = 'dno-ps-lang', btns = document.querySelectorAll('.dno-ps-pick [data-pick]');
  function set(l) {{
    if (!document.querySelector('.dno-ps-lang[data-lang="' + l + '"]')) l = 'cs';
    document.querySelectorAll('.dno-ps-lang').forEach(function (b) {{ b.hidden = b.getAttribute('data-lang') !== l; }});
    btns.forEach(function (b) {{ b.setAttribute('aria-pressed', b.getAttribute('data-pick') === l); }});
    try {{ localStorage.setItem(KEY, l); }} catch (e) {{}}
  }}
  btns.forEach(function (b) {{ b.addEventListener('click', function () {{ set(b.getAttribute('data-pick')); }}); }});
  var q = (location.search.match(/[?&]lang=(cs|java|py|cpp)/) || [])[1], s = null;
  try {{ s = localStorage.getItem(KEY); }} catch (e) {{}}
  set(q || s || 'cs');
}})();
</script>'''
open("post.html", "w").write(page)
print("bytes:", len(page.encode()))
