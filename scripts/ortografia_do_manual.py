"""A ortografia e a gramática da prosa do livro novo, com o LanguageTool (`languagetool -l pt-BR`), num comando à parte.

Uso, da raiz do repositório: `sh scripts/ortografia_do_manual.sh` (uma vez por capítulo novo; não entra no `testar.sh` nem nos hooks).

O que faz: junta a prosa dos arquivos novos do livro num só texto (o LanguageTool demora de 20 a 45 s só a arrancar, e assim
paga-se uma vez), corre-o com só a ortografia e a gramática ligadas e escreve cada alarme com o arquivo, o trecho e as
sugestões. Os nomes e os termos do livro, e uma lista curta da casa, não contam como erro de ortografia. Sai com 1 se sobrar
algum alarme, com 0 se não sobrar nenhum ou se o `languagetool` não estiver instalado (só avisa). Nenhum texto sai da
máquina: o programa corre local, sem servidor.

O que ele não apanha: o «e» repetido, a vírgula a juntar duas frases e o que não tem sentido. Isso é dos testes da escrita
(`tests/verificador_do_manual.py`) e da leitura do autor."""

import bisect
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tests"))
import verificador_do_manual as verificador

# Só a ortografia e a gramática: as regras de estilo do LanguageTool deram 55 falsos em 56 alarmes neste livro.
REGRAS = ("MORFOLOGIK_RULE_PT_BR", "PORTUGUESE_WORD_REPEAT_RULE", "PT_SIMPLE_REPLACE_ORTHOGRAPHY_NAO", "DIACRITICS",
          "ESTA_ESTÁ", "GENERAL_VERB_AGREEMENT_ERRORS", "GENERAL_NUMBER_AGREEMENT_ERRORS", "PARONYM_ACIDULA_1")
REGRA_DO_DICIONARIO = "MORFOLOGIK_RULE_PT_BR"
# As exceções da ortografia que não são nome nem termo explicado: a alcunha, o nome com que o autor assina, as metades de
# «Morg-laws» (o hífen parte o nome em dois) e o jargão do git que o glossário já explica.
PALAVRAS_DA_CASA = ("Cenora", "Carlobks", "Morg", "laws", "commit", "commits", "commitar", "push", "issue", "issues",
                    "Code", "Akita", "Typst", "Windows", "macOS", "Linux")
LISTAS_DE_NOMES = ("manual/nomes-citaveis.txt", "manual/pessoas-citaveis.txt")
CRASES = re.compile(r"`[^`\n]*`")
NOTA_DEFINIDA = re.compile(r"^\[\^[^\]\s]+\]:.*$", re.MULTILINE)
CHAMADA_DE_NOTA = re.compile(r"\[\^[^\]\s]+\]")
IMAGEM = re.compile(r"!\[[^\]]*\]\([^)\s]*\)")
LINK = re.compile(r"\[([^\]]*)\]\([^)\s]*\)")
COMENTARIO = re.compile(r"<!--.*?-->", re.DOTALL)
INICIO_DE_LINHA = re.compile(r"^[ \t]*(?:#+[ \t]+|>[ \t]*|[-*+][ \t]+(?=\S)|\d+[.)][ \t]+)", re.MULTILINE)
DE_TABELA = re.compile(r"^[ \t]*\|.*$", re.MULTILINE)


def lista_de_dados(texto):
    """As linhas de um arquivo de dados, sem as em branco e sem as de comentário (`#`)."""
    return [linha.strip() for linha in texto.splitlines() if linha.strip() and not linha.lstrip().startswith("#")]


def palavras_conhecidas(raiz):
    """As palavras que a ortografia não estranha, em minúsculas: os nomes citáveis, as pessoas, os termos a explicar e a
    lista da casa. Uma entrada de várias palavras entra inteira e palavra a palavra («Claude Code», «Código»)."""
    entradas = list(PALAVRAS_DA_CASA)
    for nome in LISTAS_DE_NOMES:
        entradas += lista_de_dados((raiz / nome).read_text(encoding="utf-8")) if (raiz / nome).exists() else []
    arquivo_de_termos = raiz / verificador.ARQUIVO_DE_TERMOS
    if arquivo_de_termos.exists():
        entradas += [termo for termo, _ in verificador.termos_do_arquivo(arquivo_de_termos.read_text(encoding="utf-8"))[0]]
    palavras = set()
    for entrada in entradas:
        palavras.add(entrada.lower())
        palavras.update(parte.lower() for parte in re.split(r"[\s-]+", entrada) if parte)
    return palavras


def limpar_prosa(texto):
    """A prosa que o LanguageTool lê: sem blocos de código, notas, imagens, tabelas, comentários nem os sinais do Markdown;
    o código inline vira «código» e o link fica com o texto dele."""
    sem_blocos = "\n".join(verificador.prosa(texto.splitlines()))
    limpo = COMENTARIO.sub(" ", sem_blocos)
    limpo = NOTA_DEFINIDA.sub("", limpo)
    limpo = CHAMADA_DE_NOTA.sub("", limpo)
    limpo = IMAGEM.sub(" ", limpo)
    limpo = LINK.sub(r"\1", limpo)
    limpo = verificador.fontes.URL.sub(" ", CRASES.sub("código", limpo))
    limpo = INICIO_DE_LINHA.sub("", DE_TABELA.sub("", limpo))
    return re.sub(r"[ \t]+", " ", limpo.replace("**", "").replace("*", "")).strip()


def juntar(textos):
    """(o texto único, [início de cada arquivo], [nome de cada arquivo]): a prosa de cada arquivo, separada por uma linha em
    branco; os inícios servem para dizer de que arquivo vem cada alarme."""
    partes, inicios, nomes, posicao = [], [], [], 0
    for nome, texto in textos.items():
        limpo = limpar_prosa(texto) + "\n\n"
        partes.append(limpo)
        inicios.append(posicao)
        nomes.append(nome)
        posicao += len(limpo)
    return "".join(partes), inicios, nomes


def linha_de_comando():
    return ["languagetool", "-l", "pt-BR", "--json", "-eo", "-e", ",".join(REGRAS), "-"]


def alarmes_do_resultado(resultado, texto, inicios, nomes, conhecidas):
    """Um texto por alarme que sobra: o arquivo, o trecho, a regra, a mensagem e as sugestões. Os nomes e os termos
    conhecidos não contam como erro de ortografia (o `s` do plural também não: «skills» vale como «skill»)."""
    saida = []
    for achado in json.loads(resultado).get("matches", []):
        trecho = texto[achado["offset"]:achado["offset"] + achado["length"]]
        regra = achado["rule"]["id"]
        if regra == REGRA_DO_DICIONARIO and (trecho.lower() in conhecidas or trecho.lower().removesuffix("s") in conhecidas):
            continue
        arquivo = nomes[bisect.bisect_right(inicios, achado["offset"]) - 1]
        sugestoes = ", ".join(r["value"] for r in achado.get("replacements", [])[:3])
        saida.append(f"{arquivo}: «{trecho}» ({regra}) — {achado['message'].rstrip('. ')}."
                     + (f" Sugestões: {sugestoes}." if sugestoes else ""))
    return saida


def principal(raiz):
    """O código de saída: 0 sem alarmes (ou sem o `languagetool`, só com um aviso), 1 com alarmes, 2 se o programa falhar."""
    if shutil.which("languagetool") is None:
        print("AVISO a ortografia não correu: o `languagetool` não está instalado (o comando fica de fora do testar.sh por isso).",
              file=sys.stderr)
        return 0
    novos = [n for n in verificador.ordem_de_leitura(verificador.novos_do_molde(raiz)) if (raiz / n).exists()]
    texto, inicios, nomes = juntar({n: (raiz / n).read_text(encoding="utf-8-sig") for n in novos})
    corrido = subprocess.run(linha_de_comando(), check=False, input=texto, capture_output=True, text=True,
                             encoding="utf-8")
    if corrido.returncode != 0:
        print(f"ERRO o languagetool saiu com {corrido.returncode}: {corrido.stderr.strip()[-300:]}", file=sys.stderr)
        return 2
    alarmes = alarmes_do_resultado(corrido.stdout, texto, inicios, nomes, palavras_conhecidas(raiz))
    for alarme in alarmes:
        print(alarme)
    print(f"ortografia: {len(novos)} arquivos, {len(alarmes)} alarmes")
    return int(bool(alarmes))


if __name__ == "__main__":
    sys.exit(principal(Path(__file__).resolve().parent.parent))
