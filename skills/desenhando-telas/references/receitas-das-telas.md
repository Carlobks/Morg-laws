# Receitas das telas de trabalho

O detalhe que a `desenhando-telas` aponta e não repete. A origem de cada linha está em `fontes.md`.

## O quadro com gaveta (mover itens entre estados)

As colunas são quadros sobre o fundo. Ao clicar num cartão, a gaveta abre por cima, à direita.

- **O cabeçalho da gaveta é uma faixa com fundo próprio** (um degrau da escada acima do corpo). Leva o código e o
  estado numa linha pequena, o botão de fechar com a tecla, e **o título do item a 600–650, numa linha larga**. É o
  nome do item, e não o título de uma página.
- **A ação principal vem logo abaixo do cabeçalho, antes dos dados:** no quadro, o «Mover para». A seguir vem a
  posição na coluna («Posição 1 de 15»), com «Subir» e «Descer».
- **O «Mover para» em pílulas compactas, numa fila que quebra**, uma por estado, cada uma com o ícone do estado, e não
  numa lista alta a toda a largura. O estado atual fica marcado no tom suave do selecionado, com borda. A tecla do
  número diz-se numa linha por baixo.
- Depois, os dados em **grupos com título curto, numa frase a 600–650** («Responsável e prazo», «Checklist»,
  «Atividade»), e não em maiúsculas pequenas e cinzentas. Cada grupo é um bloco da escada, sem caixa a mais. A área
  vai numa etiqueta, e os contadores da atividade em dois blocos lado a lado.
- **A lateral que acompanha o scroll** junta o que faz sentido junto (o estado, as pendências, as ações do item), com
  duas condições: o conteúdo principal conserva a largura que tinha, e não sobra faixa vazia ao lado nem embaixo.

## A lista com detalhe (decidir item a item: aprovar, triar)

A tela fica parada, na altura da janela. A lista e o detalhe são dois quadros lado a lado (a lista com 380–460 px), e
cada um rola por dentro.

- **No topo do quadro da lista, o número da fila** («17 faltam decidir») e o total. Por baixo, os filtros (por decidir,
  à espera, decididas) num controlo segmentado claro: o trilho num tom da escada, o ativo branco com sombra fina, cada
  um com a contagem. Assim no computador e no celular; as pílulas de ativo escuro são só para as colunas do quadro.
  A lista agrupa primeiro o que pede atenção, com o título do grupo preso ao rolar.
- **Por baixo da lista, fora do quadro, a pista de teclas** em cinza e o «Atalhos (?)».
- **O cabeçalho do detalhe**, sem faixa, porque o quadro já o separa (de um só exemplo): o código e o estado numa linha
  pequena, **o título curto a 600** e, à direita, o número protagonista grande (o valor). Logo abaixo, quem pediu num
  subcartão.
- **Sem nome do item, a categoria é o título** («Quilometragem»), com o valor à direita, e nunca a descrição inteira
  (de um só exemplo).
- **A decisão num pé fixo do quadro do detalhe, sempre à vista:** a ação principal à direita, na cor da ação, e as
  outras à esquerda dela, em contorno, cada uma com a sua letra. No celular, o mesmo pé, fixo no fundo da tela.
  Decidir passa ao item seguinte e mostra um aviso com «Desfazer».
- **O corpo em duas colunas, com espaço** (o detalhe com ~760 px ou mais): o que decide à esquerda (o que foge da
  regra, a descrição, o conferido) e a prova à direita (o recibo, o anexo), numa coluna de ~280 px. Com menos espaço,
  uma coluna só (de um só exemplo).

O pé fixo e a pista por baixo da lista vêm das palavras do dono na V2; o resto desta receita, de uma só página, a
vencedora das Despesas da F7 (C6·D). As três linhas marcadas «de um só exemplo» saem se o ensaio mostrar que estragam.

## Os avatares (nas duas receitas)

Cor cheia, as iniciais a branco a 600. Quatro tons, um por família, todos com as iniciais a ≥ 4,5:1:

| Tom | Cor | Branco por cima |
|---|---|---|
| Azul | `#3f6fb5` | 5,1:1 |
| Ameixa | `#9a4f8c` | 5,4:1 |
| Verde-azulado | `#256b5d` | 6,3:1 |
| Terracota | `#a0582a` | 5,4:1 |

Com mais pessoas do que tons, o tom repete-se e são as iniciais que identificam: nunca um quinto tom da família de
outro (azul e violeta, terracota e ocre), que se confundem com a deuteranopia.

## Os 4 estados de cada bloco

Cada bloco que carrega dados prevê os quatro, escritos antes de entregar:

1. **Carregando:** o esqueleto do bloco, com a forma do conteúdo que vai chegar, nunca uma roda sozinha no meio.
2. **Vazio:** diz por que está vazio e mostra a ação que o enche («Nenhum pedido atrasado» ou «Criar o primeiro»).
3. **Erro:** diz o que houve, em palavras da tarefa, e como tentar de novo, sem apagar o resto da tela.
4. **Com dados:** o resumo de 3 a 5 linhas e o «ver tudo».

## Nenhum cartão abandonado sozinho

Um cartão que sobra sozinho numa linha da grade, com vazio ao lado, parece esquecido. Ou ocupa a linha toda, ou vai para
baixo, deitado na horizontal, na largura do conteúdo. Confira na captura a 1440 px.

## Os pormenores

- **O texto:** no claro, um carvão (por volta de `#1c1d1f` a `#2d2c2b`); no escuro, um quase branco (`#ededf3` sobre
  `#171721`).
- **As teclas desenhadas como objetos:** cada tecla é uma peça com raio, borda e sombra fina por baixo, em letra mono.

## O tema escuro: a luz de cima

As superfícies são o próprio fundo com um véu branco de 2 a 10 %, e não cores novas. O botão principal pode ser claro e
neutro (quase branco com texto escuro).

O cartão leva um degradê leve na diagonal, mais claro em cima (`#111214` → `#0c0d0f`), uma borda branca a cerca de
6 % e um realce interno de 1 px no topo (`inset 0 1px 0` branco a 10 %).
