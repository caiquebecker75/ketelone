#!/usr/bin/env python3
"""Apresentação de 10 telas, EN/PT, do enxoval Ketel One Botanical no roteiro sugerido pelo Daniel Coimbra
(casedeck 75lab-ketelone-global, 02/12/2026), com o AR interativo e a engenharia das peças incorporados:
capa, quem somos, conceito, enxoval, P01+P02, P03+P04, P05 (seletor de peça e abas Render · Engenharia · AR),
engenharia com as cinco vistas explodidas, serviço internacional e contato.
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
VER = {'p05': 2}                                     # versão do glb/poster no AR (P05 refeito com a frase legal)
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


# ------------------------------------------------------------------ peças: nome curto (seletor) e legendas da vista explodida
PECAS = {
    'p01': dict(cam='1_3Q_DIREITA', nome=('Display Garrafa', 'Bottle Display'), curto=('Display Garrafa', 'Bottle Display'),
                eng=[('logo', ('Logo em letra-caixa', 'Built-up logo'), ('PS 10 mm, face impressa, nas duas faces', '10 mm PS, printed face, both sides')),
                     ('carenagem', ('Carenagens frente e verso', 'Front and back skins'), ('PS 3 mm, impressão UV, garrafa vazada', '3 mm PS, UV print, bottle cut-out')),
                     ('metalon', ('Quadro de metalon', 'Steel tube frame'), ('30 × 30 mm, pintura epóxi preta', '30 × 30 mm, black epoxy')),
                     ('led', ('Borda com LED', 'LED edge'), ('fita de PS com LED 3000K, 12 V', 'PS edge band, 3000K LED, 12 V')),
                     ('prateleira', ('Prateleiras aramadas', 'Wire shelves'), ('3 níveis, epóxi oliva, 2 fileiras por face', '3 levels, olive epoxy, 2 rows per side')),
                     ('porta_preco', ('Porta-preço', 'Price strip'), ('PS na cor de cada sabor', 'PS in each flavour colour')),
                     ('jardim', ('Jardim e facas', 'Garden and die cuts'), ('folhagem artificial + frutas em PS 3 mm', 'faux foliage + 3 mm PS fruit')),
                     ('base', ('Base', 'Base'), ('MDF 18 mm laqueado oliva, frase impressa', '18 mm MDF, olive lacquer, printed line')),
                     ('sapata', ('Sapata de fixação', 'Foot plate'), ('chapa de aço parafusada na base', 'steel plate bolted into the base'))]),
    'p02': dict(cam='1_3Q_DIREITA', nome=('Display Garrafa, maior', 'Bottle Display, larger'), curto=('Versão maior', 'Larger version'),
                eng=[('logo', ('Logo em letra-caixa', 'Built-up logo'), ('PS 10 mm, face impressa, nas duas faces', '10 mm PS, printed face, both sides')),
                     ('carenagem', ('Carenagens frente e verso', 'Front and back skins'), ('PS 3 mm, impressão UV, coluna dos sabores', '3 mm PS, UV print, flavour column')),
                     ('metalon', ('Quadro de metalon', 'Steel tube frame'), ('40 × 80 mm, pintura epóxi preta', '40 × 80 mm, black epoxy')),
                     ('led', ('Borda com LED', 'LED edge'), ('fita de PS de 11 cm com LED 3000K', '11 cm PS edge band, 3000K LED')),
                     ('prateleira', ('Prateleiras aramadas', 'Wire shelves'), ('3 níveis, epóxi oliva, 2 fileiras por face', '3 levels, olive epoxy, 2 rows per side')),
                     ('porta_preco', ('Porta-preço', 'Price strip'), ('PS na cor de cada sabor', 'PS in each flavour colour')),
                     ('jardim', ('Jardim', 'Garden'), ('folhagem artificial em bandeja', 'faux foliage in a tray')),
                     ('base', ('Base', 'Base'), ('MDF 18 mm laqueado oliva, frase impressa', '18 mm MDF, olive lacquer, printed line')),
                     ('sapata', ('Sapata de fixação', 'Foot plate'), ('chapa de aço parafusada na base', 'steel plate bolted into the base'))]),
    'p03': dict(cam='2_3Q_ESQUERDA', nome=('Display de chão', 'Floor display'), curto=('Display de chão', 'Floor display'),
                eng=[('testeira', ('Testeira em faca', 'Die cut header'), ('coroa floral com logo, polionda 4 mm', 'floral crown with logo, 4 mm corrugated')),
                     ('lateral', ('Laterais em faca', 'Die cut sides'), ('contorno de folhas, impressas dos 2 lados', 'leaf outline, printed both sides')),
                     ('bandeja', ('Bandejas', 'Trays'), ('parede dupla, 6 × 2 garrafas cada', 'double wall, 6 × 2 bottles each')),
                     ('pet', ('Barreira de PET', 'PET barrier'), ('PET cristal 0,5 mm na frente de cada bandeja', '0.5 mm clear PET on each tray')),
                     ('fundo', ('Fundo impresso', 'Printed back'), ('ilustrações botânicas em tom claro', 'soft botanical illustrations')),
                     ('base', ('Base em colmeia', 'Honeycomb base'), ('frase impressa, reforço interno', 'printed line, internal bracing')),
                     ('rebite', ('Rebites plásticos', 'Plastic rivets'), ('travam laterais e bandejas', 'lock sides and trays'))]),
    'p04': dict(cam='1_3Q_DIREITA', nome=('Glorifier de balcão', 'Counter glorifier'), curto=('Glorifier de balcão', 'Counter glorifier'),
                eng=[('fundo', ('Fundo com logo', 'Back with logo'), ('PS 3 mm impresso, cantos arredondados', 'printed 3 mm PS, rounded corners')),
                     ('disco', ('Discos de luz', 'Light discs'), ('acrílico leitoso 10 mm com LED', '10 mm milky acrylic with LED')),
                     ('aro', ('Aros dourados', 'Gold rings'), ('acabamento metalizado', 'metallic finish')),
                     ('camadas', ('Camadas botânicas', 'Botanical layers'), ('PS 3 mm em faca com pé de apoio', 'die cut 3 mm PS on easel feet')),
                     ('calandrado', ('Base calandrada', 'Curved base'), ('PS 3 mm impresso, frase na frente', 'printed 3 mm PS, line on the front')),
                     ('lateral', ('Laterais', 'Side plates'), ('PS creme, fecham o perfil', 'cream PS closing the profile')),
                     ('rodape', ('Rodapé', 'Plinth'), ('preto recuado, passagem do cabo', 'recessed black, cable routing'))]),
    'p05': dict(cam='1_CORREDOR', nome=('Kit gôndola', 'Shelf kit'), curto=('Kit gôndola', 'Shelf kit'),
                eng=[('faixa', ('Faixa de gôndola', 'Shelf strip'), ('PS 1 mm impresso, frase legal no rodapé', 'printed 1 mm PS, legal line along the foot')),
                     ('stopper', ('Stoppers garrafa', 'Bottle stoppers'), ('PS 3 mm em faca, dupla face', 'die cut 3 mm PS, double sided')),
                     ('garra', ('Garra', 'Clip'), ('PET cristal, prende o stopper na faixa', 'clear PET, holds the stopper on the strip')),
                     ('regua', ('Réguas', 'Rails'), ('PS 1 mm na cor do sabor', '1 mm PS in the flavour colour')),
                     ('gondola', ('Gôndola da loja', 'Store shelving'), ('referência, não faz parte do kit', 'reference only, not part of the kit'))]),
}
ORDEM = ['p01', 'p02', 'p03', 'p04', 'p05']

# ------------------------------------------------------------------ imagens: render e vista explodida (com marcadores) de cada peça
for pid in ORDEM:
    p = PECAS[pid]; P = pid.upper()
    src = Image.open(R3 / P / f"{P}_{p['cam']}.png")
    estende(src, VW, VH)[0].save(IMG / f'{pid}_hero.jpg', quality=86, optimize=True, progressive=True)
    src.convert('RGB').save(IMG / f'{pid}_hero_zoom.jpg', quality=86)
    ex = Image.open(ENG / f'{pid}_eng.png')
    eng, (ox, oy, k) = estende(ex, VW, VH)
    eng.save(IMG / f'{pid}_eng.jpg', quality=86, optimize=True, progressive=True)
    ex.convert('RGB').save(IMG / f'{pid}_eng_zoom.jpg', quality=86)
    th = ex.convert('RGB'); th.thumbnail((640, 706), Image.LANCZOS); th.save(IMG / f'{pid}_eng_th.jpg', quality=84, optimize=True)
    anc = json.load(open(ENG / f'{pid}_eng.json'))['ancoras']
    pos = {g: [(ox + u * ex.width * k) / VW * 100, (oy + v * ex.height * k) / VH * 100] for g, (u, v) in anc.items()}
    chaves = [e[0] for e in p['eng'] if e[0] in pos]
    for _ in range(40):                                  # afasta marcadores sobrepostos
        for i, a in enumerate(chaves):
            for b in chaves[i + 1:]:
                dx, dy = pos[a][0] - pos[b][0], (pos[a][1] - pos[b][1]) * VH / VW
                if (dx * dx + dy * dy) ** .5 < 4.2:
                    pos[a][1] -= 1.1; pos[b][1] += 1.1
    p['pos'] = pos


# ------------------------------------------------------------------ peças de texto comuns
def rodape(n):
    return f'<p class="rp"><span>75LAB · Ketel One Botanical</span><span>{n:02d}</span></p>'


def ewhat(pt, en):
    return f'<div class="sw"><p class="lbl">{T("E daí", "So what")}</p><p class="sw-t">{T(pt, en)}</p></div>'


def specs(lista):
    return '<div class="sp">' + ''.join(f'<div><p class="lbl">{T(*k)}</p><p class="tx">{T(*v)}</p></div>' for k, v in lista) + '</div>'


telas = []          # (cap_pt, cap_en, titulo_pt, titulo_en, html)

# 1 · capa
telas.append(('Abertura', 'Opening', 'A coquetelaria, levada para o corredor', 'The cocktail bar, moved into the aisle', f'''
<section class="dk capa">
  <div class="capa-tx">
    <p class="eb">{T('75LAB · Trade marketing · São Paulo', '75LAB · Trade marketing · São Paulo')}</p>
    <h1 class="disp">{T('A coquetelaria,<br>levada para <i>o corredor</i>', 'The cocktail bar,<br>moved into <i>the aisle</i>')}</h1>
    <p class="lead">{T('Ninguém nos pediu. Escolhemos a linha Ketel One Botanical, desenhamos um sistema completo de PDV e detalhamos cada peça até a faca, para esta conversa começar com algo real no lugar de um deck de credenciais.',
                       'Nobody briefed us. We picked Ketel One Botanical, designed a full point of sale system for it and engineered every piece down to the cut file, so this conversation could open with something real instead of a credentials deck.')}</p>
    <p class="lbl">{T('Ketel One Botanical · sistema de trade por iniciativa própria', 'Ketel One Botanical · self-initiated trade system')}</p>
  </div>
  <img class="capa-img" src="../assets/img/botanical/conceito_trio.jpg" alt="Ketel One Botanical">
  {rodape(1)}
</section>'''))

# 2 · quem vocês estariam contratando
frentes = [(('Estratégia', 'Strategy'), ('Leitura de canal, calendário integrado, curadoria do que entra na loja', 'Channel reading, integrated calendar, curation of what is allowed into the store'), ('Time próprio', 'Our team'), ''),
           (('Design', 'Design'), ('Direção de arte, engenharia de peça, 3D e arte-final, sob um diretor de criação', 'Art direction, piece engineering, 3D and final artwork, all under one creative director'), ('Time próprio', 'Our team'), ''),
           (('Produção', 'Production'), ('Cotação, protótipo, QA e logística executados por parceiros homologados sob contrato nosso, e o cliente trata com uma empresa', 'Quoting, prototype, quality control and logistics run by vetted partners under our contract, so you deal with one company'), ('Rede de parceiros', 'Vetted partner network'), ' rede'),
           (('Tecnologia', 'Technology'), ('BIM e AR para aprovar a peça dentro da loja real antes da faca, rastreio por peça depois do envio', 'BIM and AR to approve the piece inside the real store before the cutting table, per piece tracking after it ships'), ('Time próprio', 'Our team'), '')]
fr = ''.join(f'<div class="frente{c}"><span class="n">{i:02d}</span><p class="ct">{T(*a)}</p><p class="tx">{T(*b)}</p><span class="selo">{T(*s)}</span></div>'
             for i, (a, b, s, c) in enumerate(frentes, 1))
telas.append(('75LAB', '75LAB', 'Montamos a estrutura, não só a campanha', 'We build the structure, not just the campaign', f'''
<section class="alt quem">
  <div class="head">
    <p class="eb">01 · {T('Quem vocês estariam contratando', 'Who you would be hiring')}</p>
    <h2 class="t">{T('Montamos a estrutura, <i>não só a campanha</i>', 'We build the structure, <i>not just the campaign</i>')}</h2>
  </div>
  <div class="quatro">{fr}</div>
  <p class="note">{T('Daniel Coimbra, 20 anos de indústria (Kraft, Mondelez, Unilever, Whirlpool) · Caique Becker, 15 anos de varejo (GPA, Extra, Minuto Pão de Açúcar)',
                     'Daniel Coimbra, 20 years on the industry side (Kraft, Mondelez, Unilever, Whirlpool) · Caique Becker, 15 years on the retail side (GPA, Extra, Minuto Pão de Açúcar)')}</p>
  {ewhat('Vocês informam um time, em vez de gerir quatro fornecedores para pôr uma campanha na loja', 'You brief one team instead of managing four suppliers to get one campaign onto the shop floor')}
  {rodape(2)}
</section>'''))

# 3 · conceito
conc = [('p01_d1', ('A garrafa como arquitetura', 'The bottle as architecture'), ('A silhueta real vira janela, estante e ilha, e o shopper reconhece a marca antes de ler', 'The real silhouette becomes window, shelf and island, so the shopper recognises the brand before reading a word')),
        ('ling_jardim', ('O jardim invade a peça', 'The garden invades the piece'), ('Folhagem de jardim vertical com flor de laranjeira e rosas, durável e sem manutenção na loja', 'Vertical garden foliage with orange blossom and roses, durable and free of maintenance in store')),
        ('ling_faca', ('A embalagem em faca especial', 'The label, die cut'), ('Pêssego, toranja, pepino, rosa e hortelã saem do rótulo em recortes de PS e papelão', 'Peach, grapefruit, cucumber, rose and mint step off the label into cut polystyrene and board'))]
figs = ''.join(f'<figure><img src="../assets/img/botanical/{im}.jpg" alt="" data-zoom="../assets/img/botanical/zoom/{im}.jpg" data-grupo="conc"><figcaption><p class="n">{i:02d}</p><p class="ct">{T(*a)}</p><p class="tx">{T(*b)}</p></figcaption></figure>'
               for i, (im, a, b) in enumerate(conc, 1))
telas.append(('Conceito e enxoval', 'Concept and system', 'Um jardim de frescor no meio do corredor', 'A garden in the middle of the aisle', f'''
<section class="conc">
  <div class="head">
    <p class="eb">02 · {T('Conceito e linguagem', 'Concept and visual language')}</p>
    <h2 class="t">{T('Um jardim de frescor <i>no meio do corredor</i>', 'A garden in the middle of <i>the aisle</i>')}</h2>
  </div>
  <div class="tres">{figs}</div>
  {ewhat('O ativo de marca já está na garrafa, e o display toma emprestado esse patrimônio em vez de inventar outro', 'The brand asset is already on the bottle, so the display borrows equity instead of inventing a new one')}
  {rodape(3)}
</section>'''))

# 4 · o enxoval
sist = [('p01', 'A', ('Ilha dupla face, 48 garrafas', 'Double sided island, 48 bottles'), 5),
        ('p02', 'A', ('60 garrafas e cinco frentes', '60 bottles and five facings'), 5),
        ('p03', 'B', ('36 garrafas, coroa floral em faca', '36 bottles, floral crown die cut'), 6),
        ('p04', 'C', ('Três garrafas sobre discos de luz', 'Three bottles on lit discs'), 6),
        ('p05', 'C', ('Faixa de marca e stoppers garrafa-herói', 'Brand strip and hero bottle stoppers'), 7)]
cards = ''.join(f'''<a class="pc" href="#s{s}" data-abre="{pid}"><img src="../assets/img/botanical/{pid}_capa.jpg" alt="">
      <span class="pc-tx"><b>{pid.upper()} · Cluster {cl}</b><span class="ct">{T(*PECAS[pid]['nome'])}</span><small>{T(*d)}</small></span></a>''' for pid, cl, d, s in sist)
telas.append(('Conceito e enxoval', 'Concept and system', 'Uma linguagem, cinco peças', 'One language, five pieces', f'''
<section class="dk enx">
  <div class="head">
    <p class="eb">03 · {T('O enxoval', 'The system')}</p>
    <h2 class="t">{T('Uma linguagem, cinco peças, <i>três tamanhos de loja</i>', 'One language, five pieces, <i>three store sizes</i>')}</h2>
  </div>
  <div class="cinco">{cards}</div>
  {ewhat('A loja de destaque e a loja de esquina levam a mesma marca, cada uma no investimento que merece', 'A flagship store and a corner store carry the same brand, each at the investment it deserves')}
  {rodape(4)}
</section>'''))


# 5 a 7 · telas de peça: seletor de peça (quando há duas), abas Render · Engenharia · AR
def tela_peca(n, ids, cls, eb, titulo, sp, sw):
    vis, leg, ar, det = [], [], [], []
    for pid in ids:
        det.append(f'<div class="det" data-p="{pid}">' + ''.join(
            f'<img src="../assets/img/botanical/{pid}_d{k}.jpg" alt="" data-zoom="../assets/img/botanical/zoom/{pid}_d{k}.jpg" data-grupo="{pid}">' for k in (1, 2)) + '</div>')
        p = PECAS[pid]; v = VER.get(pid, 1)
        mks = []; li = []
        for k, (g, nome, desc) in enumerate(p['eng'], 1):
            li.append(f'<li><b>{k}</b><span><strong>{T(*nome)}</strong><small>{T(*desc)}</small></span></li>')
            if g in p['pos']:
                x, y = p['pos'][g]; mks.append(f'<span class="mk" style="left:{x:.2f}%;top:{y:.2f}%">{k}</span>')
        vis.append(f'''<img class="v-render" data-p="{pid}" src="img/{pid}_hero.jpg" alt="{p['nome'][1]}" data-zoom="img/{pid}_hero_zoom.jpg" data-grupo="{pid}">
    <div class="v-eng" data-p="{pid}"><img src="img/{pid}_eng.jpg" alt="" data-zoom="img/{pid}_eng_zoom.jpg" data-grupo="{pid}-eng">{''.join(mks)}</div>
    <div class="v-ar" data-p="{pid}"><model-viewer data-src="{AR}{pid}.glb?v={v}" poster="{AR}{pid}-poster.webp?v={v}" alt="{p['nome'][1]} 3D"
        camera-controls auto-rotate auto-rotate-delay="1500" rotation-per-second="14deg" camera-orbit="-25deg 78deg auto"
        min-camera-orbit="auto 25deg auto" max-camera-orbit="auto 92deg auto" interaction-prompt="none" shadow-intensity="1" shadow-softness="0.9"
        environment-image="/ar/assets/hdr/supermercado.hdr" tone-mapping="neutral" exposure="1" ar ar-modes="webxr scene-viewer quick-look" ar-scale="fixed"></model-viewer>
      <p class="arraste">{T('Arraste para girar · role para aproximar', 'Drag to rotate · scroll to zoom')}</p></div>''')
        leg.append(f'<ol class="leg" data-p="{pid}">{"".join(li)}</ol>')
        ar.append(f'''<div class="qrbox" data-p="{pid}"><div class="qr" data-url="{AR_URL}?modelo={pid}"></div>
        <div><p class="ct">{T('Veja em tamanho real', 'See it at real size')}</p>
        <ol class="passos"><li>{T('Aponte a câmera do celular para o código.', 'Point your phone camera at the code.')}</li>
        <li>{T('Confirme a idade e toque em <b>Ver no meu espaço</b>.', 'Confirm your age and tap <b>Ver no meu espaço</b> (view in my space).')}</li>
        <li>{T('A peça aparece no chão, em escala real: ande em volta.', 'The piece appears on the floor at real scale: walk around it.')}</li></ol></div></div>
      <a class="abrir-ar" data-p="{pid}" href="{AR_URL}?modelo={pid}" target="_blank" rel="noopener">{T('Abrir a página de AR ↗', 'Open the AR page ↗')}</a>''')
    sel = ''
    if len(ids) > 1:
        sel = '<div class="selp" role="group">' + ''.join(
            f'<button data-sel="{pid}"><b>{pid.upper()}</b> {T(*PECAS[pid]["curto"])}</button>' for pid in ids) + '</div>'
    return f'''
<section class="peca {cls}" data-aba="render" data-peca="{ids[0]}">
  <div class="vis">
    {(chr(10) + '    ').join(vis)}
  </div>
  <div class="txt">
    <p class="eb">{eb}</p>
    <h2 class="t">{titulo}</h2>
    {sel}
    <div class="abas" role="tablist">
      <button data-ir="render" role="tab">Render</button>
      <button data-ir="eng" role="tab">{T('Engenharia', 'Engineering')}</button>
      <button data-ir="ar" role="tab">AR · 3D</button>
    </div>
    <div class="t-render">{sp}{''.join(det)}</div>
    <div class="t-eng">{''.join(leg)}<p class="note">{T('Vista explodida do 3D. Materiais sugeridos: o executivo confirma medidas, espessuras e acabamentos.', 'Exploded view of the 3D model. Suggested materials: the technical drawings confirm sizes, gauges and finishes.')}</p></div>
    <div class="t-ar">{''.join(ar)}<p class="tx pq">{T('iPhone (Safari) e Android (Chrome), sem aplicativo. Peça vazia, sem produtos. Conteúdo restrito a maiores de 18 anos.', 'iPhone (Safari) and Android (Chrome), no app needed. Empty piece, no products. Content gated to adults of legal drinking age.')}</p></div>
    {sw}
  </div>
  {rodape(n)}
</section>'''


telas.append(('As peças', 'The pieces', 'P01 · P02 · Ilha de destaque', 'P01 · P02 · Hero island', tela_peca(
    5, ['p01', 'p02'], 'alt', f"04 · Hero · cluster A",
    T('A ilha de destaque <i>paga o chão que ocupa</i>', 'The hero island earns <i>the floor it takes</i>'),
    specs([(('Medidas', 'Size'), ('P01 62 × 206 × 44 cm · P02 109 × 223 × 46 cm', 'P01 62 × 206 × 44 cm · P02 109 × 223 × 46 cm')),
           (('Capacidade', 'Capacity'), ('P01 48 garrafas · P02 60 garrafas, as duas dupla face', 'P01 48 bottles · P02 60 bottles, both double sided')),
           (('Estrutura', 'Structure'), ('P01 metalon 30 × 30 · P02 metalon 40 × 80 com borda de 11 cm, as duas com PS de 3 mm', 'P01 30 × 30 steel tube · P02 40 × 80 steel tube with an 11 cm edge, both skinned in 3 mm polystyrene')),
           (('Prateleiras', 'Shelves'), ('Aramado epóxi oliva, com aba e porta-preço', 'Olive epoxy wire, with lip and price holder')),
           (('Luz', 'Light'), ('Fita de LED no meio da borda', 'LED strip running along the mid edge')),
           (('Base', 'Base'), ('Jardim artificial e botânicos em faca', 'Artificial garden and die cut botanicals'))]),
    ewhat('Dois tamanhos de uma ideia, e uma aprovação só cobre os dois formatos', 'Two sizes of one idea, so a single approval covers both store formats'))))

telas.append(('As peças', 'The pieces', 'P03 · P04 · Apoio', 'P03 · P04 · Support', tela_peca(
    6, ['p03', 'p04'], '', f"05 · {T('Apoio · clusters B e C', 'Support · clusters B and C')}",
    T('A mesma linguagem <i>numa fração do espaço</i>', 'The same language at <i>a fraction of the footprint</i>'),
    specs([(('P03', 'P03'), ('50 × 166 × 27 cm · 36 garrafas', '50 × 166 × 27 cm · 36 bottles')),
           (('Material', 'Material'), ('Polionda 4 mm reforçada, base em colmeia, barreira de PET cristal em cada bandeja', '4 mm reinforced corrugated plastic, honeycomb base, clear PET barrier on every tray')),
           (('P04', 'P04'), ('54 × 58,5 × 24 cm · 3 garrafas, uma por sabor', '54 × 58.5 × 24 cm · 3 bottles, one per flavour')),
           (('Material', 'Material'), ('PS de 3 mm calandrado, discos de acrílico leitoso com LED e aro dourado', 'Curved 3 mm polystyrene, milky acrylic discs with LED and a gold ring')),
           (('Montagem', 'Assembly'), ('Encaixe, com rebites plásticos no P03, sem ferramenta na loja', 'Slot fit, with plastic rivets on P03, no tools on the shop floor'))]),
    ewhat('A peça mais barata da linha é a mais florida, e o orçamento não aparece na loja', 'The cheapest piece in the range is the most floral one, so the budget never shows in store'))))

telas.append(('As peças', 'The pieces', 'P05 · Kit gôndola', 'P05 · Shelf kit', tela_peca(
    7, ['p05'], 'alt', f"06 · {T('Escala · cluster C', 'Scale · cluster C')}",
    T('Na gôndola lê como Ketel One <i>sem roubar o corredor</i>', 'At shelf it reads as Ketel One <i>without stealing the aisle</i>'),
    specs([(('Módulo', 'Module'), ('Gôndola de 100 cm, bloco de três prateleiras', '100 cm bay, a block of three shelves')),
           (('Faixa', 'Strip'), ('100 × 14 cm em PS na prateleira do meio, marca e frase ao centro, frase legal no rodapé', '100 × 14 cm polystyrene on the middle shelf, brand and line on the centre, legal line along the foot')),
           (('Stoppers', 'Stoppers'), ('Garrafa em faca, 9,6 × 37,5 cm, dupla face, garra de PET, avançando pouco no corredor', 'Die cut bottle, 9.6 × 37.5 cm, double sided, PET clip, barely into the aisle')),
           (('Réguas', 'Rails'), ('Uma cor por sabor nas outras prateleiras', 'One colour per flavour on the remaining shelves'))]),
    ewhat('Esta é a peça que escala para centenas de lojas, e é também a mais barata de enviar', 'This is the piece that scales to hundreds of stores, and it is also the cheapest to ship'))))

# 8 · engenharia: as cinco vistas explodidas + garrafa, planograma e categoria
vistas = ''.join(f'''<figure><img src="img/{pid}_eng_th.jpg" alt="" data-zoom="img/{pid}_eng_zoom.jpg" data-grupo="eng-todas"><figcaption><b>{pid.upper()}</b> {T(*PECAS[pid]['curto'] if pid != 'p02' else ('Display Garrafa, maior', 'Bottle Display, larger'))}</figcaption></figure>'''
                 for pid in ORDEM)
pontos = [(('A garrafa, medida', 'The bottle, measured'), ('A garrafa de 700 ml foi modelada a partir da foto oficial, Ø 6,95 por 32 cm, com rótulo, faixa e tampa nas posições reais', 'The 700 ml bottle was modelled from the official photograph, 6.95 cm across and 32 cm tall, with label, band and cap in their real positions')),
          (('O planograma, conferido', 'The planogram, checked'), ('Um sabor por nível ou coluna, nunca intercalado, Grapefruit &amp; Rose na altura dos olhos. A verificação automática devolve zero colisões e zero garrafas sem apoio nas cinco peças', 'One flavour per level or column, never interleaved, Grapefruit &amp; Rose at eye level. The automatic check returns zero collisions and zero unsupported bottles across all five pieces')),
          (('A categoria, respeitada', 'The category, respected'), ('Toda peça leva o painel legal e a venda proibida a menores, e o conteúdo de QR é restrito a adultos, redigido pelo código de marketing do dono da marca', "Every piece carries the legal panel and the no sale to minors line, and any QR content is gated to adults, drafted to the brand owner's marketing code"))]
pts = ''.join(f'<div><p class="ct">{T(*a)}</p><p class="tx">{T(*b)}</p></div>' for a, b in pontos)
telas.append(('Engenharia', 'Engineering', 'Cada peça nasce da garrafa real', 'Every piece is modelled from the real bottle', f'''
<section class="dk engt">
  <div class="head">
    <p class="eb">07 · {T('Engenharia e comunicação responsável', 'Engineering and responsible communication')}</p>
    <h2 class="t">{T('Cada peça nasce da garrafa real, <i>não de um desenho</i>', 'Every piece is modelled from the real bottle, <i>not from a sketch</i>')}</h2>
  </div>
  <div class="vistas">{vistas}</div>
  <div class="pontos">{pts}</div>
  {ewhat('O que vocês aprovam na tela é o que a mesa de corte recebe, e o protótipo não traz surpresa', 'What you approve on screen is what the cutting table receives, so the prototype holds no surprises')}
  {rodape(8)}
</section>'''))

# 9 · serviço internacional a partir do Brasil
brasil = [(('Cotado e faturado em reais', 'Quoted and invoiced in reais'), ('Estratégia, design e engenharia 3D são cotados na moeda brasileira. Um orçamento em dólar, euro ou libra compra mais dessas horas aqui do que em Londres, Nova York ou Amsterdã, e as telas que vocês acabaram de ler são o que essas horas produzem.', 'Strategy, design and 3D engineering are priced in Brazilian currency. A budget held in dollars, euros or pounds buys more of those hours here than in London, New York or Amsterdam, and the screens you just read are what those hours produce.')),
          (('O entregável viaja, a produção fica', 'The deliverable travels, production stays'), ('Conceito, modelos 3D, vista explodida, facas e memoriais independem de mercado. A produção fica local em cada país, cotada e homologada por nós, contratada por quem vocês preferirem, sem frete nem imposto de importação sobre um display.', 'Concept, 3D models, exploded views, cut files and spec sheets are market independent. Production stays local to each market, quoted and vetted by us, contracted by whoever you prefer, with no shipping and no import duty on a display.')),
          (('O Brasil é a versão difícil do varejo', 'Brazil is the hard version of retail'), ('Uma marca enfrenta hipermercado, atacarejo, rede regional e loja de bairro na mesma semana, com corredores de larguras diferentes e uma equipe diferente instalando cada vez. Uma peça projetada para isso já está projetada para um mercado mais fácil.', 'One brand faces hypermarket, cash and carry, regional chain and corner store in the same week, with different aisle widths and a different crew installing each time. A piece engineered for that is already engineered for an easier market.'))]
br = ''.join(f'<div class="card"><span class="n">{i:02d}</span><p class="ct">{T(*a)}</p><p class="tx">{T(*b)}</p></div>' for i, (a, b) in enumerate(brasil, 1))
telas.append(('Trabalhar com a 75LAB', 'Working with 75LAB', 'Serviço internacional a partir do Brasil', 'International service from Brazil', f'''
<section class="cu brasil">
  <div class="head">
    <p class="eb">08 · {T('Serviço internacional a partir do Brasil', 'International service from Brazil')}</p>
    <h2 class="t">{T('Contratar de São Paulo transforma a moeda forte <i>em mais ofício</i>', 'Contracting from São Paulo turns your currency <i>into more craft</i>')}</h2>
  </div>
  <div class="tres">{br}</div>
  {ewhat('Um time global compra capacidade de design brasileira sem mudar a produção de lugar e sem informar uma segunda agência', 'A global team can buy Brazilian design capacity without moving production and without briefing a second agency')}
  {rodape(9)}
</section>'''))

# 10 · contato
telas.append(('Trabalhar com a 75LAB', 'Working with 75LAB', 'Vamos pôr uma dentro de uma loja', 'Let us put one in a store', f'''
<section class="dk contato">
  <div class="ct-tx">
    <h1 class="disp">{T('Vamos pôr uma <i>dentro de uma loja</i>', 'Let us put one <i>in a store</i>')}</h1>
    <p class="lead">{T('Uma conversa basta para decidir se isso vira piloto. Levamos os arquivos 3D, o estudo de engenharia e a cotação de produtores homologados, vocês trazem as lojas onde querem testar.',
                       'One call is enough to decide whether this becomes a pilot. We bring the 3D files, the engineering study and a quote from vetted producers, you bring the stores you want to test.')}</p>
    <div class="dados">
      <div><p class="ct">Daniel Coimbra</p><p class="lbl">{T('Sócio proprietário · CEO', 'Founding partner · CEO')}</p>
        <p class="tx">daniel.coimbra@75lab.com.br<br>+55 11 99127 0939<br>75lab.com.br</p></div>
      <div><p class="tx">Av. das Nações Unidas, 12901<br>CJ 12-107, Torre Norte, CENU<br>{T('São Paulo, Brasil', 'São Paulo, Brazil')}</p></div>
    </div>
    <div class="qrbox"><div class="qr" data-url="{AR_URL}"></div><div><p class="ct">{T('Todo o enxoval em AR', 'The whole system in AR')}</p><p class="tx">{T('Cinco peças em tamanho real, no celular.', 'Five pieces at real size, on your phone.')}</p></div></div>
  </div>
  <img class="ct-img" src="../assets/img/botanical/p04_hero.jpg" alt="">
  <p class="rp"><span>{T('75LAB · Estratégia, design, gestão de produção, tecnologia', '75LAB · Strategy, design, production management, technology')}</span><span>10</span></p>
</section>'''))

assert len(telas) == 10, len(telas)

secoes = []
for cpt, cen, tpt, ten, src in telas:
    a = (f'data-cap="{html.escape(cen)}" data-cap-pt="{html.escape(cpt)}" data-titulo="{html.escape(ten)}" data-titulo-pt="{html.escape(tpt)}"')
    secoes.append(src.strip().replace('<section class="', f'<section {a} class="slide ', 1))

pagina = f'''<!doctype html>
<html lang="pt-BR" data-lang="pt">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="author" content="75LAB">
<meta name="robots" content="noindex">
<title>Ketel One Botanical × 75LAB · Um sistema de trade por iniciativa própria</title>
<meta name="description" content="Ketel One Botanical: sistema de PDV por iniciativa própria em 10 telas, português e inglês, com engenharia e realidade aumentada.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Instrument+Sans:wght@400;500;600;700&display=swap">
<link rel="stylesheet" href="../assets/css/telas.css">
<link rel="stylesheet" href="../assets/css/app.css">
<link rel="stylesheet" href="deck10.css?v=4">
<script>(function(){{try{{var q=new URLSearchParams(location.search).get('lang')||localStorage.getItem('ko-lang');if(q==='en'||q==='pt'){{document.documentElement.dataset.lang=q;document.documentElement.lang=q==='pt'?'pt-BR':'en'}}}}catch(e){{}}}})()</script>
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
  <button id="abrir" aria-label="Sumário (tecla M)">{T('Sumário', 'Contents')}</button>
</nav>
<div id="sumario" hidden>
  <div class="sum-in">
    <div class="sum-top"><p>{T('Sumário', 'Contents')}</p><button id="fechar" aria-label="Fechar">{T('Fechar', 'Close')} ✕</button></div>
    <div id="lista"></div>
  </div>
</div>
<main id="stage">
{chr(10).join(secoes)}
</main>
<script src="../assets/js/app.js"></script>
<script src="../assets/js/zoom.js"></script>
<script src="deck10.js?v=3"></script>
</body>
</html>
'''
(OUT / 'index.html').write_text(pagina, encoding='utf-8')
print('botanical/index.html', len(telas), 'telas')
