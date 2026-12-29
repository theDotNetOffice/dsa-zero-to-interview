import json, random, re, sys
sys.path.insert(0, "/home/claude/dsai")
from qs import Q, TOPICS

# Balanced answer positions: each letter is right 15 times, in a fixed shuffled order.
rng = random.Random(60)
pos = [0, 1, 2, 3] * (len(Q) // 4)
rng.shuffle(pos)
items = []
for q, p in zip(Q, pos):
    wrong = q["opts"][1:]
    rng.shuffle(wrong)
    opts = wrong[:p] + [q["opts"][0]] + wrong[p:]
    d = {"t": q["t"], "l": q["lvl"], "q": q["q"], "o": opts, "a": p, "e": q["exp"]}
    if q["code"]:
        d["c"] = q["code"]; d["lang"] = q["lang"]
    items.append(d)

data = json.dumps({"topics": TOPICS, "qs": items}, ensure_ascii=True, separators=(",", ":"))
data = data.replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026")
js = open("/home/claude/dsai/app.js").read().replace("</", "<\\/")

W = "#dsai-mcq"
css = """
W{--ink:#0f172a;--muted:#475569;--line:#e2e8f0;--soft:#f1f5f9;--brand:#0B1220;--accent:#2563eb;--good:#16a34a;--goodbg:#ecfdf3;--bad:#dc2626;--badbg:#fef2f2;--mid:#d97706;
  font-family:inherit;color:var(--ink);line-height:1.55;max-width:820px;margin:0 auto;box-sizing:border-box}
W *,W *::before,W *::after{box-sizing:border-box}
W .dsai-title{font-size:clamp(1.4rem,4.5vw,2rem);line-height:1.25;margin:0 0 12px;color:var(--ink)}
W .dsai-intro{font-size:1rem;color:var(--muted);margin:0 0 10px}
W .dsai-covers{display:flex;flex-wrap:wrap;gap:6px;list-style:none;margin:0 0 18px;padding:0}
W .dsai-covers li{margin:0;padding:3px 10px;font-size:.8rem;border-radius:999px;background:var(--soft);color:var(--muted);border:1px solid var(--line)}
W .dsai-card{background:#fff;border:1px solid var(--line);border-radius:16px;padding:20px;box-shadow:0 1px 3px rgba(15,23,42,.06)}
W .dsai-label{font-weight:700;font-size:.95rem;margin:4px 0 8px;color:var(--ink)}
W .dsai-label span{font-weight:400;color:var(--muted);font-size:.85rem}
W .dsai-chips{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 16px}
W .dsai-chip{font:inherit;font-size:.88rem;line-height:1.3;padding:8px 13px;border-radius:999px;border:1px solid var(--line);background:#fff;color:var(--ink);cursor:pointer;min-height:38px;text-align:left}
W .dsai-chip:hover{border-color:#94a3b8}
W .dsai-chip[aria-pressed="true"]{background:var(--brand);border-color:var(--brand);color:#fff}
W .dsai-check{display:flex;align-items:center;gap:8px;font-size:.92rem;color:var(--muted);margin:0 0 16px;cursor:pointer}
W .dsai-check input{width:18px;height:18px;margin:0}
W .dsai-btn{font:inherit;font-weight:700;font-size:.95rem;padding:11px 18px;border-radius:10px;border:1px solid var(--line);background:#fff;color:var(--ink);cursor:pointer;min-height:44px}
W .dsai-btn:hover{border-color:#94a3b8}
W .dsai-btn--main{background:var(--accent);border-color:var(--accent);color:#fff}
W .dsai-btn--main:hover{background:#1d4ed8;border-color:#1d4ed8}
W .dsai-btn:disabled{opacity:.5;cursor:not-allowed}
W .dsai-btn:focus-visible,W .dsai-chip:focus-visible,W .dsai-opt:focus-visible,W .dsai-link:focus-visible{outline:3px solid #93c5fd;outline-offset:2px}
W .dsai-start .dsai-btn{width:100%}
W .dsai-bar{display:flex;justify-content:space-between;gap:10px;flex-wrap:wrap;font-size:.85rem;color:var(--muted);margin:0 0 8px}
W .dsai-progress{height:8px;border-radius:999px;background:var(--soft);overflow:hidden;margin:0 0 18px}
W .dsai-progress span{display:block;height:100%;width:0;background:linear-gradient(90deg,#2563eb,#60a5fa);transition:width .3s}
W .dsai-tags{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 10px}
W .dsai-tag{font-size:.75rem;font-weight:700;letter-spacing:.02em;padding:3px 9px;border-radius:6px;background:#eef2ff;color:#3730a3}
W .dsai-tag--easy{background:#ecfdf3;color:#166534}
W .dsai-tag--medium{background:#fffbeb;color:#92400e}
W .dsai-tag--hard{background:#fef2f2;color:#991b1b}
W .dsai-q{font-size:1.06rem;font-weight:600;margin:0 0 14px;color:var(--ink)}
W pre.dsai-code{position:relative;margin:0 0 16px;padding:30px 14px 14px;background:#0b1220;color:#e2e8f0;border-radius:12px;overflow-x:auto;font-size:13.5px;line-height:1.55;white-space:pre;border:0;-webkit-overflow-scrolling:touch}
W pre.dsai-code::before{content:attr(data-lang);position:absolute;top:8px;left:14px;font:700 11px/1 system-ui,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:#60a5fa}
W pre.dsai-code code{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,"Liberation Mono",monospace;background:none;color:inherit;padding:0;font-size:inherit;white-space:pre}
W .dsai-opts{display:grid;gap:10px;margin:0 0 14px}
W .dsai-opt{display:flex;align-items:flex-start;gap:12px;width:100%;text-align:left;font:inherit;font-size:.97rem;padding:12px 14px;border-radius:12px;border:1.5px solid var(--line);background:#fff;color:var(--ink);cursor:pointer;min-height:48px}
W .dsai-opt:hover:not(:disabled){border-color:var(--accent);background:#f8fbff}
W .dsai-opt:disabled{cursor:default}
W .dsai-key{flex:none;display:inline-flex;align-items:center;justify-content:center;width:28px;height:28px;border-radius:8px;background:var(--soft);font-weight:700;font-size:.85rem}
W .dsai-txt{padding-top:3px;word-break:break-word}
W .dsai-opt.is-right{border-color:var(--good);background:var(--goodbg)}
W .dsai-opt.is-right .dsai-key{background:var(--good);color:#fff}
W .dsai-opt.is-wrong{border-color:var(--bad);background:var(--badbg)}
W .dsai-opt.is-wrong .dsai-key{background:var(--bad);color:#fff}
W .dsai-opt:disabled:not(.is-right):not(.is-wrong){opacity:.6}
W .dsai-fb{padding:12px 14px;border-radius:12px;font-size:.95rem;margin:0 0 14px;border-left:4px solid}
W .dsai-fb.is-right{background:var(--goodbg);border-color:var(--good)}
W .dsai-fb.is-wrong{background:var(--badbg);border-color:var(--bad)}
W .dsai-fb strong{color:var(--ink)}
W .dsai-foot{display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap}
W .dsai-link{font:inherit;font-size:.88rem;background:none;border:0;padding:6px 0;color:var(--muted);text-decoration:underline;cursor:pointer}
W .dsai-result{text-align:left}
W .dsai-big{font-size:3rem;font-weight:800;line-height:1;margin:4px 0 8px}
W .is-good{color:var(--good)} W .is-mid{color:var(--mid)} W .is-low{color:var(--bad)}
W .dsai-sum{margin:0 0 18px;color:var(--muted)}
W .dsai-result h3{font-size:1.05rem;margin:18px 0 8px;color:var(--ink)}
W .dsai-tablewrap{overflow-x:auto}
W .dsai-table{width:100%;border-collapse:collapse;font-size:.92rem;margin:0}
W .dsai-table th,W .dsai-table td{padding:8px 6px;border:0;border-bottom:1px solid var(--line);text-align:left;vertical-align:middle;background:none}
W .dsai-table thead th{font-size:.78rem;text-transform:uppercase;letter-spacing:.05em;color:var(--muted)}
W .dsai-table tbody th{font-weight:600}
W .dsai-table td:nth-child(2){white-space:nowrap;color:var(--muted)}
W .dsai-cellbar{display:flex;align-items:center;gap:8px;min-width:120px}
W .dsai-cellbar b{min-width:40px;text-align:right}
W .dsai-mini{flex:1;height:8px;border-radius:999px;background:var(--soft);overflow:hidden}
W .dsai-mini span{display:block;height:100%}
W .dsai-mini .is-good{background:var(--good)} W .dsai-mini .is-mid{background:var(--mid)} W .dsai-mini .is-low{background:var(--bad)}
W .dsai-actions{display:flex;flex-wrap:wrap;gap:10px;margin-top:20px}
W .dsai-note{font-size:.85rem;color:var(--muted);margin:14px 0 0}
@media (max-width:560px){
  W .dsai-card{padding:14px;border-radius:14px}
  W .dsai-q{font-size:1rem}
  W pre.dsai-code{font-size:12.5px;padding:28px 12px 12px;margin-left:-4px;margin-right:-4px}
  W .dsai-opt{padding:11px 12px;font-size:.94rem}
  W .dsai-foot{flex-direction:column-reverse;align-items:stretch}
  W .dsai-foot .dsai-btn,W .dsai-actions .dsai-btn{width:100%}
  W .dsai-table td:nth-child(2){display:none}
  W .dsai-table thead th:nth-child(2){display:none}
}
""".replace("W", W).replace("\n", "")
css = re.sub(r"\s{2,}", " ", css)

topic_list = "".join(f"<li>{t}</li>" for t in TOPICS)
html = f'''<div id="dsai-mcq">
<style>{css}</style>
<h2 class="dsai-title">Data Science and AI MCQ Test: 60 Interview Questions from Python to RAG and AI Agents</h2>
<p class="dsai-intro">Practise for data science, machine learning and AI engineer interviews with 60 free multiple-choice questions. They cover Python, NumPy, Pandas and SQL, statistics, machine learning, deep learning with PyTorch, NLP, generative AI and LLMs, RAG, AI agents, and MLOps. Most questions show a short program, a bug to spot or a real work situation, and every code answer has been run to confirm it.</p>
<p class="dsai-intro">Pick the topics and level you want, answer each question to see right or wrong with an explanation straight away, and get your score by topic at the end.</p>
<ul class="dsai-covers">{topic_list}</ul>
<div class="dsai-app"><noscript>Please turn on JavaScript to take this test.</noscript></div>
<script>window.DSAI_MCQ_DATA={data};
{js}</script>
</div>'''

# Safety checks for pasting into Blogger.
script = html[html.index("<script>") + 8: html.rindex("</script>")]
assert all(ord(c) < 128 for c in script), "script must be ASCII-only"
assert "</" not in script, "script must not contain </"
assert all(ord(c) < 128 for c in css)
open("/home/claude/dsai/Data-Science-AI-MCQ-Test.html", "w").write(html)
print("bytes", len(html.encode()), "answer letters", {L: pos.count(i) for i, L in enumerate("ABCD")})
