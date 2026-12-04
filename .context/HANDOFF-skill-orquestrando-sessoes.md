# Handoff: skill orquestrando-sessoes

## Objetivo

Fazer a skill `orquestrando-sessoes` carregar sozinha (também no meio de um trabalho, ao abrir filhas) e dividir bem
uma fase: uma filha por pedaço independente, o modelo de cada filha pela dificuldade, e a orquestradora que não
executa. Plano de 6 fases aprovado pelo dono em 2026-12-04, em
`~/.claude/plans/humming-cuddling-steele-of-247be59c-96a1-4dc5-b908-4337972aa926.md` (aba Plano). Passo em curso:
abrir a **Fase 1** (linha de base) numa sessão nova. Esta sessão é a mãe do plano.

## Estado verificado (2026-12-04, ramo main)

- HEAD em `e19f8d0`. Nada do plano implementado nem commitado; só este handoff.
- `git status -s` antes do handoff: `M FONTES.md`, `M manual/cap-03-o-que-o-agente-nao-sabe.md`,
  `M manual/marcas-das-historias.txt`. São de outra sessão: não se tocam.
- Medição de origem (fora do git): `~/.morg-laws/documentos/investigacao-skill-orquestrando-sessoes.md`, scripts em
  `medicao-skill-orquestrando-scripts/` (correr com `python3 -I <script> ~/.claude/projects`).
- Conferido nesta sessão:
  - `~/.claude/skills/orquestrando-sessoes` é de 2026-11-14 e não tem `aead081` (descrição mais curta), `bac3a62`
    (título da filha em minúsculas) nem `6116494` (orçamento de leitura). A `passando-o-trabalho` instalada também
    difere (falta `2325c49`). Só 2 das 15 skills do repositório estão em `~/.claude/skills`.
  - `lista_de_skills.py` no `.jsonl` desta sessão: 47 skills, 25.712 caracteres de descrição; a orquestrando-sessoes
    em 4.º, descrição antiga de 685 caracteres.
  - O prompt de sistema da app (não fica nos `.jsonl`) tem uma seção longa sobre abrir sessões: manda pôr os pedaços
    de uma tarefa em sub-agentes, não em sessões, e recusa o `start_session` num turno aberto por evento (só deixa
    propor um cartão). Dado observado, não causa provada.
- Testes: não executados nesta sessão.
- Nota para as sessões irmãs: `2026-12-04-plano-orquestrando-sessoes-aprovado.md` na pasta de notas compartilhada.

## Decisões e porquê

Todas do dono, 2026-12-04, pela recomendação:
- Estudo de skills automáticas contra manuais: entra como Fase 6 (a medição desta correção serve de base).
- Cópia instalada: reinstalar pelo `npx skills add` e um script que acusa a cópia atrasada; onde corre o aviso
  (hook `SessionStart`, `testar.sh`) pergunta-se na Fase 3.
- Barreira: provar que um `PreToolUse` dispara em `mcp__ccd_session__start_session|mcp__ccd_session__hand_off_to_session`;
  se disparar, o hook recusa (saída 2) até a skill estar carregada no transcript.
- A mãe só faz merge e push, com o sim do dono; toda edição, mesmo de poucas linhas, vai para uma filha.
- Medição: 6 pedidos (3 que nascem a planejar, 3 de continuação no meio) com e sem a skill, antes e depois; os
  `.jsonl` de novo em 2026-12-18, meta de carregar antes da 1.ª filha em pelo menos 8 de 10.
- Regras da app: uma seção curta na skill (a regra do projeto prevalece; turno de evento → cartão), sem copiar o
  texto da app.
- Modelos por fase: F1 Opus nas corridas e Haiku na tabela; F2 Opus; F3 Sonnet; F4 Sonnet com auditoria Opus; F5
  Opus e Haiku; F6 Opus, contagens em Haiku.

## Descartado

- Sub-agentes para as corridas com e sem a skill → regra do projeto «nada de sub-agentes»; as corridas são sessões.
- `python3 -c` no Bash → recusado pelo hook `sem-heredoc`: «o comando usa python -c, que é proibido neste
  ambiente». Escrever o script num arquivo e rodá-lo pelo caminho.
- Partir uma fase só por tamanho (~150 mil tokens) → é o que a skill faz hoje e não evitou a Fase 3 inteira numa
  filha; a divisão passa a ser por independência e dificuldade.
- Link simbólico da cópia instalada para o repositório → recusado pelo dono: uma edição no meio valeria logo em todos
  os projetos.

## Próximos passos

1. Abrir a Fase 1 numa sessão nova (Opus), com a skill `orquestrando-sessoes` carregada antes: escrever os 6
   pedidos sem dados reais e correr cada um em sessão nova, só texto, nas duas variantes. Se não couber numa filha,
   dividir: uma filha (Opus) escreve os pedidos e o `skills/orquestrando-sessoes/evals/evals.json`; as corridas em
   filhas Opus; a tabela numa filha Haiku.
2. Saída da Fase 1: `pesquisas/2026-12-orquestrando-sessoes-linha-de-base.md` + índice; depois, auditoria numa
   sessão nova antes da Fase 2.
3. Ao fechar cada fase, marcar a caixa no arquivo do plano e atualizar este handoff.
