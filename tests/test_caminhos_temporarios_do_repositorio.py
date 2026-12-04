"""Os testes do próprio Morg-laws não escrevem em caminhos temporários fixos: roda o modelo
modelos/testes/test_caminhos_temporarios.py contra este repositório (hoje sem nenhum; os antigos, se houvesse, iriam
para tests/linhas-de-base/caminhos-temporarios-fixos.json, pelo motor modelos/testes/linha_de_base.py). O detector
roda aqui no processo, para o modelo contar na cobertura."""

import sys
import types
import unittest
from unittest import mock

from carregar_modelos import PASTA_TESTES_MODELO, RAIZ, carregar, correr_como_script

# O modelo importa RAIZ de carregar_por_caminho (e o motor linha_de_base); aqui a raiz é a deste repositório.
sys.modules["carregar_por_caminho"] = types.SimpleNamespace(RAIZ=RAIZ)
MOTOR = sys.modules["linha_de_base"] = carregar(PASTA_TESTES_MODELO / "linha_de_base.py", "linha_de_base")
modelo = carregar(PASTA_TESTES_MODELO / "test_caminhos_temporarios.py", "test_caminhos_temporarios_modelo")
del sys.modules["carregar_por_caminho"], sys.modules["linha_de_base"]


class DetectorNoMorgLaws(modelo.DetectorDeCaminhosFixos):
    """Os exemplos do modelo, mais os casos que este repositório tem."""

    def test_o_comando_citado_num_teste_do_hook_nao_e_caminho(self):
        # tests/test_bloquear_segredos.py cita um comando que copia um segredo para a pasta temporária.
        self.assertEqual(modelo.caminhos_temporarios_fixos("comandos = ['cp .env /tmp/x']\n"), [])

    def test_o_valor_entre_aspas_depois_do_igual_tambem_conta(self):
        fonte = f"args = ['{modelo.OPCAO_DO_PYTEST}\"/tmp/x\"', '{modelo.OPCAO_DO_PYTEST}\"$(mktemp -d)\"']\n"
        self.assertEqual(modelo.caminhos_temporarios_fixos(fonte), [(1, modelo.BASETEMP_COM_CAMINHO_FIXO)])


class CaminhosDoMorgLaws(modelo.CaminhosTemporariosFixos):
    """As três verificações da linha de base, aplicadas aos testes deste repositório."""

    def test_o_proprio_repositorio_nao_tem_nenhum(self):
        self.assertEqual(self.medir(), {})

    def test_a_folga_so_julga_os_arquivos_de_teste(self):
        self.assertEqual([self.julga(c, "caminhosFixos") for c in ("tests/x.py", "src/y.py")], [True, False])

    def test_rodado_como_script_os_testes_do_modelo_passam(self):
        # Como o projeto o roda (`python tests/test_caminhos_temporarios.py`), mas no processo, para contar na cobertura.
        dependencias = {"carregar_por_caminho": types.SimpleNamespace(RAIZ=RAIZ),
                        "linha_de_base": MOTOR}
        # O filtro -k da corrida de fora fica no carregador comum do unittest; o modelo rodaria filtrado por ele.
        with mock.patch.dict(sys.modules, dependencias), \
                mock.patch.object(unittest.defaultTestLoader, "testNamePatterns", None):
            codigo, _, erro = correr_como_script(PASTA_TESTES_MODELO / "test_caminhos_temporarios.py", b"")
        self.assertEqual(codigo, False, erro)
        self.assertIn("OK", erro)


del modelo.DetectorDeCaminhosFixos, modelo.CaminhosTemporariosFixos  # senão o unittest as roda uma segunda vez

if __name__ == "__main__":
    unittest.main()
