// O molde de página do manual de uso: não é conteúdo. Lê as partes em Markdown, põe a página, os pares e o colofão.
// A página, as letras, os títulos, os pares e as notas estão em `manual/molde/`. Gerar o PDF, da raiz do repositório (o mesmo
// comando em sh e no PowerShell):
//   typst compile --root . --font-path manual/fontes --ignore-system-fonts --input commit="$(git describe --always --dirty)" manual/manual.typ manual/manual.pdf
#import "@preview/cmarker:0.1.10"
#import "molde/pagina.typ": *
#import "molde/pares.typ": *
#import "molde/titulos.typ": *
#import "molde/notas.typ": *

#let partes = ("02-preparar-o-computador", "03-instalar", "04-pedir", "05-sessoes",
  "06-o-ciclo-de-uma-mudanca", "07-as-regras", "08-como-se-garante", "09-quando-da-errado", "10-glossario",
  "11-pedidos-prontos", "12-como-este-manual-foi-feito")
// O Typst não sabe se um arquivo existe: cada fase acrescenta aqui a parte que escreveu (as outras não partem a compilação).
#let escritas = ("02-preparar-o-computador", "03-instalar", "04-pedir", "05-sessoes",
  "06-o-ciclo-de-uma-mudanca", "07-as-regras", "08-como-se-garante", "09-quando-da-errado", "10-glossario", "11-pedidos-prontos", "12-como-este-manual-foi-feito")

// O livro novo, na ordem do mapa: os capítulos e as peças já escritos (o verificador confere-os com o git e só neles vale N1 a N7).
#let capitulos-novos = ("cap-01-o-morg-laws", "cap-02-as-ferramentas-e-as-palavras", "cap-03-o-que-o-agente-nao-sabe", "cap-04-cada-regra-nasceu-de-um-erro", "cap-05-texto-vira-barreira")
#let pecas-novas = ("prefacio", "como-ler", "introducao", "referencias")

// A parte de cada capítulo (pelo número) e o título-pergunta de cada parte; cada sessão acrescenta a arte das suas partes.
#let parte-do-capitulo = (1, 1, 2, 2, 2, 3, 3, 3, 3, 4, 4, 4, 4, 5, 5, 5)
#let titulos-das-partes = ("O que é o Morg-laws, e com que ferramentas se usa?", "Por que um agente precisa de regras?",
  "Como começo, e como peço o que quero?", "Por que uma conversa só não basta?", "Como uma mudança chega ao repositório sem estragar nada?")
#let artes-da-parte(parte) = if parte == 1 {
  (image("imagens/arte-parte-1-a.svg", width: 100%, height: 100%, fit: "contain"), image("imagens/arte-parte-1-b.svg", width: 324pt))
} else if parte == 2 {
  (image("imagens/arte-parte-2-a.svg", width: 100%, height: 100%, fit: "contain"), image("imagens/arte-parte-2-b.svg", width: 324pt))
} else if parte == 4 {
  (image("imagens/arte-parte-4-a.svg", width: 100%, height: 100%, fit: "contain"), image("imagens/arte-parte-4-b.svg", width: 324pt))
} else { (none, none) }

#let commit = sys.inputs.at("commit", default: none)
// A figura de um capítulo: o desenho (o caminho vale a partir deste arquivo) e a legenda, que já traz o «Figura N.M» do alt do Markdown.
#let figura-do-capitulo(fonte, alt: none) = block(width: 100%, breakable: false, above: 14pt, below: 14pt, {
  set par(first-line-indent: 0pt, justify: false)
  align(center, image(fonte, width: 82%))
  v(6pt)
  text(font: fonte-titulos, size: 8.5pt, fill: cinza-escuro, alt)
})
#let escopo-do-markdown = (marca-de-par: marca-de-par, image: figura-do-capitulo)

#set document(title: nome-da-obra + ": " + lower(subtitulo-da-obra))
#show: configura
#show: regras-das-notas
#show: regras-dos-titulos
#show: regras-dos-pares

// O rosto e a página de créditos: o rosto sem número, o verso com o que o livro deve às letras e ao commit.
#sem-cabecalho-aqui()
#v(91pt)
#align(center)[
  #text(font: fonte-titulos, weight: "semibold", size: 27pt, fill: tinta)[#nome-da-obra]
  #v(14pt)
  #fio()
  #v(17pt)
  #text(font: fonte-titulos, size: 12pt, fill: cinza-escuro)[#subtitulo-da-obra]
]
#pagebreak()
#sem-cabecalho-aqui()
#set par(first-line-indent: 0pt)
#set text(size: 9pt)
#v(1fr)
*Créditos.* Gerado em #datetime.today().display("[day]/[month]/[year]")#if commit != none [ a partir do commit #raw(commit)].

Corpo em Source Serif 4 e títulos em Source Sans 3, de Adobe (SIL Open Font License 1.1, em `manual/fontes/`). Código em
DejaVu Sans Mono (licença Bitstream Vera, vem com o Typst). Composto com o Typst (Apache-2.0). As artes e as figuras são
desenho vetorial do agente, em Typst e SVG, sem imagem feita por IA.
#pagebreak()
#set par(first-line-indent: 12.6pt)
#set text(size: 10.5pt)
#sumario()

#let renderiza(nome) = {
  cmarker.render(read(nome + ".md"), h1-level: 2, scope: escopo-do-markdown)
  fecha-o-par()
}
// A ordem: o começo, os capítulos novos (cada parte abre com as suas duas artes), as partes de hoje que faltam absorver,
// os apêndices, as Notas (a lista de tudo o que as páginas chamam) e as Referências.
#for nome in pecas-novas.filter(p => p in ("prefacio", "como-ler", "introducao")) { renderiza(nome) }
#{
  let parte-atual = none
  for nome in capitulos-novos {
    let parte = parte-do-capitulo.at(int(nome.slice(4, 6)) - 1)
    if parte != parte-atual {
      let (arte-a, arte-b) = artes-da-parte(parte)
      pagina-de-parte(titulos-das-partes.at(parte - 1), arte-a: arte-a, arte-b: arte-b)
      parte-atual = parte
    }
    renderiza(nome)
  }
}
#for parte in partes.filter(p => p in escritas) { renderiza(parte) }
#for nome in pecas-novas.filter(p => p not in ("prefacio", "como-ler", "introducao", "referencias")) { renderiza(nome) }
#heading(level: 2)[Notas]
#lista-de-notas()
#for nome in pecas-novas.filter(p => p == "referencias") { renderiza(nome) }

#confere-os-pares()
#confere-as-partes()
#vai-para("even")
#sem-cabecalho-aqui()
#set par(first-line-indent: 0pt, justify: false)
#set text(size: 9pt)
#v(1fr)
*Colofão.* #nome-da-obra, #lower(subtitulo-da-obra). Gerado em #datetime.today().display("[day]/[month]/[year]")#if commit != none [ a partir do commit #raw(commit)].

Corpo em Source Serif 4 e títulos em Source Sans 3, de Adobe (SIL Open Font License 1.1, em `manual/fontes/`). Código em
DejaVu Sans Mono (licença Bitstream Vera, vem com o Typst). As artes e as figuras são desenho vetorial do agente, em Typst e
SVG, sem imagem feita por IA. Composto com o Typst (Apache-2.0).
