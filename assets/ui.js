/* Small shared behaviours. Angular equivalents: a toggle directive and (cdk) a11y utilities. */
(function () {
  document.addEventListener('click', function (e) {
    var btn = e.target.closest && e.target.closest('[data-toggle]');
    if (!btn) return;
    var target = document.getElementById(btn.getAttribute('aria-controls'));
    var open = btn.getAttribute('aria-expanded') === 'true';
    btn.setAttribute('aria-expanded', String(!open));
    if (target) target.hidden = open;
  });
  document.addEventListener('keydown', function (e) {
    if (e.key !== 'Escape') return;
    document.querySelectorAll('[data-toggle][aria-expanded="true"]').forEach(function (b) {
      b.setAttribute('aria-expanded', 'false');
      var t = document.getElementById(b.getAttribute('aria-controls')); if (t) t.hidden = true; b.focus();
    });
  });
})();
