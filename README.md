# Morg-laws

Regras, boas práticas e aprendizados para trabalhar com agentes de IA no código
(Claude Code, Codex, Cursor, Copilot e outros). Tudo saiu do dia a dia de um sistema real em produção:
o que deu errado, a regra que nasceu disso e a fonte que a sustenta.

## O que tem aqui

| Pasta | O que guarda |
|---|---|
| `AGENTS.md` | O núcleo das regras e o índice. É o que o agente lê primeiro. |
| `skills/` | Regras por assunto (SQL, Supabase, Next.js, segurança, sessões…). O agente só abre o que o projeto usa. |
| `biblia-akita/` | Resumo, com palavras nossas, do livro *Competente o Suficiente*, de Fabio Akita, um arquivo por tema, cada conselho com a página e a skill que já o aplica. |
| `manual/` | O manual de uso, em Markdown, para gerar em PDF; veja o [índice e o comando](manual/README.md). |
| `aprendizados/` | Notas datadas sobre bibliotecas, ferramentas e erros que custaram caro. |
| `modelos/` | Arquivos prontos para copiar, que transformam as regras em barreiras de máquina: hooks do Claude Code e `settings.json` em três colunas, hooks e portões do git, testes das regras, testes prontos da forma do código em Python e em TypeScript (vitest), changelog por fragmentos, CI e moldes de documento (AGENTS.md, CLAUDE.md, documento do projeto, mapa das barreiras, plano, handoff, ADR). Índice em [modelos/README.md](modelos/README.md). |
| `tests/` e `scripts/testar.sh` | Os testes dos modelos: cobertura de linhas e ramos a 100 %, um projeto de exemplo em Python e outro em TypeScript (`tests/exemplo-ts/`, com o `package-lock.json` fixado) montados só com eles, e a prova de que as duas línguas dão o mesmo veredito. |
| `pesquisas/` | As pesquisas feitas para o repositório, uma por arquivo, com o índice em [pesquisas/README.md](pesquisas/README.md). |
| `projetos/` | O catálogo de projetos reais, anonimizados: de onde vem cada regra, com o incidente que a fez nascer. A regra de anonimato e o que barra cada commit estão em [projetos/README.md](projetos/README.md). |
| `FONTES.md` | Todas as fontes usadas, com a data em que foram lidas. |

O repositório está em construção: as pastas aparecem conforme as fases avançam.

## Como usar num projeto

```bash
npx skills add Carlobks/Morg-laws --list
npx skills add Carlobks/Morg-laws -a claude-code -y --skill auditoria-de-seguranca --skill codigo-legivel --skill escrevendo-regras-de-agente --skill git-e-commits --skill orquestrando-sessoes --skill passando-o-trabalho --skill testes-e-provas
```

O primeiro mostra as skills; o segundo instala as que servem a qualquer projeto em `.claude/skills/`. As de projeto novo, as da sua pilha (Postgres, Supabase, Next.js, telas), a de todas e a do Codex estão no [P1 do manual](manual/03-instalar.md#p1--instalar-as-skills). As regras não vêm com elas: copie o molde [modelos/documentos/AGENTS.md](modelos/documentos/AGENTS.md) para a raiz do projeto, como `AGENTS.md`, e preencha o que está entre `<…>`. No Claude Code, junte um `CLAUDE.md` com a linha `@AGENTS.md` (molde em [modelos/documentos/CLAUDE.md](modelos/documentos/CLAUDE.md)). O `AGENTS.md` da raiz deste repositório não se copia: leva também as regras de quem trabalha no próprio Morg-laws. Ou deixe a skill `comecando-um-projeto`, do conjunto de projeto novo, escrever os dois (veja a primeira mensagem, abaixo). Detalhes e versões testadas em [aprendizados/2026-10-30-instalacao-das-skills.md](aprendizados/2026-10-30-instalacao-das-skills.md) e [aprendizados/2026-11-14-instalar-so-algumas-skills.md](aprendizados/2026-11-14-instalar-so-algumas-skills.md).

Para que as regras sejam cumpridas e não só lidas, copie os modelos que servem ao projeto: os passos estão em
[modelos/README.md](modelos/README.md). O mínimo recomendado é a guarda do git, o hook de segredos e o que pergunta
antes do push (`modelos/claude/`), o `pre-commit` com o comando único de testes (`modelos/git/`) e o
`test_regras.py`, que liga cada regra do `AGENTS.md` à barreira que a obriga. Para a forma do código (arquivo até 500
linhas, função nova até 20, nomes únicos, alarmes e testes pulados), copie os testes prontos de `modelos/testes/`
(Python) ou de `modelos/testes-ts/` (TypeScript, vitest); a skill `codigo-legivel` diz as regras e como adotá-las num
projeto que já viola.

### Primeira mensagem num projeto

A mensagem chama uma skill do conjunto de projeto novo: instale-o antes, com o comando dele no [P1 do manual](manual/03-instalar.md#os-comandos-da-instalação).

No Claude Code:

```text
/comecando-um-projeto Quero começar (ou organizar) este projeto com você. Antes de escrever código, me faça as perguntas em rondas, confirme comigo cada resposta e deixe escritos o documento do projeto, o AGENTS.md, o primeiro plano e as decisões de arquitetura.
```

No Codex:

```text
$comecando-um-projeto Quero começar (ou organizar) este projeto com você. Antes de escrever código, me faça as perguntas em rondas, confirme comigo cada resposta e deixe escritos o documento do projeto, o AGENTS.md, o primeiro plano e as decisões de arquitetura.
```

## Para quem contribui

Ative os hooks depois de clonar:

```bash
git config core.hooksPath .githooks
```

O `pre-commit` recusa commits com e-mail que não seja o noreply do GitHub, com um nome de autor da lista negra, com AGENTS.md acima de 60 linhas e com dado pessoal ou identificador em `projetos/` (o teste lê o que está preparado).
Ele também procura nomes e dados sensíveis numa lista que fica **fora** do repositório
(`git config morg.listaNegra <arquivo>`); sem essa lista, só avisa. No GitHub, o `gitleaks` procura segredos em todo push.
O workflow `links` confere os links externos dos `.md` uma vez por semana e em cada mudança de `.md`: um vermelho dele quer dizer que um site não respondeu, e não que um teste quebrou. Os links relativos e as fontes são conferidos pela suíte local, sem rede. O job `npm-audit` do workflow `segurança` audita o lockfile do exemplo TypeScript: um vermelho só dele quer dizer que uma dependência tem um aviso alto ou crítico (ou que o registro do npm não respondeu), e não que um teste quebrou.

Achou um problema numa regra, tem uma sugestão ou uma correção de fonte? Entre pelos formulários do [New issue](https://github.com/Carlobks/Morg-laws/issues/new/choose): os formulários desses três casos pedem a prova. Problema de segurança não vai numa issue, que é pública: use o aviso privado, como diz a [política de segurança](https://github.com/Carlobks/Morg-laws/blob/main/.github/SECURITY.md). Numa PR, siga a lista do modelo que aparece no corpo dela.

Mudou um modelo? Rode os testes antes de commitar (o CI roda os mesmos em todo push). Precisam do Python, do Node da
versão em `tests/exemplo-ts/.nvmrc` e do npm; o script roda o `npm ci` do exemplo quando o lockfile muda:

```bash
pip install coverage ruff pyyaml
sh scripts/testar.sh
```

## Licença

Texto sob [CC BY 4.0](LICENSE): pode copiar e adaptar, citando a origem.
