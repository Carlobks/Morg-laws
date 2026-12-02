# De onde vem cada regra da `desenhando-sites`

Três origens, nesta ordem de peso:

- **O oráculo (2026-11-24):** cinco produtos de que o dono gosta (Mercury, Raycast e Attio, aplicações; Headspace e
  Pitch, sites), medidos no navegador por duas leituras independentes que não se viram, numa junção e nas marcas do
  dono, destaque por destaque («é bom», «não me diz nada», «não gosto»). Só entra o que ele marcou «é bom». Os números
  são as faixas medidas pelas duas leituras.
- **Os julgamentos às cegas do dono:** os da F6 (2026-11-19; C4 o site da empresa, C5 o da psicóloga, C7 o da escola
  de música; o número depois dos dois pontos é a linha do julgamento) e, uma vez, o da psicóloga anterior à F6. O dono
  ordenou quatro versões de cada caso sem saber qual era qual, e comentou. Na F7 (2026-12-02) deu notas às cegas e
  comentou (C4 o site da empresa, C7 a escola de música; a letra depois do caso, C4·B, é a versão, e «l.» a linha das
  notas dele); três análises a frio juntaram as queixas num plano, e o dono decidiu os pontos em aberto no mesmo dia.
- **A versão anterior e as skills de fora** que ela destilou (em [`FONTES.md`](https://github.com/Carlobks/Morg-laws/blob/main/FONTES.md), «Ensaios de design»): só quando a regra
  não choca com as duas acima. Cada linha diz quando é o caso.

Ficou de fora: a paleta roxa e lima do Pitch («não gosto»: a ideia de cartões de cor vale, as cores não), o «título de
cartaz, e só um» e os «cartões sem sombra» como regra («não me diz nada»), a lateral `sticky` e o resto da versão
anterior que não respondia a uma queixa.

**Escolhas do dono (2026-11-24):**
- **Acima da `cuidando-da-acessibilidade`:** o cinza da continuação do título (~3,7:1), as entradas de 500–700 ms, a
  troca de fundo por capítulos e a frase que se acende ficam como medidos. A versão com o movimento reduzido e o texto
  corrido a ≥ 4,5:1 continuam a valer.
- **A lateral fixa nos sites continua proibida**, como se decidiu a 19-11, sem botão flutuante no lugar. A 2026-12-02
  o dono confirmou (P4): apesar do elogio na F7, C4·B, l. 55 («Foi a primeira vez que a o balao flutuante que acompanha
  o scroll ficou bom»), o balão fica proibido como está.

## Seção 2 · Letra

| Regra | Origem |
|---|---|
| Títulos a 700 | Padrão dos sites, 2/2, «é bom»; Headspace 700, Pitch Mark Pro Bold |
| Muito apertados, pelo tamanho, cerca de −3 % | Padrão, «é bom»; Headspace −3 % em todos os títulos. O −4 % e a linha de 0,8 do Pitch são do título-cartaz («não me diz nada») e ficaram de fora |
| Linha justa nos títulos, folgada no texto | Padrão de 5/5, «é bom»; Headspace 1,0–1,15 e 1,5, Pitch 1,2 e 1,6 |
| `text-wrap: balance`, títulos centrados de 550–824 px | Mercury, «é bom»; Pitch nos h2 e h3, títulos centrados de 550–824 px |
| Título em duas tintas | Padrão, «é bom»; Raycast e Attio, medido nas páginas de vendas deles (Raycast 3,7:1, Attio 4,2–4,4:1) |
| Citação em serifa | Attio, «é bom» (serifada de 48 px que se acende palavra a palavra) |
| Texto nunca preto puro | Padrão de 4/5, «é bom»; Headspace `#2d2c2b`, «texto quente», «é bom» |

## Seção 3 · Cor

| Regra | Origem |
|---|---|
| Uma só cor saturada, para a ação | Padrão de 5/5, «é bom»; Headspace `#0061ef`, Mercury `#5266eb` |
| Cor em superfícies grandes; os blocos não se confundem com a ação | Padrão dos sites, «é bom»; Headspace, «cor em blocos inteiros», raio de 16 px, sem sombra, com o amarelo `#ffce00` e o próprio azul da ação em blocos. O critério dos blocos é do dono (2026-11-24) |
| Capítulos pela cor do fundo, troca de ~500 ms | Padrão de 4/5, «é bom»; Mercury, «a página muda de luz», transição de 500 ms |
| Bandas escuras numa página clara | Attio, «é bom» (`#101010` na prova, na chamada final e no rodapé) |
| Profundidade pela cor | Padrão de 4/5, «é bom» |
| Botão claro num capítulo escuro | Raycast, «é bom» |

## Seção 4 · Capa e cabeçalho

| Regra | Origem |
|---|---|
| O produto verdadeiro, a ser usado | Padrão de 4/5, «é bom»; Pitch e Attio, «o produto a ser usado» e «a funcionar sozinho», «é bom» |
| A capa entra ao carregar, como um portão | F6, C5:10: «a imagem abrindo como fosse um portão aumentando o tamanho, está incrível»; a capa que não espera pelo scroll vem da `ui-animation` (fonte de fora) |
| Uma imagem a toda a largura | F6, C4:18: «Adorei o quadro… que utiliza a imagem por inteira, causa um visual muito bonito» |
| O cabeçalho se veste ao descer | Pitch, «é bom» (transparente → sólido em 600 ms); Headspace ganha `0 5px 10px rgba(0,0,0,.07)`; o vidro: F6, C5:16, «um cabeçalho de vidro lindo» |
| O cabeçalho alinhado | F6, C4: «cabeçalho horrível, textos com alinhamento terrível» (regra antiga que ficou) |
| Dois botões, duas formas | Pitch, «é bom» (pílula de raio 30 px e retângulo de raio 4 px) |
| Favicon | F6, C4 e C5: em cada um, uma só das quatro páginas o tinha, «valorizo isto» |

## Seções 5 e 6 · Espaço, estrutura e preços

| Regra | Origem |
|---|---|
| Vazios de propósito, 96–128 px | Padrão de 5/5, «é bom»; Headspace 96–128 px em baixo, Attio faixas de 128 px; conteúdo de 1024 (Mercury) a 1224 px (Pitch) |
| Nada de objeto lateral fixo | F6, C4:20, C5:14 e C7:10: a coluna presa encolheu o site; decisão do dono de 19-11, mantida a 24-11 |
| Poucas palavras, com um ícone próprio | O julgamento da psicóloga anterior à F6: «entrega a mensagem com poucas palavras»; F6, C5: «todas fizeram ótimos ícones» |
| Linhas abaixo de 80 caracteres | Fonte de fora: `frontend-design` (em [`FONTES.md`](https://github.com/Carlobks/Morg-laws/blob/main/FONTES.md)) |
| Um só caminho no celular | Attio, «é bom» (um campo e um botão a toda a largura) |
| O recomendado sobe e acende | Raycast, «é bom» (sobe ~15 px, superfície mais clara, o único botão claro); Attio, azul só no recomendado |
| Degraus de cor contam os planos | Pitch, «é bom» (a ideia dos degraus; a paleta roxa ficou de fora) |
| A página de compra perde o menu | Headspace, «é bom» |

## Seções 7 a 9 · Movimento, rodapé e como trabalhar

| Regra | Origem |
|---|---|
| Animações que aparecem com o tempo, não rápidas | F6, C4: «vão aparecendo com tempo» e «as animações de D são demasiado rápidas» |
| Entradas de 500–700 ms, 0–20 px | Padrão «Entradas curtas ao rolar», 5/5, «é bom»: «opacidade (e às vezes 2–20 px de subida)»; Headspace 500 ms só por opacidade, Pitch 600 ms e 20 px, Mercury 670 ms |
| Disparo com 10–20 % à vista, `IntersectionObserver`, uma vez, sem JavaScript tudo visível | Fonte de fora: `ui-animation` (em [`FONTES.md`](https://github.com/Carlobks/Morg-laws/blob/main/FONTES.md)), receita da versão anterior testada nos ensaios; protege a queixa do conteúdo que não aparece |
| Pelo menos dois tipos de entrada ao longo da página | F7, C4·B, l. 55: «Faltou tentar animacoes diferentes, ao descer o site tenho muito do igual» e «Sinto que ficou meio sem graça»; F6, C4: as animações que «vão aparecendo com tempo». Os tipos (crescer de 0,96, máscara, números que contam) são exemplos da análise a frio 1 |
| Um momento marcante, uma vez só, na oferta principal | F7, C7·D, l. 71: «A animaçcao de entrada da primeira aula gratis ficou incrivel. Chama muito bem a atencao e ficou lindo»; F6, C5:10, a capa que se abre «como fosse um portão». Três análises a frio concordaram, e entrou no plano juntado que o dono aceitou |
| Cada efeito com a versão de movimento reduzido | A `cuidando-da-acessibilidade` §5; vale também para o momento marcante |
| Uma curva da casa, que trava no fim | Entra pela marca «Entradas curtas ao rolar» («com uma curva que trava no fim»). Quatro de 5 arrancam depressa (Raycast `(.23,1,.32,1)`, Attio, Mercury, Headspace `(.32,.94,.6,1)`); o Pitch arranca devagar, `(.6,0,.05,1)` em 600 ms |
| A frase que se acende ao rolar | Pitch, «é bom» (20–21 palavras, `filter` e `opacity`, 200 ms cada) |
| Hover só de cor, que pousa | Padrão de 5/5, «é bom»; Headspace, «hover que pousa», `#0061ef` → `#0040ea` em 150 ms |
| Anima-se `transform` e `opacity`, a cor e o `filter` só no estado | A `cuidando-da-acessibilidade` §5, com as escolhas do dono acima (a troca de capítulo e a frase que se acende) |
| Rodapé em cartão sobre a marca gigante | Pitch, «é bom» |
| A passagem de acabamento na captura: um elemento por baixo de outro, texto mal encaixado, um bloco sozinho | Quatro queixas da F7 em casos diferentes: C4·A, l. 52, «a seta amarela na direta está por baixo da imagem»; C4·D, l. 60, «Falta um pequeno polimento»; C3·B, l. 29, «o texto fica mal encaixado»; C3·C, l. 32, «ficou abandonada sozinha na tela». As versões desta skill levaram 4 em Acabamento nos dois sites da F7, nunca 5 |
| O plano confrontado com o pedido | Fonte de fora: `frontend-design` (em [`FONTES.md`](https://github.com/Carlobks/Morg-laws/blob/main/FONTES.md)), o padrão que serviria a qualquer cliente |
