# Handoff: testes isolados e paralelos

## Objetivo

Pôr no Morg-laws as regras de testes que não colidem entre corridas simultâneas e que usam os núcleos da máquina,
mais o passo de medir isso num projeto novo. Plano de 3 fases, aprovado pelo dono em 2026-12-02, em
`~/.claude/plans/jaunty-weaving-seahorse-of-54304df4-26bf-4d0f-92d9-4bec8f4667a1.md` (aba Plano). As três fases
estão **feitas e auditadas**; a Fase 3 passou por auditoria a frio, correções, reauditoria e última volta. Falta só o
push, com o «sim» do dono.

## Estado verificado (2026-12-04, ramo main)

- Fase 1 (pesquisa): `57121d2` e `65117c2`. Arquivo `pesquisas/2026-12-02-testes-isolados-e-paralelos.md`; fontes na
  seção «Testes isolados e paralelos» do `FONTES.md`.
- Fase 2 (medição, fora do git): `~/.morg-laws/documentos/medicao-testes-paralelos.md`, com scripts e saídas brutas
  em `medicao-testes-paralelos-scripts/`; auditoria e reauditoria no mesmo lugar (`auditoria-fase-2-…`,
  `reauditoria-fase-2-…`).
- Fase 3 (escrever), commits do handoff anterior: `ac53912`, `de9f210`, `5be96a4`, `95829a4`, `7551dca`, `b0ccae5`,
  `9299042` (seção 10 da `testes-e-provas`, ronda 0 de medir na `comecando-um-projeto`, barreira Python e TS contra
  caminhos temporários fixos, `COVERAGE_FILE` por corrida no `scripts/testar.sh`).
- **Desde `d66bc9f`:**
  1. Auditoria a frio em 3 partes (barreiras B1–B16, skills S1–S10, `testar.sh` T1–T4), conferida na fonte:
     30 achados, 24 confirmados, 3 juízo, 3 «precisa rodar», nenhum não confirmado.
  2. Correções: `38e55d2` (seção 10), `4bc9f40` (o ajudante `correr_como_script` ignora o `-k` de fora), `0ac6761`
     (a barreira pega as formas que escapavam), `d78316b` (`testar.sh` exige Python 3.11), `f7317ce` (o
     `correr_como_script` volta às 20 linhas).
  3. Reauditoria em 2 partes (código e skills): verde com ressalvas. Entre as correções, `7c5fecd` (a regra entra no
     teste das duas línguas) e `7a4c591` (o veredito do TS passa a ser o do Python).
  4. Última volta: `f0caaf5` (RS1 e RS5 na skill), `3e99b1a` (RC1 a RC7: o nome que muda passa e as duas línguas dão
     o mesmo veredito) e `8129727` (RC8, RC9 e o comentário do T2 junto ao `npm ci`).
  5. RS7: `0cbd1c9`. A mensagem de erro e a docstring dos dois moldes mandam `--basetemp="$(mktemp -d)"` e deixam o
     «tire-o» para quando só uma corrida roda por vez, como a seção 10.
- **Relatórios** em `~/.morg-laws/documentos/` (fora do git): `auditoria-fase-3-barreiras.md`,
  `auditoria-fase-3-skills.md`, `auditoria-fase-3-testar-sh.md`, `conferencia-auditoria-fase-3.md`,
  `reauditoria-fase-3-codigo.md`, `reauditoria-fase-3-skills.md`.
- Prova de hoje (com `0cbd1c9`): `MORG_PY=$HOME/.venvs/morg/bin/python sh scripts/testar.sh` → «OK: todos os testes
  passaram», cobertura **100 %** (2192 linhas, 660 ramos), ruff OK. `gitleaks git --log-opts="origin/main..HEAD"`:
  28 commits examinados, nenhum vazamento. O `main` está 28 commits à frente do `origin/main`, sem push.
- `FONTES.md` e `manual/` aparecem modificados por outra sessão: não são deste trabalho e não foram commitados.
- Não verificado: duas corridas do `testar.sh` ao mesmo tempo; a barreira num projeto real fora dos exemplos; o CI no
  GitHub (sem push); o T2 (dois `npm ci` concorrentes) nunca foi provocado.

## Decisões e porquê

- O dono quer as regras no Morg-laws, não só no ERP: os problemas aparecem em todos os PCs e projetos.
- Fase 2 mediu neste PC o Morg-laws (Python, `unittest`) e a Cidadela (`node:test`). ERP fora da medição (o e2e
  escreve no banco real); Morg-Nor fora.
- Decisões do dono na Fase 3, todas com a recomendação: a barreira é catraca com linha de base; a descrição da
  `testes-e-provas` ganha o gatilho «ao rodar testes em paralelo ou com outras sessões»; o `COVERAGE_FILE` por
  corrida entra num commit próprio.
- **S6:** a ronda 0 mede os testes só depois de ler o que a suíte toca (banco, serviços, portas, `test-results/`) e
  nunca roda testes de banco de dados real.
- **S10:** a descrição da `testes-e-provas` leva um «Não usar» para dividir trabalho entre sessões (é a
  `orquestrando-sessoes`). Só esta skill aponta para a outra.
- **B16:** a correção do `-k` fica no ajudante `correr_como_script`, não em cada teste.
- Na última volta: corrigir os achados médios e baixos; os nits só se registram.
- Cada fase numa sessão nova, auditada a frio antes da seguinte; push só no fim e com o «sim» do dono.

### Nits registrados e limites aceitos

- Nits da reauditoria das skills, só registrados: RS2 (a média de processos prontos é da máquina, não do projeto
  Python), RS3 (a promessa «onde o ponto vem só da documentação, o texto o diz» falha em dois pontos), RS4 («onde o
  `--basetemp` costuma morar» sem fonte), RS6 (a descrição da barreira cala dois limites dos moldes).
- Limites aceitos, com o motivo escrito no código: B6 (texto que começa por `/tmp` é recusado), B8 (o `mkdtemp()` sem
  limpeza não é verificado), T3, B14 em parte, e os limites novos da barreira (apelido do import, walrus, `os.sep`,
  `%` com tupla, `--basetemp out`). T2 fica sem correção, só explicado num comentário ao lado do `npm ci`.
- O `--basetemp=$VAR` é recusado mesmo quando a variável guarda um `mktemp -d` da própria corrida (anotado pela
  reauditoria, não testado).

## Descartado

- Regra «coverage com `-p` e `combine` no fim» → dá 100 % FALSO com duas corridas na mesma pasta → trocada por
  `COVERAGE_FILE` próprio por corrida, com `-p` só para os subprocessos de dentro.
- Pôr só `-p` no `scripts/testar.sh` → troca vermelho falso por verde falso → não fazer.
- Assumir que `-n auto` do xdist = núcleos físicos → só com o `psutil`; sem ele dá os lógicos.
- «Metade dos lógicos» como teto, e «físicos ÷ N» ou «o teto 2 já resolve» como regra → só o teto fixo 2 foi medido,
  numa passagem; a fórmula fica como hipótese.
- `taskset`/`nice` para conter corridas → não medido, por decisão do dono; não propor sem fato novo.

## Próximos passos

1. O push do Morg-laws (28 commits à frente do `origin/main`), só com o «sim» do dono.
2. `manual/08-como-se-garante.md:73` ainda diz «os seis testes» que usam o motor da linha de base; agora são sete.
   Fora do escopo da Fase 3 (o manual está com outra sessão).
3. Perguntar ao dono o nome e o PC do projeto Python (o do `pytest-xdist`) para aplicar lá.
4. Investigar a skill `orquestrando-sessoes`: ver `~/.morg-laws/documentos/investigacao-skill-orquestrando-sessoes.md`.
5. Estudo das skills automáticas contra as manuais (pedido do dono em 2026-12-04, plano próprio): as automáticas
   deixam a descrição sempre na janela e custam tokens; as manuais só entram quando chamadas. Decidir quais ficam
   automáticas.
