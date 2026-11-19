# AGENTS.md — <nome do projeto>

<Uma linha: o que é o projeto e a pilha.> Documentação: `docs/README.md`.
Lido inteiro em todo turno: por isso fica curto. Cada regra tem a barreira que a obriga em `docs/regras-e-barreiras.md`;
o detalhe está nas skills. Regras gerais: [Morg-laws](https://github.com/Carlobks/Morg-laws).
No Claude Code, o CLAUDE.md do projeto tem só a linha `@AGENTS.md` e o que vale apenas lá.

## Regra n.º 1

- **<O PERIGO MAIS CARO>:** <o que nunca fazer e o que fazer em vez disso>. · *<o que custou da última vez>.*

## Núcleo

- **PLANO ANTES DE MEXER:** mudança com vários arquivos começa por um plano e pelo "sim" do dono do projeto.
  · *Cada palpite errado custa uma volta de retrabalho.*
- **DECISÃO É DO DONO:** decisão no meio do trabalho vai ao dono, explicada, com a opção recomendada marcada. · *Não se decide sozinho o que é dele.*
- **COMMIT SEM PEDIDO, PUSH COM O SIM:** commitar não precisa de pedido; push e PR precisam, a cada vez. Commit atômico, por caminho; nunca `git add -A` ou `.`.
  · *O push publica no momento em que sai.*
- **OS HOOKS SÃO A REDE:** nunca pular (`--no-verify`) nem desligar. Hook recusou: se corrige a causa. · *Pulado, deixa passar o erro.*
- **NÃO PIORAR:** o que já viola não pode piorar; arquivo novo nasce limpo. · *Senão a dívida só cresce.*
- **SEM SILENCIAR ALARME SEM MOTIVO:** se corrige o apontado. Um `eslint-disable`, `@ts-expect-error` ou `noqa` novo só com o motivo na mesma linha,
  e a contagem por tipo não sobe. · *Um alarme calado sem motivo esconde o seguinte.*
- **BUG TRAZ TESTE:** bug corrigido traz o teste que o pega, visto falhando antes da correção. · *Um teste que nunca falhou não prova nada.*
- **PROVAR MEDINDO:** comando e saída, tela, consulta; nunca "pronto". Dizer também o que não se verificou. · *Parecer certo não é prova.*
- **NOMES ÚNICOS E PESQUISÁVEIS:** nada de `data`, `utils`, `Props` genéricos: `grep` antes de criar. · *Um nome genérico esconde onde está a lógica.*
- **TEXTO VIRA BARREIRA:** texto é conselho; o que tem de ser cumprido vira hook, teste ou CI. · *Regra só escrita não se cumpre.*

## Nunca

- **SEM ESCRITA NO BANCO:** nunca escrever no banco de produção (esquema ou dados) sem o "sim" explícito do dono.
  · *O banco de produção é de todo mundo.*
- **SEM DADOS REAIS:** nunca dados reais (nomes, documentos, IDs de pessoas) em testes, exemplos ou commits.
  · *O que entra num repositório público não sai mais.*
- **SEM SEGREDOS:** nunca ler `.env` e segredos; rodar `curl | sh`; mudar as próprias permissões do agente.
  · *Um segredo lido vai para o contexto e pode sair num commit.*
- **SÓ O PRÓPRIO TRABALHO:** nunca commitar trabalho de outra sessão ou de outra pessoa que esteja na mesma pasta.
  · *Um commit de tudo leva o trabalho de outra sessão.*

## Índice: quando ler o quê

As skills abrem pelo nome, estejam onde estiverem instaladas. Tire da tabela a skill que não instalou, e a linha que ficar vazia.
Instalar ou atualizar: o [P1 do manual](https://github.com/Carlobks/Morg-laws/blob/main/manual/03-instalar.md#p1--instalar-as-skills).

| Situação | Skill |
|---|---|
| Vai escrever ou mudar um CLAUDE.md, AGENTS.md ou skill | `escrevendo-regras-de-agente` |
| Projeto novo ou sem documentos, pedido grande ou mudança sem limites ou sem forma de validar | `comecando-um-projeto`, `pondo-o-plano-a-prova` |
| Vai dividir trabalho entre sessões ou agentes | `orquestrando-sessoes` |
| Vai compactar a conversa, parar ou retomar trabalho | `passando-o-trabalho` |
| Vai commitar ou fechar um ciclo de trabalho | `git-e-commits` |
| Vai escrever ou partir código, corrigir um bug, testar ou provar que funciona | `codigo-legivel`, `testes-e-provas` |
| Vai criar, redesenhar ou rever uma tela ou um site, ou conferir a acessibilidade | `desenhando-telas`, `desenhando-sites`, `cuidando-da-acessibilidade` |
| Vai fazer push de código | `auditoria-de-seguranca` |
| O projeto usa Postgres, Supabase, Next.js ou React | `sql-postgres`, `supabase`, `nextjs-react` |

## Skills deste projeto

As que não estão ligadas por inteiro. O `skillOverrides` do `.claude/settings.json` diz o mesmo, e um teste confere:
[`test_estado_das_skills.py`](https://github.com/Carlobks/Morg-laws/blob/main/modelos/testes/test_estado_das_skills.py).
De ocasião: `name-only`; de um só momento: `user-invocable-only`; não serve ao projeto: `off`. Sem linha, a skill está `on`.

| Skill | Estado | Motivo | Quando rever |
|---|---|---|---|
| `escrevendo-regras-de-agente` | `name-only` | De ocasião; o índice acima já a aponta pelo nome | Ao mudar as regras ou ao acabar o trimestre |
