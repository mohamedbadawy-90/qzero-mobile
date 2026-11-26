/* Small behaviours for the mobile preview: OTP boxes, live countdown, simple toggles. Flutter equivalents are widgets. */
(function () {
  // OTP: move forward as digits are typed, back on Backspace, and accept a pasted code.
  document.querySelectorAll('.otp').forEach(function (g) {
    var boxes = [].slice.call(g.querySelectorAll('input'));
    boxes.forEach(function (b, i) {
      b.addEventListener('input', function () { b.value = b.value.replace(/\D/g, '').slice(-1); if (b.value && boxes[i + 1]) boxes[i + 1].focus(); });
      b.addEventListener('keydown', function (e) { if (e.key === 'Backspace' && !b.value && boxes[i - 1]) boxes[i - 1].focus(); });
      b.addEventListener('paste', function (e) {
        var d = (e.clipboardData.getData('text') || '').replace(/\D/g, '').slice(0, boxes.length); if (!d) return; e.preventDefault();
        boxes.forEach(function (x, j) { x.value = d[j] || ''; }); (boxes[Math.min(d.length, boxes.length - 1)]).focus();
      });
    });
  });
  // Countdown (code screen): data-countdown="seconds"
  document.querySelectorAll('[data-countdown]').forEach(function (el) {
    var s = parseInt(el.getAttribute('data-countdown'), 10);
    function fmt() { var m = Math.floor(s / 60), r = s % 60; el.textContent = m + ':' + (r < 10 ? '0' : '') + r; }
    fmt(); setInterval(function () { if (s > 0) { s--; fmt(); } }, 1000);
  });
})();
