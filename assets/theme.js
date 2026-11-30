/* Theme: 'auto' follows the device, 'light' and 'dark' force it. ?theme= wins over the saved choice.
   In Flutter this is ThemeMode.system / light / dark. */
(function () {
  var KEY = 'qz-theme', root = document.documentElement;
  function stored() { try { return localStorage.getItem(KEY); } catch (e) { return null; } }
  var q = new URLSearchParams(location.search).get('theme');
  var cur = (q === 'light' || q === 'dark' || q === 'auto') ? q : (stored() || 'auto');
  function apply(v) { if (v === 'light' || v === 'dark') root.setAttribute('data-theme', v); else root.removeAttribute('data-theme'); }
  function isDark() { return cur === 'dark' || (cur === 'auto' && window.matchMedia && matchMedia('(prefers-color-scheme: dark)').matches); }
  function sync() {
    document.querySelectorAll('input[data-theme-set]').forEach(function (i) { i.checked = i.getAttribute('data-theme-set') === cur; });
    document.querySelectorAll('[data-mode-pick]').forEach(function (b) { var v = b.getAttribute('data-mode-pick'); b.setAttribute('aria-pressed', String(v === cur)); b.textContent = window.QZ ? window.QZ.t('ap.' + v) : v; });
    document.querySelectorAll('[data-theme-toggle]').forEach(function (b) { b.setAttribute('aria-pressed', String(isDark())); });
  }
  function set(v) { cur = v; try { localStorage.setItem(KEY, v); } catch (e) {} apply(v); sync(); document.dispatchEvent(new CustomEvent('qz:theme', { detail: { theme: v } })); }
  apply(cur);
  document.addEventListener('change', function (e) { var i = e.target.closest && e.target.closest('input[data-theme-set]'); if (i) set(i.getAttribute('data-theme-set')); });
  document.addEventListener('click', function (e) { var m = e.target.closest && e.target.closest('[data-mode-pick]'); if (m) { set(m.getAttribute('data-mode-pick')); return; } var b = e.target.closest && e.target.closest('[data-theme-toggle]'); if (b) set(isDark() ? 'light' : 'dark'); });
  document.addEventListener('qz:lang', sync);
  window.QZTheme = { get: function () { return cur; }, set: set, isDark: isDark };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', sync); else sync();
})();
