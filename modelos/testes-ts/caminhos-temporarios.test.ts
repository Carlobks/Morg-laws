// Nenhum caminho temporário fixo no código de testes (Morg-laws: não piorar; testes isolados e paralelos).
//
// Duas corridas ao mesmo tempo (duas sessões na mesma máquina, ou os processos do vitest) que escrevem no mesmo
// caminho fixo apagam o trabalho uma da outra. Nos arquivos de teste, lidos pela árvore, é recusado:
// - um texto que começa por `/tmp` ou `/var/tmp` (`'/tmp/saida.json'`, um template que começa assim);
// - o `tmpdir()` com um nome fixo junto (`join(tmpdir(), 'x')`, `tmpdir() + '/x'`, um template com `tmpdir()`);
// - um `--basetemp` com caminho fixo (o valor `/tmp/x` ou `.tmp` logo depois do `=`), para quem chama o pytest.
// A forma certa é uma pasta única de cada teste, apagada no fim: `mkdtemp(join(tmpdir(), 'nome-'))` (o Node junta
// seis caracteres aleatórios ao prefixo) ou o `testInfo.outputPath()` do Playwright. O que está dentro de um
// `mkdtemp`, `mkdtempSync` ou `mkdtempDisposable` passa: a pasta criada é única. É a regra do molde Python
// test_caminhos_temporarios.py.
// Limites conhecidos: um caminho montado em pedaços (`'/tm' + 'p'`) ou numa variável que vem de outro arquivo, um
// caminho do Windows (`C:\Temp`) e um caminho fixo fora do código (`package.json`, scripts de shell) passam; um texto
// de exemplo que começa por `/tmp` (uma mensagem, um comando citado) é recusado: comece-o por outra palavra.
// Linha de base: tests/linhas-de-base/caminhos-temporarios-fixos.json (linha-de-base.ts).
// Instalar: copiar esta pasta para tests/catracas/ do projeto e ajustar o bloco abaixo.
import ts from 'typescript'
import { describe, expect, it } from 'vitest'
import { arquivosDoIndice, estaFora, lerDoGit, testarCatraca, type ExcessoPorArquivo } from './linha-de-base.js'
import { eCodigoJsOuTs, lerArvore, linhaDaPosicao } from './ler-codigo-ts.js'

// Ajuste ao projeto. Arquivo de teste: numa pasta tests/, test/ ou __tests__/, ou com .test. ou .spec. no nome.
const ARQUIVOS_DE_TESTE_DOS_CAMINHOS_TS = /(?:^|\/)(?:tests?|__tests__)\/|\.(?:test|spec)\.[^/]+$/
const FORA_DOS_CAMINHOS_FIXOS_TS = ['vendor/', 'node_modules/']

const COMECA_NA_PASTA_COMUM_TS = /^\/(?:var\/)?tmp(?:\/|$)/
const BASETEMP_FIXO_TS = /--basetemp=["']?(?=[\w./~])/
const QUEM_CRIA_PASTA_UNICA = new Set(['mkdtemp', 'mkdtempSync', 'mkdtempDisposable', 'mkdtempDisposableSync'])
const QUEM_JUNTA_CAMINHOS_TS = new Set(['join', 'resolve'])

const TEXTO_NA_PASTA_COMUM_TS = 'caminho fixo na pasta temporária comum: use mkdtemp(join(tmpdir(), "nome-"))'
const NOME_FIXO_NO_TMPDIR = 'tmpdir() com um nome fixo: use mkdtemp(join(tmpdir(), "nome-"))'
const BASETEMP_COM_CAMINHO_FIXO_TS = '--basetemp com caminho fixo: tire-o ou use --basetemp="$(mktemp -d)"'

type CaminhoFixo = { linha: number, motivo: string }
type PedacoDeTexto = ts.StringLiteral | ts.NoSubstitutionTemplateLiteral | ts.TemplateHead | ts.TemplateMiddle
    | ts.TemplateTail

/** `path.join(…)` → 'join', `tmpdir()` → 'tmpdir'; null se não for um nome. */
function nomeDaFuncaoChamadaTs(chamada: ts.CallExpression): string | null {
    const alvo = chamada.expression
    if (ts.isIdentifier(alvo)) return alvo.text
    return ts.isPropertyAccessExpression(alvo) ? alvo.name.text : null
}

/** True se o nó está dentro dos argumentos de um `mkdtemp` (a pasta criada lá é única). */
function dentroDeUmaPastaUnica(no: ts.Node): boolean {
    for (let pai = no.parent; pai && (ts.isExpression(pai) || ts.isTemplateSpan(pai)); pai = pai.parent) {
        if (ts.isCallExpression(pai) && QUEM_CRIA_PASTA_UNICA.has(nomeDaFuncaoChamadaTs(pai) ?? '')) return true
    }
    return false
}

const ePedacoDeTexto = (no: ts.Node): no is PedacoDeTexto => ts.isStringLiteral(no)
    || ts.isNoSubstitutionTemplateLiteral(no) || ts.isTemplateHead(no) || ts.isTemplateMiddle(no) || ts.isTemplateTail(no)

/** Porque este texto é um caminho temporário fixo; null se não for. */
function erroDoPedacoDeTexto(pedaco: PedacoDeTexto): string | null {
    if (BASETEMP_FIXO_TS.test(pedaco.text)) return BASETEMP_COM_CAMINHO_FIXO_TS
    const pedacoDoMeio = ts.isTemplateMiddle(pedaco) || ts.isTemplateTail(pedaco)
    const fixo = !pedacoDoMeio && COMECA_NA_PASTA_COMUM_TS.test(pedaco.text) && !dentroDeUmaPastaUnica(pedaco)
    return fixo ? TEXTO_NA_PASTA_COMUM_TS : null
}

/** Porque este `tmpdir()` monta um caminho fixo; null se estiver sozinho ou dentro de um `mkdtemp`. */
function erroDoTmpdir(chamada: ts.CallExpression): string | null {
    if (nomeDaFuncaoChamadaTs(chamada) !== 'tmpdir' || dentroDeUmaPastaUnica(chamada)) return null
    const pai = chamada.parent
    const somado = ts.isBinaryExpression(pai) && pai.operatorToken.kind === ts.SyntaxKind.PlusToken
    const juntado = ts.isCallExpression(pai) && QUEM_JUNTA_CAMINHOS_TS.has(nomeDaFuncaoChamadaTs(pai) ?? '')
        && pai.arguments.length > 1
    return somado || juntado || ts.isTemplateSpan(pai) ? NOME_FIXO_NO_TMPDIR : null
}

function caminhosTemporariosFixos(caminho: string, texto: string): CaminhoFixo[] {
    const arvore = lerArvore(caminho, texto)
    const fixos: CaminhoFixo[] = []
    const visitar = (no: ts.Node): void => {
        const motivo = ePedacoDeTexto(no) ? erroDoPedacoDeTexto(no) : ts.isCallExpression(no) ? erroDoTmpdir(no) : null
        if (motivo) fixos.push({ linha: linhaDaPosicao(arvore, no.getStart(arvore)), motivo })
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
const OPCAO_DO_PYTEST_TS = '--basetemp='

describe('detector de caminhos temporários fixos', () => {
    it('recusa o caminho fixo na pasta temporária comum', () => {
        const fonte = ["const alvo = '/tmp/saida.json'", "const cache = '/var/tmp/cache'", 'const nome = `/tmp/${alvo}`',
            `const args = ['${OPCAO_DO_PYTEST_TS}/tmp/x', '${OPCAO_DO_PYTEST_TS}.tmp']`].join('\n')
        expect(linhasComCaminhoFixo(fonte)).toEqual([1, 2, 3, 4, 4])
    })

    it('recusa o tmpdir() com um nome fixo', () => {
        const fonte = ["const a = join(tmpdir(), 'x')", "const b = os.tmpdir() + '/x'", 'const c = `${tmpdir()}/x`',
            "const d = path.resolve(tmpdir(), 'x')"].join('\n')
        expect(linhasComCaminhoFixo(fonte)).toEqual([1, 2, 3, 4])
    })

    it('deixa a pasta única de cada teste', () => {
        const fonte = ["const pasta = mkdtempSync(join(tmpdir(), 'nome-'))", "const outra = await mkdtemp(tmpdir() + '/nome-')",
            "const base = fs.mkdtempSync('/tmp/nome-')", 'const sozinha = tmpdir()', "const arquivo = testInfo.outputPath('a.json')",
            `const args = ['${OPCAO_DO_PYTEST_TS}$(mktemp -d)', \`${OPCAO_DO_PYTEST_TS}\${pasta}\`]`,
            "const comando = 'cp .env /tmp/x'", 'const meio = `${pasta}/tmp/x`', 'const numero = 42'].join('\n')
        expect(linhasComCaminhoFixo(fonte)).toEqual([])
    })

    it('só julga os arquivos de teste', () => {
        expect(['tests/x.ts', 'src/a.test.ts', '__tests__/b.tsx', 'src/c.ts', 'vendor/tests/d.ts'].map(eTesteDosCaminhos))
            .toEqual([true, true, true, false, false])
    })
})

testarCatraca('caminhos-temporarios-fixos', 'escreva numa pasta única de cada teste (mkdtemp(join(tmpdir(), "nome-")))',
    () => excessoDosCaminhosFixos(lerDoGit(arquivosDoIndice().filter(eTesteDosCaminhos))),
    (caminho) => eTesteDosCaminhos(caminho))
