/* Ketel One · 75LAB — navegação */
(function () {
  var slides = [].slice.call(document.querySelectorAll('.slide'));
  var n = slides.length, cur = -1;
  var stage = document.getElementById('stage');
  var num = document.getElementById('num'), prog = document.getElementById('prog');
  var sum = document.getElementById('sumario'), lista = document.getElementById('lista');
  var cel = function () { return window.matchMedia('(max-width: 900px) and (orientation: portrait)').matches; };

  /* sumário por capítulo */
  var botoes = [], grupo = null, ultimo = null;
  slides.forEach(function (s, i) {
    var c = s.dataset.cap;
    if (c !== ultimo) {
      grupo = document.createElement('div'); grupo.className = 'cap';
      var h = document.createElement('h3'); h.textContent = c; grupo.appendChild(h);
      lista.appendChild(grupo); ultimo = c;
    }
    var b = document.createElement('button');
    b.innerHTML = '<b>' + (i + 1) + '</b><span></span>';
    b.querySelector('span').textContent = s.dataset.titulo;
    b.onclick = function () { fechar(); ir(i); };
    grupo.appendChild(b); botoes.push(b);
  });
  function abrir() { sum.hidden = false; botoes[Math.max(cur, 0)].focus(); }
  function fechar() { sum.hidden = true; }

  function ajustar() {
    if (cel()) {
      document.body.classList.add('cel');
      document.documentElement.style.setProperty('--z', (window.innerWidth / 1920).toFixed(4));
      slides.forEach(function (s) { s.classList.add('on'); });
      return;
    }
    if (document.body.classList.contains('cel')) {
      document.body.classList.remove('cel');
      slides.forEach(function (s, i) { s.classList.toggle('on', i === cur); });
    }
    var k = Math.min(window.innerWidth / 1920, window.innerHeight / 1080);
    stage.style.transform = 'translate(-50%, -50%) scale(' + k + ')';
  }

  function ir(i) {
    i = Math.max(0, Math.min(n - 1, i));
    if (cel()) { slides[i].scrollIntoView({ behavior: 'smooth' }); cur = i; return; }
    if (i === cur) return;
    if (cur >= 0) slides[cur].classList.remove('on');
    cur = i;
    slides[cur].classList.add('on');
    num.textContent = (cur + 1) + ' / ' + n;
    prog.style.width = ((cur + 1) / n * 100) + '%';
    botoes.forEach(function (b, j) { b.classList.toggle('atual', j === cur); });
    if (location.hash !== '#s' + (cur + 1)) history.replaceState(null, '', '#s' + (cur + 1));
  }

  document.getElementById('ant').onclick = function () { ir(cur - 1); };
  document.getElementById('prox').onclick = function () { ir(cur + 1); };
  document.getElementById('abrir').onclick = abrir;
  document.getElementById('fechar').onclick = fechar;

  document.addEventListener('keydown', function (e) {
    if (e.metaKey || e.ctrlKey || e.altKey) return;
    if (!sum.hidden) { if (e.key === 'Escape' || e.key === 'm' || e.key === 'M') { fechar(); e.preventDefault(); } return; }
    if (cel()) { if (e.key === 'm' || e.key === 'M') abrir(); return; }
    var k = e.key;
    if (k === 'ArrowRight' || k === 'ArrowDown' || k === 'PageDown' || k === ' ' || k === 'Enter') { ir(cur + 1); e.preventDefault(); }
    else if (k === 'ArrowLeft' || k === 'ArrowUp' || k === 'PageUp' || k === 'Backspace') { ir(cur - 1); e.preventDefault(); }
    else if (k === 'Home') ir(0);
    else if (k === 'End') ir(n - 1);
    else if (k === 'm' || k === 'M') abrir();
  });

  /* clique: metade direita avança, esquerda volta */
  stage.addEventListener('click', function (e) {
    if (cel() || e.target.closest('a, button, model-viewer, .qrbox')) return;
    ir(e.clientX > window.innerWidth / 2 ? cur + 1 : cur - 1);
  });

  /* roda do mouse, com trava */
  var trava = 0;
  window.addEventListener('wheel', function (e) {
    if (cel() || !sum.hidden || Math.abs(e.deltaY) < 20 || (e.target.closest && e.target.closest('model-viewer'))) return;
    var t = Date.now(); if (t - trava < 700) return; trava = t;
    ir(e.deltaY > 0 ? cur + 1 : cur - 1);
  }, { passive: true });

  /* deslize no toque (paisagem) */
  var x0 = null;
  window.addEventListener('touchstart', function (e) { x0 = (e.target.closest && e.target.closest('model-viewer')) ? null : e.touches[0].clientX; }, { passive: true });
  window.addEventListener('touchend', function (e) {
    if (x0 === null || cel()) return;
    var dx = e.changedTouches[0].clientX - x0; x0 = null;
    if (Math.abs(dx) > 50) ir(dx < 0 ? cur + 1 : cur - 1);
  }, { passive: true });

  /* controles aparecem ao mexer o mouse */
  var tm;
  window.addEventListener('mousemove', function () {
    document.body.classList.add('mexeu'); clearTimeout(tm);
    tm = setTimeout(function () { document.body.classList.remove('mexeu'); }, 1800);
  });

  window.addEventListener('resize', ajustar);
  window.addEventListener('hashchange', function () {
    var m = /^#s(\d+)$/.exec(location.hash); if (m) ir(parseInt(m[1], 10) - 1);
  });

  ajustar();
  var m = /^#s(\d+)$/.exec(location.hash);
  ir(m ? parseInt(m[1], 10) - 1 : 0);
})();
