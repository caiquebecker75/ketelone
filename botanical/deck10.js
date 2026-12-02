/* Ketel One Botanical · 10 telas — idioma EN/PT (com o sumário), seletor de peça, abas (render · engenharia · 3D/AR) e QR codes */
(function () {
  var root = document.documentElement;
  var slides = [].slice.call(document.querySelectorAll('.slide'));

  /* sumário no idioma escolhido (o app.js monta com data-cap/data-titulo em inglês) */
  function rotular(l) {
    var pt = l === 'pt', bts = document.querySelectorAll('#lista button span'), caps = document.querySelectorAll('#lista .cap h3'), g = -1, ult = null;
    slides.forEach(function (s, i) {
      if (bts[i]) bts[i].textContent = pt ? s.dataset.tituloPt : s.dataset.titulo;
      if (s.dataset.cap !== ult) { ult = s.dataset.cap; g++; if (caps[g]) caps[g].textContent = pt ? s.dataset.capPt : s.dataset.cap; }
    });
  }
  function idioma(l) {
    root.dataset.lang = l; root.lang = l === 'en' ? 'en' : 'pt-BR'; rotular(l);
    try { localStorage.setItem('ko-lang', l); } catch (e) {}
  }
  document.getElementById('lang').addEventListener('click', function (e) {
    e.stopPropagation(); idioma(root.dataset.lang === 'en' ? 'pt' : 'en');
  });
  rotular(root.dataset.lang);

  function qr(el) {
    if (el.dataset.ok || typeof qrcode === 'undefined') return;
    var q = qrcode(0, 'M'); q.addData(el.dataset.url); q.make();
    el.innerHTML = q.createSvgTag({ cellSize: 6, margin: 0, scalable: true }); el.dataset.ok = '1';
  }
  function carregar(sec) {            // 3D da peça escolhida só quando a aba AR abre
    if (sec.dataset.aba !== 'ar') return;
    var mv = sec.querySelector('.v-ar[data-p="' + sec.dataset.peca + '"] model-viewer');
    if (mv && !mv.getAttribute('src')) mv.setAttribute('src', mv.dataset.src);
    sec.querySelectorAll('.qr').forEach(qr);
  }
  document.querySelectorAll('.peca .abas button').forEach(function (b) {
    b.addEventListener('click', function (e) { e.stopPropagation(); var s = b.closest('.peca'); s.dataset.aba = b.dataset.ir; carregar(s); });
  });
  document.querySelectorAll('.peca .selp button').forEach(function (b) {
    b.addEventListener('click', function (e) { e.stopPropagation(); var s = b.closest('.peca'); s.dataset.peca = b.dataset.sel; carregar(s); });
  });
  /* cartões do enxoval abrem a tela da peça já com ela escolhida */
  document.querySelectorAll('.pc[data-abre]').forEach(function (a) {
    a.addEventListener('click', function () {
      var m = /#s(\d+)/.exec(a.getAttribute('href')), s = m && slides[parseInt(m[1], 10) - 1];
      if (s) { s.dataset.peca = a.dataset.abre; carregar(s); }
    });
  });
  function qrs() { document.querySelectorAll('.contato .qr').forEach(qr); }
  if (document.readyState === 'complete') qrs(); else window.addEventListener('load', qrs);
})();
