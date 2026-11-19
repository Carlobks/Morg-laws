"""O comando da ortografia (`scripts/ortografia_do_manual.py`): a limpeza da prosa, a lista de palavras conhecidas, a leitura do
resultado do LanguageTool e a corrida. O programa em si nunca corre aqui: a chamada é simulada (mock), por isso a suíte não
depende de Java nem do LanguageTool."""

import contextlib
import importlib.util
import io
import json
import runpy
import shutil
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from carregar_modelos import RAIZ

SCRIPT = RAIZ / "scripts" / "ortografia_do_manual.py"
especificacao = importlib.util.spec_from_file_location("ortografia_do_manual", SCRIPT)
ortografia = importlib.util.module_from_spec(especificacao)
especificacao.loader.exec_module(ortografia)

MOLDE = '#let capitulos-novos = ("cap-01-x",)\n#let pecas-novas = ("prefacio", "como-ler")\n'


def alarme(texto, trecho, regra="MORFOLOGIK_RULE_PT_BR", mensagem="Possível erro.", sugestoes=("a", "b", "c", "d"), desde=0):
    offset = texto.index(trecho, desde)
    return {"offset": offset, "length": len(trecho), "rule": {"id": regra}, "message": mensagem,
            "replacements": [{"value": s} for s in sugestoes]}


class LimparAProsa(unittest.TestCase):

    def test_tira_o_que_nao_e_prosa_e_deixa_o_texto_dos_links(self):
        texto = ("# Título\n\nUm [link bom](https://example.com/x) com `codigo` e **negrito**.[^n] Veja https://example.org/y.\n\n"
                 "- item de lista\n1. outro item\n> citação\n| a | b |\n\n```pedido\nnão entra\n```\n\n"
                 "![Figura 1.1 · legenda](imagens/f.svg)\n\n<!--raw-typst #marca-de-par() -->\nFim *com ênfase*.\n\n"
                 "[^n]: A nota inteira.\n")
        limpo = ortografia.limpar_prosa(texto)
        for fora in ("#", "https", "não entra", "legenda", "raw-typst", "A nota", "[^", "**", "|", "```", "`"):
            self.assertNotIn(fora, limpo)
        for dentro in ("Título", "Um link bom com código e negrito.", "item de lista", "outro item", "citação", "Fim com ênfase."):
            self.assertIn(dentro, limpo)

    def test_junta_os_arquivos_e_diz_onde_cada_um_comeca(self):
        texto, inicios, nomes = ortografia.juntar({"a.md": "Um dois.\n", "b.md": "Três.\n"})
        self.assertEqual((nomes, inicios), (["a.md", "b.md"], [0, len("Um dois.\n\n")]))
        self.assertEqual(texto, "Um dois.\n\nTrês.\n\n")


class PalavrasConhecidas(unittest.TestCase):

    def setUp(self):
        self.raiz = Path(tempfile.mkdtemp(prefix="morg-orto-"))
        self.addCleanup(shutil.rmtree, self.raiz, ignore_errors=True)
        (self.raiz / "manual").mkdir()

    def test_sem_listas_so_a_lista_da_casa(self):
        palavras = ortografia.palavras_conhecidas(self.raiz)
        self.assertEqual(palavras, {p.lower() for p in ortografia.PALAVRAS_DA_CASA})

    def test_as_listas_de_nomes_e_os_termos_entram_inteiros_e_palavra_a_palavra(self):
        (self.raiz / "manual/nomes-citaveis.txt").write_text("# nota\nClaude Code\nMegazord\n", encoding="utf-8")
        (self.raiz / "manual/pessoas-citaveis.txt").write_text("Fabio Akita\n", encoding="utf-8")
        (self.raiz / "manual/termos-a-explicar.txt").write_text("vibe coding | programar pedindo à IA\nOmarchy | um Linux\n",
                                                                encoding="utf-8")
        palavras = ortografia.palavras_conhecidas(self.raiz)
        for esperada in ("claude code", "claude", "code", "megazord", "fabio akita", "fabio", "vibe coding", "vibe", "coding",
                         "omarchy", "cenora", "morg", "laws"):
            self.assertIn(esperada, palavras)
        self.assertNotIn("programar", palavras)


class LerOResultado(unittest.TestCase):

    TEXTO = "Os crusos e o Cenora.\n\nUm skills do do git.\n\n"
    INICIOS, NOMES = [0, 23], ["manual/prefacio.md", "manual/como-ler.md"]

    def alarmes(self, matches, conhecidas=frozenset({"cenora", "skill"})):
        return ortografia.alarmes_do_resultado(json.dumps({"matches": matches}), self.TEXTO, self.INICIOS, self.NOMES, conhecidas)

    def test_o_que_sobra_traz_arquivo_trecho_regra_mensagem_e_tres_sugestoes(self):
        saida = self.alarmes([alarme(self.TEXTO, "crusos", sugestoes=("cursos", "cruzos", "cruzes", "outro"))])
        esperado = ("manual/prefacio.md: «crusos» (MORFOLOGIK_RULE_PT_BR) — Possível erro. "
                    "Sugestões: cursos, cruzos, cruzes.")
        self.assertEqual(saida, [esperado])

    def test_a_palavra_conhecida_nao_conta_nem_no_plural_nem_com_outra_maiuscula(self):
        matches = [alarme(self.TEXTO, "Cenora"), alarme(self.TEXTO, "skills"), alarme(self.TEXTO, "crusos")]
        self.assertEqual(len(self.alarmes(matches)), 1)
        self.assertEqual(len(self.alarmes([alarme(self.TEXTO, "Cenora")], conhecidas=frozenset({"cenora"}))), 0)

    def test_so_o_dicionario_perdoa_as_outras_regras_valem_mesmo_com_a_palavra_conhecida(self):
        saida = self.alarmes([alarme(self.TEXTO, "do do", regra="PORTUGUESE_WORD_REPEAT_RULE", sugestoes=())])
        self.assertEqual(saida, ["manual/como-ler.md: «do do» (PORTUGUESE_WORD_REPEAT_RULE) — Possível erro."])
        mesma = self.alarmes([alarme(self.TEXTO, "Cenora", regra="DIACRITICS")])
        self.assertEqual(len(mesma), 1)

    def test_cada_alarme_diz_o_arquivo_de_onde_vem(self):
        saida = self.alarmes([alarme(self.TEXTO, "git")])
        self.assertTrue(saida[0].startswith("manual/como-ler.md: «git»"))

    def test_resultado_sem_alarmes(self):
        self.assertEqual(ortografia.alarmes_do_resultado("{}", "", [0], ["x"], set()), [])

    def test_a_linha_de_comando_liga_so_as_regras_da_lista(self):
        comando = ortografia.linha_de_comando()
        self.assertEqual(comando[:6], ["languagetool", "-l", "pt-BR", "--json", "-eo", "-e"])
        self.assertEqual(comando[6].split(","), list(ortografia.REGRAS))
        self.assertEqual(comando[-1], "-")


class AcorrerOComando(unittest.TestCase):

    def setUp(self):
        self.raiz = Path(tempfile.mkdtemp(prefix="morg-orto-"))
        self.addCleanup(shutil.rmtree, self.raiz, ignore_errors=True)
        (self.raiz / "manual").mkdir()
        (self.raiz / "manual/manual.typ").write_text(MOLDE, encoding="utf-8")
        (self.raiz / "manual/prefacio.md").write_text("# P\n\nOs crusos que segui.\n", encoding="utf-8")
        # o «como-ler» e o capítulo estão no molde mas não no disco: ficam de fora

    def corre(self):
        saida, erro = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(saida), contextlib.redirect_stderr(erro):
            codigo = ortografia.principal(self.raiz)
        return codigo, saida.getvalue(), erro.getvalue()

    def com_programa(self, resultado):
        return (mock.patch.object(ortografia.shutil, "which", return_value="/usr/bin/languagetool"),
                mock.patch.object(ortografia.subprocess, "run", return_value=resultado))

    def test_sem_o_languagetool_avisa_e_sai_com_0_sem_chamar_nada(self):
        with mock.patch.object(ortografia.shutil, "which", return_value=None), \
                mock.patch.object(ortografia.subprocess, "run") as correr:
            codigo, saida, erro = self.corre()
        self.assertEqual((codigo, saida), (0, ""))
        self.assertIn("AVISO", erro)
        correr.assert_not_called()

    def test_sem_alarmes_sai_com_0_e_chama_o_programa_com_o_texto_na_entrada(self):
        procurar, correr = self.com_programa(SimpleNamespace(returncode=0, stdout='{"matches": []}', stderr=""))
        with procurar, correr as chamada:
            codigo, saida, _ = self.corre()
        self.assertEqual(codigo, 0)
        self.assertIn("1 arquivos, 0 alarmes", saida)
        argumentos, opcoes = chamada.call_args
        self.assertEqual(argumentos[0], ortografia.linha_de_comando())
        self.assertIn("Os crusos que segui.", opcoes["input"])
        self.assertNotIn("# P", opcoes["input"])

    def test_com_alarmes_escreve_cada_um_e_sai_com_1(self):
        alarmes = json.dumps({"matches": [alarme("P\n\nOs crusos que segui.\n\n", "crusos")]})
        procurar, correr = self.com_programa(SimpleNamespace(returncode=0, stdout=alarmes, stderr=""))
        with procurar, correr:
            codigo, saida, _ = self.corre()
        self.assertEqual(codigo, 1)
        self.assertIn("manual/prefacio.md: «crusos»", saida)
        self.assertIn("1 arquivos, 1 alarmes", saida)

    def test_se_o_programa_falha_sai_com_2_e_diz_porque(self):
        procurar, correr = self.com_programa(SimpleNamespace(returncode=3, stdout="", stderr="Java quebrou"))
        with procurar, correr:
            codigo, saida, erro = self.corre()
        self.assertEqual((codigo, saida), (2, ""))
        self.assertIn("saiu com 3: Java quebrou", erro)

    def test_o_script_corre_como_programa_e_sem_o_languagetool_sai_com_0(self):
        erro = io.StringIO()
        with mock.patch.object(shutil, "which", return_value=None), contextlib.redirect_stderr(erro), \
                self.assertRaises(SystemExit) as saida:
            runpy.run_path(str(SCRIPT), run_name="__main__")
        self.assertEqual(saida.exception.code, 0)
        self.assertIn("AVISO", erro.getvalue())


if __name__ == "__main__":
    unittest.main()
