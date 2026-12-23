/* Menus, search and file filtering. No libraries. */
(function () {
  var nav = document.getElementById('nav');
  var burger = document.querySelector('.burger');

  function closeDrops(except) {
    document.querySelectorAll('.drop.open').forEach(function (d) {
      if (d !== except) {
        d.classList.remove('open');
        d.firstElementChild.setAttribute('aria-expanded', 'false');
      }
    });
  }

  function closeBurger() {
    nav.classList.remove('open');
    burger.setAttribute('aria-expanded', 'false');
  }

  burger.addEventListener('click', function () {
    burger.setAttribute('aria-expanded', String(nav.classList.toggle('open')));
  });

  document.querySelectorAll('.drop > button').forEach(function (b) {
    b.addEventListener('click', function () {
      var d = b.parentElement;
      closeDrops(d);
      b.setAttribute('aria-expanded', String(d.classList.toggle('open')));
    });
  });

  // Choosing a section on the same page closes the menus that cover it.
  nav.addEventListener('click', function (ev) {
    if (ev.target.closest('a')) { closeDrops(); closeBurger(); }
  });

  var q = document.getElementById('q');
  var res = document.getElementById('res');
  var data = null;

  function show() {
    var v = q.value.trim().toLowerCase();
    res.textContent = '';
    res.hidden = v.length < 2;
    if (res.hidden || !data) return;
    var hits = [];
    data.forEach(function (p) {
      var i = p.x.toLowerCase().indexOf(v);
      var inTitle = p.t.toLowerCase().indexOf(v) >= 0;
      if (i >= 0 || inTitle) hits.push({ p: p, i: i, rank: inTitle ? 0 : 1 });
    });
    hits.sort(function (a, b) { return a.rank - b.rank; });
    hits.slice(0, 8).forEach(function (h) {
      var a = document.createElement('a');
      a.href = h.p.u;
      var t = document.createElement('b');
      t.textContent = h.p.t;
      var s = document.createElement('small');
      s.textContent = h.i >= 0 ? h.p.x.substr(Math.max(0, h.i - 30), 90) : '';
      a.append(t, s);
      res.append(a);
    });
    if (!hits.length) res.textContent = 'No results';
  }

  q.addEventListener('input', function () {
    if (data) return show();
    fetch('search.json')
      .then(function (r) { return r.json(); })
      .then(function (d) { data = d; show(); })
      .catch(function () { res.hidden = false; res.textContent = 'Search is unavailable'; });
  });
  q.addEventListener('focus', show);
  q.addEventListener('keydown', function (ev) {
    if (ev.key === 'Enter') {
      var first = res.querySelector('a');
      if (first) location.href = first.href;
    }
  });

  document.addEventListener('click', function (ev) {
    if (!ev.target.closest('.drop')) closeDrops();
    if (!ev.target.closest('.search')) res.hidden = true;
  });
  document.addEventListener('keydown', function (ev) {
    if (ev.key === 'Escape') { closeDrops(); closeBurger(); res.hidden = true; }
  });

  var filter = document.querySelector('.filter');
  if (filter) {
    filter.addEventListener('input', function () {
      var v = filter.value.trim().toLowerCase();
      document.querySelectorAll('main section').forEach(function (sec) {
        var any = false;
        sec.querySelectorAll('li').forEach(function (li) {
          li.hidden = li.textContent.toLowerCase().indexOf(v) < 0;
          if (!li.hidden) any = true;
        });
        sec.hidden = !any;
      });
    });
  }
})();
