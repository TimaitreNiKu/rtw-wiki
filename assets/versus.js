/* Bloc « Affronter » : verdict Faible / Moyen / Fort selon le build du simulateur. */
(function () {
  var el = document.getElementById('vs-data');
  if (!el) return;
  var V = JSON.parse(el.textContent), I = V.i18n, $ = function (id) { return document.getElementById(id); };
  var KEY = 'vs-' + V.slug, LIM = 20, build = null;
  function gear() { return +$('vs-gear').value; }
  // m = [sans, avec équipement] × 2 armées × (adversaires × 2 armées) × [base, 12 talents] ; valeurs en points de % d'armée restante
  function row(opp) { return V.m[gear()][+$('vs-own').value][opp * 2 + (+$('vs-army').value)]; }
  function feats(b) {
    var x = [];
    b.t.forEach(function (t, i) { x.push(t / 15); b.s[i].forEach(function (s) { x.push(s / 7); }); });
    return x;
  }
  function score(r, x) { var s = r[0]; x.forEach(function (v, i) { s += v * r[i + 1]; }); return Math.max(-100, Math.min(100, s)); }
  function cls(s) { return s >= LIM ? 'fort' : s <= -LIM ? 'faible' : 'moyen'; }
  // talent à monter : le plus de gain par point parmi ceux encore accessibles
  function tip(r) {
    if (build.free <= 0) return null;
    var best = null;
    build.t.forEach(function (t, i) {
      if (build.open[i] && t < 15) test(r[1 + i * 3] / 15, V.names[i * 3]);
      build.s[i].forEach(function (s, j) { if (build.open[i] && s < Math.min(7, Math.floor(t / 2))) test(r[2 + i * 3 + j] / 7, V.names[i * 3 + 1 + j]); });
    });
    function test(g, n) { if (g > 0.15 && (!best || g > best.g)) best = { g: g, n: n }; }
    return best;
  }
  function draw() {
    if (!build) return;
    var o = $('vs-opp').value, box = $('vs-out');
    try { localStorage.setItem(KEY, [o, $('vs-own').value, $('vs-army').value, $('vs-gear').value].join('|')); } catch (e) {}
    $('vs-own-note').textContent = +$('vs-own').value ? I.vs_oath : V.armies[gear()][V.self];
    $('vs-gear-note').textContent = gear() ? I.vs_g1n : I.vs_g0n;
    $('vs-gbox').hidden = !gear();
    document.querySelectorAll('.vsgear').forEach(function (g) { g.hidden = g.dataset.own !== $('vs-own').value; });
    if (o === '') { box.className = 'vsout'; box.innerHTML = '<p class="vsmsg">' + I.vs_pick + '</p>'; $('vs-army-note').textContent = ''; return; }
    $('vs-army-note').textContent = +$('vs-army').value ? I.vs_oath : V.armies[gear()][o];
    if (!build.spent) { box.className = 'vsout'; box.innerHTML = '<p class="vsmsg">' + I.vs_empty + '</p>'; return; }
    var r = row(+o), s = Math.round(score(r, feats(build))), c = cls(s), name = $('vs-opp').selectedOptions[0].textContent, t = tip(r);
    box.className = 'vsout ' + c;
    box.innerHTML = '<p class="vsv">' + I['vs_' + c] + '</p><div class="vsbar"><i style="left:' + ((s + 100) / 2) + '%"></i></div><div class="vsends"><span>' + I.vs_faible + '</span><span>' + I.vs_moyen + '</span><span>' + I.vs_fort + '</span></div>' +
      '<p class="vsmsg"></p>' + (build.free > 0 ? '<p class="vstip"></p>' : '');
    box.querySelector('.vsmsg').textContent = I['vs_msg_' + (Math.abs(s) < 4 ? 'even' : s > 0 ? 'up' : 'down')].replace('{o}', name).replace('{n}', Math.abs(s));
    if (build.free > 0) box.querySelector('.vstip').textContent = t ? I.vs_tip.replace('{f}', build.free).replace('{t}', t.n) : I.vs_left.replace('{f}', build.free);
  }
  document.addEventListener('rtw-build', function (e) { build = e.detail; draw(); });
  ['vs-opp', 'vs-own', 'vs-army', 'vs-gear'].forEach(function (id) { $(id).addEventListener('change', draw); });
  try { var v = (localStorage.getItem(KEY) || '').split('|'); if (v.length >= 3) { $('vs-opp').value = v[0]; $('vs-own').value = v[1]; $('vs-army').value = v[2]; if (v[3]) $('vs-gear').value = v[3]; } } catch (e) {}
  if ($('vs-opp').selectedIndex < 0) $('vs-opp').value = '';
  if (window.rtwBuild) { build = window.rtwBuild; draw(); }
})();
