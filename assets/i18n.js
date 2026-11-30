/* QZero i18n: tiny runtime used by the static design preview.
   Keys and JSON files are the same ones Transloco will load in the Angular app, so nothing here is thrown away. */
(function () {
  var KEY = 'qz-lang', DICT = window.QZ_I18N || {};
  function stored() { try { return localStorage.getItem(KEY); } catch (e) { return null; } }
  function initial() {
    var q = new URLSearchParams(location.search).get('lang');
    if (q === 'ar' || q === 'en') return q;
    var s = stored(); if (s === 'ar' || s === 'en') return s;
    return (navigator.language || 'ar').toLowerCase().indexOf('en') === 0 ? 'en' : 'ar';
  }
  var lang = initial();
  /* Arabic text with Latin numbers: wrap every number (with its #, +, %, :, / marks) in a left-to-right isolate so "#07" stays "#07" and "+10" stays "+10". */
  var NUM = /([#+]?\d[\d.,:\/%+\-]*)/g;
  function isolateNumbers(s) {
    return s.split(/(<[^>]*>)/).map(function (part) { return part.charAt(0) === '<' ? part : part.replace(NUM, '\u2066$1\u2069'); }).join('');
  }
  function t(key, vars) {
    var s = DICT[lang] && DICT[lang][key];
    if (s == null) s = (DICT.ar && DICT.ar[key]) || key;
    if (vars) s = s.replace(/\{(\w+)\}/g, function (_, k) { return vars[k] != null ? vars[k] : ''; });
    return lang === 'ar' ? isolateNumbers(s) : s;
  }
  function apply() {
    var root = document.documentElement;
    root.lang = lang; root.dir = lang === 'ar' ? 'rtl' : 'ltr';
    document.querySelectorAll('[data-i18n]').forEach(function (el) { el.textContent = t(el.getAttribute('data-i18n')); });
    document.querySelectorAll('[data-i18n-html]').forEach(function (el) { el.innerHTML = t(el.getAttribute('data-i18n-html')); });
    document.querySelectorAll('[data-i18n-attr]').forEach(function (el) {
      el.getAttribute('data-i18n-attr').split(';').forEach(function (p) {
        var kv = p.split('='); if (kv.length === 2) el.setAttribute(kv[0].trim(), t(kv[1].trim()));
      });
    });
    document.querySelectorAll('[data-lang-toggle]').forEach(function (b) {
      b.setAttribute('lang', lang === 'ar' ? 'en' : 'ar');          /* the button text is in the OTHER language */
      b.textContent = lang === 'ar' ? 'English' : 'عربي';
      b.setAttribute('aria-label', t('common.switchLang'));
    });
    document.dispatchEvent(new CustomEvent('qz:lang', { detail: { lang: lang } }));
  }
  function set(l) { lang = l; try { localStorage.setItem(KEY, l); } catch (e) {} apply(); }
  document.addEventListener('click', function (e) {
    var b = e.target.closest && e.target.closest('[data-lang-toggle]');
    if (b) set(lang === 'ar' ? 'en' : 'ar');
  });
  window.QZ = { t: t, lang: function () { return lang; }, set: set };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', apply); else apply();
})();
