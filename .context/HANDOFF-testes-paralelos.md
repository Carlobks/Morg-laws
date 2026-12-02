# Handoff: testes isolados e paralelos

## Objetivo

Pôr no Morg-laws as regras de testes que não colidem entre corridas simultâneas e que usam os núcleos da máquina,
mais o passo de medir isso num projeto novo. Plano de 3 fases, aprovado pelo dono a 2026-12-02, em
`~/.claude/plans/jaunty-weaving-seahorse-of-54304df4-26bf-4d0f-92d9-4bec8f4667a1.md` (aba Plano). Em curso: **Fase 2
(medir)**, parada a meio no fim do dia.

## Estado verificado (2026-12-02, ramo main)

- Fase 1 (pesquisa) feita e auditada a frio: `57121d2` (pesquisa + 31 fontes) e `65117c2` (correções dos 14 achados:
  13 corrigidos, 1 em parte). Arquivo: `pesquisas/2026-12-02-testes-isolados-e-paralelos.md`; fontes na secção
  «Testes isolados e paralelos» do `FONTES.md`. Suíte: 802 testes verdes, cobertura 100 % (relatado pela sessão da
  fase 1; não executado nesta sessão).
- Auditoria da Fase 1: `~/.morg-laws/documentos/auditoria-fase-1-testes-paralelos.md` (fora do git).
- Fase 2 (medição, fora do git): `~/.morg-laws/documentos/medicao-testes-paralelos.md`, com a secção «A RETOMAR»
  pedida à sessão da fase 2 ao parar (não verificado: confirmar que a secção existe). Mede-se em cópias `git clone`
  numa pasta temporária, nunca nos repositórios.
- Já medido na Fase 2 (relatado pela sessão, não verificado): tempos do Morg-laws em série e com `-n`; na Cidadela,
  os e2e já usam `mkdtemp(join(tmpdir(), 'life-e2e-'))` e `port: 0`; partilham só `dist/Cidadela` (leitura) e as
  fotografias em `docs/fases/…/revisao`, gravadas só com uma variável `FOTOS_*`.
- Fase 2 parada em ponto seguro: medido o Morg-laws inteiro e os tempos da Cidadela; faltam as duas corridas da
  Cidadela na mesma cópia e as sessões simultâneas (o teto; script `lote-sessoes.sh`). Cópias apagadas; nenhum
  processo de testes a correr (`pgrep` vazio às ~16:00 de Lisboa).
- Achado de passagem: há 82 pastas `/tmp/morg-metas-*` deixadas pela própria suíte do Morg-laws
  (`tests/test_metas_da_narrativa.py:118`, `mkdtemp` sem limpeza). Entra na Fase 3 como caso real da regra.
- `git status -s` sem mudanças antes deste handoff.

## Decisões e porquê

- O dono quer as regras no Morg-laws (não só no ERP): os problemas aparecem em todos os PCs e projetos.
- Fase 2 mede neste PC no **Morg-laws** (Python, `unittest`, 802 testes que o pytest coleta) e na **Cidadela**
  (`~/Projects/Cidadela/cidadela`, `node:test`, integração com `--test-concurrency=1`). Escolha «(R)». O projeto
  Python do outro PC (o que motivou o pedido, com `pytest-xdist`) fica para depois; o dono ainda não disse o nome.
- ERP fora da medição (o e2e escreve na BD real); Morg-Nor fora (17 ficheiros, sem pasta temporária).
- Cada fase numa sessão nova, auditada a frio antes da seguinte; push só no fim e com o «sim» do dono.

## Descartado

- Regra «coverage com `-p` e `combine` no fim» → dá 100 % FALSO com duas corridas na mesma pasta (desde a 7.14 o
  `report` junta os `.coverage.*` da outra sessão; pytest-cov com xdist igual) → trocada por `COVERAGE_FILE` próprio
  por corrida, com `-p` só para os subprocessos de dentro (achados A1/A2).
- Pôr só `-p` no `scripts/testar.sh` → troca vermelho falso por verde falso → não fazer.
- Assumir que `-n auto` do xdist = núcleos físicos → só com o `psutil`; sem ele dá os lógicos (8 aqui) (A3).
- «Metade dos lógicos» como teto → não resolve várias sessões ao mesmo tempo; o número sai da Fase 2 (A6).

## Próximos passos

1. Ler a secção «A RETOMAR» de `~/.morg-laws/documentos/medicao-testes-paralelos.md` e acabar a Fase 2 numa sessão
   nova (título `ativo | morg · fase 2 medir testes paralelos`), com o mesmo pedido: cópias temporárias, uma passagem
   por cenário, sem commits; inclui o teto de processos com 2 e 3 corridas simultâneas.
2. Auditoria a frio da medição numa sessão nova (achados em `~/.morg-laws/documentos/auditoria-fase-2-testes-paralelos.md`),
   devolvida à sessão da fase até verde.
3. Fase 3: regras em `skills/testes-e-provas/SKILL.md`, item no passo «0. Ler» de
   `skills/comecando-um-projeto/SKILL.md`, barreira em `modelos/testes/` (Python e TS) e página HTML do plano
   para o dono; perguntar ao dono o nome e o PC do projeto Python para aplicar lá.
