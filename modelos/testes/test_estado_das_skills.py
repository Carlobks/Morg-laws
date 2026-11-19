"""As skills desligadas estão às claras: a tabela do arquivo de regras e o `.claude/settings.json` dizem o mesmo (Morg-laws).

- A seção «Skills deste projeto» do AGENTS.md tem uma linha por skill que não está ligada por inteiro:
  `| <skill> | <estado> | <motivo> | <quando rever> |`, com o estado entre `on`, `name-only`, `user-invocable-only` e
  `off`, o motivo e quando rever escritos, e cada skill uma vez só.
- O `skillOverrides` do `.claude/settings.json` tem a mesma skill com o mesmo estado. Sem linha e sem entrada, a skill
  é `on`, o padrão do Claude Code. Uma entrada sem linha reprova: uma skill desligada às escondidas faz o agente não a
  achar, e ninguém sabe por quê.
- O `.claude/settings.local.json`, onde o menu `/skills` grava, é de cada pessoa e não se confere aqui.
- Sem a seção e sem `skillOverrides`, o teste pula e diz por quê.
Instalar: copiar para `tests/` do projeto, ao lado do `carregar_por_caminho.py`, e ajustar o bloco abaixo.
"""

import json
import unittest

from carregar_por_caminho import RAIZ

# Ajuste ao projeto.
REGRAS_COM_OS_ESTADOS = RAIZ / "AGENTS.md"
SETTINGS_COM_OS_ESTADOS = RAIZ / ".claude" / "settings.json"
SECAO_DOS_ESTADOS = "## Skills deste projeto"

ESTADOS_DAS_SKILLS = ("on", "name-only", "user-invocable-only", "off")  # os do `skillOverrides` (documentação das skills)


def linhas_da_tabela_dos_estados(texto):
    """As linhas de tabela da seção, sem o cabeçalho e o separador; vazio se o texto não tem a seção."""
    partes = texto.split(SECAO_DOS_ESTADOS + "\n")
    secao = partes[1].split("\n## ")[0] if len(partes) > 1 else ""
    linhas = [linha.strip() for linha in secao.splitlines() if linha.strip().startswith("|")]
    return linhas[2:]


def ler_a_tabela(texto):
    """({skill: (estado, motivo, quando rever)}, erros de forma) da tabela da seção."""
    tabela, erros = {}, []
    for linha in linhas_da_tabela_dos_estados(texto):
        colunas = [coluna.strip().strip("`") for coluna in linha.strip("|").split("|")]
        if len(colunas) != 4:
            erros.append(f"linha da tabela fora do formato (skill, estado, motivo, quando rever): {linha}")
            continue
        skill, estado, motivo, quando = colunas
        erros += [f"{skill}: duas linhas na tabela"] * (skill in tabela)
        erros += [f"{skill}: falta o motivo"] * (not motivo) + [f"{skill}: falta quando rever"] * (not quando)
        tabela[skill] = estado
    return tabela, erros


def erros_dos_estados(texto, overrides):
    """Uma mensagem por diferença entre a tabela (`texto` do arquivo de regras) e o `skillOverrides`."""
    if not isinstance(overrides, dict):
        return ["o skillOverrides não é um mapa de skill para estado"]
    tabela, erros = ler_a_tabela(texto)
    for skill in sorted(set(tabela) | set(overrides)):
        na_tabela, no_settings = tabela.get(skill), overrides.get(skill, "on")
        for estado in {na_tabela or "on", no_settings} - set(ESTADOS_DAS_SKILLS):
            erros.append(f"{skill}: estado «{estado}» desconhecido; use {', '.join(ESTADOS_DAS_SKILLS)}")
        if na_tabela is None and no_settings != "on":
            erros.append(f"{skill}: no skillOverrides («{no_settings}») e fora da tabela «Skills deste projeto»")
        elif na_tabela is not None and na_tabela != no_settings:
            erros.append(f"{skill}: na tabela «{na_tabela}», no skillOverrides «{no_settings}»")
    return erros


def ha_o_que_conferir(texto, overrides):
    return SECAO_DOS_ESTADOS + "\n" in texto or bool(overrides)


class EstadoDasSkills(unittest.TestCase):

    def test_a_tabela_e_o_settings_dizem_o_mesmo(self):
        texto = REGRAS_COM_OS_ESTADOS.read_text(encoding="utf-8")
        lido = SETTINGS_COM_OS_ESTADOS.read_text(encoding="utf-8") if SETTINGS_COM_OS_ESTADOS.is_file() else "{}"
        settings = json.loads(lido)
        overrides = settings.get("skillOverrides", {})
        if not ha_o_que_conferir(texto, overrides):
            self.skipTest(f"sem a seção «{SECAO_DOS_ESTADOS[3:]}» e sem skillOverrides: todas as skills estão ligadas")
        self.assertEqual(erros_dos_estados(texto, overrides), [],
                         "a tabela «Skills deste projeto» e o skillOverrides do settings.json divergem")


if __name__ == "__main__":
    unittest.main()
