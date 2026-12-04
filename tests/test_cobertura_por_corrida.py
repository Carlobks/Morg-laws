"""O scripts/testar.sh grava os dados do coverage numa pasta só daquela corrida (skill testes-e-provas, seção «Testes
isolados e paralelos»). Com o `.coverage` fixo na raiz, duas sessões que rodam o script ao mesmo tempo na mesma pasta
sobrescrevem os dados uma da outra (vermelho falso); com o `-p` sozinho, o `report` de uma junta os dados da outra
(verde falso). Medido nos ensaios 1 e 2 de pesquisas/2026-12-02-testes-isolados-e-paralelos.md."""

import re
import unittest

from carregar_modelos import RAIZ

TESTAR = RAIZ / "scripts" / "testar.sh"


def erros_da_cobertura_por_corrida(texto):
    """O que falta no script para cada corrida ter o seu COVERAGE_FILE, apagado no fim."""
    pasta = re.search(r"^(\w+)=\$\(mktemp -d\)", texto, re.MULTILINE)
    exporta = pasta and re.search(rf'^export COVERAGE_FILE="\${pasta.group(1)}/', texto, re.MULTILINE)
    apaga = pasta and re.search(rf"""^trap 'rm -rf "\${pasta.group(1)}"' EXIT""", texto, re.MULTILINE)
    primeira_medicao = texto.find("coverage run")
    erros = [] if pasta else ["falta a pasta da corrida: <nome>=$(mktemp -d)"]
    erros += [] if not pasta or exporta else ['falta export COVERAGE_FILE="$<pasta>/…"']
    erros += [] if not pasta or apaga else ["falta o trap que apaga a pasta no fim"]
    if exporta and exporta.start() > primeira_medicao:
        erros.append("o COVERAGE_FILE tem de vir antes do primeiro coverage run")
    erros += ["o -p sozinho junta os dados de outra corrida"] if re.search(r"coverage run[^\n]* -p\b", texto) else []
    return erros


class CoberturaPorCorrida(unittest.TestCase):

    def test_o_testar_sh_grava_a_cobertura_numa_pasta_da_corrida(self):
        self.assertEqual(erros_da_cobertura_por_corrida(TESTAR.read_text(encoding="utf-8")), [])

    def test_o_detector_pega_o_coverage_fixo_e_o_p_sozinho(self):
        fixo = 'py -m coverage run -m unittest\n'
        tarde = 'p=$(mktemp -d)\ntrap \'rm -rf "$p"\' EXIT\npy -m coverage run x\nexport COVERAGE_FILE="$p/.coverage"\n'
        sem_trap = 'p=$(mktemp -d)\nexport COVERAGE_FILE="$p/.coverage"\npy -m coverage run -p x\n'
        self.assertEqual(erros_da_cobertura_por_corrida(fixo), ["falta a pasta da corrida: <nome>=$(mktemp -d)"])
        self.assertEqual(erros_da_cobertura_por_corrida(tarde),
                         ["o COVERAGE_FILE tem de vir antes do primeiro coverage run"])
        self.assertEqual(erros_da_cobertura_por_corrida(sem_trap),
                         ["falta o trap que apaga a pasta no fim", "o -p sozinho junta os dados de outra corrida"])


if __name__ == "__main__":
    unittest.main()
