/* ---------- Learning playlists: left panel, step diagrams, checks, drill ---------- */
(function () {
  var D = document, W = window, LIST = [{"id": "solid-design-patterns", "title": "SOLID & Design Patterns", "hub": "/2017/06/design-pattern-tutorial-list.html", "groups": [{"id": "start", "t": "Start here", "l": [{"s": "what", "t": "What is a design pattern?", "u": "/2017/06/what-is-design-pattern.html", "k": "gof gang of four categories creational structural behavioural vocabulary", "m": 1}]}, {"id": "solid", "t": "SOLID principles", "l": [{"s": "solid", "t": "SOLID in one example", "u": "/2018/10/solid-design-principles-introduction.html", "k": "solid principles five uncle bob clean code maintainable", "m": 1}, {"s": "srp", "t": "S: Single Responsibility", "u": "/2018/10/single-responsibility-principle.html", "k": "srp single responsibility one reason to change god class split", "m": 1}, {"s": "ocp", "t": "O: Open/Closed", "u": "/2018/10/open-closed-principle.html", "k": "ocp open closed extension modification switch if else discount rules plugin", "m": 1}, {"s": "lsp", "t": "L: Liskov Substitution", "u": "/2018/10/liskov-substitution-principle.html", "k": "lsp liskov substitution inheritance rectangle square contract override throws", "m": 0}, {"s": "isp", "t": "I: Interface Segregation", "u": "/2018/10/interface-segregation-principle.html", "k": "isp interface segregation fat interface small role repository mock", "m": 0}, {"s": "dip", "t": "D: Dependency Inversion", "u": "/2018/10/dependency-inversion-principle.html", "k": "dip dependency inversion injection di ioc container lifetime scoped singleton transient captive test fake", "m": 1}]}, {"id": "creational", "t": "Creational patterns", "l": [{"s": "singleton", "t": "Singleton", "u": "/2017/06/singleton-design-pattern.html", "k": "singleton one instance lazy thread safe lock double checked static addsingleton", "m": 1}, {"s": "simple-factory", "t": "Simple Factory", "u": "/2022/02/factory-design-pattern-in-c-with-real.html", "k": "factory simple create switch notifier payment keyed services", "m": 1}, {"s": "factory-method", "t": "Factory Method", "u": "/2022/02/factory-method-design-pattern-in-c.html", "k": "factory method subclass creator product report export template virtual", "m": 0}, {"s": "abstract-factory", "t": "Abstract Factory", "u": "/2022/02/abstract-factory-design-pattern-in-c.html", "k": "abstract factory family related cloud azure aws provider theme", "m": 0}, {"s": "af-vs-fm", "t": "Factory patterns compared", "u": "/2024/07/differences-between-abstract-factory.html", "k": "difference compare versus abstract factory method simple which one choose", "m": 0}, {"s": "builder", "t": "Builder", "u": "/2022/02/builder-design-pattern-in-c-with-real.html", "k": "builder telescoping constructor optional parameters step by step director prompt request", "m": 1}, {"s": "fluent", "t": "Fluent Interface", "u": "/2022/02/fluent-interface-design-pattern-in-c.html", "k": "fluent interface chaining return this linq extension validation api", "m": 0}, {"s": "prototype", "t": "Prototype", "u": "/2022/02/prototype-design-pattern-in-c-with.html", "k": "prototype clone copy shallow deep memberwiseclone record with icloneable", "m": 0}]}, {"id": "structural", "t": "Structural patterns", "l": [{"s": "adapter", "t": "Adapter", "u": "/2026/12/adapter-design-pattern-csharp.html", "k": "adapter wrapper convert interface legacy third party sdk payment incompatible", "m": 1}, {"s": "decorator", "t": "Decorator", "u": "/2026/12/decorator-design-pattern-csharp.html", "k": "decorator wrap logging caching retry stream pipeline cross cutting delegatinghandler", "m": 1}, {"s": "facade", "t": "Facade", "u": "/2026/12/facade-design-pattern-csharp.html", "k": "facade simplify subsystem entry point checkout order api gateway", "m": 1}, {"s": "proxy", "t": "Proxy", "u": "/2026/12/proxy-design-pattern-csharp.html", "k": "proxy lazy loading protection access control remote virtual cache permission approval", "m": 0}, {"s": "composite", "t": "Composite", "u": "/2026/12/composite-design-pattern-csharp.html", "k": "composite tree hierarchy folder menu category recursion part whole nested", "m": 0}, {"s": "bridge", "t": "Bridge", "u": "/2026/12/bridge-design-pattern-csharp.html", "k": "bridge two dimensions abstraction implementation class explosion alert channel", "m": 0}, {"s": "flyweight", "t": "Flyweight", "u": "/2026/12/flyweight-design-pattern-csharp.html", "k": "flyweight memory share intern pool cache immutable performance many objects", "m": 0}]}, {"id": "behavioural", "t": "Behavioural patterns", "l": [{"s": "strategy", "t": "Strategy", "u": "/2026/12/strategy-design-pattern-csharp.html", "k": "strategy algorithm swap runtime delegate func pricing shipping model routing switch", "m": 1}, {"s": "observer", "t": "Observer", "u": "/2026/12/observer-design-pattern-csharp.html", "k": "observer event publish subscribe notify delegate iobservable memory leak signalr", "m": 1}, {"s": "command", "t": "Command", "u": "/2026/12/command-design-pattern-csharp.html", "k": "command undo redo queue history button action request tool call audit", "m": 1}, {"s": "chain", "t": "Chain of Responsibility", "u": "/2026/12/chain-of-responsibility-pattern-csharp.html", "k": "chain of responsibility pipeline middleware handler guardrail filter validation next", "m": 1}, {"s": "state", "t": "State", "u": "/2026/12/state-design-pattern-csharp.html", "k": "state machine workflow transition order status enum switch lifecycle", "m": 0}, {"s": "template", "t": "Template Method", "u": "/2026/12/template-method-pattern-csharp.html", "k": "template method hook abstract base class steps skeleton import job backgroundservice", "m": 0}, {"s": "mediator", "t": "Mediator", "u": "/2026/12/mediator-design-pattern-csharp.html", "k": "mediator mediatr request handler decouple hub chat vertical slice pipeline", "m": 0}, {"s": "iterator", "t": "Iterator", "u": "/2026/12/iterator-design-pattern-csharp.html", "k": "iterator yield return ienumerable foreach lazy streaming iasyncenumerable await tokens", "m": 0}, {"s": "visitor", "t": "Visitor", "u": "/2026/12/visitor-design-pattern-csharp.html", "k": "visitor double dispatch pattern matching switch expression tree ast roslyn analyzer", "m": 0}, {"s": "memento", "t": "Memento", "u": "/2026/12/memento-design-pattern-csharp.html", "k": "memento undo snapshot checkpoint restore save history draft agent resume", "m": 0}, {"s": "interpreter", "t": "Interpreter", "u": "/2026/12/interpreter-design-pattern-csharp.html", "k": "interpreter rule engine expression parser grammar dsl calculator formula evaluate", "m": 0}]}, {"id": "modern", "t": "Modern .NET & AI", "l": [{"s": "repository", "t": "Repository & Unit of Work", "u": "/2026/12/repository-unit-of-work-pattern-csharp.html", "k": "repository unit of work ef core dbcontext data access transaction generic specification", "m": 1}, {"s": "cqrs", "t": "CQRS", "u": "/2026/12/cqrs-pattern-csharp.html", "k": "cqrs command query responsibility segregation read model write model projection eventual consistency", "m": 1}, {"s": "resilience", "t": "Retry & Circuit Breaker", "u": "/2026/12/retry-circuit-breaker-pattern-csharp.html", "k": "retry circuit breaker resilience polly timeout backoff jitter http transient fallback rate limit", "m": 1}, {"s": "outbox", "t": "Outbox", "u": "/2026/12/outbox-pattern-csharp.html", "k": "outbox transactional message event reliable idempotent consumer microservices kafka service bus saga", "m": 0}, {"s": "ai-patterns", "t": "Patterns in AI apps", "u": "/2026/12/design-patterns-for-ai-apps-csharp.html", "k": "ai llm agent ichatclient rag guardrail router tool prompt cache fallback microsoft.extensions.ai", "m": 1}]}, {"id": "practice", "t": "Interview practice", "l": [{"s": "choose", "t": "Which pattern do I need?", "u": "/2026/12/which-design-pattern-to-use-csharp.html", "k": "choose decide cheat sheet compare which pattern scenario table quick revision", "m": 1}, {"s": "mock", "t": "Mock interview room", "u": "/2026/12/design-patterns-solid-mock-interview.html", "k": "mock interview practice questions quiz random timer drill revision test", "m": 1}]}]}], COURSES = [{"t": "SOLID Principles", "u": "/2018/10/solid-design-principles-introduction.html", "n": "6 lessons", "g": ["solid"]}, {"t": "Design Patterns", "u": "/2017/06/design-pattern-tutorial-list.html", "n": "34 lessons", "g": ["start", "creational", "structural", "behavioural", "modern", "practice"]}, {"t": "DSA: Zero to Interview"}, {"t": "System Design", "u": "/p/system-design.html"}, {"t": "SQL Server", "u": "/search/label/SQL%20Server%20Tutorials"}, {"t": "ASP.NET Core", "u": "/search/label/DotNet%2FdotnetCore"}, {"t": "Angular", "u": "/search/label/Angular"}, {"t": "Build Your Own LLM"}];
  var esc = function (s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };
  var ic = function (n) { return '<svg class="dno-icon" aria-hidden="true"><use href="#i-' + n + '"></use></svg>'; };
  var all = function (s, c) { return Array.prototype.slice.call((c || D).querySelectorAll(s)); };
  var get = function (k) { try { return JSON.parse(localStorage.getItem(k)) || []; } catch (e) { return []; } };
  var put = function (k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} };
  var still = W.matchMedia && W.matchMedia('(prefers-reduced-motion: reduce)').matches;

  function start(root) {
    var mark = root.querySelector('[data-dno-series]'); if (!mark) return;
    var S = LIST.filter(function (x) { return x.id === mark.getAttribute('data-dno-series'); })[0]; if (!S) return;
    var here = mark.getAttribute('data-dno-lesson'), key = 'dno-series-' + S.id, n = 0, flat = [];
    S.groups.forEach(function (g) { g.l.forEach(function (l) { l.n = ++n; l.g = g; flat.push(l); }); });
    var cur = flat.filter(function (l) { return l.s === here; })[0];
    D.body.classList.add('is-series');
    all('.dno-sl,.dno-slbar').forEach(function (e) { e.remove(); });
    panel(root, S, cur, flat, key);
    all('.dno-lt', root).forEach(tabs);
    all('.dno-anim', root).forEach(anim);
    all('.dno-chart', root).forEach(chart);
    all('.dno-check', root).forEach(check);
    all('.dno-drill', root).forEach(drill);
  }

  function panel(root, S, cur, flat, key) {
    var layout = root.querySelector('.dno-layout'), col = root.querySelector('.dno-col'), done = get(key), mode = 'all';
    var p = D.createElement('nav'); p.className = 'dno-sl'; p.setAttribute('aria-label', S.title + ' lessons');
    p.innerHTML = '<div class="dno-sl__top"><button class="dno-sl__x" type="button" aria-label="Close lessons">×</button><div class="dno-cs"><button type="button" aria-expanded="false">All courses' + ic('chev') + '</button><ul hidden>' + COURSES.map(function (c) { var in1 = location.pathname === c.u || (c.g || []).some(function (g) { return cur && cur.g.id === g; }); return '<li>' + (c.u ? '<a href="' + c.u + '"' + (in1 ? ' aria-current="true"' : '') + '>' + esc(c.t) + '<small>' + esc(c.n || '') + '</small></a>' : '<span class="off">' + esc(c.t) + '<small>Coming soon</small></span>') + '</li>'; }).join('') + '</ul></div><a class="dno-sl__title" href="' + S.hub + '">' + esc(S.title) + '</a>' +
      '<div class="dno-sl__prog"><span class="dno-sl__bar"><i></i></span><span class="t"></span></div>' +
      '<div class="dno-sl__q">' + ic('search') + '<input type="search" placeholder="Search lessons, e.g. undo" aria-label="Search lessons in this playlist"></div>' +
      '<div class="dno-sl__chips"><button type="button" data-m="all" aria-pressed="true">All</button><button type="button" data-m="must" aria-pressed="false">Must know</button><button type="button" data-m="todo" aria-pressed="false">Not done</button></div></div>' +
      '<div class="dno-sl__list">' + S.groups.map(function (g) {
        return '<details' + (!cur || cur.g === g ? ' open' : '') + '><summary>' + ic('chev') + esc(g.t) + '<small></small></summary><ol>' + g.l.map(function (l) {
          return '<li data-s="' + l.s + '"><a href="' + l.u + '"' + (l === cur ? ' aria-current="page"' : '') + '><b>' + l.n + '</b><span><span class="nm">' + esc(l.t) + '</span></span></a></li>';
        }).join('') + '</ol></details>';
      }).join('') + '<div class="dno-sl__none" hidden>No lesson found. Try another word.</div></div>';
    layout.insertBefore(p, layout.firstChild);
    var cs = p.querySelector('.dno-cs>button'), cu = p.querySelector('.dno-cs ul');
    cs.addEventListener('click', function (e) { e.stopPropagation(); cu.hidden = !cu.hidden; cs.setAttribute('aria-expanded', !cu.hidden); });
    D.addEventListener('click', function (e) { if (!cu.hidden && !cu.contains(e.target)) { cu.hidden = true; cs.setAttribute('aria-expanded', false); } });
    var input = p.querySelector('input'), lis = all('.dno-sl__list li', p), groups = all('details', p), none = p.querySelector('.dno-sl__none');
    var open0 = groups.map(function (g) { return g.open; });

    function paint() {
      var c = flat.filter(function (l) { return done.indexOf(l.s) > -1; }).length;
      p.querySelector('.t').textContent = c + ' of ' + flat.length + ' done'; p.querySelector('.dno-sl__bar i').style.width = c / flat.length * 100 + '%';
      lis.forEach(function (li, i) { var d = done.indexOf(li.dataset.s) > -1; li.classList.toggle('is-done', d); li.querySelector('b').textContent = d ? '✓' : flat[i].n; });
      S.groups.forEach(function (g, i) { groups[i].querySelector('small').textContent = g.l.filter(function (l) { return done.indexOf(l.s) > -1; }).length + '/' + g.l.length; });
      all('.dno-hubg a[data-s]', root).forEach(function (a) { a.classList.toggle('is-done', done.indexOf(a.dataset.s) > -1); });
      var go = root.querySelector('.dno-go'); if (go) { var nx = flat.filter(function (l) { return done.indexOf(l.s) < 0; })[0] || flat[0]; go.href = nx.u; go.textContent = (c ? 'Continue: ' : 'Start: ') + nx.t; }
      if (btn) { var on = done.indexOf(cur.s) > -1; btn.setAttribute('aria-pressed', on); btn.textContent = on ? '✓ Lesson completed' : 'Mark this lesson as completed'; }
    }
    function filter() {
      var q = input.value.trim().toLowerCase(), hits = 0;
      lis.forEach(function (li, i) {
        var l = flat[i], nm = l.t.toLowerCase(), at = q ? nm.indexOf(q) : -1, kw = '';
        if (q && at < 0) kw = l.k.split(' ').filter(function (w) { return w.indexOf(q) === 0; })[0] || (l.k.indexOf(q) > -1 ? q : '');
        var ok = (!q || at > -1 || kw) && (mode === 'all' || (mode === 'must' ? l.m : done.indexOf(l.s) < 0));
        li.hidden = !ok; if (ok) hits++;
        li.querySelector('a>span').innerHTML = '<span class="nm">' + (at > -1 ? esc(l.t.slice(0, at)) + '<mark>' + esc(l.t.substr(at, q.length)) + '</mark>' + esc(l.t.slice(at + q.length)) : esc(l.t)) + '</span>' + (kw ? '<em>about: ' + esc(kw) + '</em>' : '');
      });
      var act = q || mode !== 'all';
      groups.forEach(function (g, i) { var any = g.querySelector('li:not([hidden])'); g.hidden = !any; g.open = act ? true : open0[i]; });
      none.hidden = hits > 0;
    }
    input.addEventListener('input', filter);
    input.addEventListener('keydown', function (e) { if (e.key === 'Enter') { var a = p.querySelector('li:not([hidden]) a'); if (a) a.click(); } if (e.key === 'Escape' && input.value) { input.value = ''; filter(); e.stopPropagation(); } });
    all('[data-m]', p).forEach(function (b) { b.addEventListener('click', function () { mode = b.dataset.m; all('[data-m]', p).forEach(function (x) { x.setAttribute('aria-pressed', x === b); }); filter(); }); });

    var bar = D.createElement('div'); bar.className = 'dno-slbar';
    bar.innerHTML = '<button type="button" aria-expanded="false">' + ic('menu') + 'Lessons</button><span>' + (cur ? cur.n + ' of ' + flat.length + ' · ' + esc(cur.t) : esc(S.title)) + '</span>';
    col.insertBefore(bar, col.firstChild);
    var bb = bar.querySelector('button');
    function show(o) { p.classList.toggle('is-open', o); bb.setAttribute('aria-expanded', o); if (!o) bb.focus(); }
    bb.addEventListener('click', function (e) { e.stopPropagation(); show(true); centre(); p.querySelector('.dno-sl__x').focus(); });
    p.querySelector('.dno-sl__x').addEventListener('click', function () { show(false); });
    D.addEventListener('click', function (e) { if (p.classList.contains('is-open') && !p.contains(e.target)) show(false); });
    D.addEventListener('keydown', function (e) { if (e.key === 'Escape' && p.classList.contains('is-open')) show(false); });

    var btn = root.querySelector('.dno-lnav button');
    if (btn) btn.addEventListener('click', function () { var i = done.indexOf(cur.s); if (i > -1) done.splice(i, 1); else done.push(cur.s); put(key, done); paint(); });
    if (cur) {
      var h = root.querySelector('.dno-article-head h1'), cr = root.querySelector('.dno-crumbs');
      if (h && !root.querySelector('.dno-lbadge')) h.insertAdjacentHTML('beforebegin', '<span class="dno-lbadge">Lesson ' + cur.n + ' of ' + flat.length + ' · ' + esc(cur.g.t) + '</span>');
      if (cr) cr.innerHTML = '<li><a href="/">Home</a></li><li><a href="' + S.hub + '">' + esc(S.title) + '</a></li><li aria-current="page">' + esc(cur.t) + '</li>';
    }
    function centre() { var a = p.querySelector('[aria-current]'), box = p.querySelector('.dno-sl__list'); if (a) box.scrollTop += a.getBoundingClientRect().top - box.getBoundingClientRect().top - box.clientHeight / 3; }
    paint(); centre();
  }

  function anim(f) {
    if (f.classList.contains('js')) return; f.classList.add('js');
    var svg = f.querySelector('svg'), caps = all('li', f), steps = f.getAttribute('data-steps').split(';').map(function (s) { return s.split('>'); });
    var dot = D.createElementNS('http://www.w3.org/2000/svg', 'circle'); dot.setAttribute('r', 9); dot.style.display = 'none'; svg.appendChild(dot);
    var i = -1, playing = false, tm, raf, seen = false, user = false;
    var ctl = D.createElement('div'); ctl.className = 'dno-anim__ctl';
    ctl.innerHTML = '<button type="button" aria-label="Previous step">‹</button><button type="button" class="pl">Play</button><button type="button" aria-label="Next step">›</button><span></span>'; f.appendChild(ctl);
    var b = all('button', ctl);
    function node(id) { return svg.querySelector('[data-n="' + id + '"]'); }
    function mid(g) { return [+g.getAttribute('data-x'), +g.getAttribute('data-y')]; }
    function go(k) {
      clearTimeout(tm); cancelAnimationFrame(raf); i = (k + steps.length) % steps.length;
      all('.on,.err', svg).forEach(function (e) { e.classList.remove('on', 'err'); }); dot.classList.remove('err');
      caps.forEach(function (c, j) { c.classList.toggle('on', j === i); });
      ctl.querySelector('span').textContent = 'Step ' + (i + 1) + ' of ' + steps.length;
      var path = steps[i].map(function (x) { return { id: x.replace('!', ''), err: x.indexOf('!') > -1 }; }), h = 0;
      function light(j) { var g = node(path[j].id); if (g) g.classList.add(path[j].err ? 'err' : 'on'); if (j) { var a = path[j - 1].id, c = path[j].id, l = svg.querySelector('[data-e="' + a + '-' + c + '"],[data-e="' + c + '-' + a + '"]'); if (l) { l.classList.add('on'); if (path[j].err) l.classList.add('err'); } } }
      light(0);
      function finish() { dot.style.display = 'none'; if (playing) tm = setTimeout(function () { go(i + 1); }, Math.max(2200, caps[i].textContent.length * 42)); }
      if (still) { for (var j = 1; j < path.length; j++) light(j); return finish(); }
      function hop() {
        if (h >= path.length - 1) return finish();
        var A = mid(node(path[h].id)), B = mid(node(path[h + 1].id)), t0 = performance.now(); dot.style.display = '';
        if (path[h + 1].err) dot.classList.add('err');
        (function fr(t) { var u = Math.min(1, Math.max(0, (t - t0) / 800)), e = u < .5 ? 2 * u * u : 1 - Math.pow(2 - 2 * u, 2) / 2; dot.setAttribute('cx', A[0] + (B[0] - A[0]) * e); dot.setAttribute('cy', A[1] + (B[1] - A[1]) * e); if (u < 1) raf = requestAnimationFrame(fr); else { h++; light(h); hop(); } })(t0);
      }
      hop();
    }
    function play(o) { playing = o; b[1].textContent = o ? 'Pause' : 'Play'; if (o) go(i < 0 ? 0 : i); else clearTimeout(tm); }
    b[0].onclick = function () { user = true; play(false); go(i - 1); }; b[2].onclick = function () { user = true; play(false); go(i + 1); }; b[1].onclick = function () { user = true; play(!playing); };
    caps[0].classList.add('on'); go(0);
    if ('IntersectionObserver' in W && !still) new IntersectionObserver(function (es) { var v = es[0].isIntersecting; if (v && !seen) { seen = true; play(true); } else if (!v && playing) { play(false); seen = user; } }, { threshold: .45 }).observe(f);
  }

  /* One language choice for the whole site, remembered on this device */
  var NAMES = { csharp: 'C#', java: 'Java', c: 'C', cpp: 'C++', python: 'Python' };
  function pick(l) { all('.dno-lt.js').forEach(function (t) { var has = t.querySelector('.dno-code[data-l="' + l + '"]'); var use = has ? l : 'csharp'; all('.dno-code', t).forEach(function (c) { c.hidden = c.dataset.l !== use; }); all('[role=tab]', t).forEach(function (b) { var on = b.dataset.l === use; b.setAttribute('aria-selected', on); b.tabIndex = on ? 0 : -1; }); }); }
  function tabs(t) {
    if (t.classList.contains('js')) return;
    var codes = all('.dno-code', t); if (codes.length < 2) return; t.classList.add('js');
    var bar = D.createElement('div'); bar.className = 'dno-lt__bar'; bar.setAttribute('role', 'tablist'); bar.setAttribute('aria-label', 'Code language');
    codes.forEach(function (c) { var l = c.querySelector('pre').getAttribute('data-l'); c.dataset.l = l; var b = D.createElement('button'); b.type = 'button'; b.setAttribute('role', 'tab'); b.dataset.l = l; b.textContent = NAMES[l]; bar.appendChild(b); });
    t.insertBefore(bar, t.firstChild);
    bar.addEventListener('click', function (e) { var b = e.target.closest('button'); if (!b) return; var y = t.getBoundingClientRect().top; put('dno-lang', [b.dataset.l]); pick(b.dataset.l); W.scrollBy(0, t.getBoundingClientRect().top - y); });
    bar.addEventListener('keydown', function (e) { var d = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0; if (!d) return; var bs = all('button', bar), n = bs[(bs.indexOf(D.activeElement) + d + bs.length) % bs.length]; n.click(); n.focus(); });
    pick(get('dno-lang')[0] || 'csharp');
  }

  function chart(f) { if (!('IntersectionObserver' in W)) return; f.classList.add('js'); var io = new IntersectionObserver(function (es) { if (es[0].isIntersecting) { f.classList.add('in'); io.disconnect(); } }, { threshold: .2 }); io.observe(f); }

  function check(f) {
    if (f.classList.contains('js')) return; f.classList.add('js'); var ok = +f.getAttribute('data-ok');
    var ex = f.querySelector('.dno-check__ex'); ex.setAttribute('aria-live', 'polite');
    all('li', f).forEach(function (li, i) {
      var b = D.createElement('button'); b.type = 'button'; b.innerHTML = li.innerHTML; li.innerHTML = ''; li.appendChild(b);
      b.onclick = function () { all('li', f).forEach(function (x) { x.classList.remove('no'); }); li.classList.add(i === ok ? 'ok' : 'no'); if (i === ok) f.classList.add('done'); else { b.setAttribute('aria-label', b.textContent + ' (not correct, try again)'); } };
    });
  }

  function drill(f) {
    var bank = all('.dno-bank details', D).map(function (d) { return { q: d.querySelector('summary').textContent, a: d.querySelector('div').innerHTML, g: d.getAttribute('data-g') }; });
    var groups = bank.map(function (x) { return x.g; }).filter(function (g, i, a) { return a.indexOf(g) === i; }), last = -1, t, left;
    f.innerHTML = '<div class="dno-drill__row"><label class="dno-sr" for="dno-dg">Topic</label><select id="dno-dg"><option value="">All topics (' + bank.length + ' questions)</option>' + groups.map(function (g) { return '<option>' + esc(g) + '</option>'; }).join('') + '</select><button type="button" class="dno-btn dno-btn--primary nx">Give me a question</button><span class="dno-drill__t" aria-label="Time left">2:00</span></div><p class="dno-drill__q" aria-live="polite">Your question will appear here. Answer it aloud.</p><button type="button" class="dno-btn dno-btn--ghost sh" hidden>Show a sample answer</button><div class="dno-drill__a" hidden></div>';
    var q = f.querySelector('.dno-drill__q'), a = f.querySelector('.dno-drill__a'), sh = f.querySelector('.sh'), T = f.querySelector('.dno-drill__t');
    function tick() { T.textContent = Math.floor(left / 60) + ':' + String(left % 60).padStart(2, '0'); if (left-- <= 0) { clearInterval(t); T.textContent = 'Time!'; } }
    f.querySelector('.nx').onclick = function () { var g = f.querySelector('select').value, pool = bank.map(function (x, i) { return i; }).filter(function (i) { return (!g || bank[i].g === g) && i !== last; }); last = pool[Math.floor(Math.random() * pool.length)]; q.textContent = bank[last].q; a.hidden = true; sh.hidden = false; this.textContent = 'Next question'; clearInterval(t); left = 120; tick(); t = setInterval(tick, 1000); };
    sh.onclick = function () { a.innerHTML = bank[last].a; a.hidden = false; sh.hidden = true; clearInterval(t); };
  }

  W.DNOSeries = start; if (!W.DNO_NO_SERIES) start(D);
})();
