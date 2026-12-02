---
name: desenhando-telas
description: Desenha telas de sistema (ERP, Kanban, ficha, painel) — hierarquia, resumir e abrir ao clicar, KPIs, atalhos, celular e movimento. Usar ao criar, redesenhar ou rever telas. Não usar para sites (é a desenhando-sites), acessibilidade (é a cuidando-da-acessibilidade) nem provas (é a testes-e-provas).
---

# Desenhando telas

**Uma tela de sistema se abre dezenas de vezes por dia.** Os dados são o protagonista: calma nos neutros e nada que
distraia de achar a coisa certa num relance.

As regras vêm de cinco produtos que o dono aprovou um a um e das queixas dele nos ensaios às cegas; a origem de cada
uma está em `references/fontes.md`. As receitas das duas telas de trabalho (o quadro com gaveta e a lista com detalhe),
os 4 estados de cada bloco e a luz de cima do tema escuro estão em `references/receitas-das-telas.md`.
Contraste, alvos, foco e movimento reduzido são da `cuidando-da-acessibilidade`.

**Escolha do dono acima da `cuidando-da-acessibilidade`, só em dois pontos:** o cinza da continuação do título (até
~3,7:1) e as entradas de 500–700 ms ficam como medidos. No resto ela vale: o texto corrido fica em ≥ 4,5:1, e cada
efeito tem a versão com `prefers-reduced-motion` (sem movimento, só cor ou nada).

## 1. Antes de desenhar

Escreva em poucas linhas, antes do código:

1. **Quem abre a tela e o verbo da tarefa** (aprovar, achar o atrasado, mover para o próximo estado).
2. **O único número** que responde à pergunta da tela, e **a única ação principal**.
3. **O volume:** quantos registros, o nome mais longo.
4. **A receita:** mover entre estados pede o quadro com gaveta; decidir item a item, a lista com detalhe.

## 2. Cor

- **Uma só cor saturada, guardada para a ação:** o botão principal e o que pede ação. O resto da estrutura em neutros.
- **A identificação leva cores próprias:** a prioridade, o atraso, a coluna e a pessoa ganham cada uma o seu tom
  suave, em pontos, pílulas ou uma barra fina à esquerda do cartão atrasado, nunca em fundos grandes. **Os avatares
  são de cor cheia, com as iniciais a branco** (os tons nas receitas). Sempre com texto ou ícone ao lado, e nunca duas
  da mesma família na mesma tela (`cuidando-da-acessibilidade` §3). Uma lista toda cinzenta não se lê num relance.
- **O item selecionado é um tom suave com borda**, nunca uma faixa escura.
- **Texto nunca preto puro, nem branco puro no escuro:** um carvão no claro, um quase branco no escuro.
- **Uma escada de cinzas com nome**, do fundo ao texto: cada superfície e cada nível de texto é um degrau dela. O tema
  escuro tem regras próprias nas receitas.
- **Nada de listras, barras cinza nem padrões decorativos** no fundo ou nos cartões.

## 3. Profundidade

- **Pela cor, quase sem sombras.** Um cartão se separa do fundo por um degrau da escada e uma borda de 1 px a 5–6 % de
  preto; no máximo, uma sombra difusa a ~4 %. No escuro, a luz de cima (`references/receitas-das-telas.md`).
- **As áreas de trabalho são quadros sobre o fundo tingido:** as colunas, a lista e o detalhe, cada um no seu quadro,
  com raio de 12–16 px e 16–24 px de intervalo e de margem. Uma linha de 1 px separa só o cabeçalho do resto, nunca
  duas áreas encostadas.
- **Partes grandes pela cor do fundo:** quando a tela tem partes de natureza diferente (o trabalho e o resumo, o que
  pede atenção e o resto), cada uma ganha o seu tom de fundo em vez de uma caixa a mais.

## 4. Letra

- **O peso segue o tipo de texto.** O título da página e o texto corrido ficam em pesos médios (360–500), sem negrito:
  ali a hierarquia vem do tamanho e do tom. **O nome do item numa lista, num cartão ou na gaveta (o título do cartão,
  o nome da pessoa) vai a 600–650:** é ele que o olho procura. O número protagonista vai a 600–700.
- **Título em duas tintas:** a frase principal no tom do texto e a continuação, no mesmo tamanho, num cinza da escada.
- **Linha justa nos títulos, folgada no texto:** altura de linha de 0,95 a 1,2 nos títulos e de 1,35 a 1,6 no texto.
- **Títulos levemente apertados**, mais quanto maior, e equilibrados (`text-wrap: balance`; `pretty` nos parágrafos).
- **Letra mono para o técnico:** códigos, identificadores, unidades («/ mês») e teclas. Os números que se comparam levam
  `tabular-nums`, não mono.

## 5. Grade e espaço

- **Vazio de propósito, nunca vazio por acidente.** O ar fica em volta (margens, entre as partes, em volta do ponto
  focal). Dentro da grade não sobra buraco.
- **Nenhuma coluna que cresce sozinha.** Uma lista alta e estreita ao lado do resto deixa metade da tela vazia. Listas
  longas vão para baixo, na largura toda. Exceção: a lista ao lado do detalhe, que rola por dentro.
- **Cada bloco mostra um resumo e abre o resto ao clicar:** as primeiras 3 a 5 linhas e um «ver tudo» com a contagem
  («Documentos · 15»). O resto abre num modal ou numa gaveta, que some quando acaba.
- **Cartões vizinhos com a mesma altura**, alinhados em grade. Se um fica meio vazio ao lado de um cheio, troque a grade
  ou estique o cartão; desorganizar é pior.
- **A lateral que acompanha o scroll pode ficar**, nas condições das receitas.
- **KPIs agrupados por categoria**, numa grade de 2 ou 3 colunas, e não numa linha da largura toda.
- **O histórico em linha do tempo:** cada evento um círculo, ligado ao seguinte por uma linha.
- **Cartões com raio de 12 px**, borda fraca ou nenhuma. Botões e campos em 8 px, ou em pílula; nada de muitos raios.

## 6. A entrada da tela

**O cabeçalho é o cartão do nome**: o nome grande, a informação que identifica
logo abaixo e **uma só coisa em destaque** (o estado, o saldo, «trabalhando agora»), perto do nome e não encostada ao
canto. O botão de editar fica encaixado nesse cartão, não solto. Logo abaixo, **o que precisa de atenção num bloco
próprio**, com um ícone diferente por tipo de pendência.

**Numa tela de trabalho, o cabeçalho é fino** (o nome, a data, quem usa); os números ficam por cima do que contam.

## 7. Teclado

Atalho que não aparece é como se não existisse; atalho demais à vista polui a tela.

- **Uma pista curta à vista ao carregar**, de 3 a 5 teclas, pequena e em cinza, que começa por como entrar:
  **«↓ para entrar»**. Fica junto do que o teclado percorre (por baixo da lista; num quadro de colunas, no cabeçalho, à
  direita), longe dos números. Entra-se pelas setas, nunca pelo Tab, que é do navegador.
- **Um «Atalhos (?)»** no fim da pista, que também abre com a tecla `?`, mostra o mapa completo num diálogo.
- **Letras de inicial nas ações** (A aprovar, R recusar), mostradas no próprio botão, e **números para os estados**:
  as teclas 1 a 5 movem o item para o estado da mesma ordem.
- **O arrasto tem alternativa** pelo teclado e pelo clique: ver a `cuidando-da-acessibilidade` §7.

## 8. Movimento

- **Passar o mouse muda só a cor**, do fundo, da borda ou do texto, em 120 a 300 ms. Nada cresce, sobe ou ganha
  sombra.
- **Entradas curtas:** ao abrir a tela, os blocos entram com opacidade e uma subida de 0 a 20 px, em 500 a 700 ms, em
  cascata pela ordem de importância. Ninguém espera pela entrada para clicar, e o conteúdo existe sem JavaScript.
- **Uma curva para quase tudo**, que arranca depressa e assenta devagar: `cubic-bezier(0.23, 1, 0.32, 1)` ou
  `cubic-bezier(0.2, 0, 0, 1)`. Nunca `ease-in`.
- **Mover um cartão anima**, pelo mouse e pelo teclado, curto e só com `transform`.
- **Anima-se `transform` e `opacity`; a cor só em transições curtas de estado** (o hover, o estado que mudou); nunca o
  layout. Propriedades nomeadas, nunca `transition: all`.

## 9. Celular: um só caminho

- **Uma coluna, uma ação:** o quadro mostra uma coluna de cada vez, com separadores no topo; a grade vira uma coluna, e
  a lateral desce para o topo.
- **As colunas do quadro, em separadores em pílula:** o ativo escuro, os outros num tom claro da escada, cada um com a
  contagem e pelo menos 44 px de altura. Os filtros de uma fila não são isto (ver as receitas).
- **A página não rola de lado;** uma tabela larga rola dentro do seu bloco (`cuidando-da-acessibilidade` §4).

## 10. Como trabalhar

1. Escreva a seção 1 e o plano da grade; construa com tokens (a escada, a cor da ação, as cores de identificação, o
   raio, a curva).
2. **Capture a 1440 e a 390 px** e olhe: sobra tela vazia? O cabeçalho tem uma só coisa em destaque? A ação principal
   e a pista de teclas aparecem sem rolar?
3. **Passe o acabamento na mesma captura:** um elemento por baixo de outro, texto mal encaixado num cartão (palavra
   sozinha na linha, texto a bater na borda) e um bloco sozinho numa linha. Corrija antes de entregar.
4. **Passe a `cuidando-da-acessibilidade`** e diga o que não se verificou.

**Se o projeto tem doutrina de design própria, ela vence** onde divergir; diga a divergência no relatório.
