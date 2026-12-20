# Trem de Bolso — Mapas Interativos

Página web 100% estática (HTML/CSS/JS), publicada grátis no GitHub Pages.

**Site:** https://assuncaoandre17.github.io/trem-de-bolso/

**Link curto:** https://bit.ly/trem-de-bolso

## Conteúdo (igual ao vídeo do Trem de Bolso 3)
- `index.html` — home com a grade "Trens e Locomotivas" e o menu "Via Permanente"
- `trens.html` — fichas das séries 7000, 7500, 8000, 8500, 8900, 9000, 9500, 2500, 2070, 5400 e das locomotivas de carga (GE U20C, C30-7, EMD SD40-2, Dash 9)
- `linha-11.html` — mapa unifilar interativo da Linha 11 - Coral (17 estações, Estudantes → Barra Funda), com zoom, navegação por sigla e upload local de print por estação (arquivo original do Alex)
- `linha-8.html` — Linha 8 - Diamante, 23 estações (Amador Bueno → Júlio Prestes)
- `linha-9.html` — Linha 9 - Esmeralda, 21 estações (Varginha → Osasco)
- `linha-12.html` — Linha 12 - Safira, 13 estações (Calmon Viana → Brás)
- `linha-13.html` — Linha 13 - Jade, serviço regular + Expresso Aeroporto
- `patios.html` — Pátios e Oficinas · `amv.html` — AMV - Operação
- As páginas das linhas 8/9/12/13 foram geradas por `gerar.py` a partir de dados públicos de estações/integrações; os diagramas são esquemáticos, não oficiais.

## Como adicionar uma linha nova
1. Copie `linha-11.html` para `linha-X.html`, troque o array `STATIONS` e as cores.
2. Na `index.html`, troque o botão desabilitado da linha por um link para o novo arquivo.
3. Adicione o arquivo à lista `ASSETS` em `sw.js` e faça commit — o GitHub Pages republica sozinho em ~1 minuto.

## Mapas por estação
Coloque os prints em `mapas/` com os nomes já referenciados no código (ex.: `mapas/est.jpg`, `mapas/bfu.jpg`). Sem o arquivo, a área de imagem simplesmente não aparece.

Ferramenta de uso pessoal, sem vínculo oficial com CPTM / ViaMobilidade.
