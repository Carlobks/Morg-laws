---
name: cuidando-da-acessibilidade
description: Mede e corrige a acessibilidade — contraste, daltonismo, alvos de toque, teclado, movimento reduzido, formulários e leitor de tela. Usar ao terminar ou rever uma tela ou um site. Não usar para desenhar (é a desenhando-telas ou a desenhando-sites) nem para provar que funciona (é a testes-e-provas).
---

# Cuidando da acessibilidade

**Limites que se medem, não proibições de gosto.** Esta skill não diz «sem vidro» nem «sem movimento». Diz que o texto
precisa de 4,5:1 sobre o pior fundo que passa por trás dele, e que com o movimento reduzido sobram só a opacidade e a
cor, ou nada. O vidro, o movimento com o scroll e a cor forte continuam permitidos quando a `desenhando-telas` ou a
`desenhando-sites` os pedem; aqui eles ganham seus limites.

**Quando entra:** no fim de uma tela, um site ou um componente (o último passo antes de entregar), ao rever o que outro
fez, e quando alguém pergunta pelo contraste, pelo tamanho de um botão ou pelo teclado. Mede a tela que existe e
propõe a correção mínima que passa no limite, mantendo o desenho: o gosto não mede acessibilidade. O passo a passo, com os trechos prontos, está em
`references/como-medir.md`; os números, as fontes e as histórias, em `references/regras-e-fontes.md`.

## 1. Alvos de toque

- **≥ 24 × 24 px em todo alvo** (a régua da Vercel, sem exceções) e **≥ 44 × 44 px onde há toque** (Apple e Vercel).
- **A WCAG 2.2 pede menos** (critério 2.5.8, AA): 24 × 24 px, com cinco exceções; passa o alvo menor com espaço em
  volta (um círculo de 24 px centrado nele não toca outro alvo). No relatório, diga qual das réguas falhou.
- **Meça a caixa a 390 px**, depois de renderizada, nunca pelo padding ou pela letra.
- **Botão pequeno no desenho:** aumente a área de toque, não o desenho (`min-height`, padding ou um pseudo-elemento).
- **Um link dentro de uma frase** segue o tamanho da linha, nas duas réguas.
- **`touch-action: manipulation`** nos alvos. O rótulo da caixa de seleção faz parte do alvo, sem zona morta.

## 2. Contraste

| Texto | Mínimo (WCAG 2.2, AA) |
|---|---|
| Normal | **4,5:1** (critério 1.4.3) |
| Grande: ≥ 24 px, ou ≥ 18,66 px em negrito | **3:1** (critério 1.4.3) |
| Ícones e bordas que são a única pista de um controle | **3:1** (critério 1.4.11) |

- **Comece pelo texto secundário pequeno** (códigos, datas, rótulos de 11 a 13 px): é o que mais falha. Não o clareie
  para parecer leve: a hierarquia sai do tamanho, do peso e da posição.
- **O pior fundo conta:** texto sobre vidro, gradiente, imagem ou vídeo se mede contra o ponto mais claro e o mais
  escuro que passa por trás dele, com a página rolada até o fim (trecho 7 de `references/como-medir.md`).
- **Diga o método:** WCAG 2 ou APCA (que a Vercel prefere); os números não são os mesmos.
- **Cada texto contra o seu limite:** o título que passa no limite do texto grande não é falha.
- **A opacidade conta:** mede-se a cor que sobra depois de esmaecer.

## 3. Cor e daltonismo

- **A cor nunca é o único sinal** (critério 1.4.1, A): o que a cor separa leva também texto, ícone, forma ou posição.
- **Estado** (ok, erro, aviso) usa as cores de estado do projeto, que um tema de daltonismo troca; **identidade**
  (marca, categoria) é fixa.
- **Duas cores de identidade da mesma família** na mesma tela confundem: separe por rótulo, forma ou claro e escuro.
- **Link dentro do texto:** sublinhado, ou cor com 3:1 contra o texto em volta. **Gráficos:** rótulo direto ou padrão.
- **Verifique:** a captura em escala de cinza e com a deuteranopia simulada. O que deixou de se separar falha.

## 4. Letra que a pessoa escolhe

- Tamanhos em `rem`, não em `px` fixo; numa WebView sem configuração de letra, o `px` vale como decisão escrita.
- O zoom nunca se desliga: nada de `user-scalable=no` nem `maximum-scale=1`.
- A letra aumenta até 200% sem perder nada (critério 1.4.4), e a página cabe em 320 px sem scroll horizontal (critério
  1.4.10); tabelas de dados, mapas e gráficos podem rolar de lado.

## 5. Movimento

- **Com o movimento reduzido, sai o movimento e fica o sinal:** o que entrava deslizando entra só com opacidade, ou já
  está lá; uma troca de cor que diz alguma coisa pode ficar. Nada fica escondido esperando a animação.
- **`0.01ms`, não `none`**, ao zerar a duração: com `none` o `transitionend` e o `animationend` não disparam.
- **Mais de 5 s, ao lado de conteúdo, leva pausa** (critério 2.2.2, A), também o que começa com o scroll e a animação
  finita longa.
- **Anime só `transform` e `opacity`:** o acordeão não abre pela altura (`max-height`, `grid-template-rows`), e o link
  de pular entra com `transform`, não pelo `top`.
- **Nada de `transition: all`:** liste as propriedades.
- **O que mais mexe com o equilíbrio** (objeto grande que cruza a tela, fundo inteiro que anda, balanço lento de ~5 s,
  claro para escuro sem transição) sai primeiro com o movimento reduzido; sem ele, o objeto grande fica translúcido e
  os outros, curtos.
- **Paralaxe e revelar com o scroll** são permitidos; com o movimento reduzido, o conteúdo aparece no lugar. Sem
  JavaScript já está visível: o script só esconde o que ele mesmo vai revelar.
- **Quem decide:** a preferência do sistema (`prefers-reduced-motion`) **ou** um interruptor do projeto, nunca nenhum
  dos dois; escreva qual (os custos de cada um em `references/regras-e-fontes.md`). Os testes de tela rodam nos dois
  sentidos.

## 6. Transparência e contraste do sistema

- **O vidro passa no contraste sem depender de preferência**, medido pelo pior fundo; vidro sobre vidro, pelo pior das
  duas camadas juntas, ou uma delas fica sólida.
- **`prefers-reduced-transparency: reduce`:** o vidro fica sólido (um ganho a mais, não a garantia do contraste).
- **`prefers-contrast: more`:** o vidro fica quase opaco, com borda visível; o texto secundário sobe para o principal.

## 7. Teclado e foco

- **Diálogos e gavetas prendem o foco**, o levam para dentro ao abrir, fecham com Esc e o devolvem a quem os abriu.
- **`overscroll-behavior: contain`** em modais e gavetas.
- **Arrastar tem alternativa** por teclado e por clique («Mover para», ou pegar, mover com as setas e soltar).
- **«Pular para o conteúdo»** quando o primeiro Tab não cai no conteúdo.
- **`scroll-margin-top`** nos alvos das âncoras quando há cabeçalho fixo.
- **O foco não se esconde** atrás de um elemento fixo. **O anel:** `:focus-visible`, nunca `outline: none` sem
  substituto.

## 8. Formulários

- **O erro fica junto ao campo, em texto**, ligado por `aria-describedby`, com `aria-invalid="true"`. Uma borda
  vermelha sozinha não é mensagem.
- **Ao enviar, o foco vai para o primeiro campo com erro;** as mensagens chegam a uma região `aria-live="polite"` que
  já existe na página.
- **`type`, `name`, `autocomplete` e `inputmode` certos:** `type="email"` com `autocomplete="email"`, telefone com
  `type="tel"`, nome com `autocomplete="name"`.
- **Corretor desligado** (`spellcheck="false"`) no e-mail, em códigos e em nomes de usuário.
- **Letra dos campos ≥ 16 px no celular**, senão o iOS amplia a página.
- Rótulo visível em cada campo; o placeholder não é rótulo. Colar nunca se bloqueia.

## 9. Leitor de tela e semântica

- **Semântica nativa antes de ARIA:** `button` para fazer, `a` para ir, `label`, `table`, títulos `h1`–`h6` em ordem.
- **Parece link, leva a algum lado:** um `href="#"` que não navega falha.
- **SVG decorativo com `aria-hidden="true"`;** SVG que informa, com nome.
- **Botão só de ícone tem nome** (`aria-label` ou texto escondido); o `title` sozinho não basta.
- **O `<title>` da página diz onde a pessoa está.**

## 10. Hover não é affordance

A ação principal de uma linha e o rótulo de um ícone ficam sempre visíveis (nunca só no tooltip); só a ação
secundária que existe em outro lugar e o enriquecimento puro podem aparecer só no hover. O que aparece no hover fica
visível em `@media (hover: none)` e com o foco do teclado (`:focus-within`).

## 11. Acabamento que se mede

- **`font-variant-numeric: tabular-nums`** em todo número que se compara, também fora das tabelas.
- **`text-wrap: balance`** nos títulos; **`<meta name="theme-color">`** com a cor do fundo; `color-scheme: dark` no
  escuro.
- **Estados vazio e de erro** previstos e escritos. `…` e não `...`; aspas curvas.

## 12. Como medir

Siga `references/como-medir.md`: **role a página inteira antes de medir**, três larguras (1440, 390 com toque e 320
px), os trechos prontos, o movimento reduzido emulado, o Tab de verdade e as capturas de cor. **Os candidatos não são
falhas** até você olhar o elemento. **Sem navegador**, diga «medido no código, não na tela».

## 13. O relatório

Feche sempre com estas três partes, nesta ordem:

**Falhas**, uma linha por regra, da mais grave para a menos:

| Regra | Onde (elemento) | Medido | Limite | Correção mínima |
|---|---|---|---|---|
| Contraste | `span.codigo` «#A-1042», 11 px | 3,6:1 (WCAG 2) | 4,5:1 | cor do código com ≥ 4,5:1 sobre o fundo da linha |

**Passou**, em uma linha: o que se conferiu e estava certo. **Não medido**, sempre presente: o que não se conferiu e
por quê (sem navegador, sem leitor de tela, contraste em `:hover`).

Não invente falhas para encher a tabela: o que passou vai para «Passou», o título que passa no limite do texto grande
não é falha, e um link dentro de uma frase segue a altura da linha.

Os titulares das fontes estão em
[`FONTES.md`](https://github.com/Carlobks/Morg-laws/blob/main/FONTES.md#interface-e-acessibilidade); nada foi copiado.
