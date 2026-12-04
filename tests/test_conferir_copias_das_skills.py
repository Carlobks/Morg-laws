"""A conferência das cópias instaladas (`scripts/conferir_copias_das_skills.py`): compara cada skill copiada com a de
`skills/` e acusa a que ficou atrás, com o caminho e o nome. Tudo roda em pastas temporárias (só o teste do script sem argumentos lê a casa real, e só lê).
"""

import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from carregar_modelos import RAIZ, carregar, correr_como_script

SCRIPT = RAIZ / "scripts" / "conferir_copias_das_skills.py"
ccs = carregar(SCRIPT, "conferir_copias_das_skills")
CONFIGURACAO = RAIZ / ".claude" / "settings.json"


def escrever(pasta, nome, texto):
    caminho = Path(pasta) / nome
    caminho.parent.mkdir(parents=True, exist_ok=True)
    caminho.write_text(texto, encoding="utf-8")


class ConferenciaDasCopias(unittest.TestCase):

    def setUp(self):
        self.base = Path(self.enterContext(tempfile.TemporaryDirectory()))
        self.repositorio = self.base / "skills"
        self.copias = self.base / ".claude" / "skills"
        for pasta in (self.repositorio, self.copias):
            escrever(pasta, "uma/SKILL.md", "versão nova\n")
            escrever(pasta, "uma/evals/caso.json", "{}\n")

    def acusadas(self, *pastas):
        return ccs.acusacoes(self.repositorio, list(pastas or [self.copias]))

    def test_copia_igual_nao_e_acusada(self):
        self.assertEqual([], self.acusadas())

    def test_texto_diferente_acusa_com_o_caminho_e_a_skill(self):
        escrever(self.copias, "uma/SKILL.md", "versão velha\n")
        [linha] = self.acusadas()
        self.assertIn(str(self.copias / "uma"), linha)
        self.assertIn("uma", linha)
        self.assertIn("ATRASADA", linha)

    def test_arquivo_que_falta_ou_sobra_acusa(self):
        (self.copias / "uma" / "evals" / "caso.json").unlink()
        self.assertEqual(1, len(self.acusadas()))
        escrever(self.copias, "uma/evals/caso.json", "{}\n")
        escrever(self.copias, "uma/sobra.md", "x\n")
        self.assertEqual(1, len(self.acusadas()))

    def test_skill_alheia_e_skill_que_nao_esta_na_copia_nao_sao_acusadas(self):
        escrever(self.copias, "so-do-projeto/SKILL.md", "outra origem\n")
        escrever(self.repositorio, "nao-instalada/SKILL.md", "o projeto escolheu não instalar\n")
        self.assertEqual([], self.acusadas())

    def test_pasta_que_nao_existe_e_pulada(self):
        self.assertEqual([], self.acusadas(self.base / "nao-existe"))

    def test_cada_pasta_acusa_a_sua_skill(self):
        outra = self.base / "projeto" / ".claude" / "skills"
        escrever(outra, "uma/SKILL.md", "versão velha\n")
        escrever(outra, "uma/evals/caso.json", "{}\n")
        linhas = self.acusadas(self.copias, outra)
        self.assertEqual(1, len(linhas))
        self.assertIn(str(outra / "uma"), linhas[0])

    def test_as_pastas_de_copias_da_casa(self):
        casa = self.base / "casa"
        existentes = [casa / ".claude" / "skills", casa / ".agents" / "skills",
                      casa / "Projetos" / "a" / ".claude" / "skills", casa / "Projects" / "b" / ".claude" / "skills"]
        for pasta in existentes:
            pasta.mkdir(parents=True)
        (casa / "Projetos" / "sem-skills").mkdir()
        self.assertEqual(sorted(existentes), sorted(ccs.pastas_de_copias(casa)))


class SaidaDoComando(unittest.TestCase):

    def setUp(self):
        base = Path(self.enterContext(tempfile.TemporaryDirectory()))
        self.repositorio, self.copias = base / "skills", base / "copias"
        escrever(self.repositorio, "uma/SKILL.md", "nova\n")
        escrever(self.copias, "uma/SKILL.md", "velha\n")

    def rodar(self, *argumentos):
        saida = io.TextIOWrapper(io.BytesIO(), encoding="utf-8")
        with redirect_stdout(saida):
            codigo = ccs.main([str(self.repositorio), str(self.copias), *argumentos])
        saida.flush()
        return codigo, saida.buffer.getvalue().decode("utf-8")

    def test_atrasada_sai_com_1_e_diz_qual(self):
        codigo, texto = self.rodar()
        self.assertEqual(1, codigo)
        self.assertIn(str(self.copias / "uma"), texto)

    def test_em_dia_sai_com_0_e_nao_diz_nada(self):
        escrever(self.copias, "uma/SKILL.md", "nova\n")
        self.assertEqual((0, ""), self.rodar())

    def test_aviso_sai_com_0_e_poe_o_texto_no_contexto_do_agente(self):
        codigo, texto = self.rodar("--aviso")
        self.assertEqual(0, codigo)
        saida = json.loads(texto)["hookSpecificOutput"]
        self.assertEqual("SessionStart", saida["hookEventName"])
        self.assertIn(str(self.copias / "uma"), saida["additionalContext"])
        self.assertIn("npx skills add", saida["additionalContext"])

    def test_aviso_com_tudo_em_dia_nao_escreve_nada(self):
        escrever(self.copias, "uma/SKILL.md", "nova\n")
        self.assertEqual((0, ""), self.rodar("--aviso"))

    def test_roda_como_script_e_sem_argumentos_usa_o_repositorio_e_a_casa(self):
        codigo, _, _ = correr_como_script(SCRIPT, b"", [str(self.repositorio), str(self.copias)])
        self.assertEqual(1, codigo)
        codigo, _, _ = correr_como_script(SCRIPT, b"", ["--aviso"])
        self.assertEqual(0, codigo)


class LigacaoNoRepositorio(unittest.TestCase):

    def test_o_hook_do_inicio_da_sessao_chama_o_script_e_nunca_bloqueia(self):
        grupos = json.loads(CONFIGURACAO.read_text(encoding="utf-8"))["hooks"]["SessionStart"]
        hooks = [hook for grupo in grupos for hook in grupo["hooks"]]
        [hook] = [hook for hook in hooks if "conferir_copias_das_skills.py" in hook["command"]]
        self.assertEqual("continue", hook["onFailure"])
        self.assertIn("--aviso", hook["command"])
        self.assertIn(' -I "', hook["command"], "Python sempre isolado")

    def test_o_testar_sh_roda_a_conferencia(self):
        texto = (RAIZ / "scripts" / "testar.sh").read_text(encoding="utf-8")
        self.assertIn("scripts/conferir_copias_das_skills.py", texto)


if __name__ == "__main__":
    unittest.main()
