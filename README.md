# Ketel One · Ecossistema Inteligente de PDV · Diageo × 75LAB

Apresentação HTML do **planejamento estratégico** da 75LAB para Diageo / Ketel One: *levar o universo de coquetelaria de Ketel One ao varejo por meio de uma presença modular, executável e acompanhável*.

- **Link:** https://projetos.75lab.com.br/ketelone/

Esta é a versão de planejamento: traz o texto completo do documento “Planejamento Estratégico 75LAB · Ketel One” (pesquisa de 18/11/2026), da leitura do desafio às fontes.

## KV: “A coquetelaria encontra o varejo”

Linguagem própria da 75LAB, inspirada em códigos de Ketel One (sem usar a fonte ou peças da marca):
preto-oliva, creme, cítrico, pêssego e o cobre do alambique; Instrument Serif nos títulos e Instrument Sans no texto;
rodela cítrica como assinatura, taça de coquetel em traço, bolhas e molduras em arco. A agenda é uma “carta” e cada capítulo abre como uma “receita”, com os slides listados como ingredientes.

## Criação · Ketel One Botanical (dez/2026)

Capítulo novo, entre Solução e Entrega: conceito “Um jardim de frescor no meio do corredor”, linguagem (garrafa como arquitetura, jardim vertical artificial, ilustrações da embalagem em faca especial) e o enxoval em 3D: P01 Display Garrafa-Jardim, P02 Ilha Garrafa Botânica, P03 Display de chão em papelão, P04 Balcão Portal Botânico e P05 Kit Gôndola. Telas geradas por `fonte/botanical.py`; imagens em `assets/img/botanical/` (prévias de render a 128 amostras).

## Narrativa

| Telas | Capítulo |
| --- | --- |
| 1–4 | Abertura: capa, carta, leitura do desafio, ponto de partida |
| 5–12 | Briefing e lacunas |
| 13–21 | Contexto |
| 22–27 | Insights e estratégia |
| 28–31 | Pilares e territórios |
| 32–40 | Solução e tecnologia |
| 41–47 | Entrega e controle |
| 48–52 | Síntese, fontes e próximo passo |

## Arquitetura

HTML, CSS e JavaScript puros (só Google Fonts: Instrument Serif e Instrument Sans).

```
index.html             gerado por fonte/build.py
assets/css/telas.css   estilos das telas (gerado a partir de fonte/telas/deck.css)
assets/css/app.css     palco, controles, sumário e celular
assets/js/app.js       navegação
assets/img/75lab.png   logo 75LAB (aplicado por máscara)
fonte/telas/           uma tela por arquivo em slides/<id>.html, ordem em deck.json
fonte/build.py         monta o site
```

- **Palco 16:9** de 1920 × 1080 que escala para a janela; no celular em pé vira rolagem vertical.
- **Navegação:** setas, espaço, PageUp/PageDown, Home/End, roda do mouse, clique na metade direita (avança) ou esquerda (volta), deslize no toque, sumário (botão ou tecla M), link direto `#s12`.

## Como editar

1. Edite a tela em `fonte/telas/slides/<id>.html` (ou os estilos em `fonte/telas/deck.css`).
   Capa, carta, aberturas de capítulo, destaques e encerramento são gerados por `fonte/kv.py`: edite lá.
2. Rode `python3 fonte/botanical.py && python3 fonte/kv.py && python3 fonte/build.py`.

## Pendências (do próprio planejamento)

- Briefing formal da Diageo, manual visual, fotos de lojas, orçamento e ferramentas já contratadas não foram recebidos.
- SKU, canais, clusters e maturidade real de aplicativo, AR e rastreio a validar.
- Dados de dashboard, quando houver, devem ser identificados como fictícios.
