#!/usr/bin/env python3
"""Apresentação de 10 telas, PT/EN, do enxoval Ketel One Botanical (pedido de 02/12/2026):
estratégia em uma tela, conceito, enxoval, uma tela por peça com abas Render · Engenharia · AR, próximos passos.
Gera botanical/index.html e as imagens em botanical/img. Reaproveita o visual do deck completo (../assets).
Uso: python3 fonte/botanical10.py"""
import json, os, pathlib, shutil, html
from PIL import Image, ImageFilter

RAIZ = pathlib.Path(__file__).resolve().parent.parent
OUT = RAIZ / 'botanical'; IMG = OUT / 'img'; IMG.mkdir(parents=True, exist_ok=True)
W = pathlib.Path(os.path.expanduser('~/Documents/75lab-work/DIA001-ketelone'))
R3 = W / 'render' / 'previas_r03'; ENG = W / 'render' / 'engenharia'
AR = '/ar/diageo-ketelone-botanical/'
AR_URL = 'https://projetos.75lab.com.br' + AR
VW, VH = 980, 1080                                   # área visual das telas de peça

# vendor (model-viewer e QR) junto do deck
VEND = RAIZ / 'assets' / 'vendor'; VEND.mkdir(exist_ok=True)
for f in ('model-viewer.min.js', 'qrcode.min.js'):
    shutil.copy(os.path.expanduser(f'~/Documents/GitHub/ar/vendor/{f}'), VEND / f)


def T(pt, en):
    return f'<span class="pt">{pt}</span><span class="en">{en}</span>'


def estende(im, w, h, foco=0.5):
    """encaixa a imagem inteira no quadro w × h e estende o próprio fundo (bordas esticadas e desfocadas)."""
    im = im.convert('RGB'); k = min(w / im.width, h / im.height)
    fg = im.resize((max(1, round(im.width * k)), max(1, round(im.height * k))), Image.LANCZOS)
    ox, oy = (w - fg.width) // 2, int((h - fg.height) * foco)
    can = Image.new('RGB', (w, h))
    if fg.width < w:      # laterais
        e = fg.crop((0, 0, 6, fg.height)).resize((ox + 80, fg.height), Image.BILINEAR).filter(ImageFilter.GaussianBlur(8))
        d = fg.crop((fg.width - 6, 0, fg.width, fg.height)).resize((w - ox - fg.width + 80, fg.height), Image.BILINEAR).filter(ImageFilter.GaussianBlur(8))
        can.paste(e, (0, oy)); can.paste(d, (ox + fg.width - 80, oy))
        m = Image.new('L', fg.size, 255)
        for i in range(60):
            v = int(255 * i / 60); m.paste(v, (i, 0, i + 1, fg.height)); m.paste(v, (fg.width - 1 - i, 0, fg.width - i, fg.height))
    else:                  # em cima e embaixo
        t = fg.crop((0, 0, fg.width, 6)).resize((fg.width, oy + 80), Image.BILINEAR).filter(ImageFilter.GaussianBlur(8))
        b = fg.crop((0, fg.height - 6, fg.width, fg.height)).resize((fg.width, h - oy - fg.height + 80), Image.BILINEAR).filter(ImageFilter.GaussianBlur(8))
        can.paste(t, (ox, 0)); can.paste(b, (ox, oy + fg.height - 80))
        m = Image.new('L', fg.size, 255)
        for i in range(60):
            v = int(255 * i / 60); m.paste(v, (0, i, fg.width, i + 1)); m.paste(v, (0, fg.height - 1 - i, fg.width, fg.height - i))
    can.paste(fg, (ox, oy), m)
    return can, (ox, oy, k)


# ------------------------------------------------------------------ conteúdo das peças
PECAS = [
    dict(id='p01', cam='1_3Q_DIREITA', tier='Hero', cl='A',
         nome=('Display Garrafa', 'Bottle Display'),
         lead=('Ilha dupla face: a garrafa inteira vazada vira vitrine dos dois lados, as prateleiras aramadas atravessam o painel e o LED no meio da borda desenha a peça.',
               'Double-sided island: the full bottle cut-out becomes a showcase on both sides, wire shelves run through the panel and an LED line traces the edge.'),
         specs=[(('Medidas', 'Size'), ('62 × 206 × 44 cm', '62 × 206 × 44 cm')), (('Capacidade', 'Capacity'), ('48 garrafas · 3 níveis × 4 frentes × 2 faces', '48 bottles · 3 levels × 4 facings × 2 sides')),
                (('Estrutura', 'Structure'), ('metalon 30 × 30 + PS 3 mm', '30 × 30 steel tube + 3 mm PS')), (('Luz', 'Light'), ('fita de LED no meio da borda', 'LED strip along the edge')),
                (('Logo', 'Logo'), ('letra-caixa em relevo, 2 faces', 'built-up letters, both sides')), (('Base', 'Base'), ('frase, jardim artificial e facas', 'tagline, faux garden, die-cuts'))],
         eng=[('logo', ('Logo em letra-caixa', 'Built-up logo'), ('PS 10 mm, face impressa, nas duas faces', '10 mm PS, printed face, both sides')),
              ('carenagem', ('Carenagens frente e verso', 'Front and back skins'), ('PS 3 mm, impressão UV, garrafa vazada', '3 mm PS, UV print, bottle cut-out')),
              ('metalon', ('Quadro de metalon', 'Steel tube frame'), ('30 × 30 mm, pintura epóxi preta', '30 × 30 mm, black epoxy')),
              ('led', ('Borda com LED', 'LED edge'), ('fita de PS com LED 3000K, 12 V', 'PS edge band, 3000K LED, 12 V')),
              ('prateleira', ('Prateleiras aramadas', 'Wire shelves'), ('3 níveis, epóxi oliva, 2 fileiras por face', '3 levels, olive epoxy, 2 rows per side')),
              ('porta_preco', ('Porta-preço', 'Price strip'), ('PS na cor de cada sabor', 'PS in each flavour colour')),
              ('jardim', ('Jardim e facas', 'Garden and die-cuts'), ('folhagem artificial + frutas em PS 3 mm', 'faux foliage + 3 mm PS fruit')),
              ('base', ('Base', 'Base'), ('MDF 18 mm laqueado oliva, frase impressa', '18 mm MDF, olive lacquer, printed tagline')),
              ('sapata', ('Sapata de fixação', 'Foot plate'), ('chapa de aço parafusada na base', 'steel plate bolted into the base'))]),
    dict(id='p02', cam='1_3Q_DIREITA', tier='Hero', cl='A',
         nome=('Display Garrafa · versão maior', 'Bottle Display · large'),
         lead=('O mesmo racional, maior: a garrafa à direita com 5 frentes e, ao lado, uma coluna que apresenta os três sabores, cada um com o seu drink.',
               'Same idea, bigger: the bottle on the right with 5 facings and a column presenting the three flavours, each with its signature drink.'),
         specs=[(('Medidas', 'Size'), ('109 × 223 × 46 cm', '109 × 223 × 46 cm')), (('Capacidade', 'Capacity'), ('60 garrafas · 3 níveis × 5 frentes × 2 faces', '60 bottles · 3 levels × 5 facings × 2 sides')),
                (('Estrutura', 'Structure'), ('metalon 40 × 80 + PS 3 mm, 11 cm', '40 × 80 steel tube + 3 mm PS, 11 cm')), (('Luz', 'Light'), ('fita de LED no meio da borda', 'LED strip along the edge')),
                (('Comunicação', 'Messaging'), ('drinks dos 3 sabores + descrição', 'the 3 flavour drinks + description')), (('Base', 'Base'), ('frase e jardim artificial', 'tagline and faux garden'))],
         eng=[('logo', ('Logo em letra-caixa', 'Built-up logo'), ('PS 10 mm, face impressa, nas duas faces', '10 mm PS, printed face, both sides')),
              ('carenagem', ('Carenagens frente e verso', 'Front and back skins'), ('PS 3 mm, impressão UV, coluna dos sabores', '3 mm PS, UV print, flavour column')),
              ('metalon', ('Quadro de metalon', 'Steel tube frame'), ('40 × 80 mm, pintura epóxi preta', '40 × 80 mm, black epoxy')),
              ('led', ('Borda com LED', 'LED edge'), ('fita de PS de 11 cm com LED 3000K', '11 cm PS edge band, 3000K LED')),
              ('prateleira', ('Prateleiras aramadas', 'Wire shelves'), ('3 níveis, epóxi oliva, 2 fileiras por face', '3 levels, olive epoxy, 2 rows per side')),
              ('porta_preco', ('Porta-preço', 'Price strip'), ('PS na cor de cada sabor', 'PS in each flavour colour')),
              ('jardim', ('Jardim', 'Garden'), ('folhagem artificial em bandeja', 'faux foliage in a tray')),
              ('base', ('Base', 'Base'), ('MDF 18 mm laqueado oliva, frase impressa', '18 mm MDF, olive lacquer, printed tagline')),
              ('sapata', ('Sapata de fixação', 'Foot plate'), ('chapa de aço parafusada na base', 'steel plate bolted into the base'))]),
    dict(id='p03', cam='2_3Q_ESQUERDA', tier='Support', cl='B',
         nome=('Display de chão em polionda', 'Corrugated floor display'),
         lead=('O mais leve e o mais florido: o logo livre dentro da coroa floral em faca especial, a frase na base e uma bandeja por sabor.',
               'The lightest and most floral: the logo framed by a die-cut floral crown, the tagline on the base and one tray per flavour.'),
         specs=[(('Medidas', 'Size'), ('50 × 166 × 27 cm (testeira 62 cm)', '50 × 166 × 27 cm (header 62 cm)')), (('Capacidade', 'Capacity'), ('36 garrafas · 3 bandejas × 6 × 2', '36 bottles · 3 trays × 6 × 2')),
                (('Material', 'Material'), ('polionda 4 mm reforçada', 'reinforced 4 mm corrugated PP')), (('Segurança', 'Safety'), ('barreira de PET cristal', 'clear PET front guard')),
                (('Montagem', 'Assembly'), ('encaixe + rebites plásticos', 'tab-lock + plastic rivets')), (('Faca especial', 'Die-cut'), ('testeira e laterais de folhas', 'leafy header and sides'))],
         eng=[('testeira', ('Testeira em faca', 'Die-cut header'), ('coroa floral com logo, polionda 4 mm', 'floral crown with logo, 4 mm corrugated')),
              ('lateral', ('Laterais em faca', 'Die-cut sides'), ('contorno de folhas, impressas dos 2 lados', 'leaf outline, printed both sides')),
              ('bandeja', ('Bandejas', 'Trays'), ('parede dupla, 6 × 2 garrafas cada', 'double wall, 6 × 2 bottles each')),
              ('pet', ('Barreira de PET', 'PET guard'), ('PET cristal 0,5 mm na frente de cada bandeja', '0.5 mm clear PET on each tray')),
              ('fundo', ('Fundo impresso', 'Printed back'), ('ilustrações botânicas em tom claro', 'soft botanical illustrations')),
              ('base', ('Base em colmeia', 'Honeycomb base'), ('frase impressa, reforço interno', 'printed tagline, internal bracing')),
              ('rebite', ('Rebites plásticos', 'Plastic rivets'), ('travam laterais e bandejas', 'lock sides and trays'))]),
    dict(id='p04', cam='1_3Q_DIREITA', tier='Support', cl='C',
         nome=('Glorifier de balcão', 'Counter glorifier'),
         lead=('No racional do glorifier do Camila Cocktail: uma chapa de PS calandrada que é base e fundo, as três garrafas sobre discos de luz e o fundo baixo, só com o logo.',
               'Built on our Camila Cocktail glorifier: one curved PS sheet forms base and back, the three bottles sit on light discs and a low back carries only the logo.'),
         specs=[(('Medidas', 'Size'), ('54 × 58,5 × 24 cm', '54 × 58.5 × 24 cm')), (('Capacidade', 'Capacity'), ('3 garrafas (1 por sabor)', '3 bottles (1 per flavour)')),
                (('Estrutura', 'Structure'), ('PS 3 mm calandrado + laterais', 'curved 3 mm PS + side plates')), (('Luz', 'Light'), ('discos de acrílico leitoso com LED', 'opal acrylic discs with LED')),
                (('Faca especial', 'Die-cut'), ('flores e frutas em camadas', 'layered flowers and fruit')), (('Frase', 'Tagline'), ('na frente da base', 'on the base front'))],
         eng=[('fundo', ('Fundo com logo', 'Back with logo'), ('PS 3 mm impresso, cantos arredondados', 'printed 3 mm PS, rounded corners')),
              ('disco', ('Discos de luz', 'Light discs'), ('acrílico leitoso 10 mm com LED', '10 mm opal acrylic with LED')),
              ('aro', ('Aros dourados', 'Gold rings'), ('acabamento metalizado', 'metallic finish')),
              ('camadas', ('Camadas botânicas', 'Botanical layers'), ('PS 3 mm em faca com pé de apoio', 'die-cut 3 mm PS on easel feet')),
              ('calandrado', ('Base calandrada', 'Curved base'), ('PS 3 mm impresso, frase na frente', 'printed 3 mm PS, tagline on front')),
              ('lateral', ('Laterais', 'Side plates'), ('PS creme, fecham o perfil', 'cream PS closing the profile')),
              ('rodape', ('Rodapé', 'Plinth'), ('preto recuado, passagem do cabo', 'recessed black, cable routing'))]),
    dict(id='p05', cam='1_CORREDOR', tier='Scale', cl='C',
         nome=('Kit gôndola · faixa + stoppers', 'Shelf kit · strip + stoppers'),
         lead=('No formato do Cepera: uma faixa alta no bloco com a marca e a frase no centro e, nas pontas, a garrafa-herói em faca, que avança pouco no corredor.',
               'Following our Cepera format: a tall shelf strip with brand and tagline in the centre and the hero bottle die-cut at each end, barely reaching into the aisle.'),
         specs=[(('Módulo', 'Module'), ('gôndola de 100 cm, bloco de 3 prateleiras', '100 cm shelf, 3-shelf block')), (('Faixa', 'Strip'), ('100 × 14 cm em PS, prateleira do meio', '100 × 14 cm PS, middle shelf')),
                (('Stoppers', 'Stoppers'), ('garrafa em faca, 9,6 × 37,5 cm, dupla face', 'bottle die-cut, 9.6 × 37.5 cm, double-sided')), (('Fixação', 'Fixing'), ('garra de PET na faixa', 'PET clip on the strip')),
                (('Réguas', 'Shelf edges'), ('uma cor por sabor', 'one colour per flavour')), (('Produtos', 'Products'), ('Grapefruit & Rose e Peach & Orange Blossom', 'Grapefruit & Rose and Peach & Orange Blossom'))],
         eng=[('faixa', ('Faixa de gôndola', 'Shelf strip'), ('PS 1 mm impresso, encaixe no porta-etiqueta', 'printed 1 mm PS, slots into the label rail')),
              ('stopper', ('Stoppers garrafa', 'Bottle stoppers'), ('PS 3 mm em faca, dupla face', 'die-cut 3 mm PS, double-sided')),
              ('garra', ('Garra', 'Clip'), ('PET cristal, prende o stopper na faixa', 'clear PET, holds stopper on the strip')),
              ('regua', ('Réguas', 'Shelf edges'), ('PS 1 mm na cor do sabor', '1 mm PS in flavour colour')),
              ('gondola', ('Gôndola da loja', 'Store shelving'), ('referência, não faz parte do kit', 'reference only, not part of the kit'))]),
]

# ------------------------------------------------------------------ imagens das telas de peça
for p in PECAS:
    P = p['id'].upper()
    hero, _ = estende(Image.open(R3 / P / f"{P}_{p['cam']}.png"), VW, VH)
    hero.save(IMG / f"{p['id']}_hero.jpg", quality=86, optimize=True, progressive=True)
    Image.open(R3 / P / f"{P}_{p['cam']}.png").convert('RGB').save(IMG / f"{p['id']}_hero_zoom.jpg", quality=86)
    ex = Image.open(ENG / f"{p['id']}_eng.png")
    eng, (ox, oy, k) = estende(ex, VW, VH)
    eng.save(IMG / f"{p['id']}_eng.jpg", quality=86, optimize=True, progressive=True)
    ex.convert('RGB').save(IMG / f"{p['id']}_eng_zoom.jpg", quality=86)
    anc = json.load(open(ENG / f"{p['id']}_eng.json"))['ancoras']
    pos = {}
    for g, (u, v) in anc.items():
        pos[g] = [(ox + u * ex.width * k) / VW * 100, (oy + v * ex.height * k) / VH * 100]
    # afasta marcadores sobrepostos
    chaves = [e[0] for e in p['eng'] if e[0] in pos]
    for _ in range(40):
        for i, a in enumerate(chaves):
            for b in chaves[i + 1:]:
                dx, dy = pos[a][0] - pos[b][0], (pos[a][1] - pos[b][1]) * VH / VW
                if (dx * dx + dy * dy) ** .5 < 4.2:
                    pos[a][1] -= 1.1; pos[b][1] += 1.1
    p['pos'] = pos

# ------------------------------------------------------------------ telas
def rodape(n):
    return f'<p class="rp"><span>75LAB · Diageo · Ketel One Botanical</span><span>{n:02d}</span></p>'


telas = []
telas.append(('Abertura / Opening', 'Capa / Cover', f'''
<section class="dk capa">
  <div class="capa-tx">
    <p class="eb">{T('Diageo · Ketel One Botanical · PDV', 'Diageo · Ketel One Botanical · Retail')}</p>
    <h1 class="disp">{T('O frescor em sua <i>melhor expressão.</i>', 'Freshness at its <i>finest.</i>')}</h1>
    <p class="lead">{T('Enxoval de PDV com cinco peças: da estratégia ao 3D, à engenharia e à realidade aumentada.', 'A five-piece retail kit: from strategy to 3D, engineering and augmented reality.')}</p>
    <p class="lbl">{T('75LAB · Dezembro de 2026', '75LAB · December 2026')}</p>
  </div>
  <img class="capa-img" src="../assets/img/botanical/conceito_trio.jpg" alt="Ketel One Botanical">
  {rodape(1)}
</section>'''))

telas.append(('Estratégia / Strategy', 'Desafio e estratégia / Challenge and strategy', f'''
<section class="alt estr">
  <div class="head">
    <p class="eb">{T('Desafio e estratégia', 'Challenge and strategy')}</p>
    <h2 class="t">{T('Levar a coquetelaria de Ketel One ao varejo com uma presença <i>modular, executável e acompanhável.</i>', "Bringing Ketel One's cocktail culture to retail through a <i>modular, executable and trackable</i> presence.")}</h2>
  </div>
  <div class="tres">
    <div class="card"><p class="lbl">Hero</p><p class="ct">{T('Módulo principal', 'Main module')}</p><p class="tx">{T('Destaca marca e garrafa, preço legível, retirada e reposição fáceis e comunicação que se troca sem descartar a estrutura.', 'Puts brand and bottle first, with readable pricing, easy pick-up and restock, and messaging that changes without scrapping the structure.')}</p></div>
    <div class="card"><p class="lbl">Support</p><p class="ct">{T('Materiais de apoio', 'Support materials')}</p><p class="tx">{T('Display leve, balcão, stopper, régua e porta-preço: visibilidade sem bloquear a circulação.', 'Lightweight display, counter unit, stopper, shelf edge and price strip: visibility without blocking the aisle.')}</p></div>
    <div class="card"><p class="lbl">Scale</p><p class="ct">{T('Expansão com critério', 'Scaling with criteria')}</p><p class="tx">{T('Componentes e conexões padronizados, biblioteca de configurações e auditoria por loja.', 'Standard parts and joints, a configuration library and store-level audits.')}</p></div>
  </div>
  <div class="clusters">
    <div><b>A</b><span>{T('Estratégico', 'Strategic')}</span><small>{T('módulo de piso completo · P01 e P02', 'full floor module · P01 and P02')}</small></div>
    <div><b>B</b><span>{T('Intermediário', 'Intermediate')}</span><small>{T('display reduzido · P03', 'compact floor display · P03')}</small></div>
    <div><b>C</b><span>{T('Compacto', 'Compact')}</span><small>{T('balcão ou kit de gôndola · P04 e P05', 'counter or shelf kit · P04 and P05')}</small></div>
  </div>
  {rodape(2)}
</section>'''))

telas.append(('Conceito / Concept', 'Conceito / Concept', f'''
<section class="cu conc">
  <div class="head">
    <p class="eb">{T('Conceito', 'Concept')}</p>
    <h2 class="t">{T('Três ideias que viram <i>construção</i>', 'Three ideas, built into <i>every piece</i>')}</h2>
  </div>
  <div class="tres">
    <figure><img src="../assets/img/botanical/ling_garrafa.jpg" alt="" data-zoom="../assets/img/botanical/zoom/ling_garrafa.jpg" data-grupo="conc"><figcaption><p class="n">01</p><p class="ct">{T('A garrafa vira arquitetura', 'The bottle becomes architecture')}</p><p class="tx">{T('A silhueta real da garrafa vira janela, estante e ilha. O shopper reconhece a marca antes de ler.', 'The real bottle silhouette becomes window, shelf and island. Shoppers recognise the brand before reading.')}</p></figcaption></figure>
    <figure><img src="../assets/img/botanical/ling_jardim.jpg" alt="" data-zoom="../assets/img/botanical/zoom/ling_jardim.jpg" data-grupo="conc"><figcaption><p class="n">02</p><p class="ct">{T('O jardim invade a peça', 'The garden takes over')}</p><p class="tx">{T('Folhagem artificial de jardim vertical com flores de laranjeira e rosas: durável e sem manutenção.', 'Faux vertical-garden foliage with orange blossoms and roses: durable and maintenance-free.')}</p></figcaption></figure>
    <figure><img src="../assets/img/botanical/ling_faca.jpg" alt="" data-zoom="../assets/img/botanical/zoom/ling_faca.jpg" data-grupo="conc"><figcaption><p class="n">03</p><p class="ct">{T('O rótulo em faca especial', 'The label, die-cut')}</p><p class="tx">{T('As ilustrações do rótulo (pêssego, toranja, pepino, rosas e hortelã) saem do papel em recortes de PS e polionda.', 'The label illustrations (peach, grapefruit, cucumber, roses, mint) leave the paper as PS and corrugated die-cuts.')}</p></figcaption></figure>
  </div>
  {rodape(3)}
</section>'''))

cards = []
for i, p in enumerate(PECAS):
    med = p['specs'][0][1]; cap = p['specs'][1][1]
    cards.append(f'''<a class="pc" href="#s{5 + i}"><img src="../assets/img/botanical/{p['id']}_capa.jpg" alt="">
      <span class="pc-tx"><b>{p['id'].upper()}</b><span class="ct">{T(*p['nome'])}</span><small>{p['tier']} · Cluster {p['cl']}</small><small>{T(*med)}</small><small>{T(*cap)}</small></span></a>''')
telas.append(('Enxoval / Kit', 'Enxoval / Retail kit', f'''
<section class="alt enx">
  <div class="head">
    <p class="eb">{T('Enxoval', 'Retail kit')}</p>
    <h2 class="t">{T('Cinco peças, três tamanhos de loja', 'Five pieces, three store sizes')}</h2>
  </div>
  <div class="cinco">{''.join(cards)}</div>
  <p class="note">{T('Toque numa peça para ver render, engenharia e AR.', 'Tap a piece to see render, engineering and AR.')}</p>
  {rodape(4)}
</section>'''))

for i, p in enumerate(PECAS):
    n = 5 + i
    sp = ''.join(f'<div><p class="lbl">{T(*k)}</p><p class="tx">{T(*v)}</p></div>' for k, v in p['specs'])
    det = ''.join(f'<img src="../assets/img/botanical/{p["id"]}_d{k}.jpg" alt="" data-zoom="../assets/img/botanical/zoom/{p["id"]}_d{k}.jpg" data-grupo="{p["id"]}">' for k in (1, 2))
    leg, mks = [], []
    for k, (g, nome, desc) in enumerate(p['eng'], 1):
        leg.append(f'<li><b>{k}</b><span><strong>{T(*nome)}</strong><small>{T(*desc)}</small></span></li>')
        if g in p['pos']:
            x, y = p['pos'][g]; mks.append(f'<span class="mk" style="left:{x:.2f}%;top:{y:.2f}%">{k}</span>')
    url = f'{AR_URL}?modelo={p["id"]}'
    telas.append(('Peças / Pieces', f'{p["id"].upper()} · {p["nome"][0]} / {p["nome"][1]}', f'''
<section class="peca" data-aba="render">
  <div class="vis">
    <img class="v-render" src="img/{p['id']}_hero.jpg" alt="" data-zoom="img/{p['id']}_hero_zoom.jpg" data-grupo="{p['id']}">
    <div class="v-eng"><img src="img/{p['id']}_eng.jpg" alt="" data-zoom="img/{p['id']}_eng_zoom.jpg" data-grupo="{p['id']}-eng">{''.join(mks)}</div>
    <div class="v-ar"><model-viewer data-src="{AR}{p['id']}.glb?v=1" poster="{AR}{p['id']}-poster.webp?v=1" alt="{p['nome'][0]} 3D"
        camera-controls auto-rotate auto-rotate-delay="1500" rotation-per-second="14deg" camera-orbit="-25deg 78deg auto"
        min-camera-orbit="auto 25deg auto" max-camera-orbit="auto 92deg auto" interaction-prompt="none" shadow-intensity="1" shadow-softness="0.9"
        environment-image="/ar/assets/hdr/supermercado.hdr" tone-mapping="neutral" exposure="1" ar ar-modes="webxr scene-viewer quick-look" ar-scale="fixed"></model-viewer>
      <p class="arraste">{T('Arraste para girar · role para aproximar', 'Drag to rotate · scroll to zoom')}</p></div>
  </div>
  <div class="txt">
    <p class="eb">{p['id'].upper()} · {p['tier']} · Cluster {p['cl']}</p>
    <h2 class="t">{T(*p['nome'])}</h2>
    <div class="abas" role="tablist">
      <button data-ir="render" role="tab">Render</button>
      <button data-ir="eng" role="tab">{T('Engenharia', 'Engineering')}</button>
      <button data-ir="ar" role="tab">{T('AR · 3D', 'AR · 3D')}</button>
    </div>
    <div class="t-render">
      <p class="tx lead2">{T(*p['lead'])}</p>
      <div class="det">{det}</div>
      <div class="sp">{sp}</div>
    </div>
    <div class="t-eng">
      <ol class="leg">{''.join(leg)}</ol>
      <p class="note">{T('Vista explodida do 3D. Materiais sugeridos: o executivo confirma medidas, espessuras e acabamentos.', 'Exploded view of the 3D model. Suggested materials: technical drawings confirm sizes, gauges and finishes.')}</p>
    </div>
    <div class="t-ar">
      <div class="qrbox"><div class="qr" data-url="{url}"></div>
        <div><p class="ct">{T('Veja em tamanho real', 'See it at real size')}</p>
        <ol class="passos"><li>{T('Aponte a câmera do celular para o código.', 'Point your phone camera at the code.')}</li>
        <li>{T('Toque em <b>Ver no meu espaço</b>.', 'Tap <b>Ver no meu espaço</b> (View in my space).')}</li>
        <li>{T('A peça aparece no chão, em escala real: ande em volta.', 'The piece appears on the floor at real scale: walk around it.')}</li></ol></div></div>
      <p class="tx">{T('iPhone (Safari) e Android (Chrome), sem aplicativo. Peça vazia, sem produtos.', 'iPhone (Safari) and Android (Chrome), no app needed. Empty piece, no products.')}</p>
      <a class="abrir-ar" href="{url}" target="_blank" rel="noopener">{T('Abrir a página de AR ↗', 'Open the AR page ↗')}</a>
    </div>
  </div>
  {rodape(n)}
</section>'''))

telas.append(('Próximos passos / Next steps', 'Próximos passos / Next steps', f'''
<section class="dk prox">
  <div class="head">
    <p class="eb">{T('Próximos passos', 'Next steps')}</p>
    <h2 class="t">{T('Do 3D aprovado à <i>loja</i>', 'From approved 3D to <i>store</i>')}</h2>
  </div>
  <ol class="linha">
    <li><b>01</b><span class="ct">{T('Aprovação do 3D', '3D approval')}</span><small>{T('ajustes finais das cinco peças', 'final tweaks to the five pieces')}</small></li>
    <li><b>02</b><span class="ct">{T('Executivo e cotação', 'Drawings and quote')}</span><small>{T('medidas da geometria, planificados e caderno de cotação', 'measured drawings, flat patterns and quote book')}</small></li>
    <li><b>03</b><span class="ct">{T('Protótipo', 'Prototype')}</span><small>{T('montagem, estabilidade, abastecimento e custo', 'assembly, stability, stocking and cost')}</small></li>
    <li><b>04</b><span class="ct">{T('Piloto', 'Pilot')}</span><small>{T('lojas A, B e C com auditoria de execução', 'A, B and C stores with execution audits')}</small></li>
    <li><b>05</b><span class="ct">{T('Escala', 'Scale')}</span><small>{T('por cluster, onde os critérios forem atendidos', 'by cluster, where criteria are met')}</small></li>
  </ol>
  <div class="fim">
    <div class="qrbox"><div class="qr" data-url="{AR_URL}"></div><div><p class="ct">{T('Todo o enxoval em AR', 'The whole kit in AR')}</p><p class="tx">{T('Cinco peças em tamanho real, no celular.', 'Five pieces at real size, on your phone.')}</p></div></div>
    <a class="abrir-ar" href="../" target="_blank" rel="noopener">{T('Planejamento completo (62 telas) ↗', 'Full planning deck (62 slides) ↗')}</a>
  </div>
  {rodape(10)}
</section>'''))

assert len(telas) == 10, len(telas)

secoes = []
for cap, titulo, src in telas:
    src = src.strip().replace('<section class="', f'<section data-cap="{html.escape(cap)}" data-titulo="{html.escape(titulo)}" class="slide ', 1)
    secoes.append(src)

pagina = f'''<!doctype html>
<html lang="pt-BR" data-lang="pt">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="author" content="75LAB">
<meta name="robots" content="noindex">
<title>Ketel One Botanical · PDV — 75LAB</title>
<meta name="description" content="Ketel One Botanical: enxoval de PDV em 10 telas, PT/EN, com engenharia e realidade aumentada. Retail kit in 10 slides with engineering and AR.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Instrument+Sans:wght@400;500;600;700&display=swap">
<link rel="stylesheet" href="../assets/css/telas.css">
<link rel="stylesheet" href="../assets/css/app.css">
<link rel="stylesheet" href="deck10.css?v=1">
<script>(function(){{try{{var q=new URLSearchParams(location.search).get('lang')||localStorage.getItem('ko-lang');if(q==='en'||q==='pt')document.documentElement.dataset.lang=q}}catch(e){{}}}})()</script>
<script type="module" src="../assets/vendor/model-viewer.min.js"></script>
<script defer src="../assets/vendor/qrcode.min.js"></script>
</head>
<body>
<div id="barra" aria-hidden="true"><div id="prog"></div></div>
<nav id="ctl" aria-label="Navegação">
  <span class="marca">Ketel One <i>×</i> <span class="logo75" role="img" aria-label="75LAB"></span></span>
  <button id="lang" aria-label="Idioma / Language"><span data-l="pt">PT</span><span data-l="en">EN</span></button>
  <button id="ant" aria-label="Tela anterior">‹</button>
  <span id="num">1 / 10</span>
  <button id="prox" aria-label="Próxima tela">›</button>
  <button id="abrir" aria-label="Abrir sumário (tecla M)">{T('Sumário', 'Contents')}</button>
</nav>
<div id="sumario" hidden>
  <div class="sum-in">
    <div class="sum-top"><p>{T('Sumário', 'Contents')}</p><button id="fechar" aria-label="Fechar sumário">{T('Fechar', 'Close')} ✕</button></div>
    <div id="lista"></div>
  </div>
</div>
<main id="stage">
{chr(10).join(secoes)}
</main>
<script src="../assets/js/app.js"></script>
<script src="../assets/js/zoom.js"></script>
<script src="deck10.js?v=1"></script>
</body>
</html>
'''
(OUT / 'index.html').write_text(pagina, encoding='utf-8')
print('botanical/index.html', len(telas), 'telas')
