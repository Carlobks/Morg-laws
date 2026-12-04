# Handoff: testes isolados e paralelos

## Objetivo

Pôr no Morg-laws as regras de testes que não colidem entre corridas simultâneas e que usam os núcleos da máquina,
mais o passo de medir isso num projeto novo. Plano de 3 fases, aprovado pelo dono em 2026-12-02, em
`~/.claude/plans/jaunty-weaving-seahorse-of-54304df4-26bf-4d0f-92d9-4bec8f4667a1.md` (aba Plano). Fase 2 (medir)
**concluída e auditada** em 2026-12-04. Fase 3 (escrever) **feita** em 2026-12-04, sem push; falta a auditoria a
frio dela.

## Fase 3 (2026-12-04, sem push)

Commits, na ordem: `ac53912` (o `mkdtemp` das metas da narrativa vira `TemporaryDirectory`, visto deixando uma pasta
por corrida antes), `de9f210` (barreira Python `modelos/testes/test_caminhos_temporarios.py`, catraca com linha de
base, teste em `tests/test_caminhos_temporarios_do_repositorio.py`, estrago no projeto de exemplo, cobertura 100 %),
`5be96a4` (a mesma barreira em TS, `modelos/testes-ts/caminhos-temporarios.test.ts`, 7 moldes no exemplo TS),
`95829a4` (o molde rodado como script ignora o `-k` de fora), `7551dca` (seção 10 «Testes isolados e paralelos» da
`testes-e-provas` e o gatilho novo na descrição), `b0ccae5` (medir os testes na ronda 0 da `comecando-um-projeto`),
`9299042` (`COVERAGE_FILE` por corrida no `scripts/testar.sh`, com `tests/test_cobertura_por_corrida.py`, visto
falhando antes).

Decisões do dono, todas com a recomendação: plano aprovado pela página HTML; (A) a barreira é catraca com linha de
base; (B) a descrição da `testes-e-provas` ganha «ao rodar testes em paralelo ou com outras sessões»; (C) o
`COVERAGE_FILE` por corrida entra nesta fase, num commit próprio.

Prova: `MORG_PY=$HOME/.venvs/morg/bin/python sh scripts/testar.sh` → 816 testes OK em 56 s, cobertura 100 %
(2046 linhas, 614 ramos), ruff OK; nenhuma pasta `/tmp/tmp.*` ou `/tmp/morg-*` nova depois da corrida; o `.coverage`
velho da raiz (de 02-12, ignorado pelo git) ficou intacto.

Não verificado: duas corridas do `testar.sh` ao mesmo tempo depois da mudança (o teste só confere o texto do
script); a barreira rodada num projeto real fora dos exemplos; o CI no GitHub (sem push).

## Estado verificado (2026-12-04, ramo main)

- Fase 1 (pesquisa) feita e auditada a frio: `57121d2` (pesquisa + 31 fontes) e `65117c2` (correções dos 14 achados:
  13 corrigidos, 1 em parte). Arquivo: `pesquisas/2026-12-02-testes-isolados-e-paralelos.md`; fontes na seção
  «Testes isolados e paralelos» do `FONTES.md`. Auditoria: `~/.morg-laws/documentos/auditoria-fase-1-testes-paralelos.md`
  (fora do git).
- Fase 2 (fora do git): `~/.morg-laws/documentos/medicao-testes-paralelos.md`, completa (seções 2.5, 3, «A segunda
  sessão», tabela das regras e «Fecho»). Scripts e saídas brutas em
  `~/.morg-laws/documentos/medicao-testes-paralelos-scripts/` (as de 04-12 em `saidas/2026-12-04/`). Cópias e venvs
  apagados; nenhum processo de testes rodando.
- Auditoria a frio: `~/.morg-laws/documentos/auditoria-fase-2-testes-paralelos.md` (13 achados, todos aplicados em
  duas sessões filhas). Reauditoria: `reauditoria-fase-2-testes-paralelos.md` (não verde por R1–R7, só de redação;
  aplicados e conferidos trecho a trecho, como ela pede, sem nova reauditoria completa).
- O que a medição sustenta, depois das auditorias (é isto que a Fase 3 escreve, e só isto):
  - Regra 4: sozinha, os físicos (confirmado na Cidadela; no Morg-laws, inconclusivo: 8 foi ~10 % mais rápido que 4).
    Com outras sessões, **medido só o teto fixo 2** (2 e 3 sessões): não foi mais lento que o padrão, numa passagem,
    com metade dos processos. «Físicos ÷ N» é **hipótese**, não regra.
  - Regra nova (a), sustentada: teste com limite de tempo de parede fora do lote paralelo da suíte. (b), não medida:
    máquina compartilhada (com 3 sessões o teste de tempo falhou até com o teto 2).
  - Duas corridas na mesma cópia da Cidadela não colidem nos testes que passam na linha de base.
  - Os comandos exatos do dia 4 estão em `medicao-testes-paralelos-scripts/comandos-2026-12-04.md`.
- As cópias rodaram sem `core.hooksPath` (a permissão da sessão recusou o `git config`); usou-se uma linha de base
  nova, decisão do dono.
- O `main` estava vermelho desde o handoff anterior: `test_lingua_do_repositorio` recusava 4 formas de Portugal
  neste arquivo (8 ocorrências). Esta versão as corrige.
- As 82 pastas `/tmp/morg-metas-*` (`tests/test_metas_da_narrativa.py:118`, `mkdtemp` sem limpeza) sumiram com a
  reinicialização, mas a causa continua no código: entra na Fase 3 como caso real da regra 1.

## Decisões e porquê

- O dono quer as regras no Morg-laws (não só no ERP): os problemas aparecem em todos os PCs e projetos.
- Fase 2 mediu neste PC o **Morg-laws** (Python, `unittest`, 802 testes que o pytest coleta) e a **Cidadela**
  (`~/Projects/Cidadela/cidadela`, `node:test`). O projeto Python do outro PC (o que motivou o pedido, com
  `pytest-xdist`) fica para depois; o dono ainda não disse o nome.
- ERP fora da medição (o e2e escreve no banco real); Morg-Nor fora (17 arquivos, sem pasta temporária).
- 04-12, com a recomendação: baixar do PyPI os pacotes dos venvs (as mesmas versões da 1.ª parte); medir sem o
  `hooksPath` com linha de base nova; **não** fazer o ensaio opcional com `taskset`/`nice` (o teto fixo 2 já resolve).
- Cada fase numa sessão nova, auditada a frio antes da seguinte; push só no fim e com o «sim» do dono.

## Descartado

- Regra «coverage com `-p` e `combine` no fim» → dá 100 % FALSO com duas corridas na mesma pasta (desde a 7.14 o
  `report` junta os `.coverage.*` da outra sessão; pytest-cov com xdist igual) → trocada por `COVERAGE_FILE` próprio
  por corrida, com `-p` só para os subprocessos de dentro (achados A1/A2).
- Pôr só `-p` no `scripts/testar.sh` → troca vermelho falso por verde falso → não fazer.
- Assumir que `-n auto` do xdist = núcleos físicos → só com o `psutil`; sem ele dá os lógicos (8 aqui) (A3).
- «Metade dos lógicos» como teto → não resolve várias sessões ao mesmo tempo (A6 da Fase 1).
- Escrever «físicos ÷ N» ou «o teto 2 já resolve» como regra → a auditoria da Fase 2 (A1, R2) mostrou que só o 2
  fixo foi medido, numa passagem; a fórmula fica como hipótese.
- `taskset`/`nice` para conter corridas → não medido, por decisão do dono; não propor sem fato novo.

## Próximos passos

1. Auditoria a frio da Fase 3, numa sessão nova: os 7 commits acima contra a medição e a pesquisa (a seção 10 só
   diz o que foi medido?), as duas barreiras (falsos positivos e negativos) e o `testar.sh`. Depois, push com o
   «sim» do dono.
2. `manual/08-como-se-garante.md:73` ainda diz «os seis testes» que usam o motor da linha de base; agora são sete.
   Ficou fora da Fase 3 (o manual não estava no escopo).
3. Perguntar ao dono o nome e o PC do projeto Python para aplicar lá.
4. **Depois do fecho deste plano** (pedido do dono em 2026-12-04, outro assunto, plano próprio): comparar as skills
   **automáticas**, que o agente pode carregar sozinho e cuja descrição fica sempre na janela (custam contexto e
   tokens), com as **manuais** que temos no projeto, que não custam tokens por leitura e só entram quando chamadas.
   Objetivo: decidir quais skills ficam automáticas e quais passam a manuais.
