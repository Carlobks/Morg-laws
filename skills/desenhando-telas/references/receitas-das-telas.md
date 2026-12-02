# Receitas das telas de trabalho

O detalhe que a `desenhando-telas` aponta e não repete. A origem de cada linha está em `fontes.md`.

## A lateral de detalhe, por grupos

- Ao abrir um item, a lateral junta o que se decide nele em **grupos com título curto**: o estado e o responsável, as
  pendências, as ações. Cada grupo é um bloco da escada, sem caixa a mais.
- **O «Mover para» em botões, um por estado**, cada um com o ícone do estado e a tecla do número dele. O estado atual
  fica marcado no tom suave do selecionado, com borda.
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
