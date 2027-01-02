(function () {
  var list = document.getElementById('list');
  if (!list) return;
  var cards = Array.prototype.slice.call(list.children);
  var q = document.getElementById('q');
  var selects = Array.prototype.slice.call(document.querySelectorAll('select[data-filter]'));
  var count = document.getElementById('count');
  var none = document.getElementById('none');
  function apply() {
    var term = (q.value || '').trim().toLowerCase();
    var shown = 0;
    cards.forEach(function (c) {
      var ok = !term || (c.dataset.name || '').indexOf(term) !== -1;
      selects.forEach(function (s) {
        if (!ok || !s.value) return;
        var v = c.dataset[s.dataset.filter] || '';
        if (s.dataset.filter === 'tier' || s.dataset.filter === 'rank' || s.dataset.filter === 'slot' || s.dataset.filter === 'rarity' || s.dataset.filter === 'role' || s.dataset.filter === 'side') ok = v === s.value;
        else if (s.dataset.filter === 'type' || (s.dataset.filter === 'race' && s.value.length > 1)) ok = v.split(',').indexOf(s.value) !== -1;
        else ok = v.indexOf(s.value) !== -1;
      });
      c.hidden = !ok;
      if (ok) shown++;
    });
    count.textContent = shown + ' ' + count.dataset.label;
    none.hidden = shown !== 0;
  }
  var sort = document.getElementById('sort');
  if (sort) sort.addEventListener('change', function () {
    var k = sort.value;
    (k ? cards.slice().sort(function (a, b) { return a.dataset[k] - b.dataset[k]; }) : cards).forEach(function (c) { list.appendChild(c); });
    list.dataset.sort = k;
  });
  q.addEventListener('input', apply);
  selects.forEach(function (s) { s.addEventListener('change', apply); });
  apply();
})();
