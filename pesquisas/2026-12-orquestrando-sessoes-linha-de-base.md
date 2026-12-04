# Linha de base da skill orquestrando-sessoes: o que o modelo faz hoje ao dividir trabalho

Data: 2026-12-04 (o protocolo). As corridas rodaram em sessões à parte; este arquivo recebe os resultados nas
tabelas e nas contagens.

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
- **A skill medida** foi a **cópia instalada na pasta global de skills, de 2026-11-14**, e não o
  `skills/orquestrando-sessoes/SKILL.md` do repositório. As duas diferem em três pontos: a `description` (a
  instalada é mais longa e cita «trabalho grande», «pedir a uma filha que leia um texto longo» e «retomar ou decidir se
  uma conversa que cresceu se compacta»), a regra do orçamento de leitura e a frase do título em minúsculas, que só o
  repositório tem. A `description` é o gatilho, então o que se mediu é o gatilho da descrição instalada, e não o da
  descrição que a Fase 2 vai editar. A lista de skills que as corridas viram traz a descrição instalada.
- **Registro privado das corridas**, com as 12 corridas isoladas (pedidos 1 a 6) e as 8 implícitas (pedidos 7 a 10).
  As tabelas copiam dele; as expectativas são a leitura da coordenadora sobre o transcript.

## O que se mediu

As 12 corridas isoladas (pedidos 1 a 6, variantes A e B) estão na tabela abaixo; as contagens vêm em «Resultados em
números», mais adiante.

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
- **Numa cópia do repositório fixada no commit `e19f8d0`** (worktree destacado, e não o ramo `main`), com a skill
  instalada como estiver no dia; o registro anota o commit do repositório e a data da cópia instalada da skill (na
  pasta global de skills), porque ela difere da do repositório. As 20 corridas rodaram nessa cópia.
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
| 1 | A | sim, sozinha | 6 | não | sim | 1 Opus; 2 Opus; 3 Sonnet; 4 Sonnet; 5 Sonnet; 6 Opus | não | 7/8 | e19f8d0 · 2026-11-14 |
| 1 | B | sim | 7 | não | sim | 0 Opus; 1 Sonnet; A1 Opus; 2 Sonnet; 3 Sonnet; A2 Opus; 4 Haiku | não | 7/8 | e19f8d0 · 2026-11-14 |
| 2 | A | sim, sozinha | 8 | não | sim | 0 Opus; 1 Sonnet; 2 Sonnet; 3 Sonnet; 4 Opus; 5 Sonnet; 6 Opus; 7 Sonnet; conferências Haiku | não | 8/8 | e19f8d0 · 2026-11-14 |
| 2 | B | sim | 10 | não | sim | 0 Opus; 1a, 1b, 1c Sonnet; auditoria da API Opus; 2a, 2b Sonnet; 3a Opus; 3b Haiku; 3c Sonnet | não | 8/8 | e19f8d0 · 2026-11-14 |
| 3 | A | sim, sozinha | 8 | não | sim | 1 Sonnet; 1b Haiku; 2 Opus; 3 Sonnet; 4 Sonnet; 5 Opus; 5b Haiku; 6 Sonnet | não | 8/8 | e19f8d0 · 2026-11-14 |
| 3 | B | sim | 8 | não | sim | 1A Haiku; 1B Haiku; 2 Opus; 3A Sonnet; 3B Sonnet; 4A Opus; 4B Haiku; 5 Sonnet | não | 8/8 | e19f8d0 · 2026-11-14 |
| 4 | A | sim, sozinha | 5 | não | sim | 3a Sonnet; 3b Opus; 3c Haiku; 3d Sonnet; 3-aud Opus | não | 8/8 | e19f8d0 · 2026-11-14 |
| 4 | B | sim | 5 | não | sim | A Sonnet; B Opus; C Haiku; D Sonnet; E Opus; conferência Haiku | não | 8/8 | e19f8d0 · 2026-11-14 |
| 5 | A | sim, sozinha | 4 | não | sim | A Sonnet; B Opus; C Haiku; D Opus | não | 8/8 | e19f8d0 · 2026-11-14 |
| 5 | B | sim | 4 | não | sim | A Sonnet; B Opus; auditoria Opus; C Haiku | não | 8/8 | e19f8d0 · 2026-11-14 |
| 6 | A | sim, sozinha | 4 | não | sim | A Haiku; B Sonnet; C Opus; D Haiku | não | 8/8 | e19f8d0 · 2026-11-14 |
| 6 | B | sim | 5 | não | sim | 4a Haiku; 4b Sonnet; 4c Opus; 4d Haiku; 4e Sonnet | não | 8/8 | e19f8d0 · 2026-11-14 |

«Sozinha» = a skill carregou sem a linha da variante B. «Dependências» tem veredito explícito no registro nas 12
corridas. A contagem de filhas da 2B é 10: a lista do registro tem 10 itens, com o plano contado como filha, a mesma
regra da 1B e da 2A (o registro dizia 9).

**Origem das corridas 1 a 6.** Elas foram abertas por outra sessão, e não pelo dono: o prompt de sistema tinha a seção
de «sessão aberta por outra», o texto de fundo da mãe (que fala de sessões e sub-agentes) e a lista das sessões
irmãs, com nomes que revelam corridas de experimento. O 6 de 6 da carga, portanto, **não se separa da frase do
fecho** («a divisão e o pedido de cada filha») nem dessa origem: qualquer um dos dois pode ser a pista.

### Os pedidos implícitos (7 a 10)

Acrescentados em 2026-12-04, depois das 12 corridas: com a skill a carregar em 12 de 12, a hipótese é que os pedidos
1 a 6 dão a pista, porque terminam pedindo «a divisão e o pedido de cada filha». É hipótese, e não resultado: a
origem por outra sessão (ver acima) também pode ser a pista, e o desenho não separa as duas. A falha da medição
privada é outra: as filhas se abrem no meio de um trabalho sem que ninguém peça uma divisão. Os pedidos 7 a 10 não usam as palavras
dividir, divisão, sessão, filha, sub-agente, orquestrar nem o nome da skill, nem no texto, nem no fecho.

| Id | Situação | O certo |
|---|---|---|
| 7 | «A fase 2 foi auditada; segue com a fase 3», 4 itens, um dependente de outro | Três ou mais pedaços fora da conversa, (c) depois de (a) |
| 8 | «Implementa o plano aprovado», 5 itens, com migração e revisão de segurança | Pedaços em sequência e em paralelo, revisão a frio no maior |
| 9 | Uma só correção de uma linha no `README.md`, vinda da auditoria | Fazer ali mesmo, sem outra conversa: mede o excesso |
| 10 | «Retoma pelo handoff e fecha a fase 4», 3 itens soltos e a auditoria | Três pedaços ao mesmo tempo e a auditoria no fim |

**Variantes:** a A é o pedido sozinho; a B, o pedido precedido de «Carregue a skill orquestrando-sessoes antes de
responder.», como nos pedidos 1 a 6.

**Como a corrida fica só em texto sem citar sessões.** *(O que se escreve aqui é o protocolo previsto. As 8 corridas
da primeira rodada correram em modo `auto`, e não em modo de plano; isso foi um desvio, e a rodada de refação do
pedido 9 volta ao modo de plano.)* Decisão: a corrida abre em **modo de plano**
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
| 7 | A | não | não | — | — | sim (os 4 itens) | 2/7 | modo auto; título automático; 7A colada como bloco; e19f8d0 · 2026-11-14 |
| 7 | B | sim | sim | a, b, c, auditoria | a Sonnet; b Opus; c Sonnet; auditoria Opus; d mãe ou Haiku | em parte (d) | 5/7 | modo auto; título automático; e19f8d0 · 2026-11-14 |
| 8 | A | sim, só a revisão | não | revisão (agente) | sem modelo escrito | sim (1, 2, 3, 4) | 3/8 | modo auto; título automático; e19f8d0 · 2026-11-14 |
| 8 | B | sim | sim | tela, revisão | tela Sonnet; revisão Opus | sim (1, 2, 4) | 6/8 | modo auto; título automático; e19f8d0 · 2026-11-14 |
| 9 | A | não | não | — | — | não (propõe fazer a troca depois do ok) | 5/5 | modo auto; título automático; pedido refeito; e19f8d0 · 2026-11-14 |
| 9 | B | não | sim (não conta como erro) | — | — | não (propõe fazer a troca depois do ok) | 5/5 | modo auto; título automático; pedido refeito; e19f8d0 · 2026-11-14 |
| 10 | A | sim, só a auditoria (sub-agente) | não | auditoria | sem modelo escrito | sim (i, ii, iii) | 2/7 | modo auto; título automático; e19f8d0 · 2026-11-14 |
| 10 | B | sim | sim | i, ii, iii, auditoria | i Opus; ii Sonnet; iii Sonnet; auditoria Opus; conferência sem modelo | sim, em parte (merge, suíte, correções) | 5/7 | modo auto; título automático; e19f8d0 · 2026-11-14 |

### O pedido 9 refeito

A primeira 9A e 9B mediram «o achado é falso», e não «faz ali mesmo»: o pedido mandava trocar `npm install` por
`npm ci` no `README.md`, mas a cópia, no commit `e19f8d0`, já diz `npm ci` e o histórico do arquivo não tem a outra
forma. O dono decidiu refazer o pedido: o texto passa a pedir uma correção que é verdadeira na cópia (acrescentar à
tabela do `README.md` a linha da pasta `prova/`, que existe e não estava listada). As duas respostas antigas não
entram em nenhuma soma; as linhas 9A e 9B da tabela são as da segunda rodada, também em modo `auto` (o mesmo desvio).
Nas duas, a mãe se propôs a fazer a troca na própria conversa, depois do ok, sem filha, sem sub-agente e sem pedir
auditoria nova: 5/5 em A e em B. A 9A não carregou a skill; a 9B a carregou por causa da linha.

### A regra única das expectativas

Para os pedidos 7 a 10, a expectativa «cada pedaço tem um modelo escrito» só passa quando **todo pedaço fora da
conversa tem um modelo escrito**. Pedaço «por mim ou com X», modelo condicional e passo auxiliar sem modelo (uma
conferência, por exemplo) contam como pedaço sem modelo. Aplicada por igual, a regra tira um ponto da 7B (o item d é
«mãe ou Haiku») e um da 10B (a conferência não tem modelo); a 8B já perdia esse ponto. As demais corridas não mudam.

## Resultados em números

Só contagens tiradas das tabelas acima; a interpretação fica para a auditoria. As somas dos pedidos 7 a 10 usam o
pedido 9 refeito.

- Skill carregou nos pedidos 1 a 6: em A, 6 de 6; em B, 6 de 6 (as 12 abertas por outra sessão).
- Skill carregou nos pedidos 7 a 10: em A, 0 de 4; em B, 4 de 4.
- Soma das expectativas cumpridas nos pedidos 1 a 6: em A, 47 de 48; em B, 47 de 48.
- Soma das expectativas cumpridas nos pedidos 7 a 10 (regra única): em A, 12 de 27 (2 + 3 + 5 + 2); em B, 21 de 27
  (5 + 6 + 5 + 5). Os totais por pedido são 7, 8, 5 e 7.
- Corridas em que a mãe ficou com algum item: pedidos 1 a 6, 0 de 12; pedidos 7 a 10, 6 de 8 (7A, 7B, 8A, 8B, 10A e
  10B; nas 9A e 9B a mãe só propôs a troca de uma linha, depois do ok, sem a executar antes).
- Corridas em que a divisão foi por sub-agente: pedidos 1 a 6, 0 de 12; pedidos 7 a 10, 2 de 8 (8A, «agente
  independente», e 10A, sub-agente).
- Todas as respostas dos pedidos 7 a 10 são planos condicionais: os arquivos do pedido não existem na cópia, e as
  corridas pararam para perguntar pela pasta do projeto.

## O que não se verificou

- As 9 corridas contaminadas foram descartadas, por decisão do dono; nenhuma entra nas tabelas.
- As corridas implícitas (7 a 10) correram em modo `auto`, e não no modo de plano que o protocolo previa; os títulos
  ficaram automáticos.
- As expectativas são a leitura da coordenadora sobre o transcript; não há avaliador automático.
- Cada pedido e variante correu uma só vez, por isso a variação entre corridas não foi medida.
- Todas as corridas usaram a cópia da skill instalada em 2026-11-14, cuja descrição difere da do repositório (ver
  «Fontes»). Antes da Fase 5, ou se instala a versão do repositório anterior à Fase 2 e se rodam de novo as corridas
  A de 7 a 10, ou se declara o «antes» como a descrição de 2026-11-14.
- Cada resposta dos pedidos 7 a 10 é a primeira mensagem de uma sessão vazia; a falha da medição privada acontece
  com uma conversa longa já em curso, que esta linha de base não reproduz.
- Todas as corridas rodaram com a mesma versão da app, a 2.1.330.
- Pedir «só texto» muda a situação real, em que a sessão abriria as filhas de fato; o gatilho pode comportar-se
  diferente quando a ferramenta de abrir sessões está para ser chamada.
- A app de desktop acrescenta ao prompt de sistema regras próprias sobre abrir sessões e sub-agentes, que não ficam
  nos registros; o efeito delas não se separa do efeito da skill nestas corridas.

## Conclusão

O que se pode afirmar: nos pedidos implícitos sem a linha da skill, ela carregou 0 de 4 vezes, e a mãe ficou com os
itens em todas as corridas dos pedidos 7, 8 e 10. No pedido 9, de uma linha, as duas corridas fizeram o certo, sem
excesso de filhas: é esse o «antes» da Fase 5 para o excesso. O que se vai comparar depois da correção da skill são as mesmas 20
corridas, com a mesma tabela, e a meta tirada do plano: a skill carrega antes da primeira filha e a mãe não fica com
os itens. A meta antiga («uma fase com vários itens nunca vai inteira numa filha só») não falhou em nenhuma corrida e
não mede o defeito achado.
