// Os pares: o primeiro lado na página par, o segundo na ímpar seguinte, cada lado numa página só.
// O par reconhece-se por dois gatilhos: o marcador invisível `marca-de-par()` que vem antes do `##` (o das partes novas; só anuncia,
// a quebra de página é do título, depois de fechar o par anterior) e o `## P<n>` que as partes de hoje ainda trazem.
// A ordem dos lados depende do gatilho. No par marcado o «Por quê» vai à esquerda e o «Na prática» à direita, para o como
// nunca vir antes do porquê; no `## P<n>` de hoje fica a ordem antiga («Na prática», depois «Por quê» ou «Por quê e fonte»),
// até essas partes desaparecerem.
#import "pagina.typ": sem-cabecalho-aqui, texto-de

#let marca(tipo, nome) = [#metadata((tipo: tipo, nome: nome)) <marca-do-par>]
#let par-aberto = state("par-aberto", none)
#let par-marcado = state("par-marcado", false)
#let par-anunciado = state("par-anunciado", false)

// Vai para a próxima página do lado pedido ("even" ou "odd"); a página em branco que a paridade pede sai sem cabeçalho.
#let vai-para(lado) = {
  set page(header: none)
  pagebreak(to: lado, weak: true)
}

#let marca-de-par() = par-anunciado.update(true)

#let fecha-o-par() = context {
  let nome = par-aberto.get()
  if nome != none { marca("fim-segundo", nome); par-aberto.update(none) }
}

// O título do segundo lado: o «Na prática» no par marcado, o «Por quê» (ou «Por quê e fonte») no de hoje.
#let titulo-do-segundo-lado(marcado) = if marcado { ("Na prática",) } else { ("Por quê", "Por quê e fonte") }

// As regras dos títulos que abrem e fecham um par (níveis 3 e 4: os `##` e `###` do Markdown, com o capítulo no nível 2).
#let regras-dos-pares(livro) = {
  show heading: it => {
    let texto = texto-de(it.body)
    if it.level <= 3 { fecha-o-par() }
    if it.level == 3 {
      context {
        let anunciado = par-anunciado.get()
        if anunciado or texto.match(regex("^P\d+\b")) != none {
          vai-para("even")
          par-anunciado.update(false)
          par-marcado.update(anunciado)
          par-aberto.update(texto)
          marca("ini-primeiro", texto)
        }
      }
    } else if it.level == 4 and texto in ("Por quê", "Por quê e fonte", "Na prática") {
      context {
        let nome = par-aberto.get()
        if nome == none and texto != "Na prática" { panic("«" + texto + "» fora de um par: falta o marcador ou o «## P<n>» antes dela") }
        if nome != none and texto in titulo-do-segundo-lado(par-marcado.get()) {
          marca("fim-primeiro", nome)
          vai-para("odd")
          marca("ini-segundo", nome)
        }
      }
    }
    it
  }
  livro
}

// Cada lado do par cabe numa página só, o primeiro começa numa página par e o segundo é a ímpar seguinte: senão a compilação para.
// Com `--input diagnostico=1` a compilação não para: imprime no fim a lista de todos os pares que não cabem (só para medir).
#let confere-os-pares() = context {
  // A marca do fim de um lado, quando cai no alto de uma página (o título seguinte empurrou-a), vale pela página anterior.
  let pagina-da(m) = {
    let lugar = m.location().position()
    if m.value.tipo.starts-with("fim") and lugar.y <= 56pt { lugar.page - 1 } else { lugar.page }
  }
  let achadas = query(<marca-do-par>).map(m => (m.value, pagina-da(m)))
  let nomes = achadas.map(a => a.at(0).nome).dedup()
  let erros = ()
  for nome in nomes {
    let de(tipo) = achadas.find(a => a.at(0).nome == nome and a.at(0).tipo == tipo)
    let (ini-1, fim-1, ini-2, fim-2) = ("ini-primeiro", "fim-primeiro", "ini-segundo", "fim-segundo").map(tipo => {
      let achada = de(tipo)
      if achada == none { panic("o par «" + nome + "» não tem a marca «" + tipo + "»") }
      achada.at(1)
    })
    if ini-1 != fim-1 { erros.push("o par «" + nome + "»: o primeiro lado não cabe numa página só (começa na " + str(ini-1) + ", acaba na " + str(fim-1) + ")") }
    if calc.odd(ini-1) { erros.push("o par «" + nome + "»: o primeiro lado começa numa página ímpar, a " + str(ini-1)) }
    if ini-2 != fim-2 or ini-2 != fim-1 + 1 { erros.push("o par «" + nome + "»: o segundo lado não cabe na página ímpar seguinte (começa na " + str(ini-2) + ", acaba na " + str(fim-2) + ")") }
  }
  if sys.inputs.at("diagnostico", default: none) == none { for erro in erros { panic(erro) } }
  else { for erro in erros [DIAGNOSTICO #erro \ ] }
}
