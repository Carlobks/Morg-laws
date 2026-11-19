"""O teste-modelo `modelos/testes/test_estado_das_skills.py`, provado aqui com textos inventados:

- a tabela «Skills deste projeto» do AGENTS.md e o `skillOverrides` do `.claude/settings.json` dizem o mesmo; uma skill
  sem linha e sem entrada é `on`;
- cada linha tem um estado conhecido, o motivo e quando rever, e a skill aparece uma vez só;
- o molde AGENTS.md e o settings.json modelo, juntos, passam.
No projeto de exemplo (`test_exemplo_com_os_modelos.py`) ele roda como roda num projeto, com o pulo e a falha.
"""

import json
import sys
import types
import unittest

from carregar_modelos import MODELOS, PASTA_TESTES_MODELO, RAIZ, carregar
from leitura_do_repositorio import ler

# O modelo importa RAIZ de carregar_por_caminho; aqui a raiz é a deste repositório.
sys.modules["carregar_por_caminho"] = types.SimpleNamespace(RAIZ=RAIZ)
MODELO = carregar(PASTA_TESTES_MODELO / "test_estado_das_skills.py", "test_estado_das_skills_modelo")
del sys.modules["carregar_por_caminho"]

CABECA = "# Regras\n\n## Skills deste projeto\n\n| Skill | Estado | Motivo | Quando rever |\n|---|---|---|---|\n"
LINHA = "| `exemplo-a` | `name-only` | de ocasião | ao mudar as regras |\n"
FIM = "\n## Outra seção\n\n| `exemplo-b` | `off` | fora da tabela | nunca |\n"


def regras(*linhas):
    return CABECA + "".join(linhas) + FIM


class EstadoDasSkillsDoMolde(unittest.TestCase):
    def assertErro(self, texto, overrides, trecho):
        erros = MODELO.erros_dos_estados(texto, overrides)
        self.assertTrue(any(trecho in erro for erro in erros), f"esperava «{trecho}» em {erros}")

    def test_o_molde_e_o_settings_modelo_passam(self):
        settings = json.loads(ler(MODELOS / "claude" / "settings.json"))
        self.assertEqual([], MODELO.erros_dos_estados(ler(MODELOS / "documentos" / "AGENTS.md"),
                                                       settings.get("skillOverrides", {})))

    def test_a_tabela_igual_ao_settings_passa(self):
        self.assertEqual([], MODELO.erros_dos_estados(regras(LINHA), {"exemplo-a": "name-only"}))

    def test_on_na_tabela_e_sem_entrada_passa(self):
        linha = "| `exemplo-a` | `on` | voltou a ser usada | daqui a um mês |\n"
        self.assertEqual([], MODELO.erros_dos_estados(regras(linha), {}))

    def test_estado_diferente_reprova(self):
        self.assertErro(regras(LINHA), {"exemplo-a": "off"}, "exemplo-a: na tabela «name-only», no skillOverrides «off»")

    def test_entrada_no_settings_sem_linha_na_tabela_reprova(self):
        self.assertErro(regras(LINHA), {"exemplo-a": "name-only", "exemplo-b": "off"},
                        "exemplo-b: no skillOverrides («off») e fora da tabela")

    def test_linha_na_tabela_sem_entrada_no_settings_reprova(self):
        self.assertErro(regras(LINHA), {}, "exemplo-a: na tabela «name-only», no skillOverrides «on»")

    def test_estado_desconhecido_reprova(self):
        linha = LINHA.replace("`name-only`", "`desligada`")
        self.assertErro(regras(linha), {"exemplo-a": "desligada"}, "exemplo-a: estado «desligada» desconhecido")

    def test_linha_sem_motivo_reprova(self):
        self.assertErro(regras(LINHA.replace("de ocasião", " ")), {"exemplo-a": "name-only"}, "exemplo-a: falta o motivo")

    def test_linha_sem_quando_rever_reprova(self):
        self.assertErro(regras(LINHA.replace("ao mudar as regras", " ")), {"exemplo-a": "name-only"},
                        "exemplo-a: falta quando rever")

    def test_linha_fora_do_formato_reprova(self):
        self.assertErro(regras("| `exemplo-a` | `name-only` |\n"), {"exemplo-a": "name-only"},
                        "linha da tabela fora do formato")

    def test_skill_repetida_reprova(self):
        self.assertErro(regras(LINHA, LINHA), {"exemplo-a": "name-only"}, "exemplo-a: duas linhas na tabela")

    def test_skill_overrides_que_nao_e_um_mapa_reprova(self):
        self.assertErro(regras(LINHA), ["exemplo-a"], "o skillOverrides não é um mapa")

    def test_sem_a_secao_e_com_entradas_reprova(self):
        self.assertErro("# Regras\n", {"exemplo-a": "off"}, "exemplo-a: no skillOverrides («off») e fora da tabela")

    def test_o_que_conferir_sem_a_secao_e_sem_entradas_e_nada(self):
        self.assertFalse(MODELO.ha_o_que_conferir("# Regras\n", {}))
        self.assertTrue(MODELO.ha_o_que_conferir(regras(), {}))
        self.assertTrue(MODELO.ha_o_que_conferir("# Regras\n", {"exemplo-a": "off"}))


if __name__ == "__main__":
    unittest.main()
