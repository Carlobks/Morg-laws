# Handoff: skill orquestrando-sessoes

## Objetivo

Fazer a skill `orquestrando-sessoes` carregar sozinha (também no meio de um trabalho, ao abrir filhas) e dividir bem
uma fase: uma filha por pedaço independente, o modelo de cada filha pela dificuldade, e a orquestradora que não
executa. Plano de 6 fases aprovado pelo dono em 2026-12-04, em
`~/.claude/plans/humming-cuddling-steele-of-247be59c-96a1-4dc5-b908-4337972aa926.md` (aba Plano). A **Fase 1 (linha
de base), a Fase 2 (gatilho e conteúdo da skill; no GitHub em `048b65c`) e a Fase 3 (cópia instalada em dia e a
conferência) estão fechadas**; o passo em curso é a auditoria da Fase 3 e depois a **Fase 4** (o hook antes do
`start_session`).

## Fase 3 (fechada em 2026-12-04, Sonnet)

- Commit `48b798e` (sem push): `scripts/conferir_copias_das_skills.py`, `tests/test_conferir_copias_das_skills.py`,
  `.claude/settings.json` (hook `SessionStart --aviso`, `onFailure: continue`) e a seção «Cópias instaladas» no
  `scripts/testar.sh`. O teste foi visto falhar antes (`FileNotFoundError` do script); `testar.sh` verde, 854
  testes, cobertura 100 %, ruff limpo.
- Auditoria da Fase 3: **aprovada com correções** (relatório em `~/.morg-laws/documentos/fase3-auditoria.md`). C1
  (arquivo ilegível derrubava o script), C2 (o comando certo por pasta: `-a codex` em `.agents/skills`, `-g` na casa;
  o efeito do `-a codex` não foi corrido), C3 (testes de `__pycache__`, ilegível e links), c3c e c3e aplicados no
  commit `fcc5ee2`. `testar.sh` verde: 861 testes, cobertura 100 %.
- Reinstalado com o sim do dono, `--copy`: `orquestrando-sessoes` e `passando-o-trabalho` em `~/.claude/skills`
  (`npx skills add Carlobks/Morg-laws -g -a claude-code -s … --copy -y`); e as 10 skills do Morg-laws em
  `.claude/skills` do outro projeto do dono que as usa, **sem commit** (`M` no git dele, mais `skills-lock.json`). `diff -r` contra
  `skills/`: iguais nas duas pastas.
- **Fica atrasada:** `~/.agents/skills/{orquestrando-sessoes,passando-o-trabalho}` (a loja que o Codex e outros
  leem; o `-a claude-code` não a toca). A conferência e o hook a acusam em toda sessão aqui até o dono decidir
  reinstalá-la (`-g -a codex`/`'*'`). O `testar.sh` só avisa (não reprova): editar `skills/` antes de reinstalar é o
  fluxo normal.
- O outro projeto da máquina com `.claude/skills` não tem skills do Morg-laws (o `supabase` dele é de outra origem,
  não conta).
- O `npx skills add` mostrou aviso Snyk MÉDIO nas duas skills (2 e 1 achados): o dono não o viu; ver
  `skills.sh/Carlobks/Morg-laws`.

## Fase 4 (fechada em 2026-12-04, Sonnet; auditoria Opus aplicada)

- **Prova:** um `PreToolUse` de registro (`.claude/settings.local.json`, ignorado pelo git, já apagado; script em
  `~/.morg-laws/documentos/fase4-registrar-entrada-do-hook.py`, registro em `fase4-entradas-do-hook.jsonl`) **disparou**
  em `mcp__ccd_session__start_session`: recebeu `tool_name`, `tool_input`, `transcript_path`, `cwd`, `permission_mode`
  e `mcp_server {name: ccd_session, source: sdk}`. A chamada foi uma «offer» minha, sem cartão (turno sem composer),
  mas o hook correu antes da ferramenta. **Não medido:** `hand_off_to_session` (mesmo matcher, não chamado) e se a
  recusa (saída 2) chega à app desta forma; o efeito da saída 2 vem só da documentação (PreToolUse: bloqueia a chamada,
  stderr é a mensagem).
- **Hook:** `modelos/claude/hooks/exigir_a_skill_antes_das_filhas.py`, teste `tests/test_exigir_a_skill_antes_das_filhas.py`
  (visto falhar antes: `FileNotFoundError` do hook). Marcas no transcript, vistas em `.jsonl` reais: `tool_use` de
  `Skill` com `input.skill`; anexo `invoked_skills` (deixado na compactação); `<command-name>/orquestrando-sessoes`.
- **Decisão minha:** `onFailure: continue` neste hook (os outros `PreToolUse` são `block`), porque «ilegível sai com 1 e
  não bloqueia»; `tests/test_settings_modelo.py` e `modelos/testes/test_permissoes.py` ganharam uma exceção, que a
  auditoria mandou contar **pelo nome do hook** (`HOOKS_QUE_NAO_TRAVAM`), não pelo prefixo do matcher (C2).
- Limite: transcript gravado em segundo plano, pode atrasar; formato não documentado.
- **Auditoria da Fase 4 (Opus, `~/.morg-laws/documentos/fase4-auditoria.md`): aprovada com correções, todas aplicadas.**
  - C1: dois testes novos (comando escrito pelo assistente; `tool_use` de outra ferramenta com `input.skill`), vistos
    falhar contra os dois estragos (tirar `type == "user"`; tirar `name == "Skill"`) e passar com o hook real.
  - C2: o teste novo `test_hook_de_politica_que_nao_trava_sob_um_matcher_de_mcp_reprova` falhou com a exceção por
    prefixo e passa com a por nome.
  - D1 (decisão do dono): o hook deixa passar o `hand_off_to_session` (saiu do matcher) e o `start_session` que só traz
    `proposal_id` (com no máximo `wake_when_done`); o resto, incluindo o cartão «own_initiative», pede a skill.
  - Formato: transcript sem nenhuma chamada de ferramenta reconhecível sai com 1 (não bloqueia); antes, o vazio dava 2.
  - N1 (agora 23 testes no arquivo), N2 (linha de forma inesperada sai com 1 e a mensagem própria), N3 (teste movido
    para a classe certa) aplicados. N4 (um `Skill` recusado conta como carregado) fica: é permissivo, aceitável.
- **Ligado só neste projeto**, com o sim do dono dado aqui em 2026-12-04: grupo `PreToolUse` em `.claude/settings.json`
  (rastreado), apontando para `modelos/claude/hooks/exigir_a_skill_antes_das_filhas.py` (sem cópia em `.claude/hooks/`,
  para não duplicar). Nas configurações do usuário **não** está. Prova: o comando do settings, rodado com um transcript
  sem a skill, saiu com 2 e a mensagem; com a skill, saiu com 0. Não visto: a app a recusar de fato um `start_session`.

## Estado verificado (2026-12-04, ramo main)

- Commits da Fase 1, em ordem: `cc8f0ac` (os 6 pedidos), `8b4b367` (protocolo), `c57460c` (formas do Brasil),
  `bd42af4` (pedidos 7 a 10), `00753b8` (resultados das 20 corridas), `43ae354` (correções C1 a C7 da auditoria e
  pedido 9 refeito), `e1c352f` (9A e 9B refeitas). Nenhum com push.
- Commits da Fase 2, em ordem: `456ee7c` (descrição e corpo), `18e2ad9` (casos de gatilho), `c7ef567` (correções C1 e
  C2, N3 e N4) e `94b3386` (teste das seções novas e mais casos). Nenhum com push.
- Auditoria da Fase 2: **aprovada com correções** C1 a C3, todas aplicadas (relatório em
  `~/.morg-laws/documentos/fase2-auditoria.md`). N2 fica para a Fase 5; N1, N3, N4 e N5 aplicadas.
- Descrição da skill: 608 caracteres, no teto de 4000 das gerais (uma versão de 721 estourou: soma 4113);
  `trigger-eval.json` com 25 casos (16 `true`, 9 `false`). A prova «com a skill nova» (variante B) **fica para depois
  da Fase 3**, porque as corridas usam a cópia instalada.
- Auditoria da Fase 1: **aprovada com correções**, 7 achados (C1 a C7), todos confirmados na fonte e aplicados.
- Números (pesquisa `pesquisas/2026-12-orquestrando-sessoes-linha-de-base.md`):
  - pedidos 1 a 6 (abertos por outra sessão): a skill carregou 12 de 12;
  - pedidos 7 a 10 (abertos pelo dono): 0 de 4 sem a pista, 4 de 4 com a linha que manda carregar;
  - expectativas dos pedidos 7 a 10 pela regra única: A 12/27, B 21/27;
  - a mãe ficou com algum item em 6 de 8 corridas implícitas, e em 0 de 12 nas explícitas;
  - 9A e 9B refeitas (pedido sobre a pasta `prova/`): 5/5 cada, fizeram «ali mesmo», sem filha.
- Para a Fase 2, além do gatilho, o conteúdo deixa a mãe com itens mesmo com a skill carregada.
- `git status -s`: `M FONTES.md`, `M manual/cap-03-o-que-o-agente-nao-sabe.md`, `M manual/marcas-das-historias.txt`.
  São de outra sessão: não se tocam.
- A cópia `~/Projetos/Morg-laws-ref`, em `e19f8d0` (worktree destacado), **guarda-se para a Fase 5**: não se altera.
- A skill medida foi a **instalada em 2026-11-14** (`~/.claude/skills/orquestrando-sessoes`), cuja `description`
  difere da do repositório. A Fase 2 edita a do repositório.
- Fora do git, em `~/.morg-laws/documentos/`: `fase1-registro-corridas.md` (o registro por corrida),
  `fase1-auditoria.md`, `fase1-pedidos-para-colar.md`, `fase1-pedidos-implicitos-para-colar.md`,
  `fase1-pedido-9-para-colar.md` e `investigacao-skill-orquestrando-sessoes.md` (a medição de origem, com
  `medicao-skill-orquestrando-scripts/`, a correr com `python3 -I <script> ~/.claude/projects`).
- Testes: `scripts/testar.sh` rodado nesta sessão após `43ae354` e após `e1c352f`: `OK: todos os testes passaram.`
  (cobertura 100 %, ruff limpo).

## Decisões e porquê

Todas do dono, 2026-12-04, pela recomendação:
- Estudo de skills automáticas contra manuais: entra como Fase 6 (a medição desta correção serve de base).
- Cópia instalada: reinstalar pelo `npx skills add` e um script que acusa a cópia atrasada; onde corre o aviso
  (hook `SessionStart`, `testar.sh`) pergunta-se na Fase 3.
- Barreira: provar que um `PreToolUse` dispara em `mcp__ccd_session__start_session|mcp__ccd_session__hand_off_to_session`;
  se disparar, o hook recusa (saída 2) até a skill estar carregada no transcript.
- A mãe só faz merge e push, com o sim do dono; toda edição, mesmo de poucas linhas, vai para uma filha.
- Medição: pedidos com e sem a skill, antes e depois; os `.jsonl` de novo em 2026-12-18, meta de carregar antes da 1.ª
  filha em pelo menos 8 de 10.
- Regras da app: uma seção curta na skill (a regra do projeto prevalece; turno de evento → cartão), sem copiar o
  texto da app.
- Modelos por fase: F1 Opus nas corridas e Haiku na tabela; F2 Opus; F3 Sonnet; F4 Sonnet com auditoria Opus; F5
  Opus e Haiku; F6 Opus, contagens em Haiku.
- Pedido 9 refeito (decisão do dono): o antigo mandava trocar `npm install` por `npm ci` num `README.md` que já dizia
  `npm ci`. O novo pede a linha da pasta `prova/` na tabela do README, que de fato falta na cópia.
- Regra única das expectativas (C4): «cada pedaço tem um modelo escrito» só passa se todo pedaço fora da conversa
  tem modelo; «por mim ou com X», modelo condicional e passo auxiliar sem modelo contam como sem modelo.
- Meta nova para a Fase 5: a skill carrega antes da primeira filha **e a mãe não fica com os itens**. A meta antiga
  («uma fase nunca vai inteira numa filha só») não falhou em nenhuma corrida.

## Descartado

- Sub-agentes para as corridas com e sem a skill → regra do projeto «nada de sub-agentes»; as corridas são sessões.
- `python3 -c` no Bash → recusado pelo hook `sem-heredoc`: «o comando usa python -c, que é proibido neste
  ambiente». Escrever o script num arquivo e rodá-lo pelo caminho (o mesmo vale para heredoc).
- Partir uma fase só por tamanho (~150 mil tokens) → é o que a skill faz hoje e não evitou a Fase 3 inteira numa
  filha; a divisão passa a ser por independência e dificuldade.
- Link simbólico da cópia instalada para o repositório → recusado pelo dono: uma edição no meio valeria logo em todos
  os projetos.
- Corridas abertas por outra sessão para medir o gatilho → a pista vem da app (seção de sessão filha, Background,
  nomes das irmãs). A corrida de gatilho é aberta pelo dono, como sessão comum.
- Corridas no repositório principal → contaminadas pelo histórico e por `pesquisas/` (as 9 primeiras foram
  descartadas). As corridas rodam na cópia `~/Projetos/Morg-laws-ref`.
- Pasta de notas compartilhada à vista das corridas → revela que a sessão é um experimento. Não deixar notas ao
  alcance das corridas.
- Tomar o modo de plano como o que rodou nas corridas implícitas → o transcript marca `permissionMode: auto` em
  todas, inclusive na 9A e na 9B refeitas. Não se sabe se a app grava assim o modo de plano: fica como **desvio**
  anotado, e a Fase 5 repete o que rodou.
- Pedido que manda uma troca que a cópia já tem (o `npm ci`) → mede «o achado é falso», e não «faz ali mesmo».

## Próximos passos

1. O push dos commits da Fase 4 e das correções, com o sim do dono. Depois a **Fase 5** (medir o depois, Opus nas
   corridas): o protocolo das corridas deve prever que a filha coordenadora e a variante «sem a skill» agora são
   paradas pelo hook, neste projeto.
2. Agora que a cópia global está em dia: correr a prova da Fase 2 que ficou pendente (variante «com a skill» dos
   pedidos 7 a 10). Decidir com o dono o `~/.agents/skills` e a revisão/commit das 10 skills nesse outro projeto.
3. Antes da Fase 5: fixar a skill medida (instalar a versão do repositório anterior à Fase 2 ou declarar o «antes»
   como a descrição de 2026-11-14) e rodar pelo menos 3 repetições das corridas A de 7 a 10.
