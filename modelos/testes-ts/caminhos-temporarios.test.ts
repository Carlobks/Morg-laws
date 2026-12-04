// Nenhum caminho temporário fixo no código de testes (Morg-laws: não piorar; testes isolados e paralelos).
//
// Duas corridas ao mesmo tempo (duas sessões na mesma máquina, ou os processos do vitest) que escrevem no mesmo
// caminho fixo apagam o trabalho uma da outra. Nos arquivos de teste, lidos pela árvore, é recusado:
// - um texto que começa por `/tmp`, `/var/tmp`, `/private/tmp` ou `/dev/shm` (`'/tmp/saida.json'`, `` `/tmp/${x}` ``,
//   `mkdtempSync('/tmp/fixo/n-')`);
// - a pasta temporária comum com um NOME FIXO junto: só pedaços literais, sem nada que mude a cada corrida
//   (`join(tmpdir(), 'x')`, `tmpdir() + '/x'`, `` `${tmpdir()}/x` ``, `[tmpdir(), 'x'].join('/')`, `tmpdir().concat('/x')`,
//   com parênteses, `as` ou `resolve(…)` no meio). A pasta é `tmpdir()`, `process.env.TMPDIR`, `TMP` ou `TEMP`, ou
//   uma variável do MESMO arquivo ligada direto a uma delas. Um nome que vem de uma variável ou de `randomUUID()`
//   passa (`join(tmpdir(), randomUUID())`), e a pasta sozinha também (`${tmpdir()}`): cada corrida põe o seu nome;
// - um `--basetemp` com caminho fixo (um valor como `/tmp/x`, `.tmp` ou `$TMPDIR/x` depois do `=` ou de um espaço, ou
//   no item seguinte de uma lista), para quem chama o pytest.
// A forma certa é uma pasta única de cada teste, apagada no fim: `mkdtemp(join(tmpdir(), 'nome-'))` (o Node junta
// seis caracteres aleatórios ao prefixo) ou o `testInfo.outputPath()` do Playwright. Dentro do primeiro argumento de um
// `mkdtemp`, `mkdtempSync` ou `mkdtempDisposable` passa a pasta comum com UM só nome de prefixo (`'/tmp/nome-'`,
// `join(tmpdir(), 'nome-')`): a pasta criada é única; com pastas fixas no meio (`join(tmpdir(), 'fixo', 'n-')`,
// `'/tmp/fixo/n-'`), ou dentro de uma função (um callback), não. Quem registra a limpeza fica por conta da revisão.
// Julga os arquivos de teste e os de apoio (`vitest.setup.ts`, `jest.setup.ts`, `setupTests.ts`, `global-setup.ts`).
// É a regra do molde Python test_caminhos_temporarios.py.
// Limites conhecidos: um caminho montado em pedaços (`'/tm' + 'p'`, `join('/', 'tmp', 'x')`) ou numa variável que vem de
// outro arquivo ou que não foi ligada direto à pasta (`const pasta = resolve(tmpdir())`), um caminho do Windows
// (`C:\Temp`) e um caminho fixo fora do código (`package.json`, scripts de shell) passam; as pastas de apoio sem teste
// no nome (`e2e/fixtures.ts`, `test-utils/`) também (o molde Python não julga as equivalentes); um texto de exemplo que
// começa por `/tmp` (uma mensagem, um comando citado) é recusado: comece-o por outra palavra.
// Linha de base: tests/linhas-de-base/caminhos-temporarios-fixos.json (linha-de-base.ts).
// Instalar: copiar esta pasta para tests/catracas/ do projeto e ajustar o bloco abaixo.
import ts from 'typescript'
import { describe, expect, it } from 'vitest'
import { arquivosDoIndice, estaFora, lerDoGit, testarCatraca, type ExcessoPorArquivo } from './linha-de-base.js'
import { eCodigoJsOuTs, lerArvore, linhaDaPosicao } from './ler-codigo-ts.js'

// Ajuste ao projeto. Arquivo de teste: numa pasta tests/, test/ ou __tests__/, com .test. ou .spec. no nome, ou um
// arquivo de apoio aos testes (o conftest do vitest).
const ARQUIVOS_DE_TESTE_DOS_CAMINHOS_TS = new RegExp('(?:^|/)(?:tests?|__tests__)/|\\.(?:test|spec)\\.[^/]+$'
    + '|(?:^|/)(?:(?:vitest|jest)[.-][\\w.-]*setup[\\w.-]*|setup-?[Tt]ests?|global-setup|global-teardown'
    + '|conftest)\\.[cm]?[jt]sx?$')
const FORA_DOS_CAMINHOS_FIXOS_TS = ['vendor/', 'node_modules/']

const COMECA_NA_PASTA_COMUM_TS = /^\/(?:private\/)?(?:var\/)?tmp(?:\/|$)|^\/dev\/shm(?:\/|$)/
const PREFIXO_NA_RAIZ_TS = /^\/(?:(?:private\/)?var\/)?tmp\/[^/]*$/
const BASETEMP_FIXO_TS = /--basetemp(?:=["']?(?:[\w./~]|\$\{?\w)|\s+["']?(?:[/.~]|\$\{?\w))/
const VALOR_FIXO_DO_BASETEMP_TS = /^["']?(?:[/.~]|\$\{?\w)/
const QUEM_CRIA_PASTA_UNICA = new Set(['mkdtemp', 'mkdtempSync', 'mkdtempDisposable', 'mkdtempDisposableSync'])
const QUEM_JUNTA_CAMINHOS_TS = new Set(['join', 'resolve'])
const VARIAVEIS_DA_PASTA_COMUM_TS = new Set(['TMPDIR', 'TMP', 'TEMP'])

const TEXTO_NA_PASTA_COMUM_TS = 'caminho fixo na pasta temporária comum: use mkdtemp(join(tmpdir(), "nome-"))'
const NOME_FIXO_NO_TMPDIR = 'tmpdir() com um nome fixo: use mkdtemp(join(tmpdir(), "nome-"))'
const BASETEMP_COM_CAMINHO_FIXO_TS = '--basetemp com caminho fixo: tire-o ou use --basetemp="$(mktemp -d)"'

type CaminhoFixo = { linha: number, motivo: string }
type PedacoDeTexto = ts.StringLiteral | ts.NoSubstitutionTemplateLiteral | ts.TemplateHead | ts.TemplateMiddle
    | ts.TemplateTail
type Envoltura = ts.ParenthesizedExpression | ts.AsExpression | ts.NonNullExpression | ts.TypeAssertion
    | ts.SatisfiesExpression

/** `path.join(…)` → 'join', `tmpdir()` → 'tmpdir'; null se não for um nome. */
function nomeDaFuncaoChamadaTs(chamada: ts.CallExpression): string | null {
    const alvo = chamada.expression
    if (ts.isIdentifier(alvo)) return alvo.text
    return ts.isPropertyAccessExpression(alvo) ? alvo.name.text : null
}

const ePedacoDeTexto = (no: ts.Node): no is PedacoDeTexto => ts.isStringLiteral(no)
    || ts.isNoSubstitutionTemplateLiteral(no) || ts.isTemplateHead(no) || ts.isTemplateMiddle(no) || ts.isTemplateTail(no)

/** Os parênteses, o `as`, o `!`, o `<T>` e o `satisfies`: não mudam o que o valor é. */
const eEnvoltura = (no: ts.Node): no is Envoltura => ts.isParenthesizedExpression(no) || ts.isAsExpression(no)
    || ts.isNonNullExpression(no) || ts.isTypeAssertionExpression(no) || ts.isSatisfiesExpression(no)

function semEnvolturas(no: ts.Node): ts.Node {
    return eEnvoltura(no) ? semEnvolturas(no.expression) : no
}

/** O texto literal sem substituições (`'x'`, `` `x` ``), mesmo entre parênteses. */
function eTextoSemSubstituicoes(no: ts.Node): no is ts.StringLiteral | ts.NoSubstitutionTemplateLiteral {
    const limpo = semEnvolturas(no)
    return ts.isStringLiteral(limpo) || ts.isNoSubstitutionTemplateLiteral(limpo)
}

/** `process.env.TMPDIR`, `process.env['TMP']` ou `env.TEMP`. */
function eVariavelDeAmbienteDaPastaComum(no: ts.Node): boolean {
    const dono = ts.isPropertyAccessExpression(no) || ts.isElementAccessExpression(no) ? no.expression : null
    const chave = ts.isPropertyAccessExpression(no) ? no.name.text
        : ts.isElementAccessExpression(no) && eTextoSemSubstituicoes(no.argumentExpression) ? no.argumentExpression.text : null
    return dono !== null && chave !== null && VARIAVEIS_DA_PASTA_COMUM_TS.has(chave) && /(?:^|\.)env$/.test(dono.getText())
}

/** `tmpdir()`, o TMPDIR do ambiente, ou uma variável do arquivo ligada direto a uma delas. */
function ePastaTemporariaComum(no: ts.Node, nomes: Set<string>): boolean {
    if (ts.isCallExpression(no)) return nomeDaFuncaoChamadaTs(no) === 'tmpdir'
    if (ts.isIdentifier(no)) return nomes.has(no.text)
    return eVariavelDeAmbienteDaPastaComum(no)
}

/** Os nomes que o arquivo liga direto a uma pasta temporária comum: `const pasta = tmpdir()`. */
function nomesDaPastaComum(arvore: ts.SourceFile): Set<string> {
    const nomes = new Set<string>()
    const visitar = (no: ts.Node): void => {
        if (ts.isVariableDeclaration(no) && ts.isIdentifier(no.name) && no.initializer
            && ePastaTemporariaComum(semEnvolturas(no.initializer), new Set())) nomes.add(no.name.text)
        ts.forEachChild(no, visitar)
    }
    visitar(arvore)
    return nomes
}

/** O `mkdtemp` em cujo primeiro argumento está o nó, sem atravessar uma função (um callback não é a pasta única). */
function mkdtempDoArgumento(no: ts.Node): ts.CallExpression | null {
    for (let pai = no.parent; pai && !ts.isFunctionLike(pai) && (ts.isExpression(pai) || ts.isTemplateSpan(pai)); pai = pai.parent) {
        const primeiro = ts.isCallExpression(pai) ? pai.arguments[0] : undefined
        if (primeiro && QUEM_CRIA_PASTA_UNICA.has(nomeDaFuncaoChamadaTs(pai as ts.CallExpression) ?? '')
            && no.pos >= primeiro.pos && no.end <= primeiro.end) return pai as ts.CallExpression
    }
    return null
}

/** Este texto é, inteiro, o prefixo do `mkdtemp` direto na pasta comum: `mkdtempSync('/tmp/nome-')`. */
function eOPrefixoDoMkdtemp(pedaco: PedacoDeTexto): boolean {
    let dono: ts.Node = ts.isTemplateHead(pedaco) ? pedaco.parent : pedaco
    while (eEnvoltura(dono.parent)) dono = dono.parent
    const chamada = dono.parent
    return ts.isCallExpression(chamada) && QUEM_CRIA_PASTA_UNICA.has(nomeDaFuncaoChamadaTs(chamada) ?? '')
        && chamada.arguments[0] === dono && PREFIXO_NA_RAIZ_TS.test(pedaco.text)
}

/** Quantas pastas e nomes fixos o argumento de um `mkdtemp` escreve: `join(tmpdir(), 'n-')` tem 1, com 'fixo' tem 2. */
function nomesFixosDoMkdtemp(argumento: ts.Node): number {
    const textos: string[] = []
    const juntar = (no: ts.Node): void => {
        if (ts.isFunctionLike(no)) return
        if (ePedacoDeTexto(no)) textos.push(no.text)
        ts.forEachChild(no, juntar)
    }
    juntar(argumento)
    return textos.join('/').split('/').filter(Boolean).length
}

/** Porque este texto é um caminho temporário fixo; null se não for. */
function erroDoPedacoDeTexto(pedaco: PedacoDeTexto): string | null {
    if (BASETEMP_FIXO_TS.test(pedaco.text)) return BASETEMP_COM_CAMINHO_FIXO_TS
    const pedacoDoMeio = ts.isTemplateMiddle(pedaco) || ts.isTemplateTail(pedaco)
    const fixo = !pedacoDoMeio && COMECA_NA_PASTA_COMUM_TS.test(pedaco.text) && !eOPrefixoDoMkdtemp(pedaco)
    return fixo ? TEXTO_NA_PASTA_COMUM_TS : null
}

/** `` `${tmpdir()}/x` ``: um só buraco e algum texto fixo. */
function eTemplateComTextoFixo(modelo: ts.TemplateExpression): boolean {
    const textos = [modelo.head.text, ...modelo.templateSpans.map((vao) => vao.literal.text)]
    return modelo.templateSpans.length === 1 && textos.some(Boolean)
}

/** `join(tmpdir(), 'x')`, `tmpdir().concat('/x')`, `[tmpdir(), 'x'].join('/')`: só pedaços literais junto do filho. */
function eChamadaComNomeFixo(filho: ts.Node, chamada: ts.CallExpression): boolean {
    const nome = nomeDaFuncaoChamadaTs(chamada)
    const dono = ts.isPropertyAccessExpression(chamada.expression) ? semEnvolturas(chamada.expression.expression) : null
    if (dono && ts.isArrayLiteralExpression(dono)) {
        return nome === 'join' && chamada.arguments.every(eTextoSemSubstituicoes) && dono.elements.length > 1
            && dono.elements.every((item) => semEnvolturas(item) === filho || eTextoSemSubstituicoes(item))
    }
    if (nome && QUEM_JUNTA_CAMINHOS_TS.has(nome)) return chamada.arguments.every((outro) => outro === filho || eTextoSemSubstituicoes(outro))
    return nome === 'concat' && dono === filho && chamada.arguments.length > 0 && chamada.arguments.every(eTextoSemSubstituicoes)
}

/** True se o pai junta o filho (uma pasta temporária) só a pedaços literais: um nome fixo. */
function eNomeFixo(filho: ts.Node): boolean {
    const pai = filho.parent
    if (ts.isBinaryExpression(pai)) {
        return pai.operatorToken.kind === ts.SyntaxKind.PlusToken && eTextoSemSubstituicoes(pai.left === filho ? pai.right : pai.left)
    }
    if (ts.isTemplateSpan(pai)) return eTemplateComTextoFixo(pai.parent)
    if (ts.isCallExpression(pai)) return eChamadaComNomeFixo(filho, pai)
    const lista = ts.isArrayLiteralExpression(pai) && ts.isPropertyAccessExpression(pai.parent) ? pai.parent.parent : null
    if (lista && ts.isCallExpression(lista)) return eChamadaComNomeFixo(filho, lista)
    const concat = ts.isPropertyAccessExpression(pai) && pai.expression === filho ? pai.parent : null
    return concat !== null && ts.isCallExpression(concat) && eChamadaComNomeFixo(filho, concat)
}

/** Sobe pelos parênteses, `as` e `join(pasta)` ou `resolve(pasta)` de um argumento só: ainda não fixam um nome. */
function subirAteQuemUsa(no: ts.Node): ts.Node {
    const pai = no.parent
    const soUmArgumento = ts.isCallExpression(pai) && QUEM_JUNTA_CAMINHOS_TS.has(nomeDaFuncaoChamadaTs(pai) ?? '')
        && pai.arguments.length === 1 && pai.arguments[0] === no
    return (eEnvoltura(pai) && pai.expression === no) || soUmArgumento ? subirAteQuemUsa(pai) : no
}

/** Porque esta pasta temporária comum monta um caminho fixo; null se estiver sozinha ou com nome próprio. */
function erroDaPastaTemporaria(no: ts.Node): string | null {
    const filho = subirAteQuemUsa(no)
    const criador = mkdtempDoArgumento(filho)
    const fixo = criador ? nomesFixosDoMkdtemp(criador.arguments[0]) > 1 : eNomeFixo(filho)
    return fixo ? NOME_FIXO_NO_TMPDIR : null
}

/** Os itens `'--basetemp'` seguidos de um caminho fixo, numa lista de argumentos. */
function basetempEmDoisItens(lista: ts.ArrayLiteralExpression): ts.Expression[] {
    return lista.elements.filter((item, indice) => {
        const seguinte = lista.elements[indice + 1]
        return eTextoSemSubstituicoes(item) && item.text === '--basetemp' && seguinte !== undefined && eTextoSemSubstituicoes(seguinte)
            && VALOR_FIXO_DO_BASETEMP_TS.test(seguinte.text)
    })
}

function achadosDoNo(no: ts.Node, nomes: Set<string>): Array<{ no: ts.Node, motivo: string }> {
    if (ts.isArrayLiteralExpression(no)) return basetempEmDoisItens(no).map((item) => ({ no: item, motivo: BASETEMP_COM_CAMINHO_FIXO_TS }))
    const motivo = ePedacoDeTexto(no) ? erroDoPedacoDeTexto(no) : ePastaTemporariaComum(no, nomes) ? erroDaPastaTemporaria(no) : null
    return motivo ? [{ no, motivo }] : []
}

function caminhosTemporariosFixos(caminho: string, texto: string): CaminhoFixo[] {
    const arvore = lerArvore(caminho, texto)
    const nomes = nomesDaPastaComum(arvore)
    const fixos: CaminhoFixo[] = []
    const visitar = (no: ts.Node): void => {
        for (const achado of achadosDoNo(no, nomes)) {
            fixos.push({ linha: linhaDaPosicao(arvore, achado.no.getStart(arvore)), motivo: achado.motivo })
        }
        ts.forEachChild(no, visitar)
    }
    visitar(arvore)
    return fixos
}

const eTesteDosCaminhos = (caminho: string) => eCodigoJsOuTs(caminho) && ARQUIVOS_DE_TESTE_DOS_CAMINHOS_TS.test(caminho)
    && !estaFora(caminho, FORA_DOS_CAMINHOS_FIXOS_TS)

function excessoDosCaminhosFixos(textos: Map<string, string>): ExcessoPorArquivo {
    const excessos: ExcessoPorArquivo = {}
    for (const [caminho, texto] of textos) {
        const fixos = caminhosTemporariosFixos(caminho, texto).length
        if (fixos > 0) excessos[caminho] = { caminhosFixos: fixos }
    }
    return excessos
}

const linhasComCaminhoFixo = (fonte: string) => caminhosTemporariosFixos('a.test.ts', fonte).map(({ linha }) => linha)
// Nos exemplos, a opção vem de uma variável: escrita por inteiro, o próprio molde se acusaria.
const OPCAO_DO_PYTEST_TS = '--basetemp'

describe('detector de caminhos temporários fixos', () => {
    it('recusa o caminho fixo na pasta temporária comum', () => {
        const fonte = ["const alvo = '/tmp/saida.json'", "const cache = '/var/tmp/cache'", 'const nome = `/tmp/${alvo}`',
            `const args = ['${OPCAO_DO_PYTEST_TS}=/tmp/x', '${OPCAO_DO_PYTEST_TS}=.tmp']`, 'const sem = `/tmp/x`',
            "const mac = '/private/tmp/x'", "const memoria = '/dev/shm/x'", "const fixo = mkdtempSync('/tmp/fixo/n-')"].join('\n')
        expect(linhasComCaminhoFixo(fonte)).toEqual([1, 2, 3, 4, 4, 5, 6, 7, 8])
    })

    it('recusa o tmpdir() com um nome fixo', () => {
        const fonte = ["const a = join(tmpdir(), 'x')", "const b = os.tmpdir() + '/x'", 'const c = `${tmpdir()}/x`',
            "const d = path.resolve(tmpdir(), 'x')", "const e = ('/x' + (tmpdir() as string))", "const f = (tmpdir()) + '/x'",
            "const g = join(resolve(tmpdir()), 'x')", "const h = [tmpdir(), 'x'].join('/')", "const i = tmpdir().concat('/x')",
            "const j = process.env.TMPDIR + '/x'", "const k = process.env['TMP'] + '/x'", "const l = join(env.TEMP!, 'x')",
            "const m = <string>tmpdir() + '/x'", "const n = (tmpdir() satisfies string) + '/x'", 'const o = join(tmpdir(), `x`)',
            "const p = join(tmpdir(), ('x'))"].join('\n')
        expect(linhasComCaminhoFixo(fonte)).toEqual([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16])
    })

    it('recusa a variável ligada ao tmpdir() com um nome fixo', () => {
        const fonte = ['const base = tmpdir()', "const alvo = join(base, 'x')", 'const copia = (base as string)',
            'const outro = `${copia}/x`'].join('\n')
        expect(linhasComCaminhoFixo(fonte)).toEqual([2])
    })

    it('recusa o que está dentro do mkdtemp mas fora da pasta única', () => {
        const fonte = ["const a = mkdtempSync(join(tmpdir(), 'fixo', 'n-'))", "const b = mkdtemp(join(tmpdir(), 'fixo/n-'))",
            "const c = mkdtemp(join(tmpdir(), 'n-'), (erro, pasta) => writeFileSync('/tmp/fixo', 'x'))",
            "const d = mkdtemp(join(tmpdir(), 'n-'), () => join(tmpdir(), 'x'))",
            "const e = mkdtemp(join(tmpdir(), 'n-'), join(tmpdir(), 'x'))", "const f = mkdtemp('n-', '/tmp/x')",
            "const g = mkdtemp((() => join(tmpdir(), 'x'))())", 'const h = mkdtemp(`${tmpdir()}/a/${nome}/n-`)'].join('\n')
        expect(linhasComCaminhoFixo(fonte)).toEqual([1, 2, 3, 4, 5, 6, 7, 8])
    })

    it('deixa a pasta única de cada teste', () => {
        const fonte = ["const pasta = mkdtempSync(join(tmpdir(), 'nome-'))", "const outra = await mkdtemp(tmpdir() + '/nome-')",
            "const base = fs.mkdtempSync('/tmp/nome-')", 'const modelo = mkdtempSync(`${tmpdir()}/n-`)',
            "const resolvida = mkdtempSync(join(resolve(tmpdir()), 'n-'))", 'const prefixo = mkdtempSync(`/tmp/${nome}`)',
            "const embrulhada = mkdtempSync(('/tmp/n-' as string))", "const aberta = mkdtempDisposableSync(join(tmpdir(), 'n-'))",
            "const calculada = mkdtempSync(join(tmpdir(), (() => '/a/b')(), 'n-'))", "const junta = `${a}/tmp/${b}`",
            'const sozinha = tmpdir()', "const arquivo = testInfo.outputPath('a.json')",
            `const args = ['${OPCAO_DO_PYTEST_TS}=$(mktemp -d)', \`${OPCAO_DO_PYTEST_TS}=\${pasta}\`]`,
            "const comando = 'cp .env /tmp/x'", 'const meio = `${pasta}/tmp/x`', 'const numero = 42'].join('\n')
        expect(linhasComCaminhoFixo(fonte)).toEqual([])
    })

    it('deixa a pasta temporária sozinha ou com um nome que muda a cada corrida', () => {
        const fonte = ['const a = `${tmpdir()}`', 'const b = join(tmpdir(), randomUUID())', 'const c = join(tmpdir())',
            'const d = tmpdir() === base', "const e = tmpdir() === 'x'", 'const f = `${tmpdir()}${nome}`',
            'const g = `${tmpdir()}/${nome}`', 'const h = tmpdir() + sufixo', "const i = process.env.HOME + '/x'",
            "const k = [tmpdir()].join('/')", "const l = tmpdir().concat(nome)",
            'const m = tmpdir().concat()', "const n = ajuda(tmpdir(), 'x')", 'const o = obj.tmpdir', "const p = tmpdir() * 2",
            "const base = tmpdir()\nconst q = { base: 1 }.base\nconst r = obj.base + '/x'",
            "const u = [tmpdir(), 'x'].map(String)", "const w = myenv.TMPDIR + '/x'", "const x = ajuda(tmpdir()) + '/x'",
            "const y = [tmpdir(), 'x'].includes('x')", 'const z = [tmpdir(), \'x\'].join(separador)'].join('\n')
        expect(linhasComCaminhoFixo(fonte)).toEqual([])
    })

    it('recusa o --basetemp com espaço, variável, aspas ou em dois itens', () => {
        const fonte = [`const a = '${OPCAO_DO_PYTEST_TS} .tmp'`, `const b = ['${OPCAO_DO_PYTEST_TS}', '.tmp']`,
            `const c = '${OPCAO_DO_PYTEST_TS}=$TMPDIR/x'`, `const d = '${OPCAO_DO_PYTEST_TS}=\${TMPDIR}/x'`,
            `const e = '${OPCAO_DO_PYTEST_TS}="/tmp/x"'`, `const f = ['${OPCAO_DO_PYTEST_TS}', "$TMPDIR/x"]`,
            `const g = '${OPCAO_DO_PYTEST_TS} $TMPDIR/x'`, `const h = ['${OPCAO_DO_PYTEST_TS}', '"/x"']`].join('\n')
        expect(linhasComCaminhoFixo(fonte)).toEqual([1, 2, 3, 4, 5, 6, 7, 8])
    })

    it('deixa o --basetemp sem caminho fixo', () => {
        const fonte = [`const a = '${OPCAO_DO_PYTEST_TS} com o caminho de cada corrida'`,
            `const b = ['${OPCAO_DO_PYTEST_TS}', '$(mktemp -d)']`, `const c = ['${OPCAO_DO_PYTEST_TS}', pasta]`, `const g = ['${OPCAO_DO_PYTEST_TS}', $pasta]`,
            `const d = ['${OPCAO_DO_PYTEST_TS}']`, `const e = ['x', '${OPCAO_DO_PYTEST_TS}']`, 'const f = [1, 2]'].join('\n')
        expect(linhasComCaminhoFixo(fonte)).toEqual([])
    })

    it('deixa o que só parece pasta temporária', () => {
        const fonte = ["const a = '/tmpx/y'", "const b = '/tmpx'", "const c = '/dev/shmx'", "const d = '/tmp-x'"].join('\n')
        expect(linhasComCaminhoFixo(fonte)).toEqual([])
    })

    it('só julga os arquivos de teste', () => {
        const caminhos = ['tests/x.ts', 'src/a.test.ts', '__tests__/b.tsx', 'src/c.ts', 'vendor/tests/d.ts', 'vitest.setup.ts',
            'jest.setup.js', 'src/setupTests.ts', 'global-setup.ts', 'tests/conftest.ts', 'src/xvitest.ts', 'e2e/fixtures.ts',
            'src/setup-tests.ts', 'global-teardown.ts', 'conftest.ts', 'src/setup.ts']
        expect(caminhos.map(eTesteDosCaminhos)).toEqual([true, true, true, false, false, true, true, true, true, true, false,
            false, true, true, true, false])
    })
})

testarCatraca('caminhos-temporarios-fixos', 'escreva numa pasta única de cada teste (mkdtemp(join(tmpdir(), "nome-")))',
    () => excessoDosCaminhosFixos(lerDoGit(arquivosDoIndice().filter(eTesteDosCaminhos))),
    (caminho) => eTesteDosCaminhos(caminho))
