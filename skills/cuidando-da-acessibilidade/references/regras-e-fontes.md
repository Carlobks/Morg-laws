# Regras e fontes

Cada número da skill `cuidando-da-acessibilidade`, com a fonte e, quando a regra foi medida, quantas das 10 páginas
dos ensaios às cegas de novembro de 2026 falharam nela. As 10 páginas foram as duas preferidas de cada um dos cinco
casos (um Kanban, uma ficha de funcionário, um painel de entrada, o site de uma empresa de serviços e o de uma
psicóloga), medidas num Chromium sem janela pelas diretrizes da Vercel. O resumo está na pesquisa
[`2026-11-17-ensaios-de-design.md`](https://github.com/Carlobks/Morg-laws/blob/main/pesquisas/2026-11-17-ensaios-de-design.md)
do Morg-laws.

«Lido em» é a data em que a página oficial foi aberta. Uma regra sem fonte oficial diz de onde veio.

## Os números

| Regra | Número | Fonte | Lido em | Falhou nos ensaios |
|---|---|---|---|---|
| Alvo mínimo | ≥ 24 × 24 px em todo alvo, salvo o link no texto | Vercel, Web Interface Guidelines | 2026-11-17 | 3 de 10 |
| Alvo mínimo na WCAG | ≥ 24 × 24 px, com cinco exceções: espaçamento (o círculo de 24 px centrado no alvo não toca outro alvo), equivalente, dentro do texto, controle do navegador, essencial | WCAG 2.2, critério 2.5.8 (AA) | 2026-11-17 | não contado à parte |
| Alvo no toque | ≥ 44 × 44 pt (padrão); 28 × 28 pt (mínimo) | Apple, Human Interface Guidelines, Accessibility | 2026-10-30 | 9 de 10 (a 390 px) |
| Alvo no celular | ≥ 44 px; aumentar a área se o desenho é menor | Vercel, Web Interface Guidelines | 2026-11-17 | — |
| `touch-action: manipulation` | nos alvos | Vercel | 2026-11-17 | 8 de 10 |
| Contraste do texto normal | ≥ 4,5:1 | WCAG 2.2, critério 1.4.3 (AA) | 2026-10-30 | 9 de 10 |
| Contraste do texto grande | ≥ 3:1; grande é ≥ 18 pt (≈ 24 px) ou ≥ 14 pt em negrito (≈ 18,66 px) | idem | 2026-10-30 | — |
| Contraste de controles e gráficos | ≥ 3:1 contra as cores vizinhas, também nos estados (selecionado, focado) | WCAG 2.2, critério 1.4.11 (AA) | 2026-11-17 | não medido |
| APCA em vez do WCAG 2 | preferido | Vercel | 2026-11-17 | — |
| A cor não é o único sinal | nível A; link no texto: sublinhado ou 3:1 contra o texto em volta | WCAG 2.2, critério 1.4.1 | 2026-11-17 | não medido |
| Letra aumentada | até 200% sem perder conteúdo nem função | WCAG 2.2, critério 1.4.4 (AA) | 2026-11-17 | não medido |
| Largura mínima | 320 px sem scroll horizontal; o vertical pode (exceto tabelas de dados, mapas, gráficos) | WCAG 2.2, critério 1.4.10 (AA) | 2026-11-17 | 1 de 10 (2 px a mais a 320 px) |
| Zoom ligado | nada de `user-scalable=no` nem `maximum-scale=1` | Vercel | 2026-11-17 | 0 de 10 |
| Letra dos campos no celular | ≥ 16 px | Vercel | 2026-11-17 | 1 de 6 com campos |
| Pausa no que se mexe | o que começa sozinho, dura mais de 5 s e está ao lado de conteúdo tem pausar, parar ou esconder; o que começa ao entrar na tela com o scroll também conta | WCAG 2.2, critério 2.2.2 (A) | 2026-11-17 | 2 de 10 |
| Só `transform` e `opacity` | nunca propriedades de layout | Vercel | 2026-11-17 | 5 de 10 |
| `transition: all` | nunca | Vercel | 2026-11-17 | 0 de 10 |
| Movimento reduzido | respeitar, com uma variante reduzida ou sem movimento | Vercel | 2026-11-17 | 0 de 10 |
| Movimento reduzido: o que fica | sobram a opacidade e a cor, ou nada; deslizar, mola e paralaxe saem; uma troca de cor que diz alguma coisa pode ficar | Emil Kowalski, skill `apple-design` | 2026-11-17 | — |
| Os movimentos que mais mexem com o equilíbrio | objeto grande cruzando a tela, fundo do tamanho da tela andando, balanço lento de mais ou menos 5 s por ciclo, claro para escuro sem transição; sem o reduzido, o objeto grande fica translúcido enquanto cruza | idem | 2026-11-17 | — |
| Encurtar os outros, sem o reduzido | os movimentos da linha de cima ficam curtos | prática nossa | — | — |
| `0.01ms` e não `none` | o evento de fim só dispara com uma duração | a `desenhando-telas` do Morg-laws, de um incidente do projeto de origem | — | — |
| Transparência reduzida | o vidro fica sólido | Emil Kowalski, skill `apple-design`; a consulta de mídia no MDN, onde ainda é experimental | 2026-11-17 | — |
| Contraste maior | o vidro fica quase opaco e ganha uma borda visível | Emil Kowalski, skill `apple-design` | 2026-11-17 | — |
| Vidro sobre vidro | duas camadas translúcidas atrapalham a leitura; medir pelo pior fundo das duas juntas ou tornar uma sólida | a advertência vem da `apple-design` (Emil Kowalski); a medida é prática nossa | 2026-11-17 | — |
| Sem JavaScript, o conteúdo visível | o script só esconde o que ele mesmo vai revelar | prática nossa | — | — |
| Foco preso, movido e devolvido | em diálogos | Vercel | 2026-11-17 | 1 de 2 com diálogo aberto |
| `overscroll-behavior: contain` | em modais e gavetas | Vercel | 2026-11-17 | 1 de 2 |
| Arrastar com alternativa | teclado e clique | Vercel | 2026-11-17 | 0 de 2 |
| «Pular para o conteúdo» | onde o primeiro Tab não cai no conteúdo | Vercel | 2026-11-17 | 1 de 5 onde se aplica |
| `scroll-margin-top` | nas âncoras, com cabeçalho fixo | Vercel | 2026-11-17 | 4 de 4 sites |
| Erro junto ao campo, foco no primeiro | ao enviar | Vercel | 2026-11-17 | 1 de 6 com formulário |
| Validação anunciada | `aria-live="polite"` | Vercel | 2026-11-17 | 1 de 10 |
| A região viva já existe antes da mensagem | os leitores de tela anunciam a mudança numa região que já estava na página | prática nossa | — | — |
| Rótulo da caixa de seleção no alvo | o rótulo conta como parte do alvo, sem zona morta | Vercel | 2026-11-17 | não contado à parte |
| Colar | nunca se bloqueia | Vercel | 2026-11-17 | 0 de 6 com campos |
| `type`, `autocomplete`, `inputmode` | certos | Vercel | 2026-11-17 | 1 de 4 sites |
| Corretor no e-mail | desligado | Vercel | 2026-11-17 | 3 de 4 com e-mail |
| Link que parece link | leva a algum lado | Vercel | 2026-11-17 | 1 de 10 |
| SVG decorativo | `aria-hidden` | Vercel | 2026-11-17 | 5 de 10 |
| `tabular-nums` | nos números que se comparam | Vercel | 2026-11-17 | 5 de 10 |
| `text-wrap: balance` | nos títulos | Vercel | 2026-11-17 | 6 de 10 |
| `theme-color` | com a cor do fundo | Vercel | 2026-11-17 | 6 de 10 (as 6 telas de sistema) |
| Estados vazio e de erro | previstos | Vercel | 2026-11-17 | 4 de 10 (pela leitura do código) |
| Hover não é affordance | a seção 10 | a `desenhando-telas` do Morg-laws | — | — |
| Duas cores de identidade da mesma família | evitar na mesma tela | regra do projeto de origem, sem fonte oficial | — | — |

## O que a régua dos ensaios mediu e o que não mediu

- **Mediu:** Tab de verdade, o movimento reduzido emulado, o formulário enviado vazio, os alvos a 1440, 390 e 320 px,
  o contraste pelo WCAG 2 em fundos sólidos, depois de rolar a página inteira.
- **Não mediu:** o APCA; o contraste sobre gradiente e imagem (pulou esses textos); os menus móveis dos sites;
  `:hover` e `:active`; os gráficos para daltonismo. Por isso «não medido» na tabela não quer dizer «passou».
- **Nenhuma das 10 falhou** em foco visível, foco tapado, alcance pelo teclado, zoom, movimento reduzido,
  `transition: all`, `<title>`, nomes acessíveis, ordem dos títulos e reticências. A skill não gasta linhas nisso:
  confere numa linha.
- **Ficaram de fora da skill**, embora a régua as tenha aplicado: os placeholders que terminam em «…» e mostram um
  exemplo (falhou em 2 de 2 onde se aplicava), porque são acabamento de texto e não barram ninguém; e a regra de subir o
  contraste no `:hover`, no `:active` e no foco, porque a régua não mediu esses estados (está em «Não medido» da
  skill).

## Os detalhes e as histórias por trás das regras

Estavam no SKILL.md até 2026-12-02 e passaram para cá para ele caber em ~1.500 palavras. Nenhuma regra saiu: lá
ficou a regra com o número, aqui fica o exemplo, o caso e a história. A numeração é a das seções do SKILL.md.

**1. Alvos.** Nos ensaios, 9 de 10 páginas tinham alvos abaixo de 44 px no celular, e todas pareciam ter botões
normais: por isso se mede a caixa renderizada. Os que mais falharam foram as abas de coluna, os botões de ação dentro
de cartões e de linhas, os atalhos, o logotipo como link, os links de telefone e os botões só de ícone (copiar,
favoritar, fixar). As duas réguas divergem: um botão de 20 px com folga em volta falha na Vercel e passa na WCAG.

**2. Contraste.** Em 9 de 10 páginas, códigos, datas, rótulos e legendas de 11 a 13 px estavam em cinzas entre 3,2:1 e
4,4:1. Um cinza abaixo do limite não é hierarquia: é texto que uma parte das pessoas não lê. Um relatório que não diz
o método (WCAG 2 ou APCA) não se confere, porque os números não são os mesmos. O título que passa no limite do texto
grande não vira falha só por estar ao lado de um texto pequeno da mesma cor que falha.

**3. Cor.** Um ponto verde e um vermelho sem nada ao lado falham. Para separar estado de identidade, a pergunta de um
segundo: uma pessoa daltônica precisa desta cor para saber se é bom ou ruim? Então é estado. Duas cores de identidade
da mesma família (dois verdes, dois azuis) confundem quem vê pouco a diferença de matiz.

**4. Letra.** Numa WebView sem configuração de letra (widgets, apps embutidas) o `1rem` é sempre 16 px e a escala do
sistema chega por outro caminho: por isso ali o `px` é aceitável, como decisão escrita do projeto.

**5. Movimento.** Duas das 10 páginas tinham várias animações infinitas sem nenhum controle, e metade animava
propriedades de layout: o acordeão das perguntas abrindo pela altura e o link de pular surgindo pelo `top`. O acordeão
pode abrir direto, com o conteúdo entrando só com opacidade.

**5. Quem decide o movimento reduzido: a história e os custos.** A preferência do sistema é o que a pessoa já
escolheu, sem pedir nada a ela, mas pode estar ligada por outra razão. Num projeto real, o sistema operacional do
próprio dono tinha os efeitos de animação desligados por velocidade; o navegador leu isso como movimento reduzido, e a
animação de uma comemoração aparecia parada para ele. O teste de tela não pegou, porque a ferramenta de teste roda sem
preferência por padrão. Aquele projeto passou a ter um interruptor seu
([regras e incidentes do projeto, regra 27](https://github.com/Carlobks/Morg-laws/blob/main/projetos/erp-de-servicos/regras-e-incidentes.md#telas-e-design)).
O interruptor exige que a pessoa o ache; começar pelo valor da preferência do sistema poupa esse trabalho a quem
precisa, mas traz de volta o custo do primeiro lado até a pessoa achar o interruptor, e o projeto de origem preferiu
não começar por ela.

**7. Teclado.** As páginas preferidas acertaram o básico sozinhas (foco visível em tudo, nada tapado, tudo
alcançável). Entre elas estava uma janela com `aria-modal="true"` em que o Tab saía para a página de trás. Os 4 sites
dos ensaios tinham cabeçalho fixo, links para as seções e nenhum `scroll-margin-top`: o título da seção ficava debaixo
do cabeçalho.

**8. Formulários.** Desligar o `autocomplete` do único campo de contato tira o preenchimento automático de quem mais
precisa dele. A borda vermelha sozinha também falha na regra da cor como único sinal.

**9. Semântica.** Metade das páginas esquecia o `aria-hidden` no logotipo, nas setas e nas ilustrações; é um atributo
só.

**11. Acabamento.** Telefones, anos, preços e horas de uma lista foram os números esquecidos no `tabular-nums`. O
`text-wrap: balance` evita a palavra sozinha na última linha. O painel e a lista que só mostram o caminho feliz deixam
a pessoa sem saber o que houve.

**13. O relatório.** «Passou» existe para a próxima revisão não refazer o que já se conferiu. Um relatório sem «Não
medido» diz mais do que mediu; entra ali também o estado que não se conseguiu abrir.

## As fontes

As páginas oficiais e as skills de terceiros estão no
[`FONTES.md`](https://github.com/Carlobks/Morg-laws/blob/main/FONTES.md#interface-e-acessibilidade) do Morg-laws, com
o link, a data e o titular:

- **WCAG 2.2** (W3C), os critérios 1.4.1, 1.4.3, 1.4.4, 1.4.10, 1.4.11, 2.2.2 e 2.5.8, nas páginas «Understanding».
- **Apple, Human Interface Guidelines**, a página de acessibilidade.
- **MDN**, a consulta de mídia `prefers-reduced-transparency`.
- **Vercel Labs, Web Interface Guidelines** (`AGENTS.md`, commit `434b7f91`, MIT, Vercel Labs).
- **Emil Kowalski, skill `apple-design`** (`emilkowalski/skills`, commit `64eb3deb`, MIT, Emil Kowalski): a seção de
  movimento reduzido e acessibilidade, e a advertência contra empilhar vidro sobre vidro.
- **A `desenhando-telas` do Morg-laws** (CC BY 4.0), de onde vieram a tabela do hover, o `0.01ms`, a letra em `rem`
  e o estado contra identidade.

Nada foi copiado: as regras estão destiladas com palavras nossas, e os números entram como valores, com a fonte ao lado.
