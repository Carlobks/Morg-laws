"""Hook exigir_a_skill_antes_das_filhas: abrir uma sessão filha sem a orquestrando-sessoes carregada para."""

import json
import tempfile
import unittest
from pathlib import Path

from carregar_modelos import PASTA_HOOKS, carregar_hook, correr_como_script

barreira = carregar_hook("exigir_a_skill_antes_das_filhas")
HOOK_DA_BARREIRA = PASTA_HOOKS / "exigir_a_skill_antes_das_filhas.py"
ABRIR_FILHA = "mcp__ccd_session__start_session"
PASSAR_A_TAREFA = "mcp__ccd_session__hand_off_to_session"


def linha_de_skill(nome):
    """A linha do transcript em que o assistente chama a ferramenta Skill."""
    bloco = {"type": "tool_use", "id": "t1", "name": "Skill", "input": {"skill": nome}}
    return {"type": "assistant", "message": {"role": "assistant", "content": [bloco]}}


def linha_das_skills_depois_de_compactar(*nomes):
    """A linha que a compactação deixa: o anexo `invoked_skills` com as skills já carregadas."""
    return {"type": "attachment", "attachment": {"type": "invoked_skills", "skills": [{"name": n} for n in nomes]}}


def linha_de_usuario(texto):
    return {"type": "user", "message": {"role": "user", "content": texto}}


class Transcript:
    """Um transcript temporário, apagado no fim do teste."""

    def __init__(self, caso, linhas=(), bytes_brutos=None):
        pasta = Path(caso.enterContext(tempfile.TemporaryDirectory()))
        self.caminho = pasta / "conversa.jsonl"
        if bytes_brutos is None:
            bytes_brutos = "".join(json.dumps(linha) + "\n" for linha in linhas).encode("utf-8")
        self.caminho.write_bytes(bytes_brutos)


def abrir(transcript_path, ferramenta=ABRIR_FILHA):
    pedido = {"hook_event_name": "PreToolUse", "tool_name": ferramenta, "transcript_path": str(transcript_path)}
    return correr_como_script(HOOK_DA_BARREIRA, json.dumps(pedido).encode("utf-8"))


class SemASkill(unittest.TestCase):

    def test_transcript_sem_a_skill_para_com_o_motivo(self):
        outra = linha_de_skill("git-e-commits")
        for caso, linhas in {"vazio": [], "só outra skill": [outra], "só a conversa": [linha_de_usuario("oi")]}.items():
            with self.subTest(caso=caso):
                codigo, saida, erro = abrir(Transcript(self, linhas).caminho)
                self.assertEqual((codigo, saida), (2, ""))
                self.assertIn("carregue a orquestrando-sessoes antes de abrir filhas", erro)

    def test_vale_para_as_duas_ferramentas_de_abrir_sessao(self):
        for ferramenta in (ABRIR_FILHA, PASSAR_A_TAREFA):
            with self.subTest(ferramenta=ferramenta):
                self.assertEqual(abrir(Transcript(self).caminho, ferramenta)[0], 2)

    def test_outra_ferramenta_passa_mesmo_sem_a_skill(self):
        self.assertEqual(abrir(Transcript(self).caminho, "Bash"), (0, "", ""))

    def test_o_nome_parecido_nao_conta(self):
        # Um nome que só contém o da skill (uma skill de outro nome) não é a skill.
        linhas = [linha_de_skill("orquestrando-sessoes-do-outro"), linha_de_skill("nao-orquestrando-sessoes")]
        self.assertEqual(abrir(Transcript(self, linhas).caminho)[0], 2)

    def test_a_skill_citada_so_no_texto_nao_conta(self):
        linhas = [linha_de_usuario("Carregue a skill orquestrando-sessoes"), {"type": "assistant", "message": {
            "role": "assistant", "content": [{"type": "text", "text": "orquestrando-sessoes"}]}}]
        self.assertEqual(abrir(Transcript(self, linhas).caminho)[0], 2)

    def test_depois_de_compactar_sem_a_skill_no_anexo_para(self):
        linhas = [linha_das_skills_depois_de_compactar("passando-o-trabalho")]
        self.assertEqual(abrir(Transcript(self, linhas).caminho)[0], 2)

    def test_o_comando_escrito_pelo_assistente_nao_conta(self):
        # Só o usuário carrega a skill digitando o comando; o assistente que o cita (ao escrever um teste) não.
        comando = "<command-name>/orquestrando-sessoes</command-name>"
        linha = {"type": "assistant", "message": {"role": "assistant", "content": [{"type": "text", "text": comando}]}}
        self.assertEqual(abrir(Transcript(self, [linha]).caminho)[0], 2)

    def test_outra_ferramenta_com_o_nome_da_skill_no_argumento_nao_conta(self):
        bloco = {"type": "tool_use", "id": "t2", "name": "Write", "input": {"skill": "orquestrando-sessoes"}}
        linha = {"type": "assistant", "message": {"role": "assistant", "content": [bloco]}}
        self.assertEqual(abrir(Transcript(self, [linha]).caminho)[0], 2)


class ComASkill(unittest.TestCase):

    def test_a_chamada_da_ferramenta_skill_passa(self):
        linhas = [linha_de_usuario("abra as filhas"), linha_de_skill("orquestrando-sessoes")]
        self.assertEqual(abrir(Transcript(self, linhas).caminho), (0, "", ""))

    def test_a_skill_de_um_plugin_passa(self):
        self.assertEqual(abrir(Transcript(self, [linha_de_skill("morg:orquestrando-sessoes")]).caminho), (0, "", ""))

    def test_a_skill_chamada_pelo_usuario_passa(self):
        texto = "<command-message>orquestrando-sessoes</command-message>\n<command-name>/orquestrando-sessoes</command-name>"
        self.assertEqual(abrir(Transcript(self, [linha_de_usuario(texto)]).caminho), (0, "", ""))

    def test_depois_de_compactar_o_anexo_das_skills_carregadas_basta(self):
        linhas = [linha_de_usuario("This session is being continued"),
                  linha_das_skills_depois_de_compactar("passando-o-trabalho", "orquestrando-sessoes")]
        self.assertEqual(abrir(Transcript(self, linhas).caminho), (0, "", ""))

    def test_uma_linha_estragada_no_meio_nao_esconde_a_skill(self):
        bruto = ("{linha partida\n42\n" + json.dumps(linha_de_skill("orquestrando-sessoes")) + "\n").encode("utf-8")
        self.assertEqual(abrir(Transcript(self, bytes_brutos=bruto).caminho), (0, "", ""))


class TranscriptIlegivel(unittest.TestCase):

    def test_sem_o_arquivo_sai_com_1_e_nao_bloqueia(self):
        codigo, _, erro = abrir("/nao/existe/conversa.jsonl")
        self.assertEqual(codigo, 1)
        self.assertIn("transcript", erro)

    def test_bytes_que_nao_sao_utf8_saem_com_1(self):
        self.assertEqual(abrir(Transcript(self, bytes_brutos=b"\xff\xfe\x00\x80").caminho)[0], 1)

    def test_sem_o_caminho_no_pedido_sai_com_1(self):
        pedido = {"hook_event_name": "PreToolUse", "tool_name": ABRIR_FILHA}
        self.assertEqual(correr_como_script(HOOK_DA_BARREIRA, json.dumps(pedido).encode("utf-8"))[0], 1)

    def test_pedido_que_nao_e_um_objeto_sai_com_1(self):
        self.assertEqual(correr_como_script(HOOK_DA_BARREIRA, b"[1, 2]")[0], 1)

    def test_pedido_que_nao_e_json_sai_com_1(self):
        self.assertEqual(correr_como_script(HOOK_DA_BARREIRA, b"nao e json")[0], 1)


if __name__ == "__main__":
    unittest.main()
