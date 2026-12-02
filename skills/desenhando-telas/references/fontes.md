# De onde vem cada regra da `desenhando-telas`

Quatro origens. As palavras do dono sobre telas de trabalho (F6, F7 e as decisões de 2026-12-02) pesam mais do que
uma medida do oráculo, que só mediu páginas de vendas:

- **O julgamento às cegas da F7 (2026-12-02) e as decisões do dono do mesmo dia:** o dono deu notas a quatro versões
  de cada caso sem saber qual era qual (C1 o Kanban, C3 o painel, C6 as despesas), com comentários. A letra depois do
  caso (C1·A) é a versão; «l.» é a linha das notas dele. Três análises a frio, que não se viram, juntaram as queixas
  num plano, e o dono decidiu os pontos em aberto: P1 o peso da letra, P2 as cores de identificação, P3 a tecla para
  começar. Depois, as notas do dono à V2 (o Kanban e as Despesas da skill nova, lado a lado com as vencedoras), a
  auditoria a frio A1, que juntou as duas vencedoras (C1·D e C6·D) nas mesmas regras, e as quatro decisões do dono
  sobre ela (2026-12-02): as duas receitas, os pormenores de um só exemplo, os avatares de cor cheia e a linha do tempo
  no SKILL.md.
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

## Seção 1 · Antes de desenhar

| Regra | Origem |
|---|---|
| A receita escolhe-se pelo verbo: mover entre estados, o quadro com gaveta; decidir item a item, a lista com detalhe | A1: as duas vencedoras, C1·D (o Kanban) e C6·D (as Despesas), pedem o mesmo (a ação sempre à vista), mas em sítios diferentes, porque a gaveta é curta e o detalhe da despesa é longo. Uma só receita (a da gaveta) empurrava a tela de aprovação para longe da vencedora. Dono (2026-12-02): as duas receitas, «sim» |

## Seções 2 e 3 · Cor e profundidade

| Regra | Origem |
|---|---|
| Uma só cor saturada, para a ação | Padrão de 5/5 sites, «é bom»; Mercury `#5266eb`, Attio `#266df0` só no plano recomendado, Raycast `#ff6363`. O «em mais nada» saiu: a F7 o leu como «tudo cinza» |
| Cores próprias suaves de identificação, com texto ao lado, nunca duas da mesma família | F7, C1·A (seguiu o «em mais nada»: prioridade e áreas em cinza), Cor 3 e Diversidade 2, l. 12: «Ficou super mediano»; C1·D (um ponto de cor por coluna, prioridade em pílulas de cor, avatares de cor), Cor 5 e Diversidade 5; C6·D (avatares de cor), 5,00, l. 47: «Perfeito». F6, C1 (a sem skill, em 1.º): «as cores são fáceis de distinguir». Dono, P2: «São cores suaves, com texto ao lado e nunca duas da mesma família» |
| Os avatares de cor cheia, com as iniciais a branco (os tons em `receitas-das-telas.md`) | F7, C6·D (a vencedora das Despesas, 5,00, l. 47: «Perfeito»): avatares de 7 tons cheios, com as iniciais a branco a 600; o Kanban vencedor (C1·D) tinha-os pastel. Dono (2026-12-02): cor cheia nas duas receitas, **contra a recomendação da A1** (não mexer, pelo P2). Os 4 tons foram escolhidos pela sessão S3: o branco por cima medido a ≥ 4,5:1 (`cuidando-da-acessibilidade`), e a paleta da vencedora reduzida a uma cor por família, porque o azul `#3f6fb5` e o violeta `#6650a8`, e a terracota `#b0622e` e o ocre `#8a6a1f`, quase se igualam com a deuteranopia simulada (Machado 2009: ΔE 5,1 e 4,3). O par mais perto que fica é a ameixa e o verde-azulado (ΔE 17,6). A terracota escureceu de `#b0622e` (4,53:1, no limite) para `#a0582a` (5,35:1), e o verde-azulado de `#2f7d6d` (4,91:1) para `#256b5d` (6,29:1) |
| O selecionado num tom suave com borda | F7, C6·A: a linha escolhida é uma faixa preta (a regra antiga «o ativo é neutro escuro»), Acabamento 3; C6·D e C1·D, selecionado suave. Dono, P2: «o selecionado deixa de ser uma faixa preta» |
| Botão principal claro no escuro | Raycast, «é bom» (`#e6e6e6` com texto `#2f3031`); Attio, ação quase preta no claro |
| Texto nunca preto puro | Padrão de 4/5, «é bom»; Mercury `#272735` e `#ededf3` sobre `#171721`, Attio `#1c1d1f`, Headspace `#2d2c2b` |
| Escada de cinzas, véus de 2–10 % no escuro | Raycast, «é bom» (10 cinzas com nome, superfícies como véus brancos) |
| Nada de listras nem padrões | F6, C1: «as listras que usa, não gosto delas» (regra antiga que ficou) |
| Profundidade pela cor, quase sem sombras | Padrão de 4/5, «é bom»; Mercury e Attio sem sombra, Attio borda de 5–6 %. A sombra difusa a ~4 %, no máximo uma: A1, as duas vencedoras da F7 têm-na (C6·D `--shadow-card`, e os cartões do C1·D) |
| Luz de cima (em `receitas-das-telas.md`) | Raycast, «é bom». Saiu do SKILL.md para caber no teto: é só do tema escuro e nenhum ensaio a testou (degradê a 137° `#111214` → `#0c0d0f`, borda branca a 6 %, realce interno de 1 px a 10 %) |
| As áreas de trabalho em quadros sobre o fundo tingido, raio de 12–16 px, intervalo de 16–24 px | A1, de duas vencedoras: C6·D, dois quadros de raio 14–16 px com 20 px de intervalo e de margem sobre `#f4f4f1`; C1·D, as colunas em `.column` de raio 12 px com 12 px de intervalo. Substitui a **moldura de linhas finas** (Attio, «é bom», um só produto), que nenhuma das vencedoras usa; a V2 das Despesas seguiu-a (duas metades encostadas por uma linha) e perdeu |
| Partes pela cor do fundo | Padrão «capítulos pela cor do fundo», 4/5, «é bom» |

## Seção 4 · Letra

| Regra | Origem |
|---|---|
| Título da página e texto corrido em pesos médios, 360–500, sem negrito | Padrão das aplicações, 3/3, «é bom», medido nas páginas de vendas delas; Mercury 480/420/360 e 700 no legal, Attio 500 em 90 % das letras, Raycast 500. O «títulos nunca em negrito» do Mercury ficou só para o título da página |
| O nome do item (título do cartão, nome da pessoa) a 600–650 | F7, C1·A (16 regras a 500 no CSS, títulos de cartão a peso normal), Diversidade 2, l. 12: «Ficou super mediano, nada de mal, nem nada extraordinario»; C1·D (títulos a 600–700), Diversidade 5. C6·A (18 a 500), 4,30, contra C6·D (15 a 600 e 10 a 550), 5,00, l. 47: «Perfeito». O oráculo avisa que não mediu telas de trabalho. Dono, P1: «Os nomes dos cartões e das pessoas nas listas vão a 600–650, e só o título da página fica sem negrito» |
| O número protagonista a 600–700 | Já estava na regra anterior (Mercury, 700 no texto legal); o plano juntado das análises a frio o manteve, e o dono disse sim no P1 |
| Título em duas tintas | Padrão, «é bom»; Attio 40 px `#1c1d1f` + `#6f7988` (4,2–4,4:1), Raycast 20 px branco + `#6a6b6c` (3,7:1) |
| Linha justa nos títulos, folgada no texto | Padrão de 5/5, «é bom»; títulos 0,95–1,2, texto 1,35–1,6 |
| Letras levemente apertadas pelo tamanho | Padrão de 4/5, «é bom». Os números, que saíram do SKILL.md para caber no teto: cerca de −1 % a 24–40 px, −1,5 % a 56 px, −2,4 % a 96 px (Attio); perto de zero no texto corrido |
| `text-wrap: balance` | Mercury, «Linhas de texto equilibradas», «é bom»; medido em 4/5 |
| Letra mono para o técnico | Raycast, «é bom» (mono em «/ month», requisitos e rótulos; os números levam `tabular-nums`) |

## Seção 5 · Grade e espaço

| Regra | Origem |
|---|---|
| Vazios de propósito, em volta | Padrão de 5/5, «é bom» |
| Nenhuma coluna que cresce sozinha | F6, C3: «colunas verticais imensas… grande parte da tela ficava vazia». A exceção da lista ao lado do detalhe, que rola por dentro: A1, é o centro da tela de aprovação da C6·D, e a regra lida à letra proibia-a |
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
| Numa tela de trabalho, o cabeçalho fino e os números por cima do que contam | A1, das duas vencedoras: C6·D com a marca, a data e quem usa, e «17 faltam decidir» no topo da lista; C1·D com o total no cabeçalho do quadro. A V2 das Despesas, com o cabeçalho alto e cheio (os 3 números, o aviso e a pista), aplicava a regra da ficha à tela de trabalho |
| A pista pequena e em cinza, junto do que o teclado percorre, longe dos números; o «Atalhos (?)» no fim dela | A1: C6·D põe-na por baixo da lista, à esquerda, com «todos os atalhos (?)» no fim; C1·D e a V2 do Kanban, no cabeçalho, à direita. A pista por baixo da lista vem das palavras do dono na V2 das Despesas, onde ela competia com os números no cabeçalho |
| Uma pista curta de 3 a 5 teclas, que começa por «↓ para entrar», nunca o Tab | F6, C1: «esqueceu de colocar a indicação do TAB» (pedia saber como começar). F7, C1·C, l. 18: «O unico problema foi aquele tanto de teclas de atalho» e «o TAB é um pessimo botao para entrar no modo seleçao, pois ele é a tecla padrao para o chrome». F7, C6·D (5,00) mostra uma legenda curta de 5 teclas. Dono, P3: «as setas («↓ para entrar»), nunca o Tab». A regra antiga («Tab para entrar no quadro» e a legenda com todas as teclas) saiu |
| Um botão «Atalhos (?)» que abre o mapa num diálogo | F7, C1·B, l. 15: «Gostei muito do botao dos atalhos»; C1·C, l. 18, e C1·D, l. 21: «se tivesse o mapa de atalhos do B estava perfeito». F7, C6·D: o link «todos os atalhos (?)» |
| Letras de inicial nas ações | F7, C3·B (o painel em 1.º), l. 29: «Os atalhos foram bons, o atalho A ficou otimo»; C6·D (5,00), atalhos de uma letra (A, R, E, Z) |
| Teclas desenhadas como objetos | Raycast, «é bom» |
| Teclas 1 a 5 para os estados | F6, C1: «trocar os estados com o 12345» |
| O arrasto tem alternativa | Remissão à `cuidando-da-acessibilidade` §7 |
| Atalho demais à vista polui | F6, C3: os ícones dos atalhos deixaram a tela «demasiado poluída»; F7, C1·C, l. 18, «aquele tanto de teclas» |

## Seções 8 a 10 · Movimento, celular e como trabalhar

| Regra | Origem |
|---|---|
| Hover só de cor, 120–300 ms | Padrão de 5/5, «é bom»; Pitch 0,12–0,18 s, Headspace 150 ms, Raycast 0,2 s, Attio 0,3 s |
| Entradas de 500–700 ms, 0–20 px | Padrão «Entradas curtas ao rolar», 5/5, «é bom», medido ao rolar em páginas de vendas: Mercury 670 ms, Attio 500–600 ms, Raycast 700 ms com 2–20 px; o Headspace entra só por opacidade. Vale também nas telas por escolha do dono |
| Curva que arranca depressa | Medida nas três aplicações: `(.23,1,.32,1)` no Raycast, `(.2,0,0,1)` no Attio; entra pela marca «Entradas curtas ao rolar» |
| Nunca `ease-in` | Fonte de fora: `emil-design-eng` (em [`FONTES.md`](https://github.com/Carlobks/Morg-laws/blob/main/FONTES.md)), a curva de saída forte e nunca `ease-in` |
| Mover cartão anima | F6, C3: «animação nas colunas, que valorizo muito» (regra antiga que ficou). Ler como mover o cartão é inferência |
| Anima-se `transform` e `opacity`, a cor só no estado | A `cuidando-da-acessibilidade` §5, com a cor do hover (padrão de 5/5, «é bom») |
| Um só caminho no celular | Attio, «é bom» |
| Separadores em pílula, só para as colunas do quadro | Headspace, «é bom» (ativo carvão, os outros creme, 44–48 px); o C1·D usa-os a 390 px para trocar de coluna. O «só para as colunas»: A1, os filtros da fila da C6·D são um segmentado claro em todas as larguras, e a V2 das Despesas, com pílulas de ativo escuro no computador, perdeu. Dono, P2: «o selecionado deixa de ser uma faixa preta» |
| A ação principal à vista sem rolar (na captura) | A1: na V2 das Despesas os botões de decisão rolavam com o detalhe e sumiam; a regra antiga só mandava ver a pista |
| A página não rola de lado; a tabela rola no bloco | Remissão à `cuidando-da-acessibilidade` §4 |
| A passagem de acabamento na captura: um elemento por baixo de outro, texto mal encaixado, um bloco sozinho | Quatro queixas da F7 em casos diferentes: C3·B, l. 29, «o texto fica mal encaixado» no cartão de boas-vindas; C3·C, Acabamento 2, l. 32, «A aba Atividade recente ficou abandonada sozinha na tela»; C4·A, l. 52, «a seta amarela na direta está por baixo da imagem»; C4·D, l. 60, «Falta um pequeno polimento». As versões desta skill nunca tiveram 5 em Acabamento na F7 |

Saiu: **a interface em vez de ilustração** (Attio, «é bom», medido em páginas de vendas). Numa aplicação a tela já é o
produto, e o corte pagou as regras novas dentro do teto de ~1.500 palavras.

## `receitas-das-telas.md`

| Receita | Origem |
|---|---|
| A lateral de detalhe por grupos, o «Mover para» em botões com o ícone do estado | F7, C1·C, l. 18: «A barra lateral ficou muito boa»; C1·D, l. 21: «a barra lateral de C». F6, C1:20 e C1:26, «a barra lateral… é muito boa». Estava na versão anterior da skill, antes do corte de tamanho |
| A gaveta (o quadro com gaveta): o cabeçalho com fundo próprio, o título a 600–650, o «Mover para» primeiro e em pílulas compactas, os grupos em frase a 600–650 | V1 (2026-12-02), o dono: «A barra lateral do kaban novo não ficou muito boa, a que tinha ficado boa nao foi a do vencedor, foi a de outro». A gaveta da F7 C1·C, comparada lado a lado com a do Kanban novo da V1, que tinha os estados numa lista alta no fundo, o título a peso médio e os grupos em maiúsculas cinzentas |
| O quadro com gaveta: o nome, e as colunas como quadros sobre o fundo | A1, e o «sim» do dono às duas receitas. As colunas já eram quadros no C1·D, no C1·C e na V2; a gaveta fica como estava |
| A lista com detalhe: a tela parada, dois quadros que rolam por dentro, o número da fila no topo da lista, os filtros em segmentado claro, o aviso com «Desfazer» | A1, e o «sim» do dono às duas receitas. De uma só página: a vencedora das Despesas da F7 (C6·D, 5,00, l. 47: «Perfeito») |
| A decisão num pé fixo, a principal à direita; a pista por baixo da lista | As palavras do dono na V2 das Despesas, conferidas na A1: na V2, a 1440 px, os botões rolavam com o detalhe e sumiam (`despesas-v2/index.html:274` e `:305`) |
| O cabeçalho do detalhe sem faixa; a categoria como título, com o valor à direita; o corpo em duas colunas | **De um só exemplo**, a C6·D (`.d-grade`, a coluna da prova com 280 px). A1, onde a V2 das Despesas tinha uma faixa cinzenta alta, a descrição inteira em 3 linhas e uma coluna só. Dono (2026-12-02): entram marcados assim, e saem se o ensaio do C6 mostrar que estragam |
| Os 4 tons dos avatares | Ver a seção 2 acima (os avatares de cor cheia) |
| Os pormenores: o carvão e o quase branco do texto, as teclas desenhadas como objetos, os véus e o botão claro do tema escuro | Saíram do SKILL.md na A1 para pagar as regras novas, sem mudar de texto. A origem de cada um fica nas linhas acima («Texto nunca preto puro», «Teclas desenhadas como objetos», «Escada de cinzas», «Botão principal claro no escuro») |
| Os 4 estados de cada bloco | A régua da Vercel da F7 acusa a falta dos estados vazio e de erro nas 8 páginas do Kanban e do painel; a `cuidando-da-acessibilidade` §11 também os pede. Estava na versão anterior |
| Nenhum cartão abandonado sozinho | F7, C3·C, l. 32: «era somente ter colocado ela horizontalmente ou ter a colocado de outra forma»; F6, C3, as colunas que deixam a tela vazia |
| A luz de cima | Ver a seção 3 acima |
