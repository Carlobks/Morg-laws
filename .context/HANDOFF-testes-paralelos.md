# Handoff: testes isolados e paralelos

## Objetivo

Pôr no Morg-laws as regras de testes que não colidem entre corridas simultâneas e que usam os núcleos da máquina,
mais o passo de medir isso num projeto novo. Plano de 3 fases, aprovado pelo dono em 2026-12-02, em
`~/.claude/plans/jaunty-weaving-seahorse-of-54304df4-26bf-4d0f-92d9-4bec8f4667a1.md` (aba Plano). Fase 2 (medir)
**concluída** em 2026-12-04; o próximo passo é a auditoria a frio dela.

## Estado verificado (2026-12-04, ramo main)

- Fase 1 (pesquisa) feita e auditada a frio: `57121d2` (pesquisa + 31 fontes) e `65117c2` (correções dos 14 achados:
  13 corrigidos, 1 em parte). Arquivo: `pesquisas/2026-12-02-testes-isolados-e-paralelos.md`; fontes na seção
  «Testes isolados e paralelos» do `FONTES.md`. Auditoria: `~/.morg-laws/documentos/auditoria-fase-1-testes-paralelos.md`
  (fora do git).
- Fase 2 (fora do git): `~/.morg-laws/documentos/medicao-testes-paralelos.md`, completa (seções 2.5, 3, «A segunda
  sessão», tabela das regras e «Fecho»). Scripts e saídas brutas em
  `~/.morg-laws/documentos/medicao-testes-paralelos-scripts/` (as de 04-12 em `saidas/2026-12-04/`). Cópias e venvs
  apagados; nenhum processo de testes rodando.
- O que a Fase 2 mediu em 04-12 (máquina recém-ligada, sem outras sessões):
  - Cidadela, duas corridas na mesma cópia: sem colisão de arquivos; só o teste de tempo do gerador a mais (já
    falhava com a concorrência 7).
  - Sessões simultâneas: o Morg-laws com teto 2 foi tão ou mais rápido que o padrão (2 sessões: 45,8 s contra 49,4 s;
    3 sessões: ~67 s contra ~74 s), com metade da carga. Teto = físicos ÷ N sessões, arredondado para cima: 4 sozinha,
    2 com outras; 2 é o número fixo seguro neste PC.
  - O teste de tempo da Cidadela falhou com 3 sessões até com o teto 2 → regra nova «testes de tempo à parte».
  - Defeito do ensaio: no `lote-sessoes.sh` o `&&` pulou a integração da Cidadela quando a unit falhou; os totais da
    Cidadela entre cenários não se comparam (registrado na medição).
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
- «Metade dos lógicos» como teto → não resolve várias sessões ao mesmo tempo (A6); o número medido é físicos ÷ N.
- `taskset`/`nice` para conter corridas → não medido, por decisão do dono; não propor sem fato novo.

## Próximos passos

1. Auditoria a frio da medição numa sessão nova, com texto neutro: ler `~/.morg-laws/documentos/medicao-testes-paralelos.md`
   e os logs de `medicao-testes-paralelos-scripts/saidas/`; achados em
   `~/.morg-laws/documentos/auditoria-fase-2-testes-paralelos.md`, devolvida à sessão da fase até verde.
2. Fase 3: regras em `skills/testes-e-provas/SKILL.md` (incluindo o teto físicos ÷ N e os testes de tempo à parte),
   item no passo «0. Ler» de `skills/comecando-um-projeto/SKILL.md`, barreira em `modelos/testes/` (Python e TS),
   a limpeza do `mkdtemp` em `tests/test_metas_da_narrativa.py:118` e a página HTML do plano para o dono.
3. Perguntar ao dono o nome e o PC do projeto Python para aplicar lá.
