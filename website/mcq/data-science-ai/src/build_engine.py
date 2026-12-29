import json, random, sys, html as H
sys.path.insert(0, "/home/claude/dsai")
from qs import Q, TOPICS
rng = random.Random(60)
pos = [0, 1, 2, 3] * (len(Q) // 4); rng.shuffle(pos)
out = []
for q, p in zip(Q, pos):
    wrong = q["opts"][1:]; rng.shuffle(wrong)
    opts = wrong[:p] + [q["opts"][0]] + wrong[p:]
    d = {"q": f'{TOPICS[q["t"]-1]} \u00b7 {q["lvl"]} \u2014 {q["q"]}', "options": opts, "answer": p, "explanation": q["exp"]}
    if q["code"]: d["code"] = q["code"]
    out.append(d)
s = json.dumps({"questions": out}, ensure_ascii=True).replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026")
assert all(ord(c) < 128 for c in s)
topics = "".join(f"<li>{H.escape(t)}</li>" for t in TOPICS)
page = f'''<style>
.dno-ds-topics{{display:flex;flex-wrap:wrap;gap:6px;padding:0;margin:10px 0 18px;list-style:none}}
.dno-ds-topics li{{font-size:13px;padding:4px 10px;border-radius:999px;background:var(--dno-surface-2,#f1f5f9);border:1px solid var(--dno-border,#e5e7eb)}}
.dno-qz-code{{overflow-x:auto;font-size:13.5px;line-height:1.5}}
</style>
<p>Practise for data science, machine learning and AI engineer interviews with <b>60 free multiple-choice questions</b>, from easy to hard, all in one timed test. They cover Python, NumPy, Pandas and SQL, statistics, machine learning, deep learning with PyTorch, NLP, generative AI and LLMs, RAG, AI agents, and MLOps. Most questions show a short program, a bug to spot or a real work situation, and every code answer has been run to confirm it.</p>
<ul class="dno-ds-topics">{topics}</ul>
<div class="dno-quiz" data-quiz-id="data-science-ai-60" data-title="Data Science and AI MCQ Test" data-minutes="75" data-pass="70" data-level="All levels">
<script type="application/json">{s}</script>
</div>
<h2>What this test covers</h2>
<p>6 questions for each of the 10 topics above (2 easy, 2 medium and 2 hard), 60 questions in total. Time limit 75 minutes, pass mark 70%. Every answer comes with a short explanation in the review after you submit.</p>
<p>More tests are on the <a href="/p/practice.html">practice page</a>.</p>'''
open("Data-Science-AI-MCQ-Test-site-engine.html", "w").write(page)
print(len(page))
