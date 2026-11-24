---
name: desenhando-telas
description: Desenha telas de sistema (ERP, Kanban, ficha, painel) — hierarquia, resumir e abrir ao clicar, KPIs, atalhos, celular e movimento. Usar ao criar, redesenhar ou rever telas. Não usar para sites (é a desenhando-sites), acessibilidade (é a cuidando-da-acessibilidade) nem provas (é a testes-e-provas).
---

# Desenhando telas

**Uma tela de sistema se abre dezenas de vezes por dia.** Os dados são o protagonista: calma nos neutros, uma só cor
para a decisão, nada que distraia de achar a coisa certa num relance.

As regras vêm dos padrões medidos em cinco produtos que o dono aprovou um a um, e das queixas dele nos ensaios às
cegas; os números são faixas medidas. A origem de cada uma está em `references/fontes.md`. Contraste, alvos, foco e
movimento reduzido são da `cuidando-da-acessibilidade`, que se passa no fim.

## 1. Antes de desenhar

Escreva em poucas linhas, antes do código:

1. **Quem abre a tela e o verbo da tarefa** (aprovar, achar o atrasado, mover para o próximo estado).
2. **O único número** que responde à pergunta da tela, e **a única ação principal**.
3. **O volume:** quantos registros, o nome mais longo. Uma tela pensada para 10 linhas quebra com 300.

## 2. Cor

- **Uma só cor saturada, guardada para a decisão.** O resto em neutros. Ela aparece no botão principal, no estado
  selecionado e no que pede ação, e em mais nada. Se o dinheiro é verde, a ação não é verde.
- **No tema escuro o botão principal pode ser claro e neutro** (quase branco com texto escuro), e a cor saturada fica
  para o que decide.
- **Texto nunca preto puro, nem branco puro no escuro.** No claro, um carvão (por volta de `#1c1d1f` a `#2d2c2b`); no
  escuro, um quase branco (`#ededf3` sobre `#171721`).
- **Uma escada de cinzas com nome**, do fundo ao texto: cada superfície e cada nível de texto é um degrau dela. No
  escuro, as superfícies são o próprio fundo com um véu branco de 2 a 10 %, e não cores novas.
- **Nada de listras, barras cinza nem padrões decorativos** no fundo ou nos cartões.

## 3. Profundidade

- **Pela cor, quase sem sombras.** Um cartão se separa do fundo por um degrau da escada, ou por uma borda de 1 px a
  5–6 % de preto. Sombra só no que flutua (menu, modal), e leve.
- **A luz de cima, no escuro:** o cartão leva um degradê quase imperceptível de cima para baixo, uma borda branca a
  cerca de 6 % e um realce interno de 1 px no topo (`inset 0 1px 0` branco a 10 %). Parece um objeto iluminado sem
  ganhar sombra.
- **Moldura de linhas finas:** linhas de 1 px de ponta a ponta separam as grandes áreas. Separe primeiro pelo espaço e
  pelo fundo; a linha vem depois.
- **Partes grandes pela cor do fundo:** quando a tela tem partes de natureza diferente (o trabalho e o resumo, o que
  pede atenção e o resto), cada uma ganha o seu tom de fundo em vez de uma caixa a mais.

## 4. Letra

- **Pesos médios e poucos.** Quase tudo entre 400 e 500; o texto legal ou o número protagonista podem ir a 600.
  **Títulos nunca em negrito:** a hierarquia vem do tamanho e do tom, não do peso.
- **Título em duas tintas:** a frase principal no tom do texto e a continuação, no mesmo tamanho, num cinza da escada
  (`#1c1d1f` e `#6f7988`, por exemplo).
- **Linha justa nos títulos, folgada no texto:** altura de linha de 0,95 a 1,2 nos títulos e de 1,35 a 1,6 no texto.
- **Letras dos títulos apertadas na proporção do tamanho:** cerca de −1 % a 24–40 px, −1,5 % a 56 px, −2,4 % a 96 px;
  perto de zero no texto corrido.
- **Títulos equilibrados:** `text-wrap: balance` nos títulos e `pretty` nos parágrafos.
- **Letra mono para o técnico:** códigos, identificadores, unidades («/ mês»), teclas e valores que se comparam, além de
  `tabular-nums` em todo número que se compara.

## 5. Grade e espaço

- **Vazio de propósito, nunca vazio por acidente.** O ar fica em volta (margens, entre as partes, em volta do ponto
  focal). Dentro da grade não sobra buraco.
- **Nenhuma coluna que cresce sozinha.** Uma lista alta e estreita ao lado do resto deixa metade da tela vazia; foi o
  defeito de todos os painéis do ensaio. Listas longas vão para baixo, na largura toda, com um «ver tudo».
- **Cartões vizinhos com a mesma altura**, alinhados em grade. Se um fica meio vazio ao lado de um cheio, troque a grade
  ou estique o cartão; desorganizar é pior.
- **Nada de painel lateral fixo** que acompanha o scroll e encolhe o conteúdo. O detalhe abre ao clicar, num modal ou
  numa gaveta, e some quando acaba.
- **KPIs numa grade de 3 × 2**, agrupados por categoria, e não numa linha da largura toda.
- **Cartões com raio de 12 px**, borda fraca ou nenhuma. Botões e campos em 8 px, ou em pílula; nada de muitos raios.

## 6. A entrada da tela

**O cabeçalho é o cartão do nome**: o nome grande, a informação que identifica
logo abaixo e **uma só coisa em destaque à direita** (o estado, o saldo, «trabalhando agora»). O botão de editar fica
encaixado nesse cartão, não solto num canto. Logo abaixo, **o que precisa de atenção num bloco próprio**, com um ícone
diferente por tipo de pendência (os ícones iguais foram outra queixa).

## 7. Teclado

Atalho que não aparece é como se não existisse.

- **Uma legenda de teclas à vista ao carregar**, no cabeçalho ou no rodapé, que diz **como começar** («Tab para entrar
  no quadro»), e não só as teclas de dentro.
- **Teclas desenhadas como objetos:** cada tecla da legenda é uma pequena peça com raio, borda e uma sombra fina por
  baixo, em letra mono.
- **Números para os estados:** no quadro e na lateral do detalhe, as teclas 1 a 5 movem o item para o estado da mesma
  ordem, e a legenda mostra isso.
- **Mover pelo teclado:** espaço pega o cartão, as setas o movem, espaço solta, Esc cancela e devolve. Uma região viva
  diz o que aconteceu.
- **Poucos ícones de atalho:** a legenda é texto curto com teclas, não uma fila de ícones que polui a tela.

## 8. Movimento

- **Passar o mouse muda só a cor**, do fundo, da borda ou do texto, em 120 a 300 ms. Nada cresce, sobe ou ganha
  sombra.
- **Entradas curtas:** ao abrir a tela, os blocos entram com opacidade e uma subida de 2 a 20 px, em 500 a 700 ms, em
  cascata pela ordem de importância. Ninguém espera pela entrada para clicar, e o conteúdo existe sem JavaScript.
- **Uma curva para quase tudo**, que arranca depressa e assenta devagar: `cubic-bezier(0.23, 1, 0.32, 1)` ou
  `cubic-bezier(0.2, 0, 0, 1)`. Nunca `ease-in`.
- **Mover um cartão anima**, pelo mouse e pelo teclado, curto e só com `transform`: é a confirmação de que foi para onde
  a pessoa queria.
- **Só `transform`, `opacity` e cor**, com as propriedades nomeadas (nunca `transition: all`).

## 9. Produto real

**A própria interface em vez de ilustração.** O estado vazio, a ajuda e a apresentação mostram a tela com dados de
exemplo, de preferência a funcionar sozinha (um campo que se preenche), nunca um desenho genérico.

## 10. Celular: um só caminho

- **Uma coluna, uma ação.** O que no computador são várias portas vira um só caminho: o quadro mostra uma coluna de cada
  vez, com separadores no topo; a grade vira uma coluna.
- **Separadores em pílula:** o ativo escuro, os outros num tom claro da escada, cada um com a contagem e pelo menos
  44 px de altura.
- **«Mover para» no lugar do arrasto**, com os estados na ordem do fluxo.
- **Sem scroll de lado:** as colunas de apoio de uma tabela saem primeiro, ou a linha vira um cartão.

## 11. Como trabalhar

1. Escreva a seção 1 e o plano da grade; construa com tokens (a escada, a cor da decisão, o raio, a curva).
2. **Capture a 1440 e a 390 px** e olhe: sobra tela vazia? O cabeçalho tem uma só coisa à direita? A legenda aparece
   sem rolar?
3. **Passe a `cuidando-da-acessibilidade`** e diga o que não se verificou.

**Se o projeto tem doutrina de design própria, ela vence** onde divergir; diga a divergência no relatório.

## 12. Lista de verificação

- [ ] Uma cor saturada só na decisão, texto nunca preto puro, superfícies da escada, nenhuma listra?
- [ ] Pesos 400–500, títulos sem negrito, apertados e de linha justa; mono no técnico?
- [ ] Nenhuma coluna alta deixando a tela vazia, nenhum painel lateral fixo, cartões de 12 px da mesma altura?
- [ ] Legenda de teclas à vista, dizendo como começar, com os números dos estados?
- [ ] Hover só de cor em 120–300 ms, entradas de 500–700 ms? No celular, um só caminho?
