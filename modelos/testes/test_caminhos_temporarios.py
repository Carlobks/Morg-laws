"""Nenhum caminho temporário fixo no código de testes (Morg-laws: não piorar; testes isolados e paralelos).

Duas corridas ao mesmo tempo (duas sessões na mesma máquina, ou o `pytest -n`) que escrevem no mesmo caminho fixo
apagam o trabalho uma da outra. Nos arquivos de teste Python, lidos pela árvore, é recusado:
- um texto que começa por `/tmp`, `/var/tmp`, `/private/tmp` ou `/dev/shm` (`"/tmp/saida.json"`, `b"/tmp/x"`,
  `Path("/tmp") / "x"`, `f"/tmp/{nome}"`, `mkdtemp(prefix="/tmp/fixo-")`);
- a pasta temporária comum com um NOME FIXO junto: só pedaços literais, sem nada que mude a cada corrida
  (`join(gettempdir(), "x")`, `Path(gettempdir()) / "x"`, `+ "/x"`, `f"{gettempdir()}/x"`, `"%s/x" % …`,
  `"{}/x".format(…)`, `"/".join([…, "x"])`, `Path(…).joinpath("x")`). A pasta é `gettempdir()`, `gettempdirb()`,
  `tempfile.tempdir`, `TMPDIR`, `TMP` ou `TEMP` do ambiente, ou uma variável do MESMO arquivo ligada direto a uma delas.
  Um nome que vem de uma variável, de `uuid4()` ou de `str(pid)` passa: é onde cada corrida põe o seu;
- um `--basetemp` com caminho fixo (um valor como `/tmp/x`, `.tmp` ou `$TMPDIR/x` depois do `=` ou de um espaço, ou no
  item seguinte de uma lista): o pytest esvazia essa pasta às cegas no início de cada corrida, e a corrida ao lado
  perde a sua.
A forma certa é a pasta que a ferramenta dá a cada teste e apaga no fim: `tmp_path` (pytest),
`self.enterContext(TemporaryDirectory())` (unittest), `mkdtemp(prefix="nome-")` com a limpeza registrada, e, no
pytest, nunca um `--basetemp` comum; com várias sessões, `--basetemp="$(mktemp -d)"`. É a regra do molde TypeScript caminhos-temporarios.test.ts.
O `dir="/tmp"` (só a raiz) de um `mkdtemp` passa: a pasta criada lá dentro é única. Quem registra a limpeza fica por
conta da revisão: um `mkdtemp()` ou um `NamedTemporaryFile(delete=False)` sem limpeza não é caminho fixo e não é acusado.
A variável vale só no escopo onde foi ligada (a função, ou o arquivo) e só se TODA ligação dela ali é a pasta: um
parâmetro homónimo ou uma reatribuição a tira da conta. Um caminho com um pedaço que muda (`gettempdir() + "/" + nome`,
`"{}/{}".format(gettempdir(), nome)`) não é fixo.
Limites conhecidos: um caminho montado em pedaços (`"/tm" + "p"`, `join("/", "tmp", "x")`, `gettempdir() + os.sep + "x"`,
`"%s/%s" % (gettempdir(), "x")`, `"{}".format(gettempdir()) + "/x"`, `gettempdir().rstrip("/") + "/x"`) ou numa variável
que vem de outro arquivo ou que não foi ligada direto à pasta (`pasta = Path(gettempdir())`, o walrus `(p := gettempdir())`),
a pasta com apelido (`from tempfile import gettempdir as g`), um caminho do Windows (`C:\\Temp`) e um caminho fixo fora
do código Python (`pytest.ini`, scripts de shell) passam: ver o caminho por esses desvios pediria seguir valores, e a
revisão fica com eles; a opção do pytest com um valor sem `/`, `.`, `~` nem `$` na frente (`out`), depois de um espaço ou
no item seguinte, também passa, para não acusar a prosa, mas com o sinal de igual esse mesmo valor é recusado; um texto de exemplo que
começa por `/tmp` (uma mensagem, um comando citado, o padrão de uma regex) é recusado: comece-o por outra palavra; a
raiz guardada numa variável (`base = "/tmp"; mkdtemp(dir=base)`) é recusada na atribuição.
Linha de base: tests/linhas-de-base/caminhos-temporarios-fixos.json (linha_de_base.py).
Instalar: copiar para `tests/` do projeto e ajustar o bloco abaixo.
"""

import ast
import re
import unittest

from linha_de_base import TresVerificacoesDaCatraca, arquivos_do_indice, ler_do_git

# Ajuste ao projeto. Arquivo de teste: numa pasta tests/ ou test/, ou com o nome test_*.py ou *_test.py.
ARQUIVOS_DE_TESTE_DOS_CAMINHOS = re.compile(
    r"(?:^|/)tests?/.*\.py$|(?:^|/)(?:test_[^/]*|[^/]*_test|conftest|tests)\.py$")
FORA_DOS_CAMINHOS_FIXOS = ("vendor/", "node_modules/")

COMECA_NA_PASTA_COMUM = re.compile(r"^/(?:private/)?(?:var/)?tmp(?:/|$)|^/dev/shm(?:/|$)")
SO_A_RAIZ_DA_PASTA_COMUM = re.compile(r"^/(?:(?:private/)?var/)?tmp/?$")
BASETEMP_FIXO = re.compile(r"--basetemp(?:=[\"']?(?:[\w./~]|\$\{?\w)|\s+[\"']?(?:[/.~]|\$\{?\w))")
VALOR_FIXO_DO_BASETEMP = re.compile(r"^[\"']?(?:[/.~]|\$\{?\w)")
QUEM_JUNTA_CAMINHOS = {"join", "Path", "PurePath", "PosixPath", "WindowsPath", "PureWindowsPath"}
QUEM_DA_A_PASTA_COMUM = {"gettempdir", "gettempdirb"}
VARIAVEIS_DA_PASTA_COMUM = {"TMPDIR", "TMP", "TEMP"}

TEXTO_NA_PASTA_COMUM = "caminho fixo na pasta temporária comum: use tmp_path ou TemporaryDirectory()"
NOME_FIXO_NA_PASTA_COMUM = "pasta temporária comum com um nome fixo: use mkdtemp(prefix=…) ou TemporaryDirectory()"
BASETEMP_COM_CAMINHO_FIXO = "--basetemp com caminho fixo: use --basetemp=\"$(mktemp -d)\" (ou tire-o, se só uma corrida roda por vez)"


def nome_da_funcao_chamada(chamada):
    """`os.path.join(…)` → "join", `gettempdir()` → "gettempdir"; None se não for um nome."""
    if isinstance(chamada.func, ast.Attribute):
        return chamada.func.attr
    return chamada.func.id if isinstance(chamada.func, ast.Name) else None


def e_texto_literal(no):
    return isinstance(no, ast.Constant) and isinstance(no.value, (str, bytes))


def valor_do_texto(no):
    return no.value.decode("latin-1") if isinstance(no.value, bytes) else no.value


def basetemp_em_dois_itens(lista):
    """Os itens `"--basetemp"` seguidos de um caminho fixo, numa lista ou tupla de argumentos."""
    return [item for item, seguinte in zip(lista.elts, lista.elts[1:])
            if e_texto_literal(item) and item.value == "--basetemp" and e_texto_literal(seguinte)
            and VALOR_FIXO_DO_BASETEMP.match(valor_do_texto(seguinte))]


def e_so_a_raiz_no_dir(no, texto, pais):
    """`mkdtemp(dir="/tmp")` e `mkdtemp(dir=Path("/tmp"))`: a pasta criada lá dentro é única."""
    while junta_caminhos(pais.get(no)) and len(pais[no].args) == 1:
        no = pais[no]
    pai = pais.get(no)
    return bool(isinstance(pai, ast.keyword) and pai.arg == "dir" and SO_A_RAIZ_DA_PASTA_COMUM.match(texto))


def erro_do_texto(no, pais):
    """Porque este texto literal é um caminho temporário fixo; None se não for."""
    texto = valor_do_texto(no)
    if BASETEMP_FIXO.search(texto):
        return BASETEMP_COM_CAMINHO_FIXO
    pai = pais.get(no)
    pedaco_do_meio = isinstance(pai, ast.JoinedStr) and pai.values[0] is not no
    so_a_raiz_no_dir = e_so_a_raiz_no_dir(no, texto, pais)
    if COMECA_NA_PASTA_COMUM.match(texto) and not pedaco_do_meio and not so_a_raiz_no_dir:
        return TEXTO_NA_PASTA_COMUM
    return None


def junta_caminhos(no):
    """True se `no` é uma chamada que junta caminhos: `join(…)`, `Path(…)`."""
    return isinstance(no, ast.Call) and nome_da_funcao_chamada(no) in QUEM_JUNTA_CAMINHOS


def e_variavel_de_ambiente_da_pasta_comum(no):
    """`os.environ["TMPDIR"]`, `os.getenv("TMP")` ou `os.environ.get("TEMP")`."""
    if isinstance(no, ast.Subscript):
        dono, chave = no.value, no.slice
    elif isinstance(no, ast.Call) and no.args:
        dono, chave = no.func, no.args[0]
    else:
        return False
    return (ast.unparse(dono).endswith(("environ", "environ.get", "getenv"))
            and isinstance(chave, ast.Constant) and chave.value in VARIAVEIS_DA_PASTA_COMUM)


def e_pasta_temporaria(no, nomes):
    """`gettempdir()`, `tempfile.tempdir`, o TMPDIR do ambiente ou o uso de uma variável ligada a uma delas (`nomes`)."""
    if isinstance(no, ast.Call) and nome_da_funcao_chamada(no) in QUEM_DA_A_PASTA_COMUM:
        return True
    if isinstance(no, ast.Attribute):
        return no.attr == "tempdir" and isinstance(no.value, ast.Name) and no.value.id == "tempfile"
    if isinstance(no, ast.Name):
        return no in nomes
    return e_variavel_de_ambiente_da_pasta_comum(no)


ESCOPOS_DE_NOMES = (ast.Module, ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda)


def escopo_do_no(no, pais):
    """A função (ou o arquivo) onde este nó está."""
    while not isinstance(no, ESCOPOS_DE_NOMES):
        no = pais[no]
    return no


def valor_ligado_ao_nome(nome, pais):
    """O valor de `pasta = valor` ou `pasta: str = valor`; None se o nome é ligado de outro jeito (for, with, +=)."""
    pai = pais[nome]
    simples = (isinstance(pai, ast.Assign) and nome in pai.targets) or (isinstance(pai, ast.AnnAssign) and pai.target is nome)
    return pai.value if simples else None


def ligacoes_dos_nomes(pais):
    """{(escopo, nome): [valor de cada ligação; None quando não é uma atribuição simples]}, parâmetros incluídos."""
    ligacoes = {}
    for no in pais:
        if isinstance(no, ast.Name) and isinstance(no.ctx, ast.Store):
            chave, valor = (escopo_do_no(no, pais), no.id), valor_ligado_ao_nome(no, pais)
        elif isinstance(no, ast.arg):
            chave, valor = (escopo_do_no(no, pais), no.arg), None
        else:
            continue
        ligacoes.setdefault(chave, []).append(valor)
    return ligacoes


def liga_so_a_pasta_comum(ligados):
    return all(e_pasta_temporaria(valor, set()) for valor in ligados)


def nomes_da_pasta_comum(pais):
    """Os usos de um nome que o arquivo liga, no mesmo escopo, só a uma pasta temporária comum: `pasta = gettempdir()`."""
    ligacoes = ligacoes_dos_nomes(pais)
    usos = set()
    for no in pais:
        if not isinstance(no, ast.Name):
            continue
        escopo = escopo_do_no(no, pais)
        while (escopo, no.id) not in ligacoes and pais.get(escopo) is not None:  # o nome é de um escopo de fora
            escopo = escopo_do_no(pais[escopo], pais)
        if liga_so_a_pasta_comum(ligacoes.get((escopo, no.id), [None])):
            usos.add(no)
    return usos


def tem_texto_alem_dos_buracos(no, buraco):
    """True se o texto literal `no` tem algo além dos `buraco`s (`%s`, `{}`): «/x» tem, «%s» não."""
    return e_texto_literal(no) and isinstance(no.value, str) and bool(re.sub(buraco, "", no.value))


def e_operador_de_caminho(no):
    return isinstance(no, ast.BinOp) and isinstance(no.op, (ast.Div, ast.Add))


def folhas_da_conta(no):
    """Os pedaços de uma conta de `+` e `/`: `a + b / c` → [a, b, c]."""
    return folhas_da_conta(no.left) + folhas_da_conta(no.right) if e_operador_de_caminho(no) else [no]


def so_texto_fixo_ao_redor(unidade, pais):
    """False se a conta de `+` e `/` onde `unidade` está traz um pedaço que muda: `gettempdir() + "/" + nome`."""
    topo = unidade
    while e_operador_de_caminho(pais.get(topo)):
        topo = pais[topo]
    return all(e_texto_literal(folha) for folha in folhas_da_conta(topo) if folha is not unidade)


def e_conta_com_nome_fixo(conta):
    """`gettempdir() + "/x"`, `Path(…) / "x"` e `"%s/x" % gettempdir()`; o resto da conta fica com `so_texto_fixo_ao_redor`."""
    if isinstance(conta.op, ast.Mod):
        return tem_texto_alem_dos_buracos(conta.left, r"%\w")
    return isinstance(conta.op, (ast.Div, ast.Add))


def e_chamada_com_nome_fixo(filho, chamada):
    """`join(gettempdir(), "x")` e `"{}/x".format(gettempdir())` (`"{}/{}".format(gettempdir(), nome)` tem nome que muda)."""
    if junta_caminhos(chamada):
        return all(e_texto_literal(outro) for outro in chamada.args if outro is not filho)
    if isinstance(chamada.func, ast.Attribute) and chamada.func.attr == "format":
        outros = [outro for outro in chamada.args if outro is not filho] + [palavra.value for palavra in chamada.keywords]
        return (tem_texto_alem_dos_buracos(chamada.func.value, r"\{\w*\}")
                and all(e_texto_literal(outro) for outro in outros))
    return False


def e_lista_com_nome_fixo(filho, lista, pais):
    """`"/".join([gettempdir(), "x"])`."""
    chamada = pais.get(lista)
    juntando = (isinstance(chamada, ast.Call) and isinstance(chamada.func, ast.Attribute)
                and chamada.func.attr == "join" and e_texto_literal(chamada.func.value))
    outros = [item for item in lista.elts if item is not filho]
    return juntando and bool(outros) and all(e_texto_literal(outro) for outro in outros)


def e_joinpath_com_nome_fixo(atributo, pais):
    """`Path(gettempdir()).joinpath("x")`."""
    chamada = pais.get(atributo)
    return (atributo.attr == "joinpath" and isinstance(chamada, ast.Call) and bool(chamada.args)
            and all(e_texto_literal(nome) for nome in chamada.args))


def e_nome_fixo(filho, pai, pais):
    """True se `pai` junta `filho` (uma pasta temporária) só a pedaços literais: um nome fixo."""
    if isinstance(pai, ast.BinOp):
        return e_conta_com_nome_fixo(pai)
    if isinstance(pai, ast.Call):
        return e_chamada_com_nome_fixo(filho, pai)
    if isinstance(pai, ast.JoinedStr):  # f"{gettempdir()}/x": um só buraco e algum texto fixo
        return (sum(isinstance(parte, ast.FormattedValue) for parte in pai.values) == 1
                and any(isinstance(parte, ast.Constant) for parte in pai.values))
    if isinstance(pai, (ast.List, ast.Tuple)):
        return e_lista_com_nome_fixo(filho, pai, pais)
    return isinstance(pai, ast.Attribute) and e_joinpath_com_nome_fixo(pai, pais)


def unidade_do_nome_fixo(filho, pai, pais):
    """O nó que junta o nome fixo à pasta: na conta de `+` e `/` é o próprio filho, no resto o pai (ou a chamada dele)."""
    if e_operador_de_caminho(pai):
        return filho
    return pais.get(pai) if isinstance(pai, (ast.List, ast.Tuple, ast.Attribute)) else pai


def erro_da_pasta_temporaria(no, pais):
    """Porque esta pasta temporária comum monta um caminho fixo; None se estiver sozinha ou com nome próprio."""
    filho, pai = no, pais.get(no)
    # `Path(pasta)` sozinho e o `{pasta}` de uma f-string ainda não fixam um nome: o que importa é o que os usa.
    while (junta_caminhos(pai) and len(pai.args) == 1) or isinstance(pai, ast.FormattedValue):
        filho, pai = pai, pais.get(pai)
    fixo = e_nome_fixo(filho, pai, pais) and so_texto_fixo_ao_redor(unidade_do_nome_fixo(filho, pai, pais), pais)
    return NOME_FIXO_NA_PASTA_COMUM if fixo else None


def erros_do_no(no, pais, nomes):
    """[(linha, motivo)] que este nó acusa."""
    if e_texto_literal(no):
        erro = erro_do_texto(no, pais)
    elif isinstance(no, (ast.List, ast.Tuple)):
        return [(item.lineno, BASETEMP_COM_CAMINHO_FIXO) for item in basetemp_em_dois_itens(no)]
    else:
        erro = erro_da_pasta_temporaria(no, pais) if e_pasta_temporaria(no, nomes) else None
    return [(no.lineno, erro)] if erro else []


def caminhos_temporarios_fixos(fonte):
    """[(linha, motivo)] dos caminhos temporários fixos num arquivo de teste Python."""
    arvore = ast.parse(fonte)
    pais = {filho: pai for pai in ast.walk(arvore) for filho in ast.iter_child_nodes(pai)}
    nomes = nomes_da_pasta_comum(pais)
    return sorted(achado for no in pais for achado in erros_do_no(no, pais, nomes))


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

    def test_recusa_o_gettempdir_com_nome_fixo_em_qualquer_forma(self):
        fonte = ("a = f'{gettempdir()}/x'\nb = '%s/x' % gettempdir()\nc = '{}/x'.format(gettempdir())\n"
                 "d = '/'.join([gettempdir(), 'x'])\ne = Path(gettempdir()).joinpath('x')\nf = PurePath(gettempdir(), 'x')\n"
                 "g = PosixPath(gettempdir(), 'x')\nh = tempfile.tempdir + '/x'\ni = os.environ['TMPDIR'] + '/x'\n"
                 "j = os.getenv('TMP') + '/x'\nk = os.environ.get('TEMP') + '/x'\nl = gettempdirb() + b'/x'\n"
                 "pasta = gettempdir()\nm = os.path.join(pasta, 'x')\nn = (gettempdir()) + '/x'\n"
                 "o = os.path.join(Path(gettempdir()), 'x')\n")
        self.assertEqual(caminhos_temporarios_fixos(fonte),
                         [(linha, NOME_FIXO_NA_PASTA_COMUM) for linha in (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 14, 15, 16)])

    def test_deixa_o_gettempdir_com_nome_proprio_ou_sozinho(self):
        fonte = ("a = Path(tempfile.gettempdir())\nb = Path(gettempdir()) / sufixo_unico\n"
                 "c = os.path.join(tempfile.gettempdir(), str(uuid.uuid4()))\nd = f'{gettempdir()}'\n"
                 "e = f'{gettempdir()}{nome}'\nf = '%s' % gettempdir()\ng = '{}'.format(gettempdir())\n"
                 "h = gettempdir() + sufixo\ni = os.environ['HOME'] + '/x'\nj = os.environ.get('HOME')\n"
                 "k = ['x', gettempdir()]\nl = Path(gettempdir()).joinpath(nome)\nm = {}['TMP'] + '/x'\n"
                 "n = tempfile.mkdtemp(dir=Path(gettempdir()))\no = f'{gettempdir()}/{nome}'\n"
                 "p = '/'.join([gettempdir()])\nq = '/'.split([gettempdir(), 'x'])\nr = config.tempdir + '/x'\n"
                 "s = Path(gettempdir()).joinpath()\nt = ajuda(Path(gettempdir()).joinpath, 'x')\n"
                 "u = os.fspath(gettempdir())\nv = gettempdir() * 2\n")
        self.assertEqual(caminhos_temporarios_fixos(fonte), [])

    def test_deixa_o_nome_que_muda_numa_conta_encadeada_ou_no_format(self):
        fonte = ("a = gettempdir() + '/' + nome\nb = f'{gettempdir()}/' + nome\nc = Path(gettempdir()) / 'proj' / nome\n"
                 "d = '{}/{}'.format(gettempdir(), nome)\ne = '{0}/{1}'.format(gettempdir(), uuid4())\n"
                 "f = '{}/{x}'.format(gettempdir(), x=nome)\ng = os.path.join(gettempdir(), 'x') + nome\n"
                 "h = '%s/x' % gettempdir() + nome\ni = '/x/' + gettempdir() + '/' + nome\nj = Path(gettempdir()).joinpath('x') + nome\n"
                 "k = '/'.join([gettempdir(), 'x']) + nome\n")
        self.assertEqual(caminhos_temporarios_fixos(fonte), [])

    def test_recusa_o_nome_fixo_numa_conta_encadeada_ou_no_format(self):
        fonte = ("a = gettempdir() + '/a' + '/b'\nb = '/x' + (gettempdir() + '/y')\nc = Path(gettempdir()) / 'a' / 'b'\n"
                 "d = '{}/{}'.format(gettempdir(), 'x')\ne = '{}/{x}'.format(gettempdir(), x='x')\n")
        self.assertEqual(caminhos_temporarios_fixos(fonte), [(linha, NOME_FIXO_NA_PASTA_COMUM) for linha in (1, 2, 3, 4, 5)])

    def test_a_variavel_vale_so_no_escopo_onde_foi_ligada(self):
        fonte = ("def a(pasta):\n    return os.path.join(pasta, 'x')\n\ndef b():\n    pasta = gettempdir()\n"
                 "    return os.path.join(pasta, 'x')\n\nc = lambda pasta: os.path.join(pasta, 'x')\n\n"
                 "def d():\n    pasta = gettempdir()\n    pasta = outra\n    return os.path.join(pasta, 'x')\n\n"
                 "def e():\n    for pasta in outras:\n        os.path.join(pasta, 'x')\n\n"
                 "def f():\n    pasta: str\n    return os.path.join(pasta, 'x')\n\nos.path.join(solta, 'x')\n")
        self.assertEqual(caminhos_temporarios_fixos(fonte), [(6, NOME_FIXO_NA_PASTA_COMUM)])

    def test_a_variavel_do_arquivo_ou_de_fora_da_funcao_vale_e_a_anotada_tambem(self):
        fonte = ("base: str = gettempdir()\n\ndef a():\n    return os.path.join(base, 'x')\n\n"
                 "def b():\n    def c():\n        return os.path.join(base, 'y')\n    return c\n\n"
                 "async def d():\n    base = 1\n    return base\n\nlambda: os.path.join(base, 'z')\n\ndef e(base):\n    return os.path.join(base, 'w')\n")
        self.assertEqual(caminhos_temporarios_fixos(fonte), [(4, NOME_FIXO_NA_PASTA_COMUM), (8, NOME_FIXO_NA_PASTA_COMUM),
                                                              (15, NOME_FIXO_NA_PASTA_COMUM)])

    def test_a_dir_com_a_raiz_dentro_do_path_passa_e_com_pasta_fixa_nao(self):
        fonte = ("a = tempfile.mkdtemp(dir=Path('/tmp'))\nb = tempfile.mkdtemp(dir=Path('/tmp/fixo'))\n"
                 "c = tempfile.mkdtemp(dir=Path('/tmp', 'x'))\nd = tempfile.mkdtemp(dir=Path(Path('/var/tmp')))\n")
        self.assertEqual(caminhos_temporarios_fixos(fonte), [(2, TEXTO_NA_PASTA_COMUM), (3, TEXTO_NA_PASTA_COMUM)])

    def test_recusa_o_basetemp_com_espaco_variavel_ou_em_dois_itens(self):
        sem_valor = OPCAO_DO_PYTEST.rstrip("=")
        fonte = (f"a = '{sem_valor} .tmp'\nb = ['{sem_valor}', '.tmp']\nc = '{OPCAO_DO_PYTEST}$TMPDIR/x'\n"
                 f"d = '{OPCAO_DO_PYTEST}${{TMPDIR}}/x'\ne = ('{sem_valor}', '/var/x')\n")
        self.assertEqual(caminhos_temporarios_fixos(fonte), [(linha, BASETEMP_COM_CAMINHO_FIXO) for linha in (1, 2, 3, 4, 5)])

    def test_deixa_o_basetemp_sem_caminho_fixo(self):
        sem_valor = OPCAO_DO_PYTEST.rstrip("=")
        fonte = (f"a = '{sem_valor} com o caminho de cada corrida'\nb = ['{sem_valor}', '$(mktemp -d)']\n"
                 f"c = ['{sem_valor}', pasta]\nd = ['{sem_valor}']\ne = ['x', '{sem_valor}']\nf = [1, 2]\n"
                 "g = ['-o', '/var/x']\nh = ['--saida', '.cache']\n")
        self.assertEqual(caminhos_temporarios_fixos(fonte), [])

    def test_recusa_a_dir_fixa_e_as_outras_raizes_temporarias(self):
        fonte = ("a = tempfile.mkdtemp(dir='/tmp/fixo')\nb = tempfile.TemporaryDirectory(dir='/tmp/fixo')\n"
                 "c = b'/tmp/x'\nd = '/private/tmp/x'\ne = '/dev/shm/x'\nf = '/private/var/tmp/x'\n"
                 "g = tempfile.mkdtemp(prefix='/tmp/fixo/n-')\n")
        self.assertEqual(caminhos_temporarios_fixos(fonte), [(linha, TEXTO_NA_PASTA_COMUM) for linha in range(1, 8)])

    def test_deixa_o_que_so_parece_pasta_temporaria(self):
        fonte = ("a = '/tmpx/y'\nb = b'/tmpx'\nc = '/dev/shmx'\nd = tempfile.mkdtemp(dir='/var/tmp')\n"
                 "e = tempfile.mkdtemp(dir='/tmp/')\nf = b'texto'\ng = 5\n")
        self.assertEqual(caminhos_temporarios_fixos(fonte), [])

    def test_deixa_a_pasta_propria_de_cada_teste(self):
        fonte = ("def test_a(tmp_path):\n    (tmp_path / 'saida.json').write_text('x')\n"
                 "pasta = self.enterContext(tempfile.TemporaryDirectory(prefix='nome-'))\n"
                 "outra = tempfile.mkdtemp(dir='/tmp')\nbase = tempfile.mkdtemp(dir=tempfile.gettempdir())\n"
                 f"args = ['{OPCAO_DO_PYTEST}$(mktemp -d)', f'{OPCAO_DO_PYTEST}{{pasta}}']\n"
                 "comando = 'cp .env /tmp/x'\nmeio = f'{pasta}/tmp/x'\nnumero = 42\n")
        self.assertEqual(caminhos_temporarios_fixos(fonte), [])

    def test_so_julga_os_arquivos_de_teste(self):
        self.assertEqual([e_teste_dos_caminhos(c) for c in ("tests/x.py", "src/test_y.py", "src/y_test.py", "src/y.py",
                                                           "vendor/tests/z.py", "conftest.py", "tests/conftest.py",
                                                           "app/tests.py", "x/vendor/tests/a.py", "node_modules/t/tests/a.py",
                                                           "app/contests.py")],
                         [True, True, True, False, False, True, True, True, False, False, False])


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
