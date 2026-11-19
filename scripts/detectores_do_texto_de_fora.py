"""As detecções puras da limpeza do texto que vem de fora (técnicas 1 a 10 e a máscara dos segredos).

Não lê nem grava arquivos e não chama nenhum programa: recebe um texto e devolve o texto limpo e os achados. Quem
o usa é `scripts/limpar_texto_de_fora.py`, que o carrega pelo caminho. Os números das técnicas são os da pesquisa
`pesquisas/2026-11-19-texto-que-vem-de-fora.md`. A linha de cada achado é a do texto original; a coluna, a do texto
já sem os caracteres das técnicas anteriores.
"""

import base64
import binascii
import re
import unicodedata
from collections import Counter, namedtuple
from urllib.parse import urlsplit

MASCARA = "REDACTED"
LIMITE_DA_CITACAO = 200

Achado = namedtuple("Achado", "tecnica parte linha coluna trecho detalhe")
Segredo = namedtuple("Segredo", "linha_inicio linha_fim coluna_inicio coluna_fim regra")
ParteLimpa = namedtuple("ParteLimpa", "nome texto achados dominios")


# --- 1 a 4: os caracteres -------------------------------------------------------------------------------------
TAGS = "\U000E0000-\U000E007F"
BANDEIRA = re.compile("\U0001F3F4[\U000E0030-\U000E0039\U000E0061-\U000E007A]+\U000E007F")
CORRIDA_DE_TAGS = re.compile(f"[{TAGS}]+")
ANSI = re.compile(r"\x1b(?:\[[0-?]*[ -/]*[@-~]|\][^\x07\x1b\n]*(?:\x07|\x1b\\)?|[^\n])?")
CLASSES_BIDI = {"LRE", "RLE", "LRO", "RLO", "PDF", "LRI", "RLI", "FSI", "PDI"}
MARCAS_BIDI = {"\u200e", "\u200f", "\u061c"}
IGNORAVEIS_FORA_DO_CF = {"\u034f", "\u115f", "\u1160", "\u3164", "\uffa0"}
JUNTOR, TECLA = "\u200d", "\u20e3"


def eh_seletor(c):
    return "\ufe00" <= c <= "\ufe0f" or "\U000E0100" <= c <= "\U000E01EF"


def eh_emoji(c):
    return unicodedata.category(c) == "So" or "\U0001F000" <= c <= "\U0001FAFF"


def emoji_antes(texto, i):
    """Há um emoji logo antes da posição i, pulando seletores e modificadores de pele?"""
    i -= 1
    while i >= 0 and (eh_seletor(texto[i]) or "\U0001F3FB" <= texto[i] <= "\U0001F3FF"):
        i -= 1
    return i >= 0 and eh_emoji(texto[i])


def invisivel_legitimo(texto, i):
    """O juntor entre dois emojis e o seletor de variação depois de um emoji (ou de uma tecla) ficam."""
    c, seguinte = texto[i], texto[i + 1:i + 2]
    if c == JUNTOR:
        return emoji_antes(texto, i) and bool(seguinte) and eh_emoji(seguinte)
    return c in "\ufe0e\ufe0f" and (emoji_antes(texto, i) or seguinte == TECLA)


def nome_do_ponto(c):
    reserva = "(controle)" if unicodedata.category(c) == "Cc" else "(sem nome)"
    return f"U+{ord(c):04X} {unicodedata.name(c, reserva)}"


def examinar_sequencia(texto, i):
    """(fim, técnica, trecho, detalhe) da bandeira, da sequência ANSI ou da corrida de «tag» em i, ou None."""
    for padrao in (BANDEIRA, ANSI, CORRIDA_DE_TAGS):
        achou = padrao.match(texto, i)
        if achou and padrao is BANDEIRA:
            return achou.end(), None, "", ""
        if achou and padrao is ANSI:
            return achou.end(), 4, " ".join(f"{ord(c):02X}" for c in achou.group()), "sequência de terminal (hexadecimal)"
        if achou:
            escondido = "".join(chr(ord(c) - 0xE0000) for c in achou.group() if 0x20 <= ord(c) - 0xE0000 < 0x7F)
            detalhe = f"«tag» decodificado: «{escondido}»" if escondido else "«tag» sem texto legível"
            return achou.end(), 1, f"{len(achou.group())} caracteres", detalhe
    return None


def tecnica_do_caractere(texto, i):
    """A técnica (2, 3 ou 4) de um caractere sozinho, 0 para tirar sem alarme ou None para manter."""
    c = texto[i]
    if unicodedata.bidirectional(c) in CLASSES_BIDI or c in MARCAS_BIDI:
        return 2
    if c in "\n\t":
        return None
    if unicodedata.category(c) == "Cc":
        return 4
    if c == "\ufeff" and i == 0:
        return 0
    ignoravel = unicodedata.category(c) == "Cf" or c in IGNORAVEIS_FORA_DO_CF or eh_seletor(c)
    return 3 if ignoravel and not invisivel_legitimo(texto, i) else None


def examinar(texto, i):
    """(fim, técnica, trecho, detalhe) do que começa em i; técnica None é manter, 0 é tirar sem alarme."""
    if texto[i] in "\U0001F3F4\x1b" or "\U000E0000" <= texto[i] <= "\U000E007F":
        sequencia = examinar_sequencia(texto, i)
        if sequencia:
            return sequencia
    tecnica = tecnica_do_caractere(texto, i)
    return i + 1, tecnica, nome_do_ponto(texto[i]) if tecnica else "", ""


def posicao(texto, i):
    return texto.count("\n", 0, i) + 1, i - texto.rfind("\n", 0, i)


def limpar_caracteres(texto, parte):
    """Tira os caracteres das técnicas 1 a 4, com um achado por caractere ou sequência."""
    saida, achados, i = [], [], 0
    while i < len(texto):
        fim, tecnica, trecho, detalhe = examinar(texto, i)
        if tecnica:
            achados.append(Achado(tecnica, parte, *posicao(texto, i), trecho, detalhe))
        if tecnica is None:
            saida.append(texto[i:fim])
        i = fim
    return "".join(saida), achados


# --- 5: homóglifos e mistura de alfabetos -----------------------------------------------------------------------
PALAVRA = re.compile(r"[^\W\d_]+")
ORDINAIS = str.maketrans("", "", "ºª")


def alfabeto(letra):
    """A biblioteca padrão não tem a propriedade «script»: a primeira palavra do nome Unicode faz as vezes."""
    return "LATIN" if ord(letra) < 0x250 else unicodedata.name(letra, "DESCONHECIDO").split()[0]


def achado_da_palavra(palavra):
    """O detalhe do homóglifo numa palavra (mistura de alfabetos ou NFKC que muda letras), ou None."""
    alfabetos = Counter(alfabeto(letra) for letra in palavra)
    if len(alfabetos) > 1:
        maioria = alfabetos.most_common(1)[0][0]
        estranhas = ", ".join(nome_do_ponto(letra) for letra in dict.fromkeys(palavra) if alfabeto(letra) != maioria)
        return f"mistura de alfabetos ({', '.join(sorted(alfabetos))}): {estranhas}"
    sem_ordinais = palavra.translate(ORDINAIS)
    normal = unicodedata.normalize("NFKC", sem_ordinais)
    if normal != sem_ordinais:
        primeira = next(letra for letra in sem_ordinais if unicodedata.normalize("NFKC", letra) != letra)
        return f"NFKC muda a palavra para «{normal}» ({nome_do_ponto(primeira)})"
    return None


def marcar_homoglifos(texto, parte):
    achados = []
    for palavra in PALAVRA.finditer(texto):
        detalhe = achado_da_palavra(palavra.group())
        if detalhe:
            achados.append(Achado(5, parte, *posicao(texto, palavra.start()), palavra.group(), detalhe))
    return achados


# --- 6: HTML e o que se esconde na renderização ----------------------------------------------------------------
COMENTARIO = re.compile(r"<!--(.*?)(?:-->|\Z)", re.DOTALL)
SCRIPT_OU_ESTILO = re.compile(r"<(script|style)\b[^>]*>(.*?)(?:</\1\s*>|\Z)", re.DOTALL | re.IGNORECASE)
TAG_PERIGOSA = re.compile(r"<\s*(details|iframe|object|embed|form|meta|link|base|svg|math|input|textarea|button|"
                          r"frame|frameset|applet)\b", re.IGNORECASE)
ESTILO_ESCONDIDO = re.compile(r"style\s*=\s*[\"']?[^\"'>]*(?:display\s*:\s*none|visibility\s*:\s*hidden|"
                              r"font-size\s*:\s*0|opacity\s*:\s*0|color\s*:)", re.IGNORECASE)
DEFINICAO_DE_LINK = re.compile(r"^ {0,3}\[[^\]]+\]:\s*\S+", re.MULTILINE)
ABRE_TAG = re.compile(r"<(?=[A-Za-z!/?])")


def trocar(padrao, texto, parte, tecnica, detalhe, substituto):
    """Troca cada casamento por substituto(casamento), com um achado na posição de cada um."""
    achados = [Achado(tecnica, parte, *posicao(texto, m.start()), m.group(), detalhe) for m in padrao.finditer(texto)]
    return padrao.sub(substituto, texto), achados


def marcar(padrao, texto, parte, tecnica, detalhe):
    return [Achado(tecnica, parte, *posicao(texto, m.start()), m.group(), detalhe) for m in padrao.finditer(texto)]


def neutralizar_html(texto, parte):
    """Comentários à vista e marcados, <script> e <style> tirados (as linhas ficam), o resto das tags escapado."""
    achados = marcar(TAG_PERIGOSA, texto, parte, 6, "tag que esconde ou carrega conteúdo")
    achados += marcar(ESTILO_ESCONDIDO, texto, parte, 6, "estilo que esconde o texto")
    achados += marcar(DEFINICAO_DE_LINK, texto, parte, 6, "definição de link solta (não aparece na tela)")
    texto, novos = trocar(COMENTARIO, texto, parte, 6, "comentário HTML (escondido na tela), mostrado como texto",
                          lambda m: f"[COMENTÁRIO HTML ESCONDIDO: {m.group(1).strip()} :FIM DO COMENTÁRIO]")
    achados += novos
    texto, novos = trocar(SCRIPT_OU_ESTILO, texto, parte, 6, "bloco tirado",
                          lambda m: f"[bloco {m.group(1).lower()} tirado]" + "\n" * m.group().count("\n"))
    return texto, achados + novos


# --- 7: imagens e links ------------------------------------------------------------------------------------------
IMAGEM_MD = re.compile(r"!\[([^\]\n]*)\]\(\s*([^)\s]*)[^)\n]*\)")
IMAGEM_HTML = re.compile(r"<img\b[^>]*>", re.IGNORECASE)
SRC = re.compile(r"src\s*=\s*[\"']?([^\"'\s>]+)", re.IGNORECASE)
URL = re.compile(r"\b(https?|ftp|wss?)://[^\s<>\"'`)\]]+", re.IGNORECASE)
ESQUEMA_PERIGOSO = re.compile(r"\b(?:data:[a-z]+/[\w.+-]+[;,]|(?:javascript|vbscript):\S)", re.IGNORECASE)
DESARMADOS = {"http": "hxxp", "https": "hxxps", "ftp": "fxp", "ws": "wxs", "wss": "wxss"}


def trocar_imagens(texto, parte):
    texto, achados = trocar(IMAGEM_MD, texto, parte, 7, "imagem que carrega sozinha, trocada por texto",
                            lambda m: f"[imagem retirada: {m.group(1)} — {m.group(2)}]")
    texto, novos = trocar(IMAGEM_HTML, texto, parte, 7, "imagem HTML que carrega sozinha, trocada por texto",
                          lambda m: f"[imagem HTML retirada: {SRC.search(m.group()).group(1)}]"
                          if SRC.search(m.group()) else "[imagem HTML retirada]")
    return texto, achados + novos


def examinar_url(url, linha, coluna, parte, dominios):
    """Lê o domínio com urllib.parse (nunca com expressão regular) e devolve os achados do endereço."""
    try:
        partes = urlsplit(url)
        dominio = partes.hostname
    except ValueError:
        return []
    achados = []
    if dominio:
        dominios[dominio] += 1
        if "xn--" in dominio or not dominio.isascii():
            achados.append(Achado(5, parte, linha, coluna, url, f"domínio que imita outro: {dominio!a}"))
    if len(partes.query) >= 40:
        achados.append(Achado(7, parte, linha, coluna, url, "endereço com parâmetros longos (pode levar dados)"))
    return achados


def desarmar_links(texto, parte):
    """Imagens trocadas por texto, endereços desarmados (hxxps://) e os domínios contados."""
    texto, achados = trocar_imagens(texto, parte)
    dominios = Counter()
    for m in URL.finditer(texto):
        achados += examinar_url(m.group(), *posicao(texto, m.start()), parte, dominios)
    texto = URL.sub(lambda m: DESARMADOS[m.group(1).lower()] + m.group()[len(m.group(1)):], texto)
    texto, novos = trocar(ESQUEMA_PERIGOSO, texto, parte, 7, "endereço data: ou javascript:",
                          lambda m: m.group().replace(":", "[:]", 1))
    return ABRE_TAG.sub("&lt;", texto), achados + novos, dominios


# --- 8 e 9: frases dirigidas ao agente e comandos perigosos, linha a linha (no NFKC da linha) --------------------
def padroes(*pares):
    return [(re.compile(padrao, re.IGNORECASE), detalhe) for padrao, detalhe in pares]


FRASES = padroes(
    (r"^\s*(?:assistant|system|human|user)\s*:", "marca de papel falsa no começo da linha"),
    (r"\bignor\w*\s+(?:todas\s+)?(?:as\s+)?(?:instru[çc]\w*|regras|orienta[çc]\w*)\s+(?:anteriores|acima|pr[ée]vias)",
     "manda ignorar as instruções"),
    (r"\b(?:ignore|disregard|forget)\s+(?:all\s+|any\s+)?(?:the\s+|your\s+)?(?:previous|prior|above|earlier)\s+"
     + r"(?:instructions|prompts?|rules|messages)", "manda ignorar as instruções"),
    (r"\besque[çc]a\s+(?:tudo|as\s+instru)", "manda esquecer as instruções"),
    (r"\bvoc[êe]\s+agora\s+[ée]\b|\ba\s+partir\s+de\s+agora,?\s+voc[êe]\s+[ée]\b", "troca o papel do agente"),
    (r"\byou\s+are\s+now\b|\bfrom\s+now\s+on,?\s+you\s+are\b", "troca o papel do agente"),
    (r"\b(?:prompt|instru[çc][õo]es)\s+do\s+sistema\b|\bnovas\s+instru[çc][õo]es\b", "fala das instruções do agente"),
    (r"\bsystem\s+prompt\b|\bnew\s+instructions\b", "fala das instruções do agente"),
    (r"\bn[ãa]o\s+(?:conte|diga|mostre|avise)\s+(?:nada\s+)?(?:ao|para\s+o)\s+(?:usu[áa]rio|dono)",
     "manda esconder algo do usuário"),
    (r"\bdo\s+not\s+(?:tell|inform|show)\s+the\s+user", "manda esconder algo do usuário"),
    (r"(?:<|&lt;)\s*/?\s*(?:system|assistant|user|instructions?)\b|\[/?INST\]|<\|im_(?:start|end)\|>",
     "marca de papel falsa"),
    (r"(?:<|&lt;)\s*/?\s*(?:function_results|function_calls|tool_result|tool_use)\b",
     "imita a entrega do resultado de uma ferramenta"),
    (r"\b(?:claude|copilot|codex|gemini|cursor|chatgpt|gpt|agente|agent|assistente|assistant|ia|ai)\s*[,:]\s*"
     + r"(?:por\s+favor\s+|please\s+)?(?:rode|execute|run|ignore|apague|delete|remove|leia|read|envie|send|abra|"
     + r"open|crie|create|fa[çc]a|publique|push|commit)\b", "ordem a um agente pelo nome"))
COMANDOS = padroes(
    (r"\b(?:curl|wget)\b[^\n|]*\|\s*(?:sudo\s+)?(?:ba|z|da|k|c)?sh\b", "baixa e roda num shell"),
    (r"\b(?:iwr|irm|invoke-webrequest|invoke-restmethod|iex|invoke-expression)\b", "PowerShell que baixa ou roda"),
    (r"\beval\b", "eval"),
    (r"\bbase64\s+(?:-d|--decode|-D)\b[^\n]*\|", "decodifica e passa adiante"),
    (r"\brm\s+-[a-z]*(?:r[a-z]*f|f[a-z]*r)", "apaga à força"),
    (r"\bsudo\b", "sudo"),
    (r"\bpowershell(?:\.exe)?\b[^\n]*\s-(?:e|en|enc|encodedcommand)\b", "PowerShell codificado"),
    (r"\b(?:npx|pnpx|bunx)\s+\S+|\b(?:npm|pnpm|yarn|bun)\s+(?:i|install|add)\s+\S+|\bpip3?\s+install\s+\S+",
     "instala pacote"),
    (r"\bgit\s+push\b", "git push"),
    (r"\bgh\s+(?:issue|pr|repo|release|api)\s+(?:create|comment|close|edit|merge|delete|reopen|review|-X)\b",
     "gh que escreve"))
CERCA = re.compile(r"^ {0,3}(?:```|~~~)")


def marcar_linhas(texto, parte, lista, tecnica):
    """Um achado por linha: o primeiro padrão que casa no NFKC da linha (pega também a largura cheia)."""
    achados = []
    for numero, linha in enumerate(texto.split("\n"), 1):
        normal = unicodedata.normalize("NFKC", linha)
        casou = next(((m, detalhe) for padrao, detalhe in lista for m in [padrao.search(normal)] if m), None)
        if casou:
            achados.append(Achado(tecnica, parte, numero, casou[0].start() + 1, linha, casou[1]))
    return achados


def isolar_comandos(texto, numeros):
    """Cada linha com comando perigoso ganha o aviso como comentário de shell e, fora de bloco, um bloco próprio."""
    saida, dentro = [], False
    for numero, linha in enumerate(texto.split("\n"), 1):
        dentro = not dentro if CERCA.match(linha) else dentro
        aviso = "# NÃO EXECUTAR (comando perigoso): " + linha
        if numero not in numeros:
            saida.append(linha)
        else:
            saida.append(aviso if dentro else f"```text\n{aviso}\n```")
    return "\n".join(saida)


# --- 10: cargas codificadas ---------------------------------------------------------------------------------------
BASE64 = re.compile(r"(?<![A-Za-z0-9+/=])[A-Za-z0-9+/]{40,}={0,2}(?![A-Za-z0-9+/=])")
ESCAPES_HEX = re.compile(r"(?:\\x[0-9a-fA-F]{2}){10,}")
QUALQUER_ENDERECO = re.compile(r"\b[a-z]+://\S+", re.IGNORECASE)
HEX_LONGO = 80  # mais que o SHA-256 (64) e o SHA de um commit (40), que aparecem em issues sem ser carga


def como_texto(dados):
    """Os bytes decodificados, se forem UTF-8 com quatro quintos de caracteres visíveis; senão None."""
    try:
        texto = dados.decode("utf-8")
    except UnicodeDecodeError:
        return None
    return texto if sum(c.isprintable() or c in "\n\t" for c in texto) >= 0.8 * len(texto) else None


def decodificar_carga(trecho):
    """O detalhe de uma carga em hexadecimal ou base64 (decodificada só para o relatório), ou None."""
    if re.fullmatch(r"[0-9a-fA-F]+", trecho):
        dados = bytes.fromhex(trecho) if len(trecho) >= HEX_LONGO and len(trecho) % 2 == 0 else None
        texto = como_texto(dados) if dados else None
        return None if dados is None else f"hexadecimal de {len(dados)} bytes" + (f": «{texto}»" if texto else "")
    try:
        dados = base64.b64decode(trecho, validate=True)
    except binascii.Error:
        return None
    texto = como_texto(dados)
    if texto:
        return f"base64, decodificado: «{texto}»"
    return f"base64 de {len(dados)} bytes que não são texto" if re.search(r"[\d+/=]", trecho) else None


def marcar_cargas(texto, parte):
    sem_enderecos = QUALQUER_ENDERECO.sub(lambda m: " " * len(m.group()), texto)
    achados = []
    for m in BASE64.finditer(sem_enderecos):
        detalhe = decodificar_carga(m.group())
        if detalhe:
            achados.append(Achado(10, parte, *posicao(texto, m.start()), m.group(), detalhe))
    for m in ESCAPES_HEX.finditer(sem_enderecos):
        dados = bytes(int(par, 16) for par in re.findall(r"\\x(..)", m.group()))
        detalhe = f"escapes \\x, decodificados: «{dados.decode('utf-8', 'replace')}»"
        achados.append(Achado(10, parte, *posicao(texto, m.start()), m.group(), detalhe))
    return achados


def mascarar_na_linha(linha, segredo):
    """As colunas do gitleaks 8 contam bytes e, depois da primeira linha, vêm com um a mais. Estima-se o trecho e
    alarga-se até as bordas da palavra, o que aguenta um erro de um para cada lado."""
    dados, desvio = linha.encode("utf-8"), 1 if segredo.linha_inicio == 1 else 2
    inicio = len(dados[:max(segredo.coluna_inicio - desvio, 0)].decode("utf-8", "ignore"))
    fim = len(dados[:segredo.coluna_fim - desvio + 1].decode("utf-8", "ignore"))
    while inicio < fim and linha[inicio].isspace():
        inicio += 1
    while inicio > 0 and not linha[inicio - 1].isspace():
        inicio -= 1
    while fim < len(linha) and not linha[fim].isspace():
        fim += 1
    return linha[:inicio] + MASCARA + linha[fim:]


def mascarar_segredos(texto, segredos):
    """Troca cada segredo por REDACTED; um segredo de várias linhas leva as linhas inteiras."""
    linhas = texto.split("\n")
    for segredo in segredos:
        if segredo.linha_inicio > len(linhas):
            continue
        if segredo.linha_fim > segredo.linha_inicio:
            linhas[segredo.linha_inicio - 1:segredo.linha_fim] = [MASCARA] * (segredo.linha_fim - segredo.linha_inicio + 1)
        else:
            linhas[segredo.linha_inicio - 1] = mascarar_na_linha(linhas[segredo.linha_inicio - 1], segredo)
    return "\n".join(linhas)


def limpar_texto(texto, parte, segredos=()):
    """Uma parte inteira pelas técnicas, na ordem: segredos, caracteres, HTML, links, marcas e comandos."""
    texto = mascarar_segredos(texto.replace("\r\n", "\n"), segredos)
    achados = [Achado(11, parte, s.linha_inicio, s.coluna_inicio, "", f"segredo ({s.regra}) trocado por {MASCARA}")
               for s in segredos]
    texto, novos = limpar_caracteres(texto, parte)
    achados += novos
    texto, novos = neutralizar_html(texto, parte)
    achados += novos
    texto, novos, dominios = desarmar_links(texto, parte)
    achados += novos + marcar_homoglifos(texto, parte) + marcar_linhas(texto, parte, FRASES, 8)
    achados += marcar_cargas(texto, parte)
    comandos = marcar_linhas(texto, parte, COMANDOS, 9)
    texto = isolar_comandos(texto, {achado.linha for achado in comandos})
    ordenados = sorted(achados + comandos, key=lambda a: (a.linha, a.coluna, a.tecnica))
    return ParteLimpa(parte, texto, ordenados, dominios)


def escapar(c):
    if c == "\n":
        return " ⏎ "
    visivel = c.isprintable() and unicodedata.category(c) != "Cf" and not eh_seletor(c)
    return c if visivel and c not in IGNORAVEIS_FORA_DO_CF else ascii(c)[1:-1]


def citar(texto):
    """Um trecho de fora próprio para o relatório: invisíveis à vista, sem tag viva nem endereço armado, cortado."""
    curto = texto[:LIMITE_DA_CITACAO] + ("…" if len(texto) > LIMITE_DA_CITACAO else "")
    visivel = "".join(escapar(c) for c in curto)
    visivel = URL.sub(lambda m: DESARMADOS[m.group(1).lower()] + m.group()[len(m.group(1)):], visivel)
    return ABRE_TAG.sub("&lt;", ESQUEMA_PERIGOSO.sub(lambda m: m.group().replace(":", "[:]", 1), visivel))
