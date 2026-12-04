"""Acusa as cópias instaladas das skills do Morg-laws que ficaram atrás de `skills/`.

A skill que o agente lê é a cópia instalada (`npx skills add`), não a do repositório: uma edição em `skills/` só vale
depois de reinstalar. Este script compara cada skill copiada com a de `skills/` (nome igual, mesmos arquivos, mesmo
conteúdo) e diz o caminho e o nome da que difere. Só lê; nunca corrige.

Sem argumentos confere o `skills/` deste repositório contra `~/.claude/skills`, `~/.agents/skills` e a `.claude/skills`
de cada projeto em `~/Projetos` e `~/Projects`. Com argumentos: o primeiro é o `skills/` de referência e os outros são
as pastas de cópias.
Modo padrão: imprime uma linha por cópia atrasada e sai com 1. Com `--aviso` (hook SessionStart): nunca falha, e o
aviso vai para o contexto do agente.
Uma skill do projeto que o repositório não tem, e uma skill do repositório que o projeto não instalou, não contam.
"""

import json
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
PASTAS_DA_CASA = (".claude/skills", ".agents/skills")
PASTAS_DOS_PROJETOS = ("Projetos", "Projects")
TEXTO_DO_AVISO = ("Cópia de skill atrasada em relação a skills/ do Morg-laws (o agente lê a cópia, não o repositório):"
                  "\n{linhas}\nReinstale com `npx skills add Carlobks/Morg-laws -a claude-code --copy -y -s <skill>` "
                  "(com `-g` para a global), depois de perguntar ao dono.")


def arquivos_da_skill(pasta):
    """{caminho relativo: conteúdo em bytes} de cada arquivo da skill."""
    return {arquivo.relative_to(pasta).as_posix(): arquivo.read_bytes()
            for arquivo in sorted(pasta.rglob("*")) if arquivo.is_file() and "__pycache__" not in arquivo.parts}


def pastas_de_copias(casa):
    """As pastas de cópias que existem sob `casa`: a global, a dos outros agentes e a de cada projeto."""
    candidatas = [casa / pasta for pasta in PASTAS_DA_CASA]
    for projetos in PASTAS_DOS_PROJETOS:
        candidatas += sorted((casa / projetos).glob("*/.claude/skills"))
    return [pasta for pasta in candidatas if pasta.is_dir()]


def acusacoes(skills_do_repositorio, pastas):
    """Uma linha por skill copiada que difere da do repositório, com o caminho dela."""
    linhas = []
    for pasta in pastas:
        for skill in sorted(path for path in Path(skills_do_repositorio).iterdir() if (pasta / path.name).is_dir()):
            if arquivos_da_skill(skill) != arquivos_da_skill(pasta / skill.name):
                linhas.append(f"ATRASADA: {pasta / skill.name} (a skill {skill.name} difere de skills/{skill.name})")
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
