"""Nenhum caminho temporário fixo no código de testes (Morg-laws: não piorar; testes isolados e paralelos).

Duas corridas ao mesmo tempo (duas sessões na mesma máquina, ou o `pytest -n`) que escrevem no mesmo caminho fixo
apagam o trabalho uma da outra. Nos arquivos de teste Python, lidos pela árvore, é recusado:
- um texto que começa por `/tmp` ou `/var/tmp` (`"/tmp/saida.json"`, `Path("/tmp") / "x"`, `f"/tmp/{nome}"`);
- o `gettempdir()` com um nome fixo junto (`join(gettempdir(), "x")`, `Path(gettempdir()) / "x"`, `+ "/x"`);
- um `--basetemp` com caminho fixo (o valor `/tmp/x` ou `.tmp` logo depois do `=`): o pytest esvazia essa pasta às
  cegas no início de cada corrida, e a corrida ao lado perde a sua.
A forma certa é a pasta que a ferramenta dá a cada teste e apaga no fim: `tmp_path` (pytest),
`self.enterContext(TemporaryDirectory())` (unittest), `mkdtemp(prefix="nome-")` com a limpeza registrada, e, no
pytest, nenhum `--basetemp` ou `--basetemp="$(mktemp -d)"`. É a regra do molde TypeScript caminhos-temporarios.test.ts.
O `dir="/tmp"` de um `mkdtemp` passa (a pasta criada lá dentro é única).
Limites conhecidos: um caminho montado em pedaços (`"/tm" + "p"`) ou numa variável que vem de outro arquivo, um
caminho do Windows (`C:\\Temp`) e um caminho fixo fora do código Python (`pytest.ini`, scripts de shell) passam; um
texto de exemplo que começa por `/tmp` (uma mensagem, um comando citado) é recusado: comece-o por outra palavra.
Linha de base: tests/linhas-de-base/caminhos-temporarios-fixos.json (linha_de_base.py).
Instalar: copiar para `tests/` do projeto e ajustar o bloco abaixo.
"""

import ast
import re
import unittest

from linha_de_base import TresVerificacoesDaCatraca, arquivos_do_indice, ler_do_git

# Ajuste ao projeto. Arquivo de teste: numa pasta tests/ ou test/, ou com o nome test_*.py ou *_test.py.
ARQUIVOS_DE_TESTE_DOS_CAMINHOS = re.compile(r"(?:^|/)tests?/.*\.py$|(?:^|/)(?:test_[^/]*|[^/]*_test)\.py$")
FORA_DOS_CAMINHOS_FIXOS = ("vendor/", "node_modules/")

COMECA_NA_PASTA_COMUM = re.compile(r"^/(?:var/)?tmp(?:/|$)")
BASETEMP_FIXO = re.compile(r"--basetemp=[\"']?(?=[\w./~])")
QUEM_JUNTA_CAMINHOS = {"join", "Path", "PurePath", "PosixPath"}

TEXTO_NA_PASTA_COMUM = "caminho fixo na pasta temporária comum: use tmp_path ou TemporaryDirectory()"
NOME_FIXO_NA_PASTA_COMUM = "gettempdir() com um nome fixo: use mkdtemp(prefix=…) ou TemporaryDirectory()"
BASETEMP_COM_CAMINHO_FIXO = "--basetemp com caminho fixo: tire-o ou use --basetemp=\"$(mktemp -d)\""


def nome_da_funcao_chamada(chamada):
    """`os.path.join(…)` → "join", `gettempdir()` → "gettempdir"; None se não for um nome."""
    if isinstance(chamada.func, ast.Attribute):
        return chamada.func.attr
    return chamada.func.id if isinstance(chamada.func, ast.Name) else None


def erro_do_texto(no, pai):
    """Porque este texto literal é um caminho temporário fixo; None se não for."""
    if BASETEMP_FIXO.search(no.value):
        return BASETEMP_COM_CAMINHO_FIXO
    pedaco_do_meio = isinstance(pai, ast.JoinedStr) and pai.values[0] is not no
    argumento_dir = isinstance(pai, ast.keyword) and pai.arg == "dir"
    if COMECA_NA_PASTA_COMUM.match(no.value) and not pedaco_do_meio and not argumento_dir:
        return TEXTO_NA_PASTA_COMUM
    return None


def junta_caminhos(no):
    """True se `no` é uma chamada que junta caminhos: `join(…)`, `Path(…)`."""
    return isinstance(no, ast.Call) and nome_da_funcao_chamada(no) in QUEM_JUNTA_CAMINHOS


def erro_do_gettempdir(no, pais):
    """Porque este `gettempdir()` monta um caminho fixo; None se estiver sozinho (`mkdtemp(dir=gettempdir())`)."""
    if not isinstance(no, ast.Call) or nome_da_funcao_chamada(no) != "gettempdir":
        return None
    pai = pais.get(no)
    while junta_caminhos(pai) and len(pai.args) == 1:  # `Path(gettempdir())` sozinho ainda não fixa um nome
        pai = pais.get(pai)
    somado = isinstance(pai, ast.BinOp) and isinstance(pai.op, (ast.Div, ast.Add))
    return NOME_FIXO_NA_PASTA_COMUM if somado or junta_caminhos(pai) else None


def caminhos_temporarios_fixos(fonte):
    """[(linha, motivo)] dos caminhos temporários fixos num arquivo de teste Python."""
    pais = {filho: pai for pai in ast.walk(ast.parse(fonte)) for filho in ast.iter_child_nodes(pai)}
    achados = []
    for no, pai in pais.items():
        texto = isinstance(no, ast.Constant) and isinstance(no.value, str)
        erro = erro_do_texto(no, pai) if texto else erro_do_gettempdir(no, pais)
        achados += [(no.lineno, erro)] if erro else []
    return sorted(achados)


def e_teste_dos_caminhos(caminho):
    return (bool(ARQUIVOS_DE_TESTE_DOS_CAMINHOS.search(caminho))
            and not any(caminho.startswith(fora) or f"/{fora}" in caminho for fora in FORA_DOS_CAMINHOS_FIXOS))


# Nos exemplos, a opção vem de uma variável: escrita por inteiro, o próprio molde se acusaria.
OPCAO_DO_PYTEST = "--basetemp="


class DetectorDeCaminhosFixos(unittest.TestCase):

    def test_recusa_o_caminho_fixo_na_pasta_temporaria_comum(self):
        fonte = ("saida = 'saida.json'\nalvo = '/tmp/saida.json'\nbase = Path('/tmp') / 'x'\n"
                 "cache = '/var/tmp/cache'\nnome = f'/tmp/{saida}'\n"
                 f"args = ['{OPCAO_DO_PYTEST}/tmp/x', '{OPCAO_DO_PYTEST}.tmp']\n")
        self.assertEqual(caminhos_temporarios_fixos(fonte), [
            (2, TEXTO_NA_PASTA_COMUM), (3, TEXTO_NA_PASTA_COMUM), (4, TEXTO_NA_PASTA_COMUM),
            (5, TEXTO_NA_PASTA_COMUM), (6, BASETEMP_COM_CAMINHO_FIXO), (6, BASETEMP_COM_CAMINHO_FIXO)])

    def test_recusa_o_gettempdir_com_nome_fixo(self):
        fonte = ("a = os.path.join(tempfile.gettempdir(), 'x')\nb = Path(gettempdir()) / 'x'\n"
                 "c = gettempdir() + '/x'\nd = Path(gettempdir(), 'x')\n")
        self.assertEqual(caminhos_temporarios_fixos(fonte), [(linha, NOME_FIXO_NA_PASTA_COMUM) for linha in (1, 2, 3, 4)])

    def test_deixa_a_pasta_propria_de_cada_teste(self):
        fonte = ("def test_a(tmp_path):\n    (tmp_path / 'saida.json').write_text('x')\n"
                 "pasta = self.enterContext(tempfile.TemporaryDirectory(prefix='nome-'))\n"
                 "outra = tempfile.mkdtemp(dir='/tmp')\nbase = tempfile.mkdtemp(dir=tempfile.gettempdir())\n"
                 f"args = ['{OPCAO_DO_PYTEST}$(mktemp -d)', f'{OPCAO_DO_PYTEST}{{pasta}}']\n"
                 "comando = 'cp .env /tmp/x'\nmeio = f'{pasta}/tmp/x'\nnumero = 42\n")
        self.assertEqual(caminhos_temporarios_fixos(fonte), [])

    def test_so_julga_os_arquivos_de_teste(self):
        self.assertEqual([e_teste_dos_caminhos(c) for c in ("tests/x.py", "src/test_y.py", "src/y_test.py", "src/y.py",
                                                           "vendor/tests/z.py")],
                         [True, True, True, False, False])


class CaminhosTemporariosFixos(TresVerificacoesDaCatraca, unittest.TestCase):
    REGRA = "caminhos-temporarios-fixos"
    CONSELHO = "escreva na pasta que a ferramenta dá a cada teste (tmp_path, TemporaryDirectory, mkdtemp)"

    def medir(self):
        textos = ler_do_git([caminho for caminho in arquivos_do_indice() if e_teste_dos_caminhos(caminho)])
        return {caminho: {"caminhosFixos": len(fixos)} for caminho, texto in textos.items()
                if (fixos := caminhos_temporarios_fixos(texto))}

    def julga(self, caminho, metrica):
        return e_teste_dos_caminhos(caminho)


if __name__ == "__main__":
    unittest.main()
