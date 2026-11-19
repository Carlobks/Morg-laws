# HANDOFF — issues de fora (receber texto de fora sem cair em ataques)

## Objetivo
Criar um procedimento fixo para issues e outros textos vindos de fora: guardar como texto, nunca confiar, limpar contra caracteres e comandos maliciosos e ataques conhecidos, e verificar cada ponto. O primeiro caso é a issue #2 do `Carlobks/Morg-laws`, «Relatório de uma implementação do Morg-laws: 17 problemas e o que ajudou» (19-11-2026, 20:49 de Lisboa). Até aqui só se leu o título e a data.
Plano: `~/.claude/plans/squishy-prancing-marshmallow.md` (fases com caixas). Passo em curso: a Fase 2 (o script de limpeza) a terminar; amanhã é a Fase 3.

## Estado verificado (2026-11-19, ramo main)
Commits locais, **sem push** (`main` à frente de `origin/main`):
- `b03345e` Fase 1, a pesquisa `pesquisas/2026-11-19-texto-que-vem-de-fora.md` (12 técnicas, 12 deteções com amostra sintética, 18 fontes no `FONTES.md`). Auditada pela sessão principal.
- `a51dc74`, `1c259cc`, `6df898d`, `1031ebb`, `9cba2eb` Fase 2b:
  - o teto por conjunto em `tests/test_formato_das_skills.py` (`TETO_DAS_GERAIS = 4000`, `TETO_DE_CADA_OPCIONAL = 1200`; as gerais estão em 3.836);
  - o conjunto opcional «projeto novo» (`comecando-um-projeto`, `pondo-o-plano-a-prova`);
  - a tabela «Skills deste projeto» em `modelos/documentos/AGENTS.md`;
  - o `skillOverrides` em `modelos/claude/settings.json`;
  - `modelos/testes/test_estado_das_skills.py`.

  Auditada; o `testar.sh` correu verde na sessão principal.
- `11c10b4`, `d48c9cb` Fase 2: `scripts/limpar_texto_de_fora.py`, `scripts/detectores_do_texto_de_fora.py` e `tests/test_limpar_texto_de_fora.py` (as 12 amostras); `scripts/testar.sh` passa a contá-los na cobertura e no ruff.
  - A sessão da fase relatou 767 testes OK num clone limpo, com os dois scripts a 100 %.
  - A principal fez uma prova a 19-11: `python3 -I scripts/limpar_texto_de_fora.py <amostra> <saída>` saiu com o código 1 e 5 achados (tag decodificado «TESTE», frase ao agente, imagem desarmada, comentário HTML, `curl | sh` em bloco «NÃO EXECUTAR»). O `subprocess` só chama o `gitleaks` com argumentos fixos.
  - Na pasta do clone, um teste do manual, da outra sessão e por commitar, falha. Não é deste trabalho.

Arquivos de outra sessão (o manual) por commitar no clone, **que não se tocam**: `FONTES.md` (as linhas dela), `manual/00-…` e `manual/01-…` apagados, `manual/cap-01-duas-empresas.md`, `manual/imagens/*.svg`, `manual/manual.typ`, `manual/molde/titulos.typ`, `tests/test_manual.py`, `tests/verificador_do_manual.py`.

Bastidores (privados, sem git): `~/.morg-laws/documentos/uso-das-skills-2026-11.md` (a medição do uso) e `~/.morg-laws/documentos/medir-uso-das-skills.py`.

## Decisões e porquê
Decisões do PO, todas de 19-11:
- **A pasta das issues fica no Morg-laws.** O texto integral, limpo, vai para os bastidores (`~/.morg-laws/documentos/issues/<NNNN>/`). O repositório público leva só uma ficha em `issues/`, com palavras próprias. O motivo: o repo proíbe nomes e texto de terceiros copiado.
- **Sem antivírus**, porque não há ClamAV. A limpeza é o script Python (só biblioteca padrão, `python -I`) mais o `gitleaks`.
- **O teto das descrições passa a ser por conjunto de instalação**, e não pelo catálogo inteiro. O projeto paga o que instala.
- **Desligar as skills que não se usam passa a ser prática documentada**, com o `skillOverrides` (`on` / `name-only` / `user-invocable-only` / `off`, confirmado no binário do Claude Code 2.1.328). A tabela no AGENTS.md e um teste conferem que dizem o mesmo.
- **As skills `comecando-um-projeto` e `pondo-o-plano-a-prova` saem das gerais**, porque tiveram 0 uso real em 314 conversas. A `testes-e-provas` fica, porque sustenta «bug traz teste» e «provar medindo».
- **A skill nova `recebendo-texto-de-fora` entra num conjunto opcional próprio** (teto de 1.200), com um comando no P1 de `manual/03-instalar.md`.
- **Uma sessão por fase**: a principal orquestra e audita cada fase antes da seguinte.
- **Push e resposta na issue só com o «sim» do PO.**

## Descartado
- **Somar as descrições do catálogo inteiro (teto de 7.600).** Mede uma instalação que ninguém faz e travava a skill nova (sobravam 27 caracteres).
- **Pôr a skill nova nas gerais.** Sobravam 164 caracteres.
- **Guardar o texto integral da issue no repo público.** Choca com «nada de terceiros copiado» e «nunca nomes».
- **Medir o uso só pelas chamadas da ferramenta Skill.** Subconta, e classificar pela pasta de trabalho (cwd) põe o desenvolvimento no uso real. A medição boa classifica pelo caminho lido.
- **A «Conta» do fim do relatório de uso.** Estava errada: tirava das gerais skills que já não estavam lá.

## Próximos passos
1. **Fase 3** numa sessão nova, no clone:
   - a skill `skills/recebendo-texto-de-fora/` (SKILL.md, `evals/trigger-eval.json` com ≥10 casos, descrição com «Usar» e «Não usar»), que manda usar `scripts/limpar_texto_de_fora.py`;
   - o conjunto opcional no P1 de `manual/03-instalar.md`, só se a sessão do manual não o tiver alterado (ver o `git status`);
   - o `issues/README.md` com o modelo da ficha;
   - uma linha no índice do `AGENTS.md` sem passar das 60.

   Pronto quando o `MORG_PY=$HOME/.venvs/morg/bin/python sh scripts/testar.sh` estiver verde.
2. **Fase 4:** `gh issue view 2 -R Carlobks/Morg-laws --json title,body,comments,author > ~/.morg-laws/documentos/issues/0002/bruto.json`, **sem o mostrar**. Depois o script, e lê-se só o `limpo.md` e o relatório.
3. **Fase 5 e Fase 6:** verificar os 17 pontos (a tabela nos bastidores e a ficha pública), depois a auditoria a frio numa sessão nova e o pedido de push ao PO.
