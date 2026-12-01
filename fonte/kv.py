#!/usr/bin/env python3
"""KV 75LAB · “A coquetelaria encontra o varejo”.

Gera as telas de assinatura visual (capa, carta, aberturas de capítulo,
destaques e encerramento) e a ordem final em fonte/telas/deck.json.
Uso: python3 fonte/kv.py && python3 fonte/build.py
"""
import json, math, re, pathlib

RAIZ = pathlib.Path(__file__).resolve().parent.parent
T = RAIZ / "fonte" / "telas"
S = T / "slides"
FOOT = '<div class="foot"><p class="fl">75LAB · Diageo • Ketel One · Planejamento</p><p class="fl pg"></p></div>'

# ---------- ornamentos ----------
def rodela(x, y, d, tipo="li", cls="orn spin", i=0):
    """Rodela cítrica. tipo: li (limão), pe (pêssego), linha (só traço escuro)."""
    if tipo == "linha":
        casca, polpa, gomo, miolo, fill_polpa = "#23221A", "none", "#23221A", "#23221A", "none"
        sw = 3
    else:
        casca, fill_polpa = ("#C2B652", "#E2D982") if tipo == "li" else ("#E09A66", "#F4C39B")
        polpa, gomo, miolo, sw = "#F5F1E7", "#F5F1E7", "#F5F1E7", 4
    linhas = []
    for k in range(10):
        a = math.radians(k * 36 + 8)
        linhas.append(f'<line x1="100" y1="100" x2="{100 + 84 * math.cos(a):.1f}" y2="{100 + 84 * math.sin(a):.1f}"/>')
    if tipo == "linha":
        corpo = (f'<circle cx="100" cy="100" r="97" fill="none" stroke="{casca}" stroke-width="3"/>'
                 f'<circle cx="100" cy="100" r="86" fill="none" stroke="{casca}" stroke-width="2"/>')
    else:
        corpo = (f'<circle cx="100" cy="100" r="98" fill="{casca}"/>'
                 f'<circle cx="100" cy="100" r="91" fill="{polpa}"/>'
                 f'<circle cx="100" cy="100" r="86" fill="{fill_polpa}"/>')
    return (f'<svg class="{cls}" style="left:{x}px; top:{y}px; width:{d}px; height:{d}px; --i:{i};" '
            f'width="{d}" height="{d}" viewBox="0 0 200 200" aria-label="Rodela cítrica (ornamento)">'
            f'{corpo}<g stroke="{gomo}" stroke-width="{sw}" stroke-linecap="round">{"".join(linhas)}</g>'
            f'<circle cx="100" cy="100" r="8" fill="{miolo}"/></svg>')

def alambique(x, y, w, cor="#23221A", cls="orn fade", i=0):
    """Taça de spritz com rodela cítrica, gelo e canudo (traço)."""
    h = round(w * 560 / 400)
    gomos = "".join(
        f'<line x1="292" y1="96" x2="{292 + 40 * math.cos(math.radians(a)):.1f}" y2="{96 + 40 * math.sin(math.radians(a)):.1f}"/>'
        for a in range(0, 360, 45))
    return (f'<svg class="{cls}" style="left:{x}px; top:{y}px; width:{w}px; height:{h}px; --i:{i};" width="{w}" height="{h}" '
            f'viewBox="0 0 400 560" aria-label="Taça de coquetel com rodela cítrica (ornamento)">'
            f'<g fill="none" stroke="{cor}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round">'
            # canudo
            '<path d="M150 20L196 300"/>'
            # taça
            '<path d="M104 110C96 250 140 330 200 334C260 330 304 250 296 110"/>'
            '<path d="M104 110H296"/>'
            # bebida
            '<path d="M106 170C150 158 250 182 294 170" stroke-width="4"/>'
            # gelo
            '<rect x="138" y="196" width="56" height="56" rx="10" transform="rotate(-12 166 224)" stroke-width="4"/>'
            '<rect x="204" y="214" width="50" height="50" rx="10" transform="rotate(14 229 239)" stroke-width="4"/>'
            # haste e base
            '<path d="M200 334V478"/><path d="M126 500C160 478 240 478 274 500Z"/>'
            '</g>'
            # bolhas na bebida
            f'<g fill="{cor}"><circle cx="262" cy="206" r="5"/><circle cx="250" cy="282" r="4"/><circle cx="150" cy="276" r="4"/><circle cx="276" cy="244" r="3"/></g>'
            # rodela cítrica na borda
            f'<g fill="none" stroke="{cor}" stroke-width="5"><circle cx="292" cy="96" r="48"/><circle cx="292" cy="96" r="40" stroke-width="3"/></g>'
            f'<g stroke="{cor}" stroke-width="3" stroke-linecap="round">{gomos}</g>'
            f'<circle cx="292" cy="96" r="5" fill="{cor}"/>'
            '</svg>')

def bolhas(x, y, w, cor="#DCD37E", cls="orn up", i=0):
    h = round(w * 1.4)
    cs = [(30, 250, 10), (80, 200, 16), (52, 130, 7), (120, 120, 22), (90, 50, 9), (150, 30, 6), (20, 60, 5)]
    c = "".join(f'<circle cx="{a}" cy="{b}" r="{r}"/>' for a, b, r in cs)
    return (f'<svg class="{cls}" style="left:{x}px; top:{y}px; width:{w}px; height:{h}px; --i:{i};" width="{w}" height="{h}" '
            f'viewBox="0 0 180 280" aria-label="Bolhas (ornamento)"><g fill="none" stroke="{cor}" stroke-width="3">{c}</g></svg>')

def titulo(sid):
    src = (S / f"{sid}.html").read_text(encoding="utf-8")
    m = re.search(r'<h[12][^>]*>(.*?)</h[12]>', src, re.S) or re.search(r'<p class="eb[^"]*"[^>]*>(.*?)</p>', src, re.S)
    return re.sub(r"<[^>]+>", "", m.group(1)).strip()

def salvar(sid, html):
    (S / f"{sid}.html").write_text(html.strip() + "\n", encoding="utf-8")

# ---------- capítulos ----------
CAP = [
    ("cap1", "Abertura", "Capa, agenda, leitura do desafio e ponto de partida.", None,
     ["cover", "agenda", "desafio", "aviso"]),
    ("cap2", "Briefing e lacunas", "Decupagem, objetivos, públicos e o que precisamos descobrir.", "cu",
     ["briefing1", "briefing2", "comunicacao", "publicos", "criticas", "criticas2", "importantes"]),
    ("cap3", "Contexto", "Marca, mercado, concorrência, shopper, jornada e tendências.", "dk",
     ["marca", "ativos", "mercado", "concorrencia", "involves", "shopper", "jornada", "tendencias"]),
    ("cap4", "Insights e estratégia", "Insights, tensões, oportunidade e estratégia central.", "pe",
     ["insights", "tensoes", "oportunidade", "hmw", "estrategia"]),
    ("cap5", "Pilares e territórios", "Cinco pilares e quatro caminhos criativos.", "dk",
     ["pilares", "territorios1", "territorios2"]),
    ("cap6", "Solução e tecnologia", "Hero, Support, Scale, produção, tecnologia e campo.", "cu",
     ["hero", "scale", "design", "tecnologia", "rastreio", "app", "responsavel", "camadas"]),
    ("capb", "Criação · Ketel One Botanical", "Conceito, linguagem e o enxoval em 3D: cinco peças para três tamanhos de loja.", "pe",
     ["bot_conceito", "bot_linguagem", "bot_enxoval", "bot_p01", "bot_p02", "bot_p03", "bot_p04", "bot_p05", "bot_produto"]),
    ("cap7", "Entrega e controle", "Entregáveis, KPIs, riscos, roadmap e recomendação.", "dk",
     ["entregaveis", "priorizacao", "kpis", "riscos", "roadmap", "recomendacao"]),
    ("cap8", "Síntese e fontes", "Síntese, próximo passo e referências.", "pe",
     ["sintese", "fontes1", "fontes2", "fim"]),
]

order = []
for cid, nome, desc, fundo, ids in CAP:
    if fundo:
        order.append(cid)
    order += ids
pagina = {sid: i + 1 for i, sid in enumerate(order)}

# ---------- capa ----------
salvar("cover", f'''
<section id="cover" class="dk" style="padding:112px 128px; justify-content:center; gap:28px;" data-transition="fade">
<div class="orn arch fade" style="left:1188px; top:150px; width:604px; height:930px; background:#DCD37E;"></div>
{alambique(1296, 330, 400, "#23221A", "orn fade", 2)}
{bolhas(1560, 170, 150, "#23221A", "orn up", 4)}
{rodela(1010, 742, 300, "pe", "orn spin", 3)}
<p class="eb fade">Planejamento estratégico · Diageo / Ketel One</p>
<h1 class="disp fade" style="--i:1; width:1000px;">Ecossistema <i>inteligente</i> de PDV</h1>
<p class="lead fade" style="--i:2; width:900px; color:#F5F1E7;">Uma proposta proativa para demonstrar como marca, materiais, tecnologia e operação podem trabalhar juntos no varejo.</p>
<div class="row fade" style="--i:3; gap:12px; align-items:center;"><p class="pill ln">Estratégia</p><p class="tx" style="color:#DCD37E;">→</p><p class="pill ln">Design</p><p class="tx" style="color:#DCD37E;">→</p><p class="pill ln">Produção / Execução</p></div>
<p class="tx fade" style="--i:4; font-weight:600; color:#DCD37E;">75LAB · Novembro 2026</p>
<p class="note fade" style="--i:5; width:860px;">Pesquisa em 18 de novembro de 2026. Documento de planejamento baseado no briefing informado e em fontes públicas. Hipóteses, capacidades tecnológicas e dados de negócio devem ser validados com a 75LAB e a Diageo.</p>
<aside>Abertura. Este é um documento de planejamento: uma proposta proativa da 75LAB para a Diageo, usando Ketel One como caso. O KV desta apresentação nasce do território recomendado, “A coquetelaria encontra o varejo”: a taça de coquetel, a rodela cítrica da guarnição e as bolhas do serviço.</aside>
</section>''')

# ---------- carta (agenda) ----------
itens = []
for k, (cid, nome, desc, fundo, ids) in enumerate(CAP, 1):
    a = pagina[cid] if fundo else pagina[ids[0]]
    b = pagina[ids[-1]]
    itens.append(f'<div class="rise" style="--i:{k - 1}; display:flex; flex-direction:column; gap:6px; padding:16px 0; border-bottom:1.5px dashed #C9BE9F;">'
                 f'<div class="mi" style="padding:0; border:none;"><p class="n">{k:02d}</p><p class="ct">{nome}</p><div class="dots"></div><p class="pp">p. {a}–{b}</p></div>'
                 f'<p class="tx" style="padding-left:82px; color:#6E6A58;">{desc}</p></div>')
col1 = "".join(itens[:5]); col2 = "".join(itens[5:])
salvar("agenda", f'''
<section id="agenda">
{rodela(1640, -90, 300, "li", "orn spin")}
<div class="head">
<p class="eb">Agenda · a carta</p>
<h2 class="t">Nove capítulos, <i>servidos em ordem</i></h2>
</div>
<div class="row" style="gap:80px;">
<div class="col" style="flex:1; gap:0;">{col1}</div>
<div class="col" style="flex:1; gap:0;">{col2}</div>
</div>
{FOOT}
</section>''')

# ---------- aberturas de capítulo ("receitas") ----------
for cid, nome, desc, fundo, ids in CAP:
    if not fundo:
        continue
    k = [c[0] for c in CAP].index(cid) + 1
    ing = list(dict.fromkeys(titulo(s) for s in ids if s != "fim"))
    metade = (len(ing) + 1) // 2
    cols = "".join(
        '<div class="rec" style="flex:1;">' + "".join(f'<p class="tx">{t}</p>' for t in parte) + "</div>"
        for parte in (ing[:metade], ing[metade:]) if parte)
    tipo = "li" if fundo == "dk" else ("pe" if fundo == "cu" else "li")
    orn = rodela(1300, 150, 780, tipo, "orn spin")
    if fundo == "dk":
        orn += alambique(1450, 340, 300, "#23221A", "orn fade", 3)
    salvar(cid, f'''
<section id="{cid}" class="{fundo}" data-transition="fade">
{orn}
<p class="eb fade">Receita nº {k:02d} · capítulo</p>
<div class="row fade" style="--i:1; gap:36px; align-items:flex-end;">
<p class="disp" style="font-size:220px; font-style:italic; line-height:.8;">{k:02d}</p>
<h2 class="disp" style="font-size:112px; width:820px;">{nome}</h2>
</div>
<p class="lead fade" style="--i:2; width:1060px; font-style:italic;">{desc}</p>
<div class="rule fade" style="--i:3;"></div>
<p class="lbl fade" style="--i:3;">Ingredientes</p>
<div class="row fade" style="--i:4; gap:48px; width:1100px;">{cols}</div>
{FOOT}
</section>''')

# ---------- destaques ----------
salvar("aviso", f'''
<section id="aviso" class="dk" style="justify-content:center;">
{rodela(1540, -150, 480, "pe", "orn spin")}
<p class="eb fade">Ponto de partida</p>
<p class="stmt fade" style="--i:1; width:1400px;">O projeto é uma <i>iniciativa proativa</i> da 75LAB: não foram recebidos briefing formal da Diageo, dados de marca no varejo, fotos de lojas, manual visual, orçamento ou informações sobre ferramentas já contratadas.</p>
<div class="rule fade" style="--i:2;"></div>
<p class="lead fade" style="--i:3; color:#DCD37E;">O desempenho de Ketel One no varejo é uma hipótese a validar.</p>
{FOOT}
</section>''')

salvar("oportunidade", f'''
<section id="oportunidade" class="cu" style="justify-content:center;">
<div class="orn arch fade" style="left:1380px; top:180px; width:420px; height:740px; background:#F5F1E7;"></div>
{alambique(1430, 400, 320, "#8A5A2B", "orn fade", 2)}
{bolhas(1600, 200, 120, "#8A5A2B", "orn up", 4)}
<p class="eb fade">12 — Oportunidade</p>
<p class="stmt fade" style="--i:1; width:1160px;">Transformar a presença de Ketel One no varejo em um <i>sistema modular de coquetelaria</i> e execução acompanhável.</p>
<div class="rule fade" style="--i:2; background:#23221A;"></div>
<p class="lead fade" style="--i:3; width:1140px;">Porque a marca possui território relevante para inspirar o shopper adulto e a 75LAB pode conectar essa expressão a uma operação capaz de aprender por loja.</p>
<p class="note fade" style="--i:4;">A dimensão do problema precisa ser confirmada.</p>
{FOOT}
</section>''')

salvar("hmw", f'''
<section id="hmw" class="dk" style="justify-content:center;">
{bolhas(1600, 70, 180, "#DCD37E", "orn up", 2)}
<p class="eb fade">13 — Como podemos...</p>
<p class="stmt fade" style="--i:1; width:1440px; font-size:76px;"><i>Como podemos</i> traduzir o universo de coquetelaria de Ketel One em uma presença de varejo que se adapte a diferentes lojas, seja simples de executar e permita à Diageo aprender com cada implantação?</p>
{FOOT}
</section>''')

salvar("fim", f'''
<section id="fim" class="dk" style="padding:112px 128px; justify-content:center; gap:28px; padding-left:860px;">
<div class="orn arch fade" style="left:128px; top:150px; width:604px; height:930px; background:#DCD37E;"></div>
{alambique(232, 330, 400, "#23221A", "orn fade", 2)}
{bolhas(500, 170, 150, "#23221A", "orn up", 4)}
{rodela(560, 742, 300, "pe", "orn spin", 3)}
<p class="eb fade">Próximo passo</p>
<p class="stmt fade" style="--i:1; width:930px;">Agendar <i>descoberta</i> com a Diageo e validar internamente a maturidade das tecnologias antes de fechar conceito e piloto.</p>
<div class="rule fade" style="--i:2;"></div>
<p class="lead fade" style="--i:3; width:900px; color:#F5F1E7;">Levar o universo de coquetelaria de Ketel One ao varejo por meio de uma presença modular, executável e acompanhável.</p>
<p class="tx fade" style="--i:4; font-weight:600; color:#DCD37E;">75LAB · Estratégia → Design → Produção / Execução</p>
</section>''')

# ---------- índice ----------
deck = json.loads((T / "deck.json").read_text(encoding="utf-8"))
deck["order"] = order
deck["sections"] = {f"s{k}": {"description": f"{nome}: {desc}", "start": (cid if fundo else ids[0])}
                    for k, (cid, nome, desc, fundo, ids) in enumerate(CAP, 1)}
deck["faces"] = {
    "instrument-serif": {"family": "Instrument Serif", "href": "https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&display=swap"},
    "instrument-sans": {"family": "Instrument Sans", "href": "https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600;700&display=swap"},
}
(T / "deck.json").write_text(json.dumps(deck, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(len(order), "telas")
