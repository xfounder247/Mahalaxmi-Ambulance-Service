(function () {
  var btn = document.querySelector('.menu'), nav = document.querySelector('.nav');
  if (btn) btn.addEventListener('click', function () {
    var open = nav.classList.toggle('open');
    btn.setAttribute('aria-expanded', open);
  });
  var f = document.getElementById('bookform');
  if (!f) return;
  f.addEventListener('submit', function (e) {
    e.preventDefault();
    var d = new FormData(f), g = function (k) { return (d.get(k) || '').toString().trim(); };
    var err = f.querySelector('.err');
    if (!g('name') || !g('phone') || !g('service') || !g('pickup')) { err.hidden = false; return; }
    err.hidden = true;
    var lines = ['Ambulance / service booking request',
      'Name: ' + g('name'), 'Mobile: ' + g('phone'), 'Service: ' + g('service'),
      'Pickup: ' + g('pickup')];
    if (g('drop')) lines.push('Drop: ' + g('drop'));
    if (g('note')) lines.push('Patient condition: ' + g('note'));
    window.open('https://wa.me/' + f.dataset.wa + '?text=' + encodeURIComponent(lines.join('\n')), '_blank', 'noopener');
  });
})();
