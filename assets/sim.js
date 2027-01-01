(function () {
  var __box = function (m) { var t = document.getElementById('tree'); if (t) t.innerHTML = '<p style="padding:1rem;color:#e0a06b">Simulateur : ' + m + '</p>'; };
  window.addEventListener('error', function (e) { __box(String(e.message || e)); });
  try {
  var el = document.getElementById('sim-data');
  if (!el) return;
  var D = JSON.parse(el.textContent), I = D.i18n;
  var $ = function (id) { return document.getElementById(id); };
  var KEY = 'sim-' + D.slug;
  var nT = D.titles.length;
  // état : level, resp, t[i] niveaux de titre, s[i][j] niveaux de compétence
  var S = { level: 50, resp: 25, t: [], s: [], sel: [0, -1] };
  D.titles.forEach(function (ti) { S.t.push(0); S.s.push(ti.skills.map(function () { return 0; })); });

  function skillCap(i) { return Math.min(7, Math.floor(S.t[i] / 2)); }
  function unlocked(i) { return S.resp >= D.titles[i].unlock; }
  function total() { return S.level + S.resp + D.bonus; }
  function spent() {
    var n = 0;
    S.t.forEach(function (v, i) { n += v; S.s[i].forEach(function (x) { n += x; }); });
    return n;
  }
  function free() { return total() - spent(); }

  // cohérence après changement de niveau / respect / retrait
  function normalize() {
    for (var i = 0; i < nT; i++) {
      if (!unlocked(i)) S.t[i] = 0;
      for (var j = 0; j < S.s[i].length; j++) S.s[i][j] = Math.min(S.s[i][j], skillCap(i));
    }
    // trop de points dépensés : on retire depuis la fin
    var guard = 500;
    while (free() < 0 && guard--) {
      var done = false;
      for (var i = nT - 1; i >= 0 && !done; i--) {
        for (var j = S.s[i].length - 1; j >= 0 && !done; j--) if (S.s[i][j] > 0) { S.s[i][j]--; done = true; }
        if (!done && S.t[i] > 0) { S.t[i]--; done = true; for (var j2 = 0; j2 < S.s[i].length; j2++) S.s[i][j2] = Math.min(S.s[i][j2], skillCap(i)); }
      }
      if (!done) break;
    }
  }

  function fmt(v) { return String(v).replace('.', D.dec); }
  function valuesAt(node, lvl) {
    return node.rows.map(function (r) { return r.const ? r.vals[0] : r.vals[Math.min(lvl, r.vals.length) - 1]; });
  }
  // remplace chaque "a → b" par la valeur du niveau courant (ligne dont le max = b)
  function descAt(node, lvl) {
    var txt = node.desc;
    if (lvl < 1) return md(txt);
    var evo = node.rows.filter(function (r) { return !r.const; });
    txt = txt.replace(/\*\*([\d.,]+) → ([\d.,]+)\*\*/g, function (m, a, b) {
      var bn = parseFloat(b.replace(',', '.')), row = null;
      evo.forEach(function (r) { if (!row && parseFloat(r.vals[r.vals.length - 1]) === bn) row = r; });
      if (!row) return '**' + a + ' → ' + b + '**';
      return '**' + fmt(row.vals[Math.min(lvl, row.vals.length) - 1]) + '**';
    });
    return md(txt);
  }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function md(s) { return esc(s).replace(/\*\*(.+?)\*\*/g, '<b>$1</b>'); }

  function nodeHtml(kind, i, j, node, lvl, max, locked, lockTxt) {
    var sel = S.sel[0] === i && S.sel[1] === j;
    return '<button type="button" class="node ' + kind + (sel ? ' sel' : '') + (locked ? ' lock' : '') + (lvl > 0 ? ' on' : '') +
      '" data-i="' + i + '" data-j="' + j + '" title="' + esc(node.name) + '">' +
      '<span class="ring"><img src="' + node.icon + '" alt="" referrerpolicy="no-referrer" onerror="this.classList.add(\'broken\')"></span>' +
      '<em>' + lvl + '/' + max + '</em><span class="nm">' + esc(node.name) + (locked ? '<small>' + lockTxt + '</small>' : '') + '</span></button>';
  }

  function render() {
    var h = '';
    D.titles.forEach(function (ti, i) {
      var lockT = !unlocked(i);
      h += '<div class="grp' + (lockT ? ' glock' : '') + '"><div class="tcol">' +
        nodeHtml('title', i, -1, ti, S.t[i], 15, lockT, I.sim_locked_r.replace('{r}', 'R' + ti.unlock)) + '</div><div class="scol">';
      ti.skills.forEach(function (k, j) {
        var lockS = lockT || S.t[i] < 2;
        h += nodeHtml('skill', i, j, k, S.s[i][j], 7, lockS, lockT ? '' : I.sim_locked_t);
      });
      h += '</div></div>';
    });
    $('tree').innerHTML = h;
    $('v-level').textContent = S.level; $('v-resp').textContent = S.resp;
    $('s-level').value = S.level; $('s-resp').value = S.resp;
    $('v-free').textContent = free();
    $('v-of').textContent = (total() - free()) + ' ' + I.sim_of + ' ' + total() + ' ';
    $('v-free').parentNode.classList.toggle('zero', free() === 0);
    panel();
    save();
    window.rtwBuild = { t: S.t.slice(), s: S.s.map(function (a) { return a.slice(); }), free: free(), spent: spent(), open: D.titles.map(function (t, i) { return unlocked(i); }) };
    document.dispatchEvent(new CustomEvent('rtw-build', { detail: window.rtwBuild }));
  }

  function panel() {
    var i = S.sel[0], j = S.sel[1], ti = D.titles[i];
    var isT = j < 0, node = isT ? ti : ti.skills[j], lvl = isT ? S.t[i] : S.s[i][j], max = isT ? 15 : 7;
    var locked = isT ? !unlocked(i) : (!unlocked(i) || S.t[i] < 2);
    var cap = isT ? 15 : skillCap(i);
    var head = '<div class="ph2"><img src="' + node.icon + '" alt="" referrerpolicy="no-referrer" onerror="this.classList.add(\'broken\')"><div><h3>' + esc(node.name) +
      '</h3><span class="tag">' + (isT ? I.sim_title : I.sim_skill) + '</span>' + (node.rounds ? ' <span class="tag">' + I.rounds + ' ' + esc(node.rounds) + '</span>' : '') + '</div></div>';
    var body = '<p class="lv2">' + I.sim_lv + ' <b>' + lvl + '</b> / ' + max + '</p>';
    body += '<p class="cur"><small>' + (lvl > 0 ? I.sim_current : '') + '</small>' + descAt(node, lvl) + '</p>';
    if (isT && node.eff.length) {
      body += '<div class="eff' + (lvl >= 15 ? ' active' : '') + '"><small>' + I.effect15 + '</small>' + node.eff.map(function (e) { return '<div>' + md(e) + '</div>'; }).join('') + '</div>';
    }
    var ctl = '<div class="ctl"><button type="button" data-a="m" ' + (lvl <= 0 ? 'disabled' : '') + '>−</button><button type="button" data-a="p" ' +
      ((locked || lvl >= cap || free() <= 0) ? 'disabled' : '') + '>+</button><button type="button" data-a="max" ' + ((locked || lvl >= cap || free() <= 0) ? 'disabled' : '') + '>' + I.sim_max + '</button><button type="button" data-a="clr" ' + (lvl <= 0 ? 'disabled' : '') + '>' + I.sim_clear + '</button></div>';
    var note = locked ? '<p class="lk">' + (!unlocked(i) ? I.sim_locked_r.replace('{r}', 'R' + ti.unlock) : I.sim_locked_t) + '</p>' : '';
    $('panel').innerHTML = head + body + note + ctl;
  }

  function change(a) {
    var i = S.sel[0], j = S.sel[1], isT = j < 0;
    var lvl = isT ? S.t[i] : S.s[i][j];
    var locked = isT ? !unlocked(i) : (!unlocked(i) || S.t[i] < 2);
    var cap = isT ? 15 : skillCap(i);
    if (a === 'p' && !locked && lvl < cap && free() > 0) lvl++;
    else if (a === 'm' && lvl > 0) lvl--;
    else if (a === 'max' && !locked) lvl = Math.min(cap, lvl + Math.max(0, free()));
    else if (a === 'clr') lvl = 0;
    if (isT) { S.t[i] = lvl; for (var q = 0; q < S.s[i].length; q++) S.s[i][q] = Math.min(S.s[i][q], skillCap(i)); }
    else S.s[i][j] = lvl;
    normalize(); render();
  }

  // ----- sauvegarde, lien
  function encode() {
    return 'l=' + S.level + '&r=' + S.resp + '&t=' + S.t.join(',') + '&s=' + S.s.map(function (x) { return x.join('.'); }).join(',');
  }
  function decode(str) {
    var p = {}; str.replace(/^#/, '').split('&').forEach(function (kv) { var a = kv.split('='); p[a[0]] = a[1]; });
    if (!p.l) return false;
    var l = parseInt(p.l, 10), r = parseInt(p.r, 10);
    if (isNaN(l) || isNaN(r)) return false;
    S.level = Math.max(1, Math.min(50, l)); S.resp = Math.max(0, Math.min(25, r));
    var t = (p.t || '').split(','), s = (p.s || '').split(',');
    for (var i = 0; i < nT; i++) {
      S.t[i] = Math.max(0, Math.min(15, parseInt(t[i], 10) || 0));
      var ss = (s[i] || '').split('.');
      for (var j = 0; j < S.s[i].length; j++) S.s[i][j] = Math.max(0, Math.min(7, parseInt(ss[j], 10) || 0));
    }
    return true;
  }
  function save() { try { localStorage.setItem(KEY, encode()); } catch (e) {} }
  function load() {
    if (location.hash && decode(location.hash)) return;
    try { var v = localStorage.getItem(KEY); if (v) decode(v); } catch (e) {}
  }

  // ----- événements
  $('tree').addEventListener('click', function (e) {
    var b = e.target.closest('.node'); if (!b) return;
    var i = +b.dataset.i, j = +b.dataset.j;
    if (S.sel[0] === i && S.sel[1] === j) change('p'); // second clic = +1
    else { S.sel = [i, j]; render(); }
  });
  $('tree').addEventListener('contextmenu', function (e) {
    var b = e.target.closest('.node'); if (!b) return; e.preventDefault();
    S.sel = [+b.dataset.i, +b.dataset.j]; change('m');
  });
  $('panel').addEventListener('click', function (e) { var b = e.target.closest('button[data-a]'); if (b && !b.disabled) change(b.dataset.a); });
  $('s-level').addEventListener('input', function () { S.level = +this.value; normalize(); render(); });
  $('s-resp').addEventListener('input', function () { S.resp = +this.value; normalize(); render(); });
  $('b-reset').addEventListener('click', function () {
    S.t = S.t.map(function () { return 0; }); S.s = S.s.map(function (a) { return a.map(function () { return 0; }); }); render();
  });
  $('b-copy').addEventListener('click', function () {
    var url = location.href.split('#')[0] + '#' + encode(), btn = this, old = btn.textContent;
    function ok() { btn.textContent = I.sim_copied; setTimeout(function () { btn.textContent = old; }, 1500); }
    try { history.replaceState(null, '', '#' + encode()); } catch (e) {}
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(url).then(ok, function () { window.prompt('', url); });
    else window.prompt('', url);
  });

  document.querySelectorAll('.bload').forEach(function (b) {
    b.addEventListener('click', function () {
      if (!decode(b.dataset.b)) return;
      var o = $('vs-own'); if (o) { o.value = b.dataset.own; }
      normalize(); render(); $('sim').scrollIntoView();
    });
  });

  var bc = $('bcmd');
  if (bc) {
    bc.addEventListener('input', function () {
      var c = +bc.value;
      if (!(c > 0) || c > 200) return;
      document.querySelectorAll('.troops b[data-k]').forEach(function (b) {
        b.textContent = Math.round(c * b.dataset.k).toLocaleString(document.documentElement.lang);
      });
    });
  }

  load(); normalize(); render();
  } catch (err) { __box(String(err && err.message || err)); }
})();
