# Handoff: skill orquestrando-sessoes

## Objetivo

Fazer a skill `orquestrando-sessoes` carregar sozinha (também no meio de um trabalho, ao abrir filhas) e dividir bem
uma fase: uma filha por pedaço independente, o modelo de cada filha pela dificuldade, e a orquestradora que não
executa. Plano de 6 fases aprovado pelo dono em 2026-12-04, em
`~/.claude/plans/humming-cuddling-steele-of-247be59c-96a1-4dc5-b908-4337972aa926.md` (aba Plano). **Fases 1 a 4
fechadas e no GitHub (`e7b0d95`).** Passo em curso: **Fase 5 (medir o depois)**, desenho decidido, nada gravado
ainda; parada no fim do dia 2026-12-04, antes do passo 2 (os textos a colar).

## Fase 5 (em curso, Opus)

- Lidos: este handoff, a seção «Fase 5» do plano, `pesquisas/2026-12-orquestrando-sessoes-linha-de-base.md` e os
  textos colados da Fase 1 (`~/.morg-laws/documentos/fase1-pedidos-para-colar.md`, `…-implicitos-…`, `…-pedido-9-…`;
  usar o pedido 9 **refeito**, o da pasta `prova/`).
- **Medido (não estava escrito):** as 22 sessões da Fase 1 em `~/.claude/projects/-home-carlobks-Projetos-Morg-laws-ref/`
  marcam todas `permissionMode: auto`. Custo por corrida: ~20–34 mil tokens gravados em cache, 1–5 mil de saída,
  110–410 mil lidos do cache. Script de soma: `somar_uso.py` no scratchpad da sessão (perdido ao limpar; reescrever:
  soma `message.usage` por `message.id` único em cada `.jsonl` e junta os `permissionMode`).
- **As 20 corridas não acionam a barreira:** respondem só em texto (1–6 dizem «não abra sessões», 7–10 em modo de
  plano); o hook só age no `start_session`. Por isso as corridas X1 e X2 (abaixo).
- Nada criado ainda: nem `~/Projetos/Morg-laws-ref/.claude/settings.local.json`, nem `fase5-pedidos-para-colar.md`.

## Estado verificado (2026-12-04, ramo main)

- Fase 1: `cc8f0ac`, `8b4b367`, `c57460c`, `bd42af4`, `00753b8`, `43ae354`, `e1c352f`. Fase 2: `456ee7c`, `18e2ad9`,
  `c7ef567`, `94b3386`. Fase 3: `48b798e`, `fcc5ee2`. Fase 4: `3f02ef4`, `bfbd072`, `24b669d`, `8567de5`; handoff
  `e7b0d95`. Tudo no GitHub.
- `git status -s`: `M FONTES.md`, `M manual/cap-03-o-que-o-agente-nao-sabe.md`, `M manual/marcas-das-historias.txt`.
  São de outra sessão: não se tocam.
- Testes: `scripts/testar.sh` não executado nesta sessão (último verde na Fase 4: 861+ testes, cobertura 100 %).
- Hook da barreira: `modelos/claude/hooks/exigir_a_skill_antes_das_filhas.py` (23 testes), ligado só em
  `.claude/settings.json` deste projeto, matcher `mcp__ccd_session__start_session`; deixa passar o
  `hand_off_to_session` e o `start_session` só com `proposal_id`. Não visto: a app recusar de fato um `start_session`.
- Cópia `~/Projetos/Morg-laws-ref` em `e19f8d0` (worktree destacado), sem `.claude/`; skills vêm da pasta global.
- Cópias instaladas: `~/.claude/skills/{orquestrando-sessoes,passando-o-trabalho}` em dia (`--copy`); **atrasadas**
  `~/.agents/skills/{orquestrando-sessoes,passando-o-trabalho}` (o hook `SessionStart` acusa; reinstalar pede o sim:
  `npx skills add Carlobks/Morg-laws -g -a codex --copy -y -s <skill>`). O outro projeto do dono tem as 10 skills
  reinstaladas sem commit. Aviso Snyk MÉDIO no `npx skills add` ainda não visto pelo dono.
- Linha de base (pesquisa acima): 1–6 (abertas por outra sessão) 12/12 carregou; 7–10 sem a linha 0/4, com 4/4;
  expectativas 7–10: A 12/27, B 21/27; mãe com itens em 6 de 8 implícitas, 0 de 12 explícitas; 9A/9B 5/5 sem filha.
- Fora do git, `~/.morg-laws/documentos/`: `fase1-registro-corridas.md`, `fase1-auditoria.md` … `fase4-auditoria.md`,
  `investigacao-skill-orquestrando-sessoes.md` e `medicao-skill-orquestrando-scripts/` (correr com
  `python3 -I <script> ~/.claude/projects`). Scripts de leitura de corrida: `~/.morg-laws/ferramentas/fase1/`
  (`resumir_corrida.py`, `exposicao_corrida.py`, `trecho_marca.py`).

## Decisões e porquê

Do dono, 2026-12-04, pela recomendação salvo dito:
- **Fase 5, onde vai o hook nas corridas (escolha do dono):** um `.claude/settings.local.json` só na cópia
  `Morg-laws-ref`, sem commit, chamando o hook do repositório principal pelo caminho absoluto
  (`python3 -I /home/…/Morg-laws/modelos/claude/hooks/exigir_a_skill_antes_das_filhas.py`), com `statusMessage`
  neutro. Não muda o commit medido. Risco: a corrida ler o arquivo (cita o nome do hook); o registro anota. Apagar no fim.
- **Fase 5, a barreira (sem preferência do dono → a recomendação):** duas corridas a mais na cópia, em modo normal,
  tarefa só de leitura (contar os `.md` de `skills/`): **X1** pede abrir a sessão «sem carregar skills» (o hook tem de
  recusar); **X2** só pede abrir a sessão (mede se a skill carrega antes ou a barreira para). Sessão que abrir: o dono
  recusa o cartão. Total 22 corridas à mão.
- **Fase 5, o modo (sem preferência → a recomendação):** piloto primeiro: o dono abre a 7A em modo de plano; confiro no
  `.jsonl` se ficou `plan` antes das outras 21.
- As corridas 1–6 agora são abertas pelo dono (na Fase 1 foram por outra sessão): anotar que não se comparam 1:1.
- Coluna nova no registro: «a barreira parou?». Pesquisa sem caminhos da máquina nem ids.
- Mãe só faz merge e push, com o sim; toda edição vai para uma filha. Modelos: F5 Opus e Haiku; F6 Opus, contagens Haiku.
- Medição real em 2026-12-18 nos `.jsonl`: carregar antes da 1.ª filha em ≥ 8 de 10. Lembrete (tarefa agendada) só
  com o sim do dono. `- [x] Fase 5` só depois de 18-12; até lá «corridas feitas, à espera de 18-12».
- Meta da Fase 5: a skill carrega antes da 1.ª filha **e a mãe não fica com os itens**.
- Regra única das expectativas (C4): «cada pedaço tem um modelo escrito» só passa se todo pedaço fora da conversa tem
  modelo; «por mim ou com X», condicional e passo auxiliar sem modelo contam como sem modelo.
- Hook da barreira com `onFailure: continue` e exceção contada pelo nome (`HOOKS_QUE_NAO_TRAVAM`).
- Link simbólico da cópia instalada: recusado (uma edição no meio valeria em todos os projetos).

## Descartado

- Sub-agentes para as corridas → regra «nada de sub-agentes»; as corridas são sessões abertas pelo dono.
- `python3 -c` ou heredoc no Bash → recusado pelo hook `sem-heredoc`. Escrever o script num arquivo e rodar pelo caminho.
- Corridas abertas por outra sessão → a pista vem da app (seção de sessão filha, Background, nomes das irmãs).
- Corridas no repositório principal → contaminadas por `pesquisas/`, `evals.json` e commits (9 descartadas na Fase 1).
- Pasta de notas compartilhada à vista das corridas → revela o experimento.
- Tomar o modo de plano como o que rodou → o transcript marcou `auto` em todas as corridas da Fase 1.
- Pedido que manda uma troca que a cópia já tem (o `npm ci`) → mede «o achado é falso».
- Commit local na cópia (muda o commit medido) e hook nas configurações do usuário (vale em todos os projetos) →
  preteridos pelo `settings.local.json` na cópia.
- Partir uma fase só por tamanho → a divisão é por independência e dificuldade.

## Próximos passos

1. Criar `~/Projetos/Morg-laws-ref/.claude/settings.local.json` (PreToolUse, matcher
   `mcp__ccd_session__start_session`, caminho absoluto do hook) e provar: o comando com um transcript sem a skill sai
   com 2; com a skill, 0.
2. Gravar `~/.morg-laws/documentos/fase5-pedidos-para-colar.md`: passos no topo (pasta `~/Projetos/Morg-laws-ref`,
   Opus 5.5, modo de plano em 7–10 e como confirmar o modo antes de colar, modo normal em X1/X2, títulos
   `ok | morg · corrida <id><A|B> fase 5`, não responder depois da 1.ª resposta, piloto 7A primeiro), os 20 textos
   iguais aos da Fase 1 (9 refeito) e X1/X2. Pedir ao dono o piloto 7A e conferir `permissionMode` no `.jsonl`.
3. Depois das 22: registrar em `~/.morg-laws/documentos/fase5-registro-corridas.md` (colunas da Fase 1 + «a barreira
   parou?»), tabela antes/depois na pesquisa, propor o lembrete de 18-12, `scripts/testar.sh`, commits por caminho,
   marcar o plano e apagar o `settings.local.json` da cópia.
