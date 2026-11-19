# Ketel One · Ecossistema Inteligente de PDV · Diageo × 75LAB

Apresentação HTML do **planejamento estratégico** da 75LAB para Diageo / Ketel One: *levar o universo de coquetelaria de Ketel One ao varejo por meio de uma presença modular, executável e acompanhável*.

- **Link:** https://projetos.75lab.com.br/ketelone/

Esta é a versão de planejamento: traz o texto completo do documento “Planejamento Estratégico 75LAB · Ketel One” (pesquisa de 18/11/2026), da leitura do desafio às fontes.

## Narrativa: 44 telas

| Telas | Capítulo | Conteúdo |
| --- | --- | --- |
| 1–4 | Abertura | Capa, agenda, leitura do desafio, ponto de partida (iniciativa proativa) |
| 5–11 | Briefing e lacunas | Decupagem, objetivo de comunicação, públicos, perguntas críticas e importantes, hipóteses |
| 12–19 | Contexto | Marca e ativos, mercado, concorrência, ferramentas de campo, shopper, jornada |
| 20–24 | Insights e estratégia | Oito insights, tensões, oportunidade, “Como podemos…”, estratégia central |
| 25–27 | Pilares e territórios | Cinco pilares, quatro territórios e o caminho recomendado |
| 28–35 | Solução e tecnologia | Hero, Support, Scale, clusters, design e produção, tecnologia, rastreio, app, privacidade, camadas |
| 36–41 | Entrega e controle | Entregáveis, priorização, KPIs, riscos, roadmap, recomendação |
| 42–44 | Síntese e fontes | Síntese, próximo passo e as 15 fontes |

## Arquitetura

HTML, CSS e JavaScript puros (só Google Fonts: Cormorant Garamond e DM Sans).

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
2. Rode `python3 fonte/build.py`.

## Pendências (do próprio planejamento)

- Briefing formal da Diageo, manual visual, fotos de lojas, orçamento e ferramentas já contratadas não foram recebidos.
- SKU, canais, clusters e maturidade real de aplicativo, AR e rastreio a validar.
- Dados de dashboard, quando houver, devem ser identificados como fictícios.
