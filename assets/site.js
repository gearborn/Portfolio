(function () {
  var b = document.querySelector('.menu'), n = document.getElementById('nav');
  function set(open) {
    n.classList.toggle('open', open);
    b.setAttribute('aria-expanded', open);
    b.textContent = open ? 'Close' : 'Menu';
  }
  b.addEventListener('click', function () { set(!n.classList.contains('open')); });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && n.classList.contains('open')) { set(false); b.focus(); }
  });

  // Home credits: the artwork follows the title being pointed at or focused.
  var stills = document.querySelectorAll('.stills img');
  document.querySelectorAll('[data-still]').forEach(function (a) {
    function show() { stills.forEach(function (s, i) { s.classList.toggle('on', i === +a.dataset.still); }); }
    a.addEventListener('pointerenter', show);
    a.addEventListener('focus', show);
  });

  var c = document.querySelector('[data-copy]');
  if (c && navigator.clipboard) {
    c.hidden = false;
    c.addEventListener('click', function () {
      navigator.clipboard.writeText(c.dataset.copy).then(
        function () { c.textContent = 'Copied'; },
        function () { c.textContent = 'Select the address to copy it'; });
      setTimeout(function () { c.textContent = 'Copy address'; }, 2500);
    });
  }
})();
