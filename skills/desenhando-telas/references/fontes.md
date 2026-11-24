# De onde vem cada regra da `desenhando-telas`

Três origens, nesta ordem de peso:

- **O oráculo (2026-11-24):** cinco produtos de que o dono gosta (Mercury, Raycast e Attio, aplicações; Headspace e
  Pitch, sites), medidos no navegador por duas leituras independentes que não se viram, numa junção e nas marcas do
  dono, destaque por destaque («é bom», «não me diz nada», «não gosto»). Só entra o que ele marcou «é bom». Os números
  são as faixas medidas pelas duas leituras, **todas em páginas de vendas**: nenhuma leitura mediu uma tela de trabalho
  atrás do login.
- **O julgamento às cegas da F6 (2026-11-19):** o dono ordenou quatro versões de cada caso sem saber qual era qual, e
  comentou. As regras antigas que ficaram respondem a uma queixa ou a um elogio dele ali. C1 a C3 são o Kanban, a
  ficha e o painel; o número depois dos dois pontos é a linha do julgamento.
- **A versão anterior e as skills de fora** que ela destilou (em [`FONTES.md`](https://github.com/Carlobks/Morg-laws/blob/main/FONTES.md), «Ensaios de design»): só quando a regra
  não choca com as duas acima. Cada linha diz quando é o caso.

A paleta roxa e lima do Pitch ficou de fora («não gosto»), e também o «título de cartaz» e os «cartões sem sombra»
como regra («não me diz nada»).

**Escolha do dono (2026-11-24), acima da `cuidando-da-acessibilidade`:** o cinza da continuação do título (o Raycast
mede 3,7:1, o Attio 4,2–4,4:1) e as entradas de 500–700 ms também nas telas ficam como medidos. A versão com o
movimento reduzido e o texto corrido a ≥ 4,5:1 continuam a valer.

## Seções 2 e 3 · Cor e profundidade

| Regra | Origem |
|---|---|
| Uma só cor saturada, para a decisão | Padrão de 5/5 sites, «é bom»; Mercury `#5266eb`, Attio `#266df0` só no plano recomendado, Raycast `#ff6363` |
| O ativo neutro, as cores de estado à parte | Inferência, alinhada à `cuidando-da-acessibilidade` §3 |
| Botão principal claro no escuro | Raycast, «é bom» (`#e6e6e6` com texto `#2f3031`); Attio, ação quase preta no claro |
| Texto nunca preto puro | Padrão de 4/5, «é bom»; Mercury `#272735` e `#ededf3` sobre `#171721`, Attio `#1c1d1f`, Headspace `#2d2c2b` |
| Escada de cinzas, véus de 2–10 % no escuro | Raycast, «é bom» (10 cinzas com nome, superfícies como véus brancos) |
| Nada de listras nem padrões | F6, C1: «as listras que usa, não gosto delas» (regra antiga que ficou) |
| Profundidade pela cor, quase sem sombras | Padrão de 4/5, «é bom»; Mercury e Attio sem sombra, Attio borda de 5–6 % |
| Luz de cima | Raycast, «é bom» (degradê a 137° `#111214` → `#0c0d0f`, borda branca a 6 %, realce interno de 1 px a 10 %) |
| Moldura de linhas finas | Attio, «é bom» (linhas de 1 px de ponta a ponta) |
| Partes pela cor do fundo | Padrão «capítulos pela cor do fundo», 4/5, «é bom» |

## Seção 4 · Letra

| Regra | Origem |
|---|---|
| Pesos médios e poucos, 360–500 | Padrão das aplicações, 3/3, «é bom»; Mercury 480/420/360 e 700 no legal, Attio 500 em 90 % das letras, Raycast 500 |
| Títulos nunca em negrito | Mercury, «é bom» |
| Título em duas tintas | Padrão, «é bom»; Attio 40 px `#1c1d1f` + `#6f7988` (4,2–4,4:1), Raycast 20 px branco + `#6a6b6c` (3,7:1) |
| Linha justa nos títulos, folgada no texto | Padrão de 5/5, «é bom»; títulos 0,95–1,2, texto 1,35–1,6 |
| Letras apertadas pelo tamanho | Padrão de 4/5, «é bom»; Attio −1 % a 24–40 px, −1,5 % a 56 px, −2,4 % a 96 px |
| `text-wrap: balance` | Mercury, «Linhas de texto equilibradas», «é bom»; medido em 4/5 |
| Letra mono para o técnico | Raycast, «é bom» (mono em «/ month», requisitos e rótulos; os números levam `tabular-nums`) |

## Seção 5 · Grade e espaço

| Regra | Origem |
|---|---|
| Vazios de propósito, em volta | Padrão de 5/5, «é bom» |
| Nenhuma coluna que cresce sozinha | F6, C3: «colunas verticais imensas… grande parte da tela ficava vazia» |
| Resumo de 3 a 5 linhas e «ver tudo» | Versão anterior («3 a 5 linhas é o nosso ponto de partida, a calibrar»); F6, C2: os cartões grandes com «informação espalhada» |
| Cartões vizinhos da mesma altura | F6, C2: esticar o cartão «é melhor que deixar desorganizado» (regra antiga que ficou) |
| A lateral que acompanha o scroll, sem roubar largura nem deixar vazio | F6, C2:10 (a ficha em 1.º): «uma barra lateral que acompanha o scroll, as informações que fazem sentido juntam. Muito bom»; C1:20 e C1:26, «a barra lateral… é muito boa», «é boa, bem feita». As condições vêm das queixas da lateral nos sites (C4, C5, C7) |
| KPIs por categoria, em 2 ou 3 colunas | F6, C3: «as informações grandes em categorias, eu gosto». As 2 ou 3 colunas são inferência da queixa das colunas que deixam vazio |
| Histórico em linha do tempo | F6, C2:14: «o histórico… com os círculos ligados por linhas eu gostei» |
| Raio de 12 px | Padrão das aplicações, 3/3, «é bom»; Mercury, Raycast e Attio |
| Botões e campos em 8 px ou pílula | Medido nas 3 aplicações, sem marca própria: Raycast botão de 8 px, Attio 8 px e pílula são os raios mais usados, Mercury pílula |

## Seções 6 e 7 · Entrada e teclado

| Regra | Origem |
|---|---|
| O cartão do nome, uma coisa em destaque perto do nome, editar encaixado | F6, C2:10: «puxando o card onde está a trabalhar mais para o centro e encaixando melhor o botão de editar»; C1: «falha no cabeçalho» |
| Pendências com ícone por tipo | F6, C2: «falta ícones diferentes» (regra antiga que ficou) |
| Legenda que diz como começar | F6, C1: «esqueceu de colocar a indicação do TAB» (regra antiga que ficou) |
| Teclas desenhadas como objetos | Raycast, «é bom» |
| Teclas 1 a 5 para os estados | F6, C1: «trocar os estados com o 12345» |
| O arrasto tem alternativa | Remissão à `cuidando-da-acessibilidade` §7 |
| Poucos ícones de atalho | F6, C3: os ícones dos atalhos deixaram a tela «demasiado poluída» |

## Seções 8 a 10 · Movimento, produto real e celular

| Regra | Origem |
|---|---|
| Hover só de cor, 120–300 ms | Padrão de 5/5, «é bom»; Pitch 0,12–0,18 s, Headspace 150 ms, Raycast 0,2 s, Attio 0,3 s |
| Entradas de 500–700 ms, 0–20 px | Padrão «Entradas curtas ao rolar», 5/5, «é bom», medido ao rolar em páginas de vendas: Mercury 670 ms, Attio 500–600 ms, Raycast 700 ms com 2–20 px; o Headspace entra só por opacidade. Vale também nas telas por escolha do dono |
| Curva que arranca depressa | Medida nas três aplicações: `(.23,1,.32,1)` no Raycast, `(.2,0,0,1)` no Attio; entra pela marca «Entradas curtas ao rolar» |
| Nunca `ease-in` | Fonte de fora: `emil-design-eng` (em [`FONTES.md`](https://github.com/Carlobks/Morg-laws/blob/main/FONTES.md)), a curva de saída forte e nunca `ease-in` |
| Mover cartão anima | F6, C3: «animação nas colunas, que valorizo muito» (regra antiga que ficou). Ler como mover o cartão é inferência |
| Anima-se `transform` e `opacity`, a cor só no estado | A `cuidando-da-acessibilidade` §5, com a cor do hover (padrão de 5/5, «é bom») |
| A interface em vez de ilustração | Padrão de 4/5, «é bom»; Attio, «o produto a funcionar sozinho», «é bom». Levar ao estado vazio e à ajuda é inferência |
| Um só caminho no celular | Attio, «é bom» |
| Separadores em pílula | Headspace, «é bom» (ativo carvão, os outros creme, 44–48 px) |
| A página não rola de lado; a tabela rola no bloco | Remissão à `cuidando-da-acessibilidade` §4 |
