"""As duas línguas dão o mesmo veredito: a mesma pasta de casos, corrida pelo molde Python e pelo molde TypeScript
da mesma regra, aprova e reprova os mesmos casos. Isso mostra que os limites, as listas e as linhas de base são iguais.

Um projeto misto leva os moldes das duas línguas. Os casos de uma regra entram juntos, cada um na sua pasta
(`casos/<n>/`), e cada molde corre UMA vez por regra: um caso é reprovado quando a falha cita a pasta dele. Nas regras
de texto (tamanho de arquivo, nomes de arquivo e de pasta, alarmes) os dois moldes julgam os MESMOS arquivos. Nas de
código (tamanho de função, identificadores, nomes de topo, testes saltados) cada molde lê a sua língua, e o caso leva
gémeos: o arquivo .py e o .ts com o mesmo defeito, ou a mesma forma certa. Um caso com «fora do índice» fica no disco
sem `git add`. Os cenários de linha de base (o alarme que muda de arquivo, a base partilhada criada pelas duas
línguas) correm à parte, com commits.
Rodar como script imprime a tabela dos vereditos: py tests/test_as_duas_linguas.py
"""

import json
import os
import shutil
import subprocess
import sys
import unittest
from unittest import mock

from carregar_modelos import MODELOS
from projeto_de_exemplo import escrever, git
from projeto_de_exemplo_ts import apagar_ts, montar_ts, rodar_vitest

MOLDES = {"tamanho-de-arquivo": "test_tamanho_dos_arquivos.py", "tamanho-de-funcao": "test_tamanho_das_funcoes.py",
          "nomes-genericos": "test_nomes.py", "nomes-unicos": "test_nomes_unicos.py", "alarmes": "test_alarmes.py",
          "testes-pulados": "test_testes_pulados.py", "caminhos-temporarios-fixos": "test_caminhos_temporarios.py"}
MOLDES_TS_COM_OUTRO_NOME = {"caminhos-temporarios-fixos": "caminhos-temporarios"}  # o resto: o nome da regra
FORA_DO_INDICE = "fora do índice"
CAMINHOS = "caminhos-temporarios-fixos"
OPCAO = "--basetemp"  # escrita por inteiro com um valor, uma linha daqui seria ela mesma um caminho fixo


def corpo(linhas, recuo="    "):
    return "".join(f"{recuo}passo_{numero} = {numero}\n" for numero in range(linhas))


def corpo_ts(linhas, recuo="    "):
    return "".join(f"{recuo}const passo{numero} = {numero}\n" for numero in range(linhas))


TEXTO = [  # (regra, caso, arquivos julgados pelos dois moldes, veredito)
    ("tamanho-de-arquivo", "500 linhas", {"no_limite.py": "x = 1\n" * 500}, "aprova"),
    ("tamanho-de-arquivo", "501 linhas em .py", {"acima.py": "x = 1\n" * 501}, "reprova"),
    ("tamanho-de-arquivo", "501 linhas em .ts", {"acima.ts": "const x = 1\n" * 501}, "reprova"),
    ("tamanho-de-arquivo", "600 linhas em .txt", {"notas.txt": "nota\n" * 600}, "aprova"),
    ("nomes-genericos", "arquivo utils.py", {"utils.py": "x = 1\n"}, "reprova"),
    ("nomes-genericos", "parte Comum de um nome", {"instalar.Comum.ps1": "x\n"}, "reprova"),
    ("nomes-genericos", "nome composto", {"bar_helper.md": "x\n"}, "aprova"),
    ("nomes-genericos", "utils.py e utils.ts fora do índice", {"utils.py": "x = 1\n", "utils.ts": "", FORA_DO_INDICE: ""},
     "aprova"),
    ("nomes-unicos", "recibo.py e recibo.ts", {"a/recibo.py": "x = 1\n", "b/recibo.ts": ""}, "reprova"),
    ("nomes-unicos", "boleto.ts e boleto.test.ts", {"boleto.ts": "", "boleto.test.ts": ""}, "aprova"),
    ("alarmes", "eslint-disable sem motivo", {"calado.ts": "// eslint-disable-next-line no-console\n"}, "reprova"),
    ("alarmes", "eslint-disable com motivo, sem base", {"motivado.ts": "// eslint-disable-line no-console — o CLI\n"},
     "reprova"),
    ("alarmes", "noqa num .py", {"calado.py": "import os  # noqa: F401 — exemplo\n"}, "reprova"),
    ("alarmes", "texto que fala do alarme", {"fala.ts": "const aviso = 'nada de eslint-disable'\n"}, "aprova"),
]

GEMEOS = [  # (regra, caso, arquivos para o molde Python, arquivos para o molde TypeScript, veredito)
    ("tamanho-de-funcao", "função de 20 linhas", {"vinte.py": "def vinte():\n" + corpo(19)},
     {"vinte.ts": "export function vinte() {\n" + corpo_ts(18) + "}\n"}, "aprova"),
    ("tamanho-de-funcao", "função de 21 linhas", {"longa.py": "def longa():\n" + corpo(20)},
     {"longa.ts": "export function longa() {\n" + corpo_ts(19) + "}\n"}, "reprova"),
    ("tamanho-de-funcao", "decorador fora da conta", {"metodo.py": "class Pedido:\n    @property\n"
                                                      "    def somar(self):\n" + corpo(19, " " * 8)},
     {"metodo.ts": "class Pedido {\n    @registrar()\n    somar() {\n" + corpo_ts(18, " " * 8) + "    }\n}\n"},
     "aprova"),
    ("tamanho-de-funcao", "20 de código e 3 comentários no fim", {"notas.py": "def notas():\n" + corpo(19)
                                                                  + "    # a\n    # b\n    # c\n"},
     {"notas.ts": "export function notas() {\n" + corpo_ts(18) + "    // a\n    // b\n    // c\n}\n"}, "reprova"),
    ("tamanho-de-funcao", "dois métodos com o mesmo nome, o 1.º longo",
     {"correr.py": "class A:\n    def correr(self):\n" + corpo(26, " " * 8) + "class B:\n    def correr(self):\n        pass\n"},
     {"correr.ts": "class A {\n    correr() {\n" + corpo_ts(25, " " * 8) + "    }\n}\nclass B {\n    correr() {}\n}\n"},
     "reprova"),
    ("tamanho-de-funcao", "teste longo", {"test_pedido.py": "class Pedido:\n    def test_soma(self):\n" + corpo(20, " " * 8)},
     {"pedido.test.ts": "describe('pedido', () => {\n    it('soma', () => {\n" + corpo_ts(20, " " * 8)
      + "    })\n})\n"}, "reprova"),
    ("tamanho-de-funcao", "agrupador longo, testes curtos", {"test_caixa.py": "class Caixa:\n"
                                                             + "    def test_a(self):\n        pass\n" * 12},
     {"caixa.test.ts": "describe('caixa', () => {\n" + "    it('a', () => {\n        usar()\n    })\n" * 12
      + "})\n"}, "aprova"),
    ("nomes-genericos", "identificador desempacotado", {"carregar.py": "data, erro = ler()\n"},
     {"carregar.ts": "const { data } = ler()\n"}, "reprova"),
    ("nomes-genericos", "parâmetro genérico", {"pagar.py": "def pagar(info):\n    return info\n"},
     {"pagar.ts": "export function pagar(info: string) {\n    return info\n}\n"}, "reprova"),
    ("nomes-genericos", "campo genérico de um tipo", {"pedido.py": "class Pedido(TypedDict):\n    data: str\n"},
     {"pedido.ts": "interface Pedido { data: string }\n"}, "reprova"),
    ("nomes-genericos", "membro genérico de um enum", {"cor.py": "class Cor(Enum):\n    data = 1\n"},
     {"cor.ts": "export enum Cor { data = 1 }\n"}, "reprova"),
    ("nomes-genericos", "uso não é declaração", {"mostrar.py": "print(pedido.data)\n"},
     {"mostrar.ts": "usar(pedido.data)\n"}, "aprova"),
    ("nomes-genericos", "nome composto", {"somar.py": "dados_do_pedido = 1\n"},
     {"somar.ts": "const dadosDoPedido = 1\n"}, "aprova"),
    ("nomes-unicos", "função de topo repetida", {"frete_a.py": "def calcular_frete():\n    pass\n",
                                                 "frete_b.py": "def calcular_frete():\n    pass\n"},
     {"frete-a.ts": "export function calcularFrete() {}\n", "frete-b.ts": "function calcularFrete() {}\n"},
     "reprova"),
    ("nomes-unicos", "main repetido e nomes locais", {"x_a.py": "def main():\n    total = 1\n",
                                                      "x_b.py": "def main():\n    total = 2\n"},
     {"x-a.ts": "export function main() { const total = 1 }\n",
      "x-b.ts": "export function main() { const total = 2 }\n"}, "aprova"),
    ("testes-pulados", "pula sempre", {"test_salto.py": "@unittest.skip('lento')\ndef test_a(): pass\n"},
     {"salto.test.ts": "it.skip('a', () => {})\n"}, "reprova"),
    ("testes-pulados", "condição sem motivo", {"test_salto.py": "@unittest.skipIf(x, '')\ndef test_a(): pass\n"},
     {"salto.test.ts": "it('a', (contexto) => { contexto.skip(semRede) })\n"}, "reprova"),
    ("testes-pulados", "condição com motivo", {"test_salto.py": "@unittest.skipIf(x, 'rede')\ndef test_a(): pass\n"},
     {"salto.test.ts": "it.skipIf(semRede)('a', () => {})\n"}, "aprova"),
    ("testes-pulados", "o test.skip do Playwright (no vitest pula sempre)", None,
     {"salto.test.ts": "test.skip(semRede, 'precisa da rede')\n"}, "reprova"),
    ("testes-pulados", "salto no corpo, sem condição", {"test_salto.py": "def test_a(self):\n    self.skipTest('x')\n"},
     {"salto.test.ts": "it('a', (contexto) => { contexto.skip('x') })\n"}, "reprova"),
    ("testes-pulados", "salto com motivo num if", {"test_salto.py": "def test_a(self):\n    if x:\n"
                                                    "        self.skipTest('sem rede')\n"},
     {"salto.test.ts": "it('a', (contexto) => { if (semRede) contexto.skip('sem rede') })\n"}, "aprova"),
    ("testes-pulados", "salto com motivo num except/catch", {"test_salto.py": "def test_a(self):\n    try:\n"
                                                              "        import numpy\n    except ImportError:\n"
                                                              "        self.skipTest('sem numpy')\n"},
     {"salto.test.ts": "it('a', async (contexto) => { try { await abrir() } catch { contexto.skip('sem o serviço') } })\n"},
     "aprova"),
    ("testes-pulados", ".only.each (só TypeScript)", None, {"so.test.ts": "test.only.each([1])('a', () => {})\n"},
     "reprova"),
    ("testes-pulados", "as opções { skip: true } do vitest (só TypeScript)", None,
     {"opcoes.test.ts": "it('a', { skip: true }, () => {})\n"}, "reprova"),
    (CAMINHOS, "texto em /tmp", {"test_a.py": "alvo = '/tmp/saida.json'\n"},
     {"a.test.ts": "const alvo = '/tmp/saida.json'\n"}, "reprova"),
    (CAMINHOS, "texto em /var/tmp", {"test_a.py": "alvo = '/var/tmp/cache'\n"},
     {"a.test.ts": "const alvo = '/var/tmp/cache'\n"}, "reprova"),
    (CAMINHOS, "apagar uma pasta fixa", {"test_a.py": "shutil.rmtree('/tmp/x')\n"},
     {"a.test.ts": "rmSync('/tmp/x', { recursive: true })\n"}, "reprova"),
    (CAMINHOS, "join com nome fixo", {"test_a.py": "alvo = os.path.join(tempfile.gettempdir(), 'x')\n"},
     {"a.test.ts": "const alvo = join(tmpdir(), 'x')\n"}, "reprova"),
    (CAMINHOS, "soma com nome fixo", {"test_a.py": "alvo = tempfile.gettempdir() + '/x'\n"},
     {"a.test.ts": "const alvo = tmpdir() + '/x'\n"}, "reprova"),
    (CAMINHOS, "f-string com nome fixo", {"test_a.py": "alvo = f'{tempfile.gettempdir()}/x'\n"},
     {"a.test.ts": "const alvo = `${tmpdir()}/x`\n"}, "reprova"),
    (CAMINHOS, "basetemp com caminho fixo", {"test_a.py": f"args = ['{OPCAO}=.tmp']\n"},
     {"a.test.ts": f"const args = ['{OPCAO}=.tmp']\n"}, "reprova"),
    (CAMINHOS, "texto que só começa como /tmp", {"test_a.py": "alvo = '/tmpx/y'\n"},
     {"a.test.ts": "const alvo = '/tmpx/y'\n"}, "aprova"),
    (CAMINHOS, "pasta própria do teste", {"test_a.py": "pasta = tempfile.mkdtemp(prefix='n-')\n"},
     {"a.test.ts": "const pasta = mkdtempSync(join(tmpdir(), 'n-'))\n"}, "aprova"),
    (CAMINHOS, "pasta temporária sozinha", {"test_a.py": "base = tempfile.gettempdir()\n"},
     {"a.test.ts": "const base = tmpdir()\n"}, "aprova"),
    (CAMINHOS, "comentário que cita /tmp", {"test_a.py": "# guarda em /tmp/x\n"},
     {"a.test.ts": "// guarda em /tmp/x\n"}, "aprova"),
    # Os casos de baixo vieram da auditoria da Fase 3 (B1 a B14); as duas línguas dão hoje o mesmo veredito.
    (CAMINHOS, "pasta temporária sozinha numa f-string", {"test_a.py": "alvo = f'{tempfile.gettempdir()}'\n"},
     {"a.test.ts": "const alvo = `${tmpdir()}`\n"}, "aprova"),
    (CAMINHOS, "nome único junto da pasta", {"test_a.py": "alvo = os.path.join(tempfile.gettempdir(), str(uuid.uuid4()))\n"},
     {"a.test.ts": "const alvo = join(tmpdir(), randomUUID())\n"}, "aprova"),
    (CAMINHOS, "entre parênteses", {"test_a.py": "alvo = (tempfile.gettempdir()) + '/x'\n"},
     {"a.test.ts": "const alvo = (tmpdir()) + '/x'\n"}, "reprova"),
    (CAMINHOS, "dentro de outra chamada", {"test_a.py": "alvo = os.path.join(Path(tempfile.gettempdir()), 'x')\n"},
     {"a.test.ts": "const alvo = join(resolve(tmpdir()), 'x')\n"}, "reprova"),
    (CAMINHOS, "prefixo fixo do mkdtemp", {"test_a.py": "pasta = tempfile.mkdtemp(prefix='/tmp/fixo/n-')\n"},
     {"a.test.ts": "const pasta = mkdtempSync('/tmp/fixo/n-')\n"}, "reprova"),
    (CAMINHOS, "pasta fixa dentro do mkdtemp", {"test_a.py": "pasta = tempfile.mkdtemp(dir='/tmp/fixo')\n"},
     {"a.test.ts": "const pasta = mkdtempSync(join(tmpdir(), 'fixo', 'n-'))\n"}, "reprova"),
    (CAMINHOS, "pasta numa variável do arquivo",
     {"test_a.py": "base = tempfile.gettempdir()\nalvo = os.path.join(base, 'x')\n"},
     {"a.test.ts": "const base = tmpdir()\nconst alvo = join(base, 'x')\n"}, "reprova"),
    (CAMINHOS, "TMPDIR do ambiente", {"test_a.py": "alvo = os.environ['TMPDIR'] + '/x'\n"},
     {"a.test.ts": "const alvo = process.env.TMPDIR + '/x'\n"}, "reprova"),
    (CAMINHOS, "lista juntada com o separador", {"test_a.py": "alvo = '/'.join([tempfile.gettempdir(), 'x'])\n"},
     {"a.test.ts": "const alvo = [tmpdir(), 'x'].join('/')\n"}, "reprova"),
    (CAMINHOS, "pasta /private/tmp do macOS", {"test_a.py": "alvo = '/private/tmp/x'\n"},
     {"a.test.ts": "const alvo = '/private/tmp/x'\n"}, "reprova"),
    (CAMINHOS, "pasta /dev/shm", {"test_a.py": "alvo = '/dev/shm/x'\n"}, {"a.test.ts": "const alvo = '/dev/shm/x'\n"}, "reprova"),
    (CAMINHOS, "basetemp com espaço", {"test_a.py": f"args = '{OPCAO} .tmp'\n"},
     {"a.test.ts": f"const args = '{OPCAO} .tmp'\n"}, "reprova"),
    (CAMINHOS, "basetemp e o valor em dois itens", {"test_a.py": f"args = ['{OPCAO}', '.tmp']\n"},
     {"a.test.ts": f"const args = ['{OPCAO}', '.tmp']\n"}, "reprova"),
    (CAMINHOS, "arquivo de apoio aos testes", {"conftest.py": "alvo = '/tmp/x'\n"},
     {"vitest.setup.ts": "const alvo = '/tmp/x'\n"}, "reprova"),
    (CAMINHOS, "texto em bytes (só Python)", {"test_a.py": "alvo = b'/tmp/x'\n"}, None, "reprova"),
    # Os casos de baixo vieram da reauditoria da Fase 3 (RC1 a RC7).
    (CAMINHOS, "separador e nome que muda", {"test_a.py": "alvo = tempfile.gettempdir() + '/' + nome\n"},
     {"a.test.ts": "const alvo = tmpdir() + '/' + nome\n"}, "aprova"),
    (CAMINHOS, "o format com nome que muda (só Python)", {"test_a.py": "alvo = '{}/{}'.format(tempfile.gettempdir(), nome)\n"},
     None, "aprova"),
    (CAMINHOS, "pasta numa variável anotada",
     {"test_a.py": "base: str = tempfile.gettempdir()\nalvo = os.path.join(base, 'x')\n"},
     {"a.test.ts": "const base: string = tmpdir()\nconst alvo = join(base, 'x')\n"}, "reprova"),
    (CAMINHOS, "parâmetro com o nome da variável da pasta",
     {"test_a.py": "def monta(base):\n    return os.path.join(base, 'x')\n\n\nbase = tempfile.gettempdir()\n"},
     {"a.test.ts": "function monta(base) { return join(base, 'x') }\nconst base = tmpdir()\n"}, "aprova"),
    (CAMINHOS, "pasta fixa e prefixo que muda no mkdtemp",
     {"test_a.py": "pasta = tempfile.mkdtemp(dir=os.path.join(tempfile.gettempdir(), 'fixo'), prefix=nome)\n"},
     {"a.test.ts": "const pasta = mkdtempSync(join(tmpdir(), 'fixo', nome))\n"}, "reprova"),
    (CAMINHOS, "a raiz /tmp só como base do mkdtemp", {"test_a.py": "pasta = tempfile.mkdtemp(dir=Path('/tmp'))\n"},
     {"a.test.ts": "const pasta = mkdtempSync(join('/tmp', 'n-'))\n"}, "aprova"),
    (CAMINHOS, "lista de argumentos que não é o basetemp", {"test_a.py": "args = ['-o', '/var/x']\n"},
     {"a.test.ts": "const args = ['-o', '/var/x']\n"}, "aprova"),
]

# O que o molde TypeScript ainda não faz como o Python: (regra, caso) → porque o TypeScript erra. Na linha, o Python
# tem de dar o esperado e o TypeScript o contrário; quando o TypeScript for corrigido, o teste cai e a linha sai daqui.
# Vazia: as 14 divergências da auditoria da Fase 3 foram corrigidas no TypeScript, nenhuma é diferença da língua.
DIVERGENCIAS_DO_TS = {
}


def montar_projeto_misto():
    """O projeto de exemplo TypeScript com os moldes Python em tests/, como num projeto que usa as duas línguas."""
    pasta = montar_ts()
    for molde in (MODELOS / "testes").glob("*.py"):
        shutil.copy2(molde, pasta / "tests" / molde.name)
    git(pasta, "add", "--", ".")
    return pasta


def rodar_molde_python(pasta, regra):
    resultado = subprocess.run([sys.executable, "-I", "-m", "unittest", "discover", "-s", "tests", "-p", MOLDES[regra]],
                               cwd=pasta, capture_output=True, text=True, encoding="utf-8", errors="replace",
                               check=False, timeout=300)
    return resultado.returncode, resultado.stderr


def rodar_molde_ts(pasta, regra):
    return rodar_vitest(pasta, f"tests/catracas/{MOLDES_TS_COM_OUTRO_NOME.get(regra, regra)}.test.ts")


def casos_da_regra(regra):
    """[(caso, arquivos para o Python, arquivos para o TypeScript, veredito)] de uma regra, os de texto e os gémeos."""
    return ([(caso, arquivos, arquivos, veredito) for r, caso, arquivos, veredito in TEXTO if r == regra]
            + [(caso, de_py, de_ts, veredito) for r, caso, de_py, de_ts, veredito in GEMEOS if r == regra])


def veredito_de_cada_caso(pasta, regra, casos, lado, correr):
    """{número do caso: 'aprova' | 'reprova' | '—'} numa só corrida do molde com todos os casos de um lado."""
    postos = []
    for numero, caso in enumerate(casos):
        arquivos = caso[lado] or {}
        for nome, texto in arquivos.items():
            if nome != FORA_DO_INDICE:
                escrever(pasta / f"casos/{numero}/{nome}", texto)
        if arquivos and FORA_DO_INDICE not in arquivos:
            postos.append(f"casos/{numero}")
    if postos:
        git(pasta, "add", "--", *postos)
    _, saida = correr(pasta, regra)
    vereditos = {numero: ("—" if not caso[lado] else "reprova" if f"casos/{numero}/" in saida else "aprova")
                 for numero, caso in enumerate(casos)}
    git(pasta, "rm", "-r", "-q", "--cached", "--ignore-unmatch", "--", "casos")
    shutil.rmtree(pasta / "casos", ignore_errors=True)
    return vereditos


def veredictos(pasta):
    """[(regra, caso, veredito do Python, veredito do TypeScript, esperado)] de todos os casos."""
    linhas = []
    for regra in MOLDES:
        casos = casos_da_regra(regra)
        do_python = veredito_de_cada_caso(pasta, regra, casos, 1, rodar_molde_python)
        do_ts = veredito_de_cada_caso(pasta, regra, casos, 2, rodar_molde_ts)
        linhas += [(regra, caso[0], do_python[numero], do_ts[numero], caso[3]) for numero, caso in enumerate(casos)]
    return linhas


def de_acordo(linha):
    """Os dois vereditos que existem são iguais entre si e ao esperado; nas divergências conhecidas do TypeScript, o
    Python dá o esperado e o TypeScript o contrário (quando ele for corrigido, a linha deixa de estar de acordo)."""
    regra, caso, do_python, do_ts, esperado = linha
    if (regra, caso) in DIVERGENCIAS_DO_TS:
        return do_python == esperado and do_ts == ("aprova" if esperado == "reprova" else "reprova")
    return all(veredito in ("—", esperado) for veredito in (do_python, do_ts))


def gravar_base(pasta, regra, valores):
    escrever(pasta / "tests" / "linhas-de-base" / f"{regra}.json", json.dumps({"regra": regra, "valores": valores}) + "\n")


def commitar(pasta):
    git(pasta, "add", "--", ".")
    git(pasta, "commit", "-q", "-m", "chore: base")


def cenario_do_alarme_que_muda_de_arquivo(pasta):
    """Achado 3: a base guarda a contagem por tipo; o mesmo alarme noutro arquivo não a sobe, nas duas línguas."""
    escrever(pasta / "src/a.ts", "// eslint-disable-next-line no-console — o CLI\n")
    gravar_base(pasta, "alarmes", {"*": {"eslint-disable": 1}})
    commitar(pasta)
    git(pasta, "rm", "-q", "--", "src/a.ts")
    escrever(pasta / "src/b.ts", "// eslint-disable-next-line no-console — o CLI\n")
    git(pasta, "add", "--", ".")
    return rodar_molde_python(pasta, "alarmes")[0], rodar_molde_ts(pasta, "alarmes")[0]


def cenario_da_base_partilhada(pasta):
    """Achado 4: com a variável, o Python cria a base de nomes únicos e o TypeScript junta-lhe as suas métricas."""
    for nome, texto in (("src/pedido_a.py", "def calcular():\n    pass\n"), ("src/pedido_b.py", "def calcular():\n    pass\n"),
                        ("src/soma-a.ts", "export function somar() {}\n"), ("src/soma-b.ts", "export function somar() {}\n")):
        escrever(pasta / nome, texto)
    with mock.patch.dict(os.environ, {"MORG_CRIAR_LINHA_DE_BASE": "1"}):
        git(pasta, "add", "--", ".")
        criou = rodar_molde_python(pasta, "nomes-unicos")[0]
        git(pasta, "add", "--", ".")
        juntou = rodar_molde_ts(pasta, "nomes-unicos")[0]
    git(pasta, "add", "--", ".")
    return criou, juntou, rodar_molde_python(pasta, "nomes-unicos")[0], rodar_molde_ts(pasta, "nomes-unicos")[0]


class AsDuasLinguas(unittest.TestCase):

    def setUp(self):
        # A variável do CI do próprio Morg-laws aponta para um commit deste repositório, não do projeto misto.
        self.enterContext(mock.patch.dict(os.environ))
        os.environ.pop("MORG_BASE_DE_COMPARACAO", None)
        self.pasta = montar_projeto_misto()
        self.addCleanup(apagar_ts, self.pasta)

    def test_o_projeto_misto_passa_sem_casos_nas_duas_linguas(self):
        self.assertEqual([(regra, rodar_molde_python(self.pasta, regra)[0], rodar_molde_ts(self.pasta, regra)[0])
                          for regra in MOLDES], [(regra, 0, 0) for regra in MOLDES])

    def test_o_mesmo_veredito_e_o_esperado(self):
        self.assertEqual([linha for linha in veredictos(self.pasta) if not de_acordo(linha)], [])

    def test_as_divergencias_conhecidas_do_ts_sao_casos_de_dois_lados(self):
        casos = {(regra, caso): (de_py, de_ts) for regra, caso, de_py, de_ts, _ in GEMEOS}
        self.assertEqual([chave for chave in DIVERGENCIAS_DO_TS if not all(casos.get(chave, (None, None)))], [])

    def test_o_alarme_que_muda_de_arquivo_passa_nas_duas(self):
        self.assertEqual(cenario_do_alarme_que_muda_de_arquivo(self.pasta), (0, 0))

    def test_a_base_partilhada_serve_as_duas_linguas(self):
        # Cada uma falha até ao git add da base que gravou; depois, as duas passam com a mesma base.
        self.assertEqual(cenario_da_base_partilhada(self.pasta), (1, 1, 0, 0))
        base = json.loads((self.pasta / "tests" / "linhas-de-base" / "nomes-unicos.json").read_text("utf-8"))
        self.assertEqual(sorted(base["valores"]), ["src/pedido_a.py", "src/pedido_b.py", "src/soma-a.ts", "src/soma-b.ts"])


def imprimir_a_tabela():
    pasta = montar_projeto_misto()
    try:
        print("| Regra | Caso | Python | TypeScript | Esperado |\n|---|---|---|---|---|")
        for linha in veredictos(pasta):
            print("| " + " | ".join(linha) + " |")
    finally:
        apagar_ts(pasta)


if __name__ == "__main__":
    imprimir_a_tabela()
