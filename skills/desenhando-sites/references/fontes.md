# De onde vem cada regra da `desenhando-sites`

Duas origens, nesta ordem de peso:

- **O oráculo (2026-11-24):** cinco produtos de que o dono gosta (Mercury, Raycast e Attio, aplicações; Headspace e
  Pitch, sites), medidos no navegador por duas leituras independentes que não se viram, numa junção e nas marcas do
  dono, destaque por destaque («é bom», «não me diz nada», «não gosto»). Só entra o que ele marcou «é bom». Os números
  são as faixas medidas pelas duas leituras.
- **O julgamento às cegas da F6 (2026-11-19):** o dono ordenou quatro versões de cada caso sem saber qual era qual, e
  comentou. As regras antigas que ficaram respondem a uma queixa dele ali.

Ficou de fora: a paleta roxa e lima do Pitch («não gosto»: a ideia de cartões de cor vale, as cores não), o «título de
cartaz, e só um» e os «cartões sem sombra» como regra («não me diz nada»), a lateral `sticky` e o resto da versão
anterior que não respondia a uma queixa.

## Seção 2 · Letra

| Regra | Origem |
|---|---|
| Títulos a 700 | Padrão dos sites, 2/2, «é bom»; Headspace 700, Pitch Mark Pro Bold |
| Muito apertados, pelo tamanho | Padrão, «é bom»; Headspace −3 % em todos os títulos, Pitch −4 % |
| Linha justa nos títulos, folgada no texto | Padrão de 5/5, «é bom»; Headspace 1,0 e 1,5, Pitch 0,8–1,2 e 1,6 |
| `text-wrap: balance` | Mercury, «é bom»; Pitch nos h2 e h3, títulos centrados de 550–824 px |
| Citação em serifa | Attio, «é bom» (serifada de 48 px que se acende palavra a palavra) |
| Texto nunca preto puro | Padrão de 4/5, «é bom»; Headspace `#2d2c2b`, «texto quente», «é bom» |

## Seção 3 · Cor

| Regra | Origem |
|---|---|
| Uma só cor saturada, para a ação | Padrão de 5/5, «é bom»; Headspace `#0061ef`, Mercury `#5266eb` |
| Cor em superfícies grandes | Padrão dos sites, «é bom»; Headspace, «cor em blocos inteiros», raio de 16 px, sem sombra |
| Capítulos pela cor do fundo, troca de ~500 ms | Padrão de 4/5, «é bom»; Mercury, «a página muda de luz», transição de 500 ms |
| Bandas escuras numa página clara | Attio, «é bom» (`#101010` na prova, na chamada final e no rodapé) |
| Profundidade pela cor | Padrão de 4/5, «é bom» |
| Botão claro num capítulo escuro | Raycast, «é bom» |

## Seção 4 · Capa e cabeçalho

| Regra | Origem |
|---|---|
| O produto verdadeiro, a ser usado | Padrão de 4/5, «é bom»; Pitch e Attio, «o produto a ser usado» e «a funcionar sozinho», «é bom» |
| O cabeçalho se veste ao descer | Pitch, «é bom» (transparente → sólido em 600 ms); Headspace ganha `0 5px 10px rgba(0,0,0,.07)` |
| O cabeçalho alinhado | F6, site da empresa: «cabeçalho horrível, textos com alinhamento terrível» (regra antiga que ficou) |
| Dois botões, duas formas | Pitch, «é bom» (pílula de raio 30 px e retângulo de raio 4 px) |
| Favicon | F6, dois sites: «foi a única com favicon, valorizo isto» (regra nova) |

## Seções 5 e 6 · Espaço, estrutura e preços

| Regra | Origem |
|---|---|
| Vazios de propósito, 96–128 px | Padrão de 5/5, «é bom»; Headspace 96–128 px em baixo, Attio faixas de 128 px; conteúdo de 1024 (Mercury) a 1224 px (Pitch) |
| Nada de objeto lateral fixo | F6, três sites (empresa, psicóloga, escola de música): a coluna presa encolheu o site |
| Poucas palavras, linhas abaixo de 80 | F6, as queixas do texto demais nos dois sites (regra antiga que ficou) |
| Um só caminho no celular | Attio, «é bom» (um campo e um botão a toda a largura) |
| O recomendado sobe e acende | Raycast, «é bom» (sobe ~15 px, superfície mais clara, o único botão claro); Attio, azul só no recomendado |
| Degraus de cor contam os planos | Pitch, «é bom» (a ideia dos degraus; a paleta roxa ficou de fora) |
| A página de compra perde o menu | Headspace, «é bom» |

## Seções 7 e 8 · Movimento e rodapé

| Regra | Origem |
|---|---|
| Animações que aparecem com o tempo, não rápidas | F6, site da empresa: «vão aparecendo com tempo» e «as animações de D são demasiado rápidas» |
| Entradas de 500–700 ms, 2–20 px | Padrão de 5/5, «é bom»; Headspace 500 ms, Pitch 600 ms e 20 px, Mercury 670 ms |
| Disparo com 10–20 % à vista, uma vez, sem JavaScript tudo visível | Versão anterior, receita testada nos ensaios (regra antiga que ficou: protege a queixa do conteúdo que não aparece) |
| Uma curva da casa | Padrão de 5/5 («arranca depressa e assenta devagar»); Pitch, 600 ms para entradas e cabeçalho |
| A frase que se acende ao rolar | Pitch, «é bom» (20–21 palavras, `filter` e `opacity`, 200 ms cada) |
| Hover só de cor, que pousa | Padrão de 5/5, «é bom»; Headspace, «hover que pousa», `#0061ef` → `#0040ea` em 150 ms |
| Rodapé em cartão sobre a marca gigante | Pitch, «é bom» |
