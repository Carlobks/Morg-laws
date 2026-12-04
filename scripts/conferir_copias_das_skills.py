"""Acusa as cópias instaladas das skills do Morg-laws que ficaram atrás de `skills/`.

A skill que o agente lê é a cópia instalada (`npx skills add`), não a do repositório: uma edição em `skills/` só vale
depois de reinstalar. Este script compara cada skill copiada com a de `skills/` (nome igual, mesmos arquivos, mesmo
conteúdo) e diz o caminho e o nome da que difere. Só lê; nunca corrige.

Sem argumentos confere o `skills/` deste repositório contra `~/.claude/skills`, `~/.agents/skills` e a `.claude/skills`
de cada projeto em `~/Projetos` e `~/Projects`. Com argumentos: o primeiro é o `skills/` de referência e os outros são
as pastas de cópias.
Modo padrão: imprime uma linha por cópia atrasada e sai com 1. Com `--aviso` (hook SessionStart): nunca falha, e o
aviso vai para o contexto do agente.
Uma skill do projeto que o repositório não tem (inclusive uma apagada de `skills/` e ainda instalada), e uma skill do
repositório que o projeto não instalou, não contam. Compara com a árvore de trabalho de `skills/`, não com o GitHub:
uma edição local sem push aparece como atrasada, e a reinstalação (que puxa do GitHub) só a apaga depois do push.
Arquivo ou pasta que não abre, e link quebrado, saem como `ilegível` e `link quebrado`, sem derrubar o script.
"""

import json
import os
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
PASTAS_DA_CASA = (".claude/skills", ".agents/skills")
PASTAS_DOS_PROJETOS = ("Projetos", "Projects")
TEXTO_DO_AVISO = ("Cópia de skill que difere de skills/ do Morg-laws (o agente lê a cópia, não o repositório):"
                  "\n{linhas}\nCada linha traz o comando da sua pasta (sem `-g`, rode-o na raiz do projeto); "
                  "pergunte ao dono antes de reinstalar. `-a claude-code` só grava em .claude/skills; a pasta "
                  ".agents/skills é a dos outros agentes (o `npx skills list -g` mostra o Codex nela).")


def _levantar(erro):
    raise erro


def arquivos_da_skill(pasta):
    """{caminho relativo: conteúdo em bytes} de cada arquivo, seguindo links de pasta; OSError se algo não abre."""
    encontrados = {}
    for raiz, subpastas, nomes in os.walk(pasta, followlinks=True, onerror=_levantar):
        subpastas[:] = [subpasta for subpasta in subpastas if subpasta != "__pycache__"]
        for nome in nomes:
            arquivo = Path(raiz) / nome
            encontrados[arquivo.relative_to(pasta).as_posix()] = arquivo.read_bytes()
    return encontrados


def comando_de_reinstalar(pasta, skill, casa):
    """O `npx skills add` que reinstala a skill nesta pasta: global se ela está direto na casa, e o agente da pasta."""
    agente = "codex" if pasta.parent.name == ".agents" else "claude-code"
    escopo = " -g" if pasta.parent.parent == casa else ""
    return f"npx skills add Carlobks/Morg-laws{escopo} -a {agente} --copy -y -s {skill}"


def motivo_do_atraso(skill, copia):
    """Por que a cópia não serve (`difere`, `ilegível`, `link quebrado`), ou None se é igual à skill do repositório."""
    if copia.is_symlink() and not copia.exists():
        return "link quebrado"
    try:
        igual = arquivos_da_skill(skill) == arquivos_da_skill(copia)
    except OSError:
        return "ilegível"
    return None if igual else "difere"


def pastas_de_copias(casa):
    """As pastas de cópias que existem sob `casa`: a global, a dos outros agentes e a de cada projeto."""
    candidatas = [casa / pasta for pasta in PASTAS_DA_CASA]
    for projetos in PASTAS_DOS_PROJETOS:
        candidatas += sorted((casa / projetos).glob("*/.claude/skills"))
    return [pasta for pasta in candidatas if pasta.is_dir()]


def acusacoes(skills_do_repositorio, pastas, casa=None):
    """Uma linha por skill copiada que não serve, com o caminho, o motivo e o comando para reinstalar."""
    casa = casa or Path.home()
    linhas = []
    for pasta in pastas:
        for skill in sorted(Path(skills_do_repositorio).iterdir()):
            copia = pasta / skill.name
            motivo = motivo_do_atraso(skill, copia) if copia.is_dir() or copia.is_symlink() else None
            if motivo:
                comando = comando_de_reinstalar(pasta, skill.name, casa)
                linhas.append(f"ATRASADA: {copia} ({skill.name}: {motivo} em relação a skills/) -> {comando}")
    return linhas


def aviso_para_o_agente(linhas):
    """O JSON do SessionStart que põe o aviso no contexto do agente."""
    texto = TEXTO_DO_AVISO.format(linhas="\n".join(linhas))
    return {"hookSpecificOutput": {"hookEventName": "SessionStart", "additionalContext": texto}}


def main(argv):
    avisar = "--aviso" in argv
    caminhos = [Path(argumento) for argumento in argv if argumento != "--aviso"]
    skills = caminhos[0] if caminhos else RAIZ / "skills"
    linhas = acusacoes(skills, caminhos[1:] if caminhos else pastas_de_copias(Path.home()))
    if avisar and linhas:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stdout.write(json.dumps(aviso_para_o_agente(linhas), ensure_ascii=False) + "\n")
    elif linhas:
        print("\n".join(linhas))
    return 0 if avisar or not linhas else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
