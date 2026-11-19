#!/usr/bin/env python3
"""Monta o site a partir das telas em fonte/telas.

Uso: python3 fonte/build.py
Gera index.html e assets/css/telas.css. As telas ficam em
fonte/telas/slides/<id>.html, na ordem de fonte/telas/deck.json.
"""
import json, re, html, pathlib

RAIZ = pathlib.Path(__file__).resolve().parent.parent
PROJ = RAIZ / "fonte" / "telas"
deck = json.loads((PROJ / "deck.json").read_text(encoding="utf-8"))

# capítulo de cada tela, a partir das seções do deck
inicio = {v["start"]: v["description"] for v in deck["sections"].values()}
NOMES = {
    "cover": "Abertura",
    "briefing1": "Briefing e lacunas",
    "marca": "Contexto",
    "insights": "Insights e estratégia",
    "pilares": "Pilares e territórios",
    "hero": "Solução e tecnologia",
    "entregaveis": "Entrega e controle",
    "sintese": "Síntese e fontes",
}

telas, cap = [], "Abertura"
for i, sid in enumerate(deck["order"], 1):
    src = (PROJ / "slides" / f"{sid}.html").read_text(encoding="utf-8").strip()
    if sid in NOMES:
        cap = NOMES[sid]
    m = re.search(r'<h[12][^>]*>(.*?)</h[12]>', src, re.S)
    if not m:
        m = re.search(r'<p class="eb[^"]*"[^>]*>(.*?)</p>', src, re.S)
    titulo = re.sub(r"<[^>]+>", "", m.group(1)).strip() if m else sid
    src = re.sub(r"<aside>.*?</aside>", "", src, flags=re.S)
    src = src.replace("<section ", f'<section data-cap="{html.escape(cap)}" data-titulo="{html.escape(titulo)}" ', 1)
    src = re.sub(r'(<section [^>]*class=")', r"\1slide ", src, count=1)
    if 'class="slide ' not in src:
        src = src.replace("<section ", '<section class="slide" ', 1)
    telas.append(src)

# estilos das telas: animações só na tela ativa
css = (PROJ / "deck.css").read_text(encoding="utf-8")
css = css.replace("\n.rise {", "\n.on .rise {").replace("\n.fade {", "\n.on .fade {")
css = css.replace("section {", ".slide {").replace("section.", ".slide.")
(RAIZ / "assets" / "css" / "telas.css").write_text(css, encoding="utf-8")

fontes = "&".join(
    f["href"].split("css2?", 1)[1].replace("&display=swap", "") for f in deck["faces"].values()
)

pagina = f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="author" content="75LAB">
<meta name="robots" content="noindex">
<title>Ketel One · Ecossistema Inteligente de PDV — Planejamento 75LAB</title>
<meta name="description" content="Planejamento estratégico 75LAB para Diageo / Ketel One: ecossistema inteligente de PDV, da estratégia ao design, à produção e à execução.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{fontes}&display=swap">
<link rel="stylesheet" href="assets/css/telas.css">
<link rel="stylesheet" href="assets/css/app.css">
</head>
<body>
<div id="barra" aria-hidden="true"><div id="prog"></div></div>
<nav id="ctl" aria-label="Navegação">
  <span class="marca">Ketel One <i>×</i> <span class="logo75" role="img" aria-label="75LAB"></span></span>
  <button id="ant" aria-label="Tela anterior">‹</button>
  <span id="num">1 / {len(telas)}</span>
  <button id="prox" aria-label="Próxima tela">›</button>
  <button id="abrir" aria-label="Abrir sumário (tecla M)">Sumário</button>
</nav>
<div id="sumario" hidden>
  <div class="sum-in">
    <div class="sum-top"><p>Sumário</p><button id="fechar" aria-label="Fechar sumário">Fechar ✕</button></div>
    <div id="lista"></div>
  </div>
</div>
<main id="stage">
{chr(10).join(telas)}
</main>
<script src="assets/js/app.js"></script>
</body>
</html>
"""
(RAIZ / "index.html").write_text(pagina, encoding="utf-8")
print(f"index.html: {len(telas)} telas")
