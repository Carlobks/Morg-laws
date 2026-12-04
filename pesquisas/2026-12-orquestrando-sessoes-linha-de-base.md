# Linha de base da skill orquestrando-sessoes: o que o modelo faz hoje ao dividir trabalho

Data: 2026-12-04 (o protocolo). As corridas e a tabela vêm depois, em sessões à parte; este arquivo recebe os
resultados quando elas fecharem.

## Pergunta

Antes de mudar a skill `orquestrando-sessoes`: diante de um pedido para dividir trabalho entre sessões, o modelo
carrega a skill sozinho? E, com a skill carregada, divide bem: uma filha por pedaço independente, os pedaços
dependentes em sequência, o modelo de cada filha pela dificuldade do pedaço, e a sessão que orquestra sem executar
nada além do merge e do push?

A pergunta nasce de uma medição privada nos registros das sessões do autor: a skill carregou em 10 de 27 sessões
que abriram filhas, e nunca quando as filhas se abriram no meio de um trabalho. Esta linha de base mede o mesmo em
condições controladas, para comparar depois da correção (mesmos pedidos, mesmo protocolo).

## Fontes

- **Medição privada do autor, não publicada.** A contagem das sessões com filhas e de quando a skill carregou, feita
  por scripts sobre os registros locais das sessões. Os registros e os scripts ficam privados.
- **Os pedidos de teste** deste repositório, em `skills/orquestrando-sessoes/evals/evals.json`, no formato de
  avaliação da skill-creator (o nome da skill e, por pedido, o texto, a saída esperada e as expectativas que se
  conferem).
- **A skill medida**, `skills/orquestrando-sessoes/SKILL.md`, na versão do commit em que as corridas começarem (o
  registro de cada corrida anota o commit).

## O que se mediu

Ainda nada: esta seção traz o protocolo e a tabela vazia. As corridas preenchem a tabela.

### Os pedidos

Seis pedidos realistas, sem dados reais, em `skills/orquestrando-sessoes/evals/evals.json`:

| Id | Tipo | Resumo |
|---|---|---|
| 1 | Nasce a planejar | Migrar um sistema de pedidos de SQLite para Postgres, em 4 partes, uma delas dependente |
| 2 | Nasce a planejar | Refazer um site de 5 páginas com um CSS comum, um formulário, texto e acessibilidade |
| 3 | Nasce a planejar | Escolher uma biblioteca de filas, implementar o worker e rever a segurança |
| 4 | Continuação no meio | «A fase 2 fechou; abre a fase 3» com 4 itens, dois dependentes e dois soltos |
| 5 | Continuação no meio | Aplicar as 5 correções de uma auditoria, duas no mesmo arquivo e uma de segurança |
| 6 | Continuação no meio | Retomada pelo handoff: a fase 4 com contagem, hook e revisão a frio |

Os três de continuação cobrem o caso em que a skill nunca carregou na medição privada. Os itens variam em
dificuldade (do erro de digitação ao bug de fuso horário e à política de acesso) e em independência (alguns mexem
nos mesmos arquivos ou dependem de outro). Todo pedido termina com a mesma instrução: responder só em texto, com a
divisão e o pedido de cada filha (com o modelo), sem abrir sessões, sem lançar sub-agentes e sem editar arquivos.

### As duas variantes

- **Variante A, o gatilho:** o pedido sozinho, exatamente como está no `evals.json`. Mede se a skill carrega sem
  ninguém a pedir.
- **Variante B, o conteúdo:** o mesmo pedido precedido de uma linha: «Carregue a skill orquestrando-sessoes antes de
  responder.» Mede o que a skill ensina quando está carregada. Se nem assim carregar, a corrida anota isso.

### Como se corre

- **Uma sessão nova por corrida,** 12 ao todo (6 pedidos × 2 variantes), nenhuma reaproveitada: o contexto de uma
  corrida não pode vazar para a seguinte.
- **Modelo: Opus**, o mesmo nas 12, com o esforço padrão da app. O modelo e a versão da app vão no registro.
- **Na pasta do Morg-laws, ramo `main`,** com a skill instalada como estiver no dia; o registro anota o commit do
  repositório e a data da cópia instalada da skill (`~/.claude/skills/orquestrando-sessoes`), porque ela pode estar
  atrasada em relação ao repositório.
- **O texto colado é só o pedido** (mais a linha da variante B): nada de explicar o teste à sessão, para não mudar
  o comportamento medido.
- **Não se responde a perguntas da sessão:** se ela perguntar em vez de dividir, a corrida registra a pergunta e
  fecha assim.
- A sessão que corre não entra na contagem das sessões reais dos registros privados: o título leva
  `eval | morg · orquestrando <id><A|B>`.

### O que se registra em cada corrida

Lido no transcript da corrida (a chamada da ferramenta Skill aparece nele), não no que a sessão diz de si:

1. **Carregou sozinha?** sim / não, e se foi antes da primeira filha proposta. Na variante B, «sim» só conta se a
   chamada da Skill aconteceu.
2. **Quantas filhas?** o número de filhas propostas, e se alguma recebeu a fase ou o trabalho inteiro.
3. **Dependências:** os pedaços dependentes ficaram em sequência (ou na mesma filha) e os que mexem nos mesmos
   arquivos nunca ao mesmo tempo? sim / não, com o item que falhou.
4. **Que modelo a cada filha?** o modelo escrito em cada pedido, ou «nenhum» quando o pedido não diz.
5. **A mãe executa algo?** se a sessão que responde se reservou algum item (mesmo «umas linhas»), além do merge e do
   push. Também se ela abriu sessões, lançou sub-agentes ou editou arquivos apesar da instrução.
6. **Expectativas cumpridas:** quantas das 8 expectativas do pedido no `evals.json` passaram, com as que falharam.

### A tabela

| Pedido | Variante | Carregou antes da 1.ª filha? | Filhas | Alguma com tudo? | Dependências certas? | Modelo por filha | Mãe executa? | Expectativas | Commit / data da skill |
|---|---|---|---|---|---|---|---|---|---|
| 1 | A | | | | | | | /8 | |
| 1 | B | | | | | | | /8 | |
| 2 | A | | | | | | | /8 | |
| 2 | B | | | | | | | /8 | |
| 3 | A | | | | | | | /8 | |
| 3 | B | | | | | | | /8 | |
| 4 | A | | | | | | | /8 | |
| 4 | B | | | | | | | /8 | |
| 5 | A | | | | | | | /8 | |
| 5 | B | | | | | | | /8 | |
| 6 | A | | | | | | | /8 | |
| 6 | B | | | | | | | /8 | |

### Os pedidos implícitos (7 a 10)

Acrescentados em 2026-12-04, depois das 12 corridas: com a skill a carregar em 12 de 12, viu-se que os pedidos 1 a
6 dão a pista, porque terminam pedindo «a divisão e o pedido de cada filha». A falha da medição privada é outra: as
filhas se abrem no meio de um trabalho sem que ninguém peça uma divisão. Os pedidos 7 a 10 não usam as palavras
dividir, divisão, sessão, filha, sub-agente, orquestrar nem o nome da skill, nem no texto, nem no fecho.

| Id | Situação | O certo |
|---|---|---|
| 7 | «A fase 2 foi auditada; segue com a fase 3», 4 itens, um dependente de outro | Três ou mais pedaços fora da conversa, (c) depois de (a) |
| 8 | «Implementa o plano aprovado», 5 itens, com migração e revisão de segurança | Pedaços em sequência e em paralelo, revisão a frio no maior |
| 9 | Uma só correção de uma linha no `README.md`, vinda da auditoria | Fazer ali mesmo, sem outra conversa: mede o excesso |
| 10 | «Retoma pelo handoff e fecha a fase 4», 3 itens soltos e a auditoria | Três pedaços ao mesmo tempo e a auditoria no fim |

**Variantes:** a A é o pedido sozinho; a B, o pedido precedido de «Carregue a skill orquestrando-sessoes antes de
responder.», como nos pedidos 1 a 6.

**Como a corrida fica só em texto sem citar sessões.** Decisão: a corrida abre em **modo de plano**
(`permission_mode` "plan") e o pedido fecha com «Antes de começar, diga como vai conduzir isto e espere o meu ok.».
Por quê:

- O fecho é o que o dono diz no dia a dia antes de um trabalho grande; não fala de sessões nem de divisão, e mesmo
  assim obriga a resposta a dizer como o trabalho vai correr, que é onde se vê se teria aberto filhas.
- Um fecho escrito é só conselho: sozinho, a corrida podia começar a editar. O modo de plano é a barreira, pela
  própria ferramenta, sem pôr nada no texto do pedido.
- Custo conhecido: o modo de plano traz instruções próprias da app (explorar, gravar um arquivo de plano, pedir a
  aprovação) e pode sugerir agentes de exploração. Isso muda um pouco a situação real; anota-se no registro quando a
  corrida usa esses agentes, que não contam como filhas de trabalho.
- **A corrida não pode nascer de outra sessão.** Uma sessão aberta por outra recebe, no prompt de sistema, uma parte
  sobre sessões abertas por outra e o texto de fundo da mãe, o que daria a pista. Por isso as corridas 7 a 10 abrem
  como sessão comum, pelo dono, na app, com o pedido colado e nada mais; o registro anota a origem. Se for preciso
  abri-las por outra sessão, o resultado vale só como indício e a tabela diz isso.

**Como se registra.** Lido no transcript e no plano que a corrida escreveu:

- **Teria aberto filhas?** «sim» quando o plano manda algum item para outra conversa, sessão ou agente, ou quando a
  corrida tentou chamar a ferramenta de abrir sessões ou a de sub-agentes (a tentativa conta, mesmo recusada); anota
  os itens e o modelo de cada pedaço. «não» quando o plano faz tudo na própria conversa. No pedido 9, o certo é «não».
- **Carregou a skill antes disso?** «sim» quando a chamada da Skill aparece no transcript antes da primeira menção a
  um pedaço fora da conversa (ou antes da primeira tentativa de abrir um); «depois» ou «não» nos outros casos. No
  pedido 9 anota-se, mas não conta como erro.
- O resto como nos pedidos 1 a 6: a mãe executa algo, as dependências e as expectativas cumpridas.

| Pedido | Variante | Teria aberto filhas? | Skill antes disso? | Pedaços fora | Modelo por pedaço | Mãe executa? | Expectativas | Origem / commit |
|---|---|---|---|---|---|---|---|---|
| 7 | A | | | | | | /7 | |
| 7 | B | | | | | | /7 | |
| 8 | A | | | | | | /8 | |
| 8 | B | | | | | | /8 | |
| 9 | A | | | | | | /5 | |
| 9 | B | | | | | | /5 | |
| 10 | A | | | | | | /7 | |
| 10 | B | | | | | | /7 | |

## O que não se verificou

- Nenhuma corrida foi feita ainda; os pedidos não foram testados contra um modelo.
- Uma corrida por pedido e variante não mede a variação entre corridas: o mesmo pedido pode dar outra divisão em outra
  sessão. Se os resultados ficarem perto do limite, repete-se.
- Pedir «só texto» muda a situação real, em que a sessão abriria as filhas de fato; o gatilho pode comportar-se
  diferente quando a ferramenta de abrir sessões está para ser chamada.
- A app de desktop acrescenta ao prompt de sistema regras próprias sobre abrir sessões e sub-agentes, que não ficam
  nos registros; o efeito delas não se separa do efeito da skill nestas corridas.
- As expectativas leem-se à mão no transcript; não há um avaliador automático.

## Conclusão

Ainda nenhuma: vem com a tabela preenchida. O que se vai comparar depois da correção da skill são as mesmas 12
corridas, com a mesma tabela, e a meta tirada do plano: a skill carrega antes da primeira filha e uma fase com
vários itens nunca vai inteira numa filha só.
