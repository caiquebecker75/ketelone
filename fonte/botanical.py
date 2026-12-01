#!/usr/bin/env python3
"""Capítulo de criação: Ketel One Botanical — enxoval de PDV em 3D (DIA001, dez/2026).
Gera as telas em fonte/telas/slides/bot_*.html. Rode antes de kv.py e build.py:
python3 fonte/botanical.py && python3 fonte/kv.py && python3 fonte/build.py"""
import pathlib

RAIZ = pathlib.Path(__file__).resolve().parent.parent
S = RAIZ / "fonte" / "telas" / "slides"
IMG = "assets/img/botanical/"
FOOT = '<div class="foot"><p class="fl">75LAB · Diageo • Ketel One · Criação</p><p class="fl pg"></p></div>'
CREME, OLIVA, LIMA = "#F3EBDC", "#5C6A2E", "#DCD37E"


def salvar(sid, html):
    (S / f"{sid}.html").write_text(html.strip() + "\n", encoding="utf-8")


def img(nome, estilo, alt, cls="rise", i=0, grupo=None):
    z = f' data-zoom="{IMG}zoom/{nome}"' + (f' data-grupo="{grupo}"' if grupo else '')
    return f'<img class="{cls}" src="{IMG}{nome}"{z} alt="{alt}" style="--i:{i}; display:block; object-fit:cover; border-radius:20px; {estilo}">'


TELAS = []

# 1 · conceito
salvar("bot_conceito", f'''
<section id="bot_conceito" class="dk" style="justify-content:center;">
{img("conceito_trio.jpg", "position:absolute; right:0; top:0; width:820px; height:1080px; border-radius:0; object-position:center;", "As três garrafas Ketel One Botanical", "fade", 1)}
<p class="eb fade">Criação · conceito</p>
<h2 class="disp fade" style="--i:1; width:980px; font-size:108px;">Um <i>jardim de frescor</i> no meio do corredor</h2>
<p class="lead fade" style="--i:2; width:960px; color:#F5F1E7;">Para demonstrar o sistema, escolhemos a linha Ketel One Botanical: três sabores, botânicos reais e um território visual que já mora na garrafa. O PDV deixa de ser prateleira e vira jardim.</p>
<div class="rule fade" style="--i:3;"></div>
<div class="col fade" style="--i:4; gap:6px;">
<p class="lbl">KETEL ONE BOTANICAL</p>
<p class="stmt" style="font-size:54px; width:980px;">O frescor em sua <i>melhor expressão.</i></p>
<p class="tx" style="width:900px;">Destilada com botânicos naturais e infundida com essências de frutas.</p>
<p class="lbl" style="margin-top:8px;">FRESCA • VIBRANTE • SURPREENDENTE</p>
</div>
{FOOT}
</section>''')

# 2 · linguagem
salvar("bot_linguagem", f'''
<section id="bot_linguagem">
<div class="head">
<p class="eb">Criação · linguagem</p>
<h2 class="t">Três ideias que viram <i>construção</i></h2>
</div>
<div class="row" style="gap:28px;">
<div class="card rise" style="--i:0; flex:1; padding:0; overflow:hidden; gap:0;">
{img("ling_garrafa.jpg", "width:100%; height:430px; border-radius:0;", "A garrafa como arquitetura")}
<div style="padding:24px 28px;"><p class="lbl">01 · A garrafa como arquitetura</p><p class="tx">A silhueta real da garrafa vira janela, estante e ilha. O shopper reconhece a marca antes de ler.</p></div></div>
<div class="card rise" style="--i:1; flex:1; padding:0; overflow:hidden; gap:0;">
{img("ling_jardim.jpg", "width:100%; height:430px; border-radius:0;", "Jardim vertical artificial")}
<div style="padding:24px 28px;"><p class="lbl">02 · O jardim que invade a peça</p><p class="tx">Folhagem artificial de jardim vertical (buxinho, eucalipto, hera) com flores de laranjeira e rosas: durável e sem manutenção.</p></div></div>
<div class="card rise" style="--i:2; flex:1; padding:0; overflow:hidden; gap:0;">
{img("ling_faca.jpg", "width:100%; height:430px; border-radius:0;", "Ilustrações em faca especial")}
<div style="padding:24px 28px;"><p class="lbl">03 · A embalagem em faca especial</p><p class="tx">As ilustrações do rótulo (pêssego, toranja, pepino, rosas e hortelã) saem do papel em recortes de PS e papelão.</p></div></div>
</div>
{FOOT}
</section>''')

# 3 · enxoval por cluster
PEC = [("P01", "Display Garrafa", "A · Estratégico", "Ilha dupla face: metalon + PS, aramado e LED na borda", "p01_capa.jpg"),
       ("P02", "Display Garrafa maior", "A · Estratégico", "Garrafa de 5 frentes + coluna com os drinks de cada sabor", "p02_capa.jpg"),
       ("P03", "Display de chão em polionda", "B · Intermediário", "Polionda reforçada, logo na coroa floral em faca", "p03_capa.jpg"),
       ("P04", "Glorifier de balcão", "C · Compacto", "PS calandrado, discos de luz e camadas botânicas", "p04_capa.jpg"),
       ("P05", "Kit gôndola", "C · Compacto", "Faixa com marca e frase + stoppers garrafa-herói", "p05_capa.jpg")]
cards = "".join(
    f'<div class="card rise" style="--i:{k}; flex:1; padding:0; overflow:hidden; gap:0;">'
    f'{img(f, "width:100%; height:470px; border-radius:0; object-fit:cover;", n, grupo="enxoval")}'
    f'<div style="padding:20px 22px; display:flex; flex-direction:column; gap:6px;"><p class="lbl" style="font-size:18px;">{c} · {cl}</p>'
    f'<p class="ct" style="font-family:\'Instrument Serif\',serif; font-size:34px; line-height:1.05; color:#23221A;">{n}</p><p class="tx" style="font-size:19px; line-height:1.35;">{m}</p></div></div>'
    for k, (c, n, cl, m, f) in enumerate(PEC))
salvar("bot_enxoval", f'''
<section id="bot_enxoval" class="alt">
<div class="head">
<p class="eb">Criação · enxoval</p>
<h2 class="t">Cinco peças, uma linguagem, <i>três tamanhos de loja</i></h2>
</div>
<div class="row" style="gap:18px;">{cards}</div>
{FOOT}
</section>''')


def tela_peca(sid, cod, nome, cluster, frase, hero, dets, specs, fundo=""):
    det = "".join(img(d, "width:100%; height:300px;", alt, "rise", k + 2, grupo=cod.lower()) for k, (d, alt) in enumerate(dets))
    sp = "".join(f'<p class="it"><b>{a}</b> — {b}</p>' for a, b in specs)
    salvar(sid, f'''
<section id="{sid}" class="{fundo}">
{img(hero, "position:absolute; left:0; top:0; width:760px; height:1080px; border-radius:0; object-fit:cover;", nome, "fade", 0, grupo=cod.lower())}
<div class="col" style="position:absolute; left:830px; top:96px; width:960px; gap:18px;">
<p class="eb">{cod} · {cluster}</p>
<h2 class="t" style="font-size:66px;">{nome}</h2>
<p class="lead" style="font-size:28px; width:940px;">{frase}</p>
<div class="grid" style="grid-template-columns:repeat({len(dets)}, 1fr); gap:16px;">{det}</div>
<div class="grid" style="grid-template-columns:1fr 1fr; gap:6px 28px;">{sp}</div>
</div>
{FOOT.replace('class="foot"', 'class="foot" style="left:830px; width:962px;"')}
</section>''')


tela_peca("bot_p01", "P01", "Display Garrafa", "Hero · cluster A",
          "Ilha dupla face: a garrafa inteira vazada vira vitrine dos dois lados, as prateleiras aramadas atravessam o painel, o LED no meio da borda desenha a peça e o logo é letra-caixa em relevo.",
          "p01_hero.jpg", [("p01_d1.jpg", "Verso: a mesma vitrine do outro lado"), ("p01_d2.jpg", "LED na borda e aramado na garrafa vazada")],
          [("Medidas", "55,5 × 223 × 46 cm"), ("Capacidade", "48 garrafas · 3 níveis × 4 frentes × 2 faces"),
           ("Estrutura", "metalon + PS 3 mm, 11 cm"), ("Prateleiras", "aramado epóxi oliva com aba e porta-preço"),
           ("Luz", "fita de LED no meio da borda"),
           ("Base", "frase, jardim e guirlanda em faca"), ("Comunicação", "UV com trepadeiras botânicas")])
tela_peca("bot_p02", "P02", "Display Garrafa · versão maior", "Hero · cluster A",
          "O mesmo racional, maior: a garrafa à direita com 5 frentes e, ao lado, uma coluna que apresenta os três sabores, cada um com o seu spritz.",
          "p02_hero.jpg", [("p02_d1.jpg", "Verso espelhado: a coluna troca de lado"), ("p02_d2.jpg", "Coluna dos sabores com drink e descrição")],
          [("Medidas", "109 × 223 × 46 cm"), ("Capacidade", "60 garrafas · 3 níveis × 5 frentes × 2 faces"),
           ("Estrutura", "metalon + PS, igual ao P01"), ("Comunicação", "drinks dos 3 sabores + descrição de cada um"),
           ("Luz", "fita de LED no meio da borda"), ("Base", "frase, jardim e guirlanda em faca")], "alt")
tela_peca("bot_p03", "P03", "Display de chão em polionda", "Support · cluster B",
          "O mais barato e o mais florido: o logo livre dentro da coroa floral em faca especial, a frase na base e uma bandeja por sabor.",
          "p03_hero.jpg", [("p03_d1.jpg", "Vista 3/4 direita"), ("p03_d2.jpg", "Coroa floral com o logo")],
          [("Medidas", "50 × 166 × 27 cm (testeira 62 cm)"), ("Capacidade", "36 garrafas · 3 bandejas × 6 × 2"),
           ("Material", "polionda 4 mm reforçada (bandeja dupla, base em colmeia)"), ("Segurança", "barreira de PET cristal em cada bandeja"),
           ("Montagem", "encaixe + rebites plásticos"), ("Faca especial", "testeira e laterais de folhas")])
tela_peca("bot_p04", "P04", "Glorifier de balcão", "Support · cluster C",
          "No racional do glorifier do Camila Cocktail, adaptado: uma chapa de PS calandrada que é base e fundo, as três garrafas sobre discos de luz e uma coroa botânica em faca com o logo.",
          "p04_hero.jpg", [("p04_d1.jpg", "Vista frontal"), ("p04_d2.jpg", "Discos de luz sob cada garrafa e camadas botânicas")],
          [("Medidas", "54 × 73 × 24 cm (coroa com 58 cm)"), ("Capacidade", "3 garrafas (1 por sabor)"),
           ("Estrutura", "PS 3 mm calandrado + laterais"), ("Luz", "discos de acrílico leitoso com LED e aro dourado"),
           ("Faca especial", "coroa botânica + flores e frutas em camadas"), ("Frase", "na frente da base")], "alt")
tela_peca("bot_p05", "P05", "Kit gôndola · faixa + stoppers", "Scale · cluster C",
          "No formato do Cepera: uma faixa alta no bloco com a marca e a frase no centro e, nas pontas, stoppers-medalhão com a garrafa-herói de cada sabor.",
          "p05_hero.jpg", [("p05_d1.jpg", "Vista frontal do bloco"), ("p05_d2.jpg", "Stopper garrafa-herói (dupla face)")],
          [("Módulo", "gôndola de 100 cm, bloco de 3 prateleiras"), ("Faixa", "100 × 14 cm em PS, na prateleira do meio"),
           ("Stoppers", "31 × 41 cm em PS 3 mm, dupla face com verso desespelhado"), ("Fixação", "garra de PET na faixa"),
           ("Réguas", "uma cor por sabor nas outras prateleiras"), ("Produtos", "Grapefruit & Rose e Peach & Orange Blossom nos stoppers")])

# produto e verificação
salvar("bot_produto", f'''
<section id="bot_produto" class="cu">
<div class="head">
<p class="eb">Criação · produto e planograma</p>
<h2 class="t">Cada peça nasce da <i>garrafa real</i></h2>
</div>
<div class="row" style="gap:48px; align-items:flex-start;">
{img("garrafas.jpg", "width:720px; height:600px; object-fit:contain; background:#F5F1E7;", "Garrafas 700 ml modeladas com o rótulo real", "rise", 0)}
<div class="col" style="flex:1; gap:16px;">
<p class="it rise" style="--i:1;"><b>Garrafa 700 ml</b> — modelada a partir da foto oficial: Ø 6,95 × 32 cm, rótulo, faixa e tampa nas posições reais (medidas a confirmar com o produto em mãos).</p>
<p class="it rise" style="--i:2;"><b>Planograma por bloco</b> — um sabor por nível ou coluna, nunca intercalado: Grapefruit & Rose na altura dos olhos.</p>
<p class="it rise" style="--i:3;"><b>Verificação automática</b> — 0 colisões entre garrafas e estrutura e 0 garrafas sem apoio em todas as peças.</p>
<p class="it rise" style="--i:4;"><b>Comunicação responsável</b> — “Aprecie com moderação” e venda proibida a menores em todas as peças; QR só com conteúdo de receita para adultos.</p>
<p class="it rise" style="--i:5;"><b>Próximo passo</b> — aprovação dos 3D → executivo para cotação → protótipo.</p>
</div>
</div>
{FOOT}
</section>''')
print("telas do capítulo Botanical geradas")
