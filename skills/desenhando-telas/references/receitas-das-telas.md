# Receitas das telas de trabalho

O detalhe que a `desenhando-telas` aponta e não repete. A origem de cada linha está em `fontes.md`.

## A lateral de detalhe, por grupos

- **O cabeçalho é uma faixa com fundo próprio** (um degrau da escada acima do corpo). Leva o código e o estado numa
  linha pequena, o botão de fechar com a tecla, e **o título do item a 600–650, numa linha larga**. É o nome do item, e
  não o título de uma página.
- **A ação principal vem logo abaixo do cabeçalho, antes dos dados:** no quadro, o «Mover para». A seguir vem a
  posição na coluna («Posição 1 de 15»), com «Subir» e «Descer».
- **O «Mover para» em pílulas compactas, numa fila que quebra**, uma por estado, cada uma com o ícone do estado, e não
  numa lista alta a toda a largura. O estado atual fica marcado no tom suave do selecionado, com borda. A tecla do
  número diz-se numa linha por baixo.
- Depois, os dados em **grupos com título curto, numa frase a 600–650** («Responsável e prazo», «Checklist»,
  «Atividade»), e não em maiúsculas pequenas e cinzentas. Cada grupo é um bloco da escada, sem caixa a mais. A área
  vai numa etiqueta, e os contadores da atividade em dois blocos lado a lado.
- A lateral cumpre as duas condições do SKILL.md: o conteúdo principal conserva a largura, e não sobra faixa vazia ao
  lado nem embaixo.

## Os 4 estados de cada bloco

Cada bloco que carrega dados prevê os quatro, escritos antes de entregar:

1. **Carregando:** o esqueleto do bloco, com a forma do conteúdo que vai chegar, nunca uma roda sozinha no meio.
2. **Vazio:** diz por que está vazio e mostra a ação que o enche («Nenhum pedido atrasado» ou «Criar o primeiro»).
3. **Erro:** diz o que houve, em palavras da tarefa, e como tentar de novo, sem apagar o resto da tela.
4. **Com dados:** o resumo de 3 a 5 linhas e o «ver tudo».

## Nenhum cartão abandonado sozinho

Um cartão que sobra sozinho numa linha da grade, com vazio ao lado, parece esquecido. Ou ocupa a linha toda, ou vai para
baixo, deitado na horizontal, na largura do conteúdo. Confira na captura a 1440 px.

## O tema escuro: a luz de cima

O cartão leva um degradê leve na diagonal, mais claro em cima (`#111214` → `#0c0d0f`), uma borda branca a cerca de
6 % e um realce interno de 1 px no topo (`inset 0 1px 0` branco a 10 %).
