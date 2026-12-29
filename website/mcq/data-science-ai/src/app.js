(function () {
  var root = document.getElementById('dsai-mcq');
  if (!root || root.getAttribute('data-ready')) return;
  root.setAttribute('data-ready', '1');
  var D = window.DSAI_MCQ_DATA, T = D.topics, ALL = D.qs;
  var LEVELS = ['Easy', 'Medium', 'Hard'], LET = 'ABCD';
  var app = root.querySelector('.dsai-app');
  var pick = { topics: [], level: 'All', mix: false };
  var st = null;

  function esc(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }
  function el(html) { var d = document.createElement('div'); d.innerHTML = html; return d.firstChild; }
  function selected() {
    return ALL.filter(function (q) {
      var okT = pick.topics.length === 0 || pick.topics.indexOf(q.t) !== -1;
      var okL = pick.level === 'All' || q.l === pick.level;
      return okT && okL;
    });
  }
  function shuffle(a) {
    a = a.slice();
    for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)); var t = a[i]; a[i] = a[j]; a[j] = t; }
    return a;
  }
  function top() {
    var r = root.getBoundingClientRect();
    if (r.top < 0) window.scrollTo({ top: window.pageYOffset + r.top - 70, behavior: 'smooth' });
  }

  /* ---------- setup screen ---------- */
  function setup() {
    st = null;
    var n = selected().length;
    var chips = '<button type="button" class="dsai-chip" data-topic="all" aria-pressed="' + (pick.topics.length === 0) + '">All topics</button>' +
      T.map(function (name, i) {
        return '<button type="button" class="dsai-chip" data-topic="' + (i + 1) + '" aria-pressed="' + (pick.topics.indexOf(i + 1) !== -1) + '">' + (i + 1) + '. ' + esc(name) + '</button>';
      }).join('');
    var lv = ['All'].concat(LEVELS).map(function (l) {
      return '<button type="button" class="dsai-chip" data-level="' + l + '" aria-pressed="' + (pick.level === l) + '">' + (l === 'All' ? 'All levels' : l) + '</button>';
    }).join('');
    app.innerHTML =
      '<div class="dsai-card">' +
      '<div class="dsai-label">Topics <span>(tap one or more)</span></div><div class="dsai-chips">' + chips + '</div>' +
      '<div class="dsai-label">Level</div><div class="dsai-chips">' + lv + '</div>' +
      '<label class="dsai-check"><input type="checkbox" data-mix' + (pick.mix ? ' checked' : '') + '> Mix up the question order</label>' +
      '<div class="dsai-start"><button type="button" class="dsai-btn dsai-btn--main" data-go' + (n ? '' : ' disabled') + '>Start test (' + n + ' question' + (n === 1 ? '' : 's') + ')</button></div>' +
      '</div>';
    app.querySelectorAll('[data-topic]').forEach(function (b) {
      b.onclick = function () {
        var v = b.getAttribute('data-topic');
        if (v === 'all') pick.topics = [];
        else {
          v = +v; var i = pick.topics.indexOf(v);
          if (i === -1) pick.topics.push(v); else pick.topics.splice(i, 1);
          if (pick.topics.length === T.length) pick.topics = [];
        }
        setup();
      };
    });
    app.querySelectorAll('[data-level]').forEach(function (b) {
      b.onclick = function () { pick.level = b.getAttribute('data-level'); setup(); };
    });
    app.querySelector('[data-mix]').onchange = function (e) { pick.mix = e.target.checked; };
    app.querySelector('[data-go]').onclick = function () { start(selected()); };
  }

  /* ---------- quiz ---------- */
  function start(list) {
    if (!list.length) return;
    st = { qs: pick.mix ? shuffle(list) : list.slice(), i: 0, ans: [] };
    frame(); show(); top();
  }
  function frame() {
    app.innerHTML =
      '<div class="dsai-card">' +
      '<div class="dsai-bar"><span data-pos></span><span data-score></span></div>' +
      '<div class="dsai-progress" role="progressbar" aria-valuemin="0" aria-valuemax="100"><span data-fill></span></div>' +
      '<div data-body></div>' +
      '<div class="dsai-foot"><button type="button" class="dsai-link" data-filters>Change topics or level</button>' +
      '<button type="button" class="dsai-btn dsai-btn--main" data-next hidden>Next question</button></div>' +
      '</div>';
    app.querySelector('[data-filters]').onclick = function () {
      if (!st.ans.length || window.confirm('Leave this test? Your answers so far will be lost.')) setup();
    };
    app.querySelector('[data-next]').onclick = next;
  }
  function status() {
    var done = st.ans.length, right = st.ans.filter(function (a) { return a.ok; }).length, n = st.qs.length;
    app.querySelector('[data-pos]').textContent = 'Question ' + (st.i + 1) + ' of ' + n;
    app.querySelector('[data-score]').textContent = right + ' correct of ' + done + ' answered';
    var pct = Math.round(done / n * 100);
    app.querySelector('[data-fill]').style.width = pct + '%';
    app.querySelector('.dsai-progress').setAttribute('aria-valuenow', pct);
  }
  function show() {
    var q = st.qs[st.i], body = app.querySelector('[data-body]');
    body.innerHTML =
      '<div class="dsai-tags"><span class="dsai-tag">' + esc(T[q.t - 1]) + '</span><span class="dsai-tag dsai-tag--' + q.l.toLowerCase() + '">' + q.l + '</span></div>' +
      '<p class="dsai-q">' + esc(q.q) + '</p>' +
      (q.c ? '<pre class="dsai-code" data-lang="' + (q.lang === 'sql' ? 'SQL' : 'Python') + '"><code>' + esc(q.c) + '</code></pre>' : '') +
      '<div class="dsai-opts">' + q.o.map(function (o, k) {
        return '<button type="button" class="dsai-opt" data-opt="' + k + '"><span class="dsai-key">' + LET[k] + '</span><span class="dsai-txt">' + esc(o) + '</span></button>';
      }).join('') + '</div>' +
      '<div class="dsai-fb" data-fb hidden></div>';
    body.querySelectorAll('[data-opt]').forEach(function (b) { b.onclick = function () { answer(+b.getAttribute('data-opt')); }; });
    var nx = app.querySelector('[data-next]');
    nx.hidden = true;
    nx.textContent = st.i === st.qs.length - 1 ? 'See my results' : 'Next question';
    status();
  }
  function answer(k) {
    if (st.ans.length > st.i) return;
    var q = st.qs[st.i], ok = k === q.a;
    st.ans.push({ q: q, pick: k, ok: ok });
    app.querySelectorAll('[data-opt]').forEach(function (b) {
      var j = +b.getAttribute('data-opt');
      b.disabled = true;
      if (j === q.a) b.classList.add('is-right');
      else if (j === k) b.classList.add('is-wrong');
    });
    var fb = app.querySelector('[data-fb]');
    fb.className = 'dsai-fb ' + (ok ? 'is-right' : 'is-wrong');
    fb.innerHTML = '<strong>' + (ok ? 'Correct!' : 'Not quite. The answer is ' + LET[q.a] + '.') + '</strong> ' + esc(q.e);
    fb.hidden = false;
    var nx = app.querySelector('[data-next]');
    nx.hidden = false;
    status();
    nx.focus({ preventScroll: true });
    var r = fb.getBoundingClientRect();
    if (r.bottom > window.innerHeight) fb.scrollIntoView({ behavior: 'smooth', block: 'center' });
  }
  function next() {
    if (st.i < st.qs.length - 1) { st.i++; show(); top(); }
    else results();
  }

  /* ---------- results ---------- */
  function results() {
    var n = st.ans.length, right = st.ans.filter(function (a) { return a.ok; }).length;
    var pct = Math.round(right / n * 100);
    var verdict = pct >= 85 ? 'Excellent, you are interview ready on these topics.' : pct >= 70 ? 'Good work. Review the topics below that scored lowest.' : pct >= 50 ? 'A fair start. Study the weaker topics and try again.' : 'Keep going. Read the explanations and retake the test.';
    function rows(keyFn, names) {
      var g = {};
      st.ans.forEach(function (a) { var k = keyFn(a.q); g[k] = g[k] || { r: 0, n: 0 }; g[k].n++; if (a.ok) g[k].r++; });
      return names.filter(function (k) { return g[k]; }).map(function (k) {
        var p = Math.round(g[k].r / g[k].n * 100);
        return '<tr><th scope="row">' + esc(k) + '</th><td>' + g[k].r + ' / ' + g[k].n + '</td><td class="dsai-cellbar"><span class="dsai-mini"><span style="width:' + p + '%" class="' + (p >= 70 ? 'is-good' : p >= 50 ? 'is-mid' : 'is-low') + '"></span></span><b>' + p + '%</b></td></tr>';
      }).join('');
    }
    var wrong = st.ans.filter(function (a) { return !a.ok; });
    app.innerHTML =
      '<div class="dsai-card dsai-result">' +
      '<div class="dsai-big ' + (pct >= 70 ? 'is-good' : pct >= 50 ? 'is-mid' : 'is-low') + '">' + pct + '%</div>' +
      '<p class="dsai-sum"><b>' + right + ' of ' + n + ' correct.</b> ' + verdict + '</p>' +
      '<h3>Score by topic</h3><div class="dsai-tablewrap"><table class="dsai-table"><thead><tr><th scope="col">Topic</th><th scope="col">Correct</th><th scope="col">Score</th></tr></thead><tbody>' +
      rows(function (q) { return T[q.t - 1]; }, T) + '</tbody></table></div>' +
      '<h3>Score by level</h3><div class="dsai-tablewrap"><table class="dsai-table"><tbody>' + rows(function (q) { return q.l; }, LEVELS) + '</tbody></table></div>' +
      '<div class="dsai-actions">' +
      '<button type="button" class="dsai-btn dsai-btn--main" data-restart>Restart test</button>' +
      (wrong.length ? '<button type="button" class="dsai-btn" data-wrong>Retry the ' + wrong.length + ' I missed</button>' : '') +
      '<button type="button" class="dsai-btn" data-filters>Change topics or level</button>' +
      '</div></div>';
    app.querySelector('[data-restart]').onclick = function () { start(selected()); };
    var w = app.querySelector('[data-wrong]');
    if (w) w.onclick = function () { start(wrong.map(function (a) { return a.q; })); };
    app.querySelector('[data-filters]').onclick = setup;
    st = null;
    top();
  }

  /* ---------- keyboard: 1-4 or A-D to answer, Enter for next ---------- */
  document.addEventListener('keydown', function (e) {
    if (!st || e.ctrlKey || e.metaKey || e.altKey) return;
    var tag = (e.target.tagName || '').toLowerCase();
    if (tag === 'input' || tag === 'textarea' || tag === 'select' || e.target.isContentEditable) return;
    var r = root.getBoundingClientRect();
    if (r.bottom < 0 || r.top > window.innerHeight) return;
    var k = e.key.toUpperCase(), idx = '1234'.indexOf(k);
    if (idx === -1) idx = LET.indexOf(k);
    if (idx !== -1 && st.ans.length === st.i) { answer(idx); e.preventDefault(); }
    else if (k === 'ENTER' && st.ans.length > st.i && e.target.getAttribute('data-next') === null) { next(); e.preventDefault(); }
  });

  setup();
})();
