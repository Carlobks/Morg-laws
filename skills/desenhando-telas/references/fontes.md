# De onde vem cada regra da `desenhando-telas`

Duas origens, nesta ordem de peso:

- **O oráculo (2026-11-24):** cinco produtos de que o dono gosta (Mercury, Raycast e Attio, aplicações; Headspace e
  Pitch, sites), medidos no navegador por duas leituras independentes que não se viram, numa junção e nas marcas do
  dono, destaque por destaque («é bom», «não me diz nada», «não gosto»). Só entra o que ele marcou «é bom». Os números
  são as faixas medidas pelas duas leituras.
- **O julgamento às cegas da F6 (2026-11-19):** o dono ordenou quatro versões de cada caso sem saber qual era qual, e
  comentou. As regras antigas que ficaram respondem a uma queixa dele ali.

A paleta roxa e lima do Pitch ficou de fora («não gosto»), e também o «título de cartaz» e os «cartões sem sombra»
como regra («não me diz nada»).

## Seções 2 e 3 · Cor e profundidade

| Regra | Origem |
|---|---|
| Uma só cor saturada, para a decisão | Padrão de 5/5 sites, «é bom»; Mercury `#5266eb`, Attio `#266df0` só no plano recomendado, Raycast `#ff6363` |
| Botão principal claro no escuro | Raycast, «é bom» (`#e6e6e6` com texto `#2f3031`); Attio, ação quase preta no claro |
| Texto nunca preto puro | Padrão de 4/5, «é bom»; Mercury `#272735` e `#ededf3` sobre `#171721`, Attio `#1c1d1f`, Headspace `#2d2c2b` |
| Escada de cinzas, véus de 2–10 % no escuro | Raycast, «é bom» (10 cinzas com nome, superfícies como véus brancos) |
| Nada de listras nem padrões | F6, Kanban: «as listras que usa, não gosto delas» (regra antiga que ficou) |
| Profundidade pela cor, quase sem sombras | Padrão de 4/5, «é bom»; Mercury e Attio sem sombra, Attio borda de 5–6 % |
| Luz de cima | Raycast, «é bom» (degradê a 137°, borda branca a 6 %, realce interno de 1 px a 10 %) |
| Moldura de linhas finas | Attio, «é bom» (linhas de 1 px de ponta a ponta) |
| Partes pela cor do fundo | Padrão «capítulos pela cor do fundo», 4/5, «é bom» |

## Seção 4 · Letra

| Regra | Origem |
|---|---|
| Pesos médios e poucos | Padrão das aplicações, 3/3, «é bom»; Mercury 480/420/360, Attio 500 em 90 % das letras, Raycast 500 |
| Títulos nunca em negrito | Mercury, «é bom» |
| Título em duas tintas | Padrão, «é bom»; Attio 40 px `#1c1d1f` + `#6f7988`, Raycast 20 px branco + `#6a6b6c` |
| Linha justa nos títulos, folgada no texto | Padrão de 5/5, «é bom»; títulos 0,95–1,2, texto 1,35–1,6 |
| Letras apertadas pelo tamanho | Padrão de 4/5, «é bom»; Attio −1 % a 24–40 px, −1,5 % a 56 px, −2,4 % a 96 px |
| `text-wrap: balance` | Mercury, «Linhas de texto equilibradas», «é bom»; medido em 4/5 |
| Letra mono para o técnico | Raycast, «é bom» |

## Seção 5 · Grade e espaço

| Regra | Origem |
|---|---|
| Vazios de propósito, em volta | Padrão de 5/5, «é bom» |
| Nenhuma coluna que cresce sozinha | F6, Painel: «colunas verticais imensas… grande parte da tela ficava vazia» |
| Cartões vizinhos da mesma altura | F6, Ficha: esticar o cartão «é melhor que deixar desorganizado» (regra antiga que ficou) |
| Nada de painel lateral fixo | F6, três sites partidos por um objeto lateral fixo; a lateral `sticky` saiu da skill |
| KPIs em grade de 3 × 2 | F6, Painel: «as informações grandes em categorias, eu gosto» (regra antiga que ficou) |
| Raio de 12 px | Padrão das aplicações, 3/3, «é bom»; Mercury, Raycast e Attio |

## Seções 6 e 7 · Entrada e teclado

| Regra | Origem |
|---|---|
| O cartão do nome, uma coisa à direita, editar encaixado | F6, Ficha: o cabeçalho foi o que mais se comentou; Kanban: «falha no cabeçalho» |
| Pendências com ícone por tipo | F6, Ficha: «falta ícones diferentes» (regra antiga que ficou) |
| Legenda que diz como começar | F6, Kanban: «esqueceu de colocar a indicação do TAB» (regra antiga que ficou) |
| Teclas desenhadas como objetos | Raycast, «é bom» |
| Teclas 1 a 5 para os estados | F6, Kanban: «trocar os estados com o 12345» |
| Poucos ícones de atalho | F6, Painel: os ícones dos atalhos deixaram a tela «demasiado poluída» |

## Seções 8 a 10 · Movimento, produto real e celular

| Regra | Origem |
|---|---|
| Hover só de cor, 120–300 ms | Padrão de 5/5, «é bom»; Pitch 0,12–0,18 s, Headspace 150 ms, Raycast 0,2 s, Attio 0,3 s |
| Entradas de 500–700 ms, 2–20 px | Padrão de 5/5, «é bom»; Mercury 670 ms, Attio 500–600 ms, Raycast 700 ms com 2–20 px |
| Curva que arranca depressa | Medida nas três aplicações: `(.23,1,.32,1)` no Raycast, `(.2,0,0,1)` no Attio |
| Mover cartão anima | F6, Painel: «animação nas colunas, que valorizo muito» (regra antiga que ficou) |
| A interface em vez de ilustração | Padrão de 4/5, «é bom»; Attio, «o produto a funcionar sozinho», «é bom» |
| Um só caminho no celular | Attio, «é bom» |
| Separadores em pílula | Headspace, «é bom» (ativo carvão, os outros creme, 44–48 px) |
