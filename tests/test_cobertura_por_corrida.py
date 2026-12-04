"""O scripts/testar.sh grava os dados do coverage numa pasta só daquela corrida (skill testes-e-provas, seção «Testes
isolados e paralelos»). Com o `.coverage` fixo na raiz, duas sessões que rodam o script ao mesmo tempo na mesma pasta
sobrescrevem os dados uma da outra (vermelho falso); com o `-p` sozinho, o `report` de uma junta os dados da outra
(verde falso). Medido nos ensaios 1 e 2 de pesquisas/2026-12-02-testes-isolados-e-paralelos.md."""

import os
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path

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


PY_FALSO = """#!/bin/sh
# Faz de Python: o -c da versão roda de verdade, no Python do teste, com a versão trocada pela de VERSAO_FALSA; no
# coverage run, anota a pasta do COVERAGE_FILE e demora um pouco.
[ "$1" = "-c" ] && exec "$PY_DO_TESTE" -c "import sys; sys.version_info = tuple(map(int, '$VERSAO_FALSA'.split('.'))); $2"
if [ "$3" = "run" ]; then
  echo "$COVERAGE_FILE" >> "$ANOTACOES"
  : > "$COVERAGE_FILE"
  sleep 1
fi
exit 0
"""


class ArvoreDeTestar:
    """Uma árvore mínima com o scripts/testar.sh (texto dado) e um Python falso, para rodar o script de verdade."""

    def __init__(self, caso, texto):
        self.raiz = Path(caso.enterContext(tempfile.TemporaryDirectory(prefix="morg-testar-")))
        (self.raiz / "scripts").mkdir()
        (self.raiz / "scripts" / "testar.sh").write_text(texto, encoding="utf-8")
        exemplo = self.raiz / "tests" / "exemplo-ts"
        (exemplo / "node_modules").mkdir(parents=True)
        (exemplo / ".nvmrc").write_text("20.0.0\n", encoding="utf-8")
        (exemplo / "package-lock.json").write_text("{}", encoding="utf-8")
        (exemplo / "node_modules" / ".package-lock.json").write_text("{}", encoding="utf-8")
        agora = time.time()
        os.utime(exemplo / "package-lock.json", (agora - 10, agora - 10))
        self.py = self.raiz / "py-falso"
        self.py.write_text(PY_FALSO, encoding="utf-8")
        self.py.chmod(0o755)
        self.anotacoes = self.raiz / "anotacoes.txt"
        caso.addCleanup(self.apagar_as_pastas_anotadas)

    def apagar_as_pastas_anotadas(self):
        """O que o script não apagou (o script errado, ou um teste que falhou no meio) não fica em /tmp."""
        for pasta in self.pastas_anotadas():
            shutil.rmtree(pasta, ignore_errors=True)

    def comecar(self, versao_falsa="3.12"):
        ambiente = dict(os.environ, MORG_PY=str(self.py), ANOTACOES=str(self.anotacoes), VERSAO_FALSA=versao_falsa,
                        PY_DO_TESTE=sys.executable)
        return subprocess.Popen(["sh", str(self.raiz / "scripts" / "testar.sh")], env=ambiente,
                                stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)

    def pastas_anotadas(self):
        if not self.anotacoes.exists():
            return []
        return [Path(linha).parent for linha in self.anotacoes.read_text(encoding="utf-8").split()]

    def esperar_a_primeira_pasta(self):
        for _ in range(100):
            if self.pastas_anotadas():
                return self.pastas_anotadas()[0]
            time.sleep(0.05)
        raise AssertionError("o script não chegou ao coverage run")


class CoberturaPorCorridaRodando(unittest.TestCase):
    """Roda o testar.sh de verdade, com o Python falso: o texto certo não basta, o comportamento tem de estar certo."""

    def setUp(self):
        self.texto = TESTAR.read_text(encoding="utf-8")

    def test_duas_corridas_ao_mesmo_tempo_usam_pastas_diferentes_e_apagam_no_fim(self):
        arvore = ArvoreDeTestar(self, self.texto)
        corridas = [arvore.comecar(), arvore.comecar()]
        saidas = [corrida.communicate()[0] for corrida in corridas]
        pastas = arvore.pastas_anotadas()
        self.assertEqual([corrida.returncode for corrida in corridas], [0, 0], saidas)
        self.assertEqual(len(pastas), 2)
        self.assertNotEqual(pastas[0], pastas[1])
        self.assertEqual([pasta.exists() for pasta in pastas], [False, False])

    def test_o_sigterm_no_meio_da_corrida_apaga_a_pasta(self):
        arvore = ArvoreDeTestar(self, self.texto)
        corrida = arvore.comecar()
        pasta = arvore.esperar_a_primeira_pasta()
        self.assertTrue(pasta.exists())
        corrida.send_signal(signal.SIGTERM)
        corrida.communicate()
        self.assertEqual(corrida.returncode, 1)
        self.assertFalse(pasta.exists())

    def test_sem_o_trap_a_pasta_sobra_e_o_teste_pega(self):
        sem_trap = self.texto.replace("trap 'rm -rf \"$pasta_da_cobertura\"' EXIT\n", "")
        self.assertNotEqual(sem_trap, self.texto)
        arvore = ArvoreDeTestar(self, sem_trap)
        arvore.comecar().communicate()
        sobra = arvore.pastas_anotadas()[0]
        self.assertTrue(sobra.exists())
        shutil.rmtree(sobra)

    def test_um_python_anterior_ao_3_11_para_antes_de_tudo_com_a_mensagem(self):
        arvore = ArvoreDeTestar(self, self.texto)
        corrida = arvore.comecar(versao_falsa="3.10")
        saida = corrida.communicate()[0]
        self.assertEqual(corrida.returncode, 1)
        self.assertIn("Python 3.11", saida)
        self.assertEqual(arvore.pastas_anotadas(), [])

    def test_o_3_11_justo_e_o_3_12_passam_pela_conta_da_versao(self):
        # A conta roda de verdade, com a versão trocada: `< (3, 10)`, `<= (3, 11)` ou `exit(0)` no script não passam.
        for versao in ("3.11", "3.12"):
            with self.subTest(versao=versao):
                corrida = ArvoreDeTestar(self, self.texto).comecar(versao_falsa=versao)
                saida = corrida.communicate()[0]
                self.assertEqual(corrida.returncode, 0, saida)


if __name__ == "__main__":
    unittest.main()
