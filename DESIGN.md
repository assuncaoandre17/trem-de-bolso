# Design System — Trem de Bolso

Stack: **Tailwind CSS (CDN) + DaisyUI 4** com tema próprio `trem`, sem build. Tudo continua 100% estático no GitHub Pages.

## Tema DaisyUI `trem`
Definido em todas as páginas (`<html data-theme="trem">` + bloco `#tema-trem`):

| Token DaisyUI | Valor | Uso |
|---|---|---|
| `primary` | laranja coral `24 95% 53%` | ações, destaques, foco |
| `secondary` | esmeralda `174 72% 40%` | apoios |
| `accent` | azul safira `217 91% 60%` | integrações |
| `base-100/200/300` | grafites `#0A0A0B / #121215 / #1C1C21` | fundos e superfícies |
| `base-content` | `#F4F4F5` | texto |
| `warning` | amarelo `48 96% 53%` | chips de trecho/alertas |
| `--rounded-box` | `1rem` | cards |
| `--rounded-btn` | `.75rem` | botões |

## Cores das linhas (identidade, padrão TfL/Metrô)
| Linha | Cor | Uso |
|---|---|---|
| 8 - Diamante | `#9CA3AF` | número, chips, trilho |
| 9 - Esmeralda | `#2DD4BF` | idem |
| 11 - Coral | `#FB923C` / header `#C2410C` | idem |
| 12 - Safira | `#60A5FA` / header `#1E40AF` | idem |
| 13 - Jade | `#34D399` / header `#065F46` | idem |

Regra: a cor da linha aparece no selo do número, no chip da estação, no círculo do trilho e no título da estação — sempre a mesma, em todas as páginas.

## Tipografia e espaçamento
- Fonte: **Inter** (400/500/600/700/800/900), antialiasing ligado.
- Títulos de seção: caixa-alta, `tracking` largo (0.18em), 14px.
- Escala de espaçamento em múltiplos de 4px; raio padrão 16px em cards, 10–12px em chips/botões.

## Componentes
- **Navbar** (DaisyUI): logo + nome à esquerda, ação à direita.
- **Badge de estatística** (DaisyUI `badge-outline` / `badge-primary`): números do projeto na home.
- **Busca** (DaisyUI `input input-bordered`): busca nas 79 estações, resultado em card com ponto na cor da linha + selo da sigla; link abre a linha já rolada na estação (`#station-XXX`).
- **Card de linha**: quadrado 44px com o número na cor da linha (fundo 13% / borda 33% da cor), nome, rota, nº de estações e seta.
- **Card de trem**: ilustração SVG lateral com faixa na cor da frota, nome da série e fabricante/ano.
- **Chip de estação**: sigla em caixa-alta sobre fundo claro, faixa inferior na cor da linha; estado ativo = fundo escuro + sigla branca.
- **Card de estação**: trilho SVG à esquerda (V1/V2, diagonal quando há travessão/integração), título na cor da linha, selo da sigla, campos Localização/Vias/MDU/Obs., caixa azul de integração, chips amarelos de trecho.
- **Bloco DADOS DA LINHA**: ficha técnica (extensão, bitola, eletrificação, sinalização, frota) no topo de cada linha.

## Acessibilidade
- Foco visível laranja (`:focus-visible`), `scroll-margin-top` nos cards de estação para o cabeçalho fixo não cobrir a âncora, botões com área mínima de 32px.

## Como manter
- Páginas das linhas 8/9/12/13 são geradas por `gerar.py` — o tema DaisyUI já está no template; edite os dados lá e rode `python3 gerar.py`.
- A Linha 11 é o arquivo original do usuário; recebe só o link do DaisyUI + tema e o bloco de polimento, sem mudanças de estrutura/dados.
