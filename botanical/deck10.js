/* Ketel One Botanical · 10 telas — idioma PT/EN, abas das peças (render · engenharia · 3D/AR) e QR codes */
(function () {
  var root = document.documentElement;
  function idioma(l) {
    root.dataset.lang = l; root.lang = l === 'en' ? 'en' : 'pt-BR';
    try { localStorage.setItem('ko-lang', l); } catch (e) {}
  }
  document.getElementById('lang').addEventListener('click', function (e) {
    e.stopPropagation(); idioma(root.dataset.lang === 'en' ? 'pt' : 'en');
  });
  function qr(el) {
    if (el.dataset.ok || typeof qrcode === 'undefined') return;
    var q = qrcode(0, 'M'); q.addData(el.dataset.url); q.make();
    el.innerHTML = q.createSvgTag({ cellSize: 6, margin: 0, scalable: true }); el.dataset.ok = '1';
  }
  function aba(sec, nome) {
    sec.dataset.aba = nome;
    if (nome === 'ar') {
      var mv = sec.querySelector('model-viewer');
      if (mv && !mv.getAttribute('src')) mv.setAttribute('src', mv.dataset.src);
      sec.querySelectorAll('.qr').forEach(qr);
    }
  }
  document.querySelectorAll('.peca .abas button').forEach(function (b) {
    b.addEventListener('click', function (e) { e.stopPropagation(); aba(b.closest('.peca'), b.dataset.ir); });
  });
  function qrs() { document.querySelectorAll('.prox .qr').forEach(qr); }
  if (document.readyState === 'complete') qrs(); else window.addEventListener('load', qrs);
})();
