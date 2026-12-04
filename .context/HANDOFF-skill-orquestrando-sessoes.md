# Handoff: skill orquestrando-sessoes

## Objetivo

Fazer a skill `orquestrando-sessoes` carregar sozinha (também no meio de um trabalho, ao abrir filhas) e dividir bem
uma fase: uma filha por pedaço independente, o modelo de cada filha pela dificuldade, e a orquestradora que não
executa. O plano de 6 fases foi aprovado pelo dono em 2026-12-04 e está em
`~/.claude/plans/humming-cuddling-steele-of-247be59c-96a1-4dc5-b908-4337972aa926.md` (aba Plano). **As Fases 1 a 4
estão fechadas, auditadas e no GitHub.** O passo em curso é a **Fase 5 (medir o depois)**: a filha
`espera | morg · fase 5 medir o depois` espera o sim do dono para o desenho das corridas. O trabalho parou no fim do
dia 2026-12-04.

## Estado verificado (2026-12-04, ramo main)

- `origin/main` em `e7b0d95`; nada local por enviar. O `git status -s` mostra só `M FONTES.md`,
  `M manual/cap-03-o-que-o-agente-nao-sabe.md` e `M manual/marcas-das-historias.txt`, que são de outra sessão e
  não se tocam.
- **Fase 1, linha de base** (`bd42af4` a `e1c352f`; auditoria aprovada com correções, C1 a C7 aplicadas):
  - os pedidos estão em `skills/orquestrando-sessoes/evals/evals.json` (ids 1 a 10);
  - a pesquisa é `pesquisas/2026-12-orquestrando-sessoes-linha-de-base.md`;
  - pedidos 1 a 6 (explícitos, abertos por outra sessão): a skill carregou 12 de 12;
  - pedidos 7 a 10 (implícitos, abertos pelo dono): carregou 0 de 4 sem a pista e 4 de 4 com a linha; as
    expectativas, pela regra única, dão A 12/27 e B 21/27; a mãe ficou com algum item em 6 de 8;
  - 9A e 9B (refeitas): 5/5, fizeram ali mesmo, sem filha.
- **Fase 2, gatilho e conteúdo** (`456ee7c`, `18e2ad9`, `c7ef567`, `94b3386`; auditoria aprovada com correções,
  aplicadas):
  - descrição de 608 caracteres, que abre pelo momento do uso;
  - seções novas sobre dividir, o modelo por pedaço, a orquestradora que não executa e quando a app limita;
  - `trigger-eval.json` com 25 casos;
  - `tests/test_orquestrando_sessoes.py` guarda as seções.
- **Fase 3, cópia instalada** (`48b798e`, `fcc5ee2`; auditoria aprovada com correções, aplicadas):
  - `scripts/conferir_copias_das_skills.py` roda no `testar.sh` e no hook `SessionStart --aviso`;
  - as cópias em `~/.claude/skills` estão iguais a `skills/` (conferido com `diff -r` pela mãe);
  - continua atrasada `~/.agents/skills` (Codex), por decisão pendente do dono; o aviso do `SessionStart` mostra
    o comando: `npx skills add Carlobks/Morg-laws -g -a codex --copy -y -s <skill>`;
  - noutro projeto do dono, as 10 skills foram reinstaladas **sem commit** lá.
- **Fase 4, barreira** (`d7ed583` a `e7b0d95`; auditoria aprovada com correções, aplicadas):
  - o hook é `modelos/claude/hooks/exigir_a_skill_antes_das_filhas.py` e está ligado **só neste projeto**, em
    `.claude/settings.json`;
  - deixa passar o `hand_off_to_session`, o `start_session` só com `proposal_id` e um transcript de formato
    desconhecido (sai com 1);
  - a mãe o rodou à mão: com a skill sai 0, sem ela sai 2 com a mensagem, e o `proposal_id` sai 0;
  - **não visto:** a app recusar de fato um `start_session`.
- Testes: `scripts/testar.sh` verde segundo as filhas (886 testes, cobertura 100 %); a mãe rodou só os testes da
  skill e do hook.
- Fora do git, em `~/.morg-laws/documentos/`, estão os registros, as auditorias (`fase1` a `fase4-auditoria.md`) e os
  textos para colar; os scripts estão em `~/.morg-laws/ferramentas/fase1/`. A cópia isolada `~/Projetos/Morg-laws-ref`
  (worktree destacado em `e19f8d0`) fica guardada para a Fase 5.

## Decisões e porquê

Todas do dono, 2026-12-04, pela recomendação:
- Estudo de skills automáticas contra manuais: entra como Fase 6.
- A mãe só faz merge e push, com o sim do dono; toda edição vai para uma filha.
- Medição: pedidos com e sem a skill, antes e depois; os `.jsonl` de novo em 2026-12-18, com a meta de carregar
  antes da 1.ª filha em pelo menos 8 de 10 e de a mãe não ficar com os itens.
- As 9 corridas contaminadas foram refeitas isoladas na cópia; entraram os pedidos implícitos 7 a 10; o pedido 9 foi
  refeito (o antigo pedia uma troca que a cópia já tinha).
- Regra única das expectativas (C4): um pedaço sem modelo escrito conta como falha.
- O hook deixa passar o `hand_off_to_session` e o cartão já proposto (`proposal_id`); o resto pede a skill.
- O hook fica ligado só no Morg-laws até a Fase 5 medir; nas configurações do usuário, não.
- Modelos por fase: F5 Opus e Haiku; F6 Opus, com as contagens em Haiku.

## Descartado

- Sub-agentes para as corridas → regra do projeto «nada de sub-agentes»; as corridas são sessões.
- `python3 -c` no Bash → recusado pelo hook `sem-heredoc`. O script se escreve num arquivo e roda pelo caminho.
- Partir uma fase só por tamanho → a divisão é por independência e dificuldade.
- Link simbólico da cópia instalada para o repositório → recusado pelo dono.
- Corridas de gatilho abertas por outra sessão → a app dá a pista (seção de sessão filha). O dono as abre como
  sessão comum.
- `start_session` com `cwd` na cópia → o classificador do modo auto recusa `cwd` fora do projeto.
- Corridas no repositório principal → ficam contaminadas pelo histórico e por `pesquisas/`. Rodam na cópia isolada.
- Pasta de notas compartilhada ao alcance das corridas → revela o experimento.
- Tomar como modo de plano o que rodou nas corridas → o transcript marca `permissionMode: auto` em todas; fica como
  desvio anotado.
- Pedido que manda uma troca que a cópia já tem → mede «o achado é falso», e não «faz ali mesmo».
- `python3 -I -m unittest tests.test_x` → falha (o `tests` não é pacote). Usar
  `python3 -m unittest discover -s tests -p 'test_x.py'`.
- SendMessage para sessão arquivada ou pelo nome antigo → falha; conferir o nome atual com `ListAgents` antes.

## Próximos passos

1. Sessão nova da mãe: ler este handoff, carregar a `orquestrando-sessoes` e abrir a filha
   `espera | morg · fase 5 medir o depois`, que traz a proposta do desenho. O problema: a cópia isolada não tem o hook,
   e o repositório principal tem a pista. O dono decide; a filha prepara os textos das 20 corridas, que o dono abre à
   mão, e propõe o lembrete de 2026-12-18.
2. Pendentes do dono, fora da Fase 5: reinstalar `~/.agents/skills` (`-g -a codex`); rever e commitar as 10 skills
   reinstaladas no outro projeto; o aviso Snyk MÉDIO do `npx skills add`; ver a app recusar um `start_session`.
3. Depois da Fase 5: a Fase 6 (o estudo de skills automáticas contra manuais), em Opus.
