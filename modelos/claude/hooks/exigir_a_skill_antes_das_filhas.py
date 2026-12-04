"""Hook PreToolUse (matcher `mcp__ccd_session__start_session|mcp__ccd_session__hand_off_to_session`): para a abertura
de uma sessão filha enquanto a skill `orquestrando-sessoes` não estiver carregada na conversa.

Lê o `transcript_path` do pedido e procura o carregamento da skill por três marcas: a chamada da ferramenta `Skill`
com esse nome (o do plugin, `plugin:orquestrando-sessoes`, vale), o anexo `invoked_skills`, que a compactação deixa
no lugar das chamadas antigas, e o comando `/orquestrando-sessoes` escrito pelo usuário. Citar o nome no texto não conta.
Sai com 2 para parar (o motivo no stderr, para o agente); com 0 se a skill está carregada ou se a ferramenta é outra.
Um hook quebrado (pedido sem JSON, sem `transcript_path`, arquivo ilegível) sai com 1: ligado com
`"onFailure": "continue"`, não bloqueia nada, porque esta barreira é um lembrete e não uma defesa de segurança.
Limite: o transcript é gravado em segundo plano e pode atrasar; a skill carregada no mesmo instante pode não constar.
Instalar: copiar para `.claude/hooks/` do projeto e ligar no `.claude/settings.json` (modelo ao lado).
"""

import json
import re
import sys

FERRAMENTAS_DE_ABRIR_SESSAO = ("mcp__ccd_session__start_session", "mcp__ccd_session__hand_off_to_session")
SKILL = "orquestrando-sessoes"
NOME_DA_SKILL = re.compile(rf"(?:^|:){SKILL}$")
COMANDO_DO_USUARIO = f"<command-name>/{SKILL}</command-name>"
TEXTO_DA_FILHA_PARADA = "Sessão filha parada (Morg-laws): carregue a orquestrando-sessoes antes de abrir filhas.\n"


class EntradaIlegivel(Exception):
    """O pedido do hook ou o transcript não pôde ser lido: o hook sai com 1 e não bloqueia."""


def linhas_do_transcript(caminho):
    """Cada linha do transcript que é um objeto JSON; as estragadas ficam de fora."""
    try:
        with open(caminho, encoding="utf-8") as arquivo:
            textos = arquivo.read().splitlines()
    except (OSError, UnicodeDecodeError) as erro:
        raise EntradaIlegivel(f"transcript ilegível ({caminho}): {erro}") from erro
    for texto in textos:
        try:
            linha = json.loads(texto)
        except ValueError:
            continue
        if isinstance(linha, dict):
            yield linha


def blocos_da_mensagem(linha):
    """Os blocos de conteúdo de uma mensagem; o conteúdo em texto simples vira um bloco só."""
    conteudo = (linha.get("message") or {}).get("content")
    if isinstance(conteudo, str):
        return [{"type": "text", "text": conteudo}]
    return [bloco for bloco in conteudo or [] if isinstance(bloco, dict)]


def carrega_a_skill(linha):
    """True se a linha do transcript marca o carregamento da skill."""
    anexo = linha.get("attachment")
    if isinstance(anexo, dict) and anexo.get("type") == "invoked_skills":
        return any(NOME_DA_SKILL.search(str(skill.get("name"))) for skill in anexo.get("skills", [])
                   if isinstance(skill, dict))
    for bloco in blocos_da_mensagem(linha):
        chamou_skill = bloco.get("type") == "tool_use" and bloco.get("name") == "Skill"
        if chamou_skill and NOME_DA_SKILL.search(str((bloco.get("input") or {}).get("skill"))):
            return True
        if linha.get("type") == "user" and COMANDO_DO_USUARIO in str(bloco.get("text")):
            return True
    return False


def abertura_sem_a_skill(pedido):
    """True se a ferramenta abre uma sessão e a skill não consta do transcript."""
    if pedido.get("tool_name") not in FERRAMENTAS_DE_ABRIR_SESSAO:
        return False
    caminho = pedido.get("transcript_path")
    if not isinstance(caminho, str) or not caminho:
        raise EntradaIlegivel("o pedido não traz o transcript_path")
    return not any(carrega_a_skill(linha) for linha in linhas_do_transcript(caminho))


def ler_o_pedido():
    # Bytes em UTF-8: no Windows o stdin de texto usaria a página de código local e estragaria os acentos.
    try:
        pedido = json.loads(sys.stdin.buffer.read().decode("utf-8"))
    except ValueError as erro:
        raise EntradaIlegivel(f"pedido sem JSON válido: {erro}") from erro
    if not isinstance(pedido, dict):
        raise EntradaIlegivel("o pedido não é um objeto JSON")
    return pedido


def main():
    sys.stderr.reconfigure(encoding="utf-8")
    try:
        parar = abertura_sem_a_skill(ler_o_pedido())
    except EntradaIlegivel as erro:
        sys.stderr.write(f"Hook exigir_a_skill_antes_das_filhas sem efeito: {erro}\n")
        sys.exit(1)
    if parar:
        sys.stderr.write(TEXTO_DA_FILHA_PARADA)
        sys.exit(2)


if __name__ == "__main__":
    main()
