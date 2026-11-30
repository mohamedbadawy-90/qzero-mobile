/* Colour themes: a dropdown picks one of the palettes in src/palettes.css (data-palette on <html>).
   Saved in localStorage; ?palette= wins. Flutter equivalent: a ThemeData built from the same token table (docs/FLUTTER-HANDOFF.md). */
(function () {
  var KEY = 'qz-palette', root = document.documentElement;
  var LIST = ['royal', 'ocean', 'rose', 'emerald', 'violet', 'sunset', 'graphite'];
  var SW = { royal: '#2B4BE0', ocean: '#096AB3', rose: '#C52049', emerald: '#0D7351', violet: '#6826D9', sunset: '#AB470D', graphite: '#5A687C' };
  function stored() { try { return localStorage.getItem(KEY); } catch (e) { return null; } }
  var q = new URLSearchParams(location.search).get('palette');
  /* No explicit choice yet: start on Royal (the vivid blue of the reference), in light and dark. A tap or ?palette= makes the choice explicit. */
  var explicit = LIST.indexOf(q) > -1 || LIST.indexOf(stored()) > -1;
  function osDark() { return !!(window.matchMedia && matchMedia('(prefers-color-scheme: dark)').matches); }
  function isDark() { var t = root.getAttribute('data-theme'); return t === 'dark' || (t !== 'light' && osDark()); }
  var cur = LIST.indexOf(q) > -1 ? q : (LIST.indexOf(stored()) > -1 ? stored() : 'royal');
  root.setAttribute('data-palette', cur);
  function name(k) { return window.QZ ? window.QZ.t('pal.' + k) : k; }
  function fill(sel) {
    if (!sel.options.length) LIST.forEach(function (k) { var o = document.createElement('option'); o.value = k; o.setAttribute('data-i18n', 'pal.' + k); sel.appendChild(o); });
    [].forEach.call(sel.options, function (o) { o.textContent = name(o.value); });
    sel.value = cur;
  }
  function dots() {
    document.querySelectorAll('[data-palette-dot]').forEach(function (d) { d.style.background = SW[cur]; });
    document.querySelectorAll('[data-palette-name]').forEach(function (n) { n.textContent = name(cur); });
    document.querySelectorAll('[data-palette-pick]').forEach(function (b) { b.setAttribute('aria-pressed', String(b.getAttribute('data-palette-pick') === cur)); b.setAttribute('aria-label', name(b.getAttribute('data-palette-pick'))); });
  }
  document.addEventListener('click', function (e) { var b = e.target.closest && e.target.closest('[data-palette-pick]'); if (b) set(b.getAttribute('data-palette-pick')); });
  function sync() { document.querySelectorAll('select[data-palette-select]').forEach(function (s) { fill(s); }); dots(); if (window.QZStyle) styleSync(); }
  function set(v) {
    if (LIST.indexOf(v) < 0) return; cur = v; explicit = true; try { localStorage.setItem(KEY, v); } catch (e) {}
    root.setAttribute('data-palette', v); sync(); document.dispatchEvent(new CustomEvent('qz:palette', { detail: { palette: v } }));
  }
  document.addEventListener('change', function (e) { var s = e.target.closest && e.target.closest('select[data-palette-select]'); if (s) set(s.value); });
  document.addEventListener('qz:lang', sync);
  document.addEventListener('qz:theme', function () { if (explicit) return; cur = 'royal'; root.setAttribute('data-palette', cur); sync(); });
  function floating() {
    if (!document.body.classList.contains('app') || document.querySelector('.pal-float')) return;
    var d = document.createElement('div'); d.className = 'pal-float';
    d.innerHTML = '<div class="pal-dots" role="group">' + LIST.map(function (k) { return '<button type="button" class="swatch" data-palette-pick="' + k + '" aria-pressed="false"><i style="background:' + SW[k] + '"></i></button>'; }).join('') + '</div><div class="seg-mini" role="group"><button type="button" data-mode-pick="auto" aria-pressed="false"></button><button type="button" data-mode-pick="light" aria-pressed="false"></button><button type="button" data-mode-pick="dark" aria-pressed="false"></button></div><div class="seg-mini" role="group"><button type="button" data-style-pick="glass" aria-pressed="false"></button><button type="button" data-style-pick="flat" aria-pressed="false"></button></div>';
    document.body.appendChild(d);
    sync();
    d.querySelectorAll('[data-palette-pick]').forEach(function (b) { b.setAttribute('aria-label', name(b.getAttribute('data-palette-pick'))); });
  }
  /* Style: glass (default) or flat solid colours. ?style= wins; saved in localStorage 'qz-style'. */
  var SKEY = 'qz-style', sq = new URLSearchParams(location.search).get('style'), ss = null;
  try { ss = localStorage.getItem(SKEY); } catch (e) {}
  var style = (sq === 'glass' || sq === 'flat') ? sq : ((ss === 'glass' || ss === 'flat') ? ss : 'glass');
  root.setAttribute('data-style', style);
  function setStyle(v) {
    if (v !== 'glass' && v !== 'flat') return; style = v; try { localStorage.setItem(SKEY, v); } catch (e) {}
    root.setAttribute('data-style', v); styleSync(); document.dispatchEvent(new CustomEvent('qz:style', { detail: { style: v } }));
  }
  function styleSync() {
    document.querySelectorAll('input[data-style-set]').forEach(function (i) { i.checked = i.getAttribute('data-style-set') === style; });
    document.querySelectorAll('[data-style-pick]').forEach(function (b) { var v = b.getAttribute('data-style-pick'); b.setAttribute('aria-pressed', String(v === style)); b.textContent = window.QZ ? window.QZ.t('ap.' + v) : v; });
    document.querySelectorAll('select[data-style-select]').forEach(function (s) {
      [].forEach.call(s.options, function (o) { o.textContent = window.QZ ? window.QZ.t('ap.' + o.value) : o.value; }); s.value = style;
    });
  }
  document.addEventListener('click', function (e) { var b = e.target.closest && e.target.closest('[data-style-pick]'); if (b) setStyle(b.getAttribute('data-style-pick')); });
  document.addEventListener('change', function (e) {
    var i = e.target.closest && e.target.closest('input[data-style-set]'); if (i) setStyle(i.getAttribute('data-style-set'));
    var s = e.target.closest && e.target.closest('select[data-style-select]'); if (s) setStyle(s.value);
  });
  document.addEventListener('qz:lang', styleSync);
  window.QZStyle = { get: function () { return style; }, set: setStyle };
  window.QZPalette = { get: function () { return cur; }, set: set, list: LIST };
  function ready() { floating(); sync(); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', ready); else ready();
})();
