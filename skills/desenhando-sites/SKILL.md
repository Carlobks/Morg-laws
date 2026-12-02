---
name: desenhando-sites
description: Guia o desenho de sites de empresa ou profissional — capa forte, letra, poucas palavras, capítulos de cor e textos que surgem com o scroll. Usar ao criar, redesenhar ou rever um site ou landing page. Não usar para telas de sistema (é a desenhando-telas) nem para acessibilidade (é a cuidando-da-acessibilidade).
---

# Desenhando sites

**Um site se visita poucas vezes e tem de causar impressão logo na entrada.** Quem chega decide em segundos se fica, e
quase sempre veio fazer uma coisa só: entender o que se oferece e pedir um contato. Por isso o site leva letra grande,
cor em superfícies inteiras e movimento que acompanha a leitura.

As regras vêm dos padrões medidos em cinco produtos que o dono aprovou um a um, e das queixas dele nos ensaios às
cegas; os números são faixas medidas. A origem de cada uma está em `references/fontes.md`. Contraste, alvos, foco e
movimento reduzido são da `cuidando-da-acessibilidade`, que se passa no fim.

**Escolha do dono acima da `cuidando-da-acessibilidade`, só nestes pontos:** o cinza da continuação do título (até
~3,7:1), as entradas de 500–700 ms, a troca de fundo por capítulos e a frase que se acende ficam como medidos. No resto
ela vale: o texto corrido fica em ≥ 4,5:1, e cada efeito tem a versão com `prefers-reduced-motion` (sem movimento, só
cor ou nada).

## 1. Antes do código

Escreva um plano curto:

1. **Do que é o site, para quem, e a única ação** que a visita deve render (pedir orçamento, marcar, comprar).
2. **A cor da ação** e os neutros; depois, **a cor das superfícies grandes** (seção 3).
3. **A sequência de capítulos** da página, cada um com o seu fundo.
4. **O que mostra o produto ou o ofício de verdade:** a interface, a obra, o lugar, o resultado.

## 2. Letra

- **Títulos a 700 e muito apertados:** espaço entre letras de cerca de −3 % nos títulos, perto de zero no texto
  corrido. O aperto acompanha o tamanho: quanto maior, mais apertado.
- **Linha justa nos títulos, folgada no texto:** altura de linha de 1,0 a 1,2 nos títulos e de 1,5 a 1,6 no texto.
- **Títulos equilibrados:** `text-wrap: balance` nos títulos e `pretty` nos parágrafos; títulos centrados numa largura
  de 550 a 824 px.
- **Título em duas tintas:** a frase principal no tom do texto e a continuação, no mesmo tamanho, num cinza mais claro.
- **Uma citação em serifa:** o depoimento ou a frase do fundador numa serifada grande.
- **Texto nunca preto puro:** carvão quente (por volta de `#2d2c2b`) no claro, quase branco no escuro.

## 3. Cor

- **Uma só cor saturada, guardada para a ação:** só a ação é «a cor que se clica». O resto em neutros, de preferência
  quentes no claro (branco e creme).
- **Cor em superfícies grandes, não em salpicos.** Blocos de cor inteiros (uma seção, um cartão largo, raio de 16 px,
  sem sombra) contam mais do que dez detalhes coloridos. Os blocos usam tons que não se confundem com a cor da ação, ou
  a própria cor da ação sem botões da mesma cor por cima. A paleta é do cliente.
- **Capítulos pela cor do fundo.** A página muda de luz a cada capítulo: claro, creme, uma banda escura, outra vez
  claro. Bandas escuras numa página clara marcam o que importa (a prova, a chamada final, o rodapé). O fundo troca
  com uma transição de cerca de 500 ms, nunca de repente.
- **Profundidade pela cor, quase sem sombras.** Os blocos se separam pelo fundo; sombra só no cabeçalho preso e no que
  flutua.
- **Botão claro num capítulo escuro:** no escuro, o botão principal pode ser quase branco com texto escuro.

## 4. A capa e o cabeçalho

- **O produto verdadeiro em vez de ilustração.** A capa mostra o que só esse cliente tem: a interface real com dados, a
  obra, o espaço, o resultado. Melhor ainda **o produto a ser usado**: uma janela feita em HTML que se preenche
  sozinha, um cursor que edita.
- **A capa entra ao carregar**, sem esperar pelo scroll: por exemplo, a imagem que se abre como um portão, crescendo.
- **Uma imagem a toda a largura** num capítulo, ocupando o quadro inteiro.
- **O cabeçalho se veste ao descer:** transparente sobre a capa; ao sair do topo ganha um fundo sólido (ou vidro) e,
  se precisar, uma sombra curta (`0 5px 10px` a 7 %). A troca leva cerca de 600 ms.
- **O cabeçalho alinhado:** o nome ou logotipo de um lado, os links na mesma linha de base, a ação principal separada
  dos links. Texto desalinhado no cabeçalho foi a queixa que quase derrubou o site mais bonito do ensaio.
- **Dois botões, duas formas:** a ação principal e a secundária se distinguem pela forma (um retângulo de cor e uma
  pílula com borda), não só pela cor.
- **Favicon sempre:** o dono repara.

## 5. Espaço e estrutura

- **Grandes vazios de propósito:** 96 a 128 px entre capítulos (mais em baixo do que em cima), conteúdo centrado numa
  largura de 1024 a 1224 px. O vazio fica em volta, nunca dentro da grade.
- **Nada de objeto lateral fixo** que acompanha o scroll. Três vezes no ensaio uma coluna presa à direita encolheu o
  site e deixou uma faixa vazia; o dono gostou da ideia e condenou a execução as três vezes. A ação principal volta
  no fim de cada capítulo, ou no cabeçalho preso.
- **Poucas palavras:** cada ideia num cartão curto, com um ícone próprio; linhas abaixo de 80 caracteres.
- **No celular, um só caminho:** a capa troca os dois botões por uma ação só, a toda a largura; o menu abre em tela
  cheia.

## 6. Preços e compra

- **O plano recomendado sobe e acende:** fica uns 15 px acima dos outros, na superfície mais clara, e é o único com o
  botão na cor da ação.
- **Os degraus de cor contam os planos:** a cabeça de cada plano escurece do mais simples ao mais completo, num só tom.
- **A página de compra perde o menu:** só o logotipo, o plano escolhido e um botão. Quem chegou ali não precisa de
  sair.

## 7. Movimento

O dono valoriza animações que vão aparecendo com o tempo, e condenou as rápidas demais.

- **Entradas curtas ao rolar:** em 500 a 700 ms, uma vez só, disparadas com 10 a 20 % do bloco à vista (um
  `IntersectionObserver`, nunca um evento de scroll). Em cascata pela importância: o título, depois o apoio, depois o
  detalhe.
- **Pelo menos dois tipos de entrada ao longo da página**, e não o mesmo efeito em todos os capítulos: alterne entre
  subir de 0 a 20 px com opacidade, crescer de 0,96, revelar com máscara (`clip-path`) e números que contam.
- **Um momento marcante, uma vez só, na oferta principal** (a primeira aula grátis, o plano recomendado, a chamada
  final): uma entrada própria, mais demorada e mais visível que as outras, que leva o olho à ação.
- **Cada efeito, o marcante incluído, tem a versão com `prefers-reduced-motion`:** aparece no lugar, só com opacidade.
- **Uma curva da casa**, que trava no fim (`cubic-bezier(0.23, 1, 0.32, 1)` ou parecida), para entradas, cabeçalho e
  trocas.
- **A frase que se acende ao rolar:** uma frase grande (a promessa, a citação) em que as palavras passam de apagadas a
  acesas uma a uma, conforme a pessoa desce; cada palavra em cerca de 200 ms.
- **Passar o mouse muda só a cor**, em 120 a 300 ms; o botão de ação escurece um tom (`#0061ef` → `#0040ea`) e
  **pousa**, sem crescer nem subir.
- **O conteúdo existe sem JavaScript:** sem script, tudo está visível no lugar.
- **Anima-se `transform` e `opacity`; a cor e o `filter` só em transições curtas de estado** (o hover, a troca de
  capítulo, a frase que se acende); nunca o layout. Propriedades nomeadas, nunca `transition: all`.

## 8. O rodapé

**Rodapé em cartão sobre a marca gigante:** a palavra da marca enorme ao fundo, cortada pela borda da página, e os
links num cartão por cima dela. Fecha a página com a marca, sem uma lista cinza de links.

## 9. Como trabalhar

1. Escreva o plano da seção 1 e confronte-o com o pedido: se outro cliente do mesmo porte o receberia sem estranhar,
   essa parte não foi escolhida.
2. Monte os capítulos e a capa; o movimento entra depois de o conteúdo estar certo sem ele.
3. **Capture a 1440 e a 390 px** e role até o fim e de volta: cada bloco surge uma vez? Algum capítulo deixa meia tela
   vazia? O cabeçalho se veste ao descer? As entradas variam, e o momento marcante aparece uma vez?
4. **Passe o acabamento na mesma captura** e procure três defeitos: um elemento por baixo de outro (setas, selos,
   cartões flutuantes), texto mal encaixado num cartão (palavra sozinha na linha, texto a bater na borda) e um bloco
   sozinho numa linha, com vazio ao lado. Corrija antes de entregar.
5. **Passe a `cuidando-da-acessibilidade`** e diga o que não se verificou.

**O manual de marca do cliente vence** onde divergir; diga a divergência no relatório.
