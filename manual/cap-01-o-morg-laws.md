# O Morg-laws, por alto

O guia que decidi escrever naquele 5 de novembro tinha duas pessoas em mente: o meu coordenador, que ia ficar quando eu saísse da empresa, e a minha namorada, que queria entrar neste mundo. Ele poderia ler e saber o que aprendi nesses meses trabalhando com o agente. Ela queria perceber algumas coisas e criar algo que ajudasse. Nesse dia eu estava lendo o livro de Fabio Akita, que para mim foi revelador. Decidi que o guia viria junto do Morg-laws, com o porquê de cada regra. Assim a pessoa percebe a minha linha de raciocínio e pode pensar por si, em vez de só seguir o que escrevo. Quando entende o que pensei, fica mais fácil concordar ou recusar e fazer de outro jeito.

O Morg-laws é um repositório público com dois tipos de peça. O primeiro é o `AGENTS.md`, um arquivo curto que o agente lê inteiro em cada pedido, num formato aberto que várias ferramentas usam.[^agentsmd] O segundo são as skills, as pastas de instruções por assunto de que o “Como ler” falou. O agente lê só a descrição de cada uma no começo e abre o resto quando o assunto aparece. A `git-e-commits`, por exemplo, só abre quando o agente vai guardar o trabalho.

O conjunto serve para três coisas. A primeira é dar ao agente o combinado do projeto, para não repetir tudo a cada conversa. A segunda é trocar o conselho por barreira, uma trava de máquina que recusa o trabalho em vez de um texto que se esquece. O detector de dados pessoais é uma delas, um programa que recusa guardar um arquivo com o nome de uma pessoa. O Capítulo 5 vai a fundo nisso. A terceira é guardar o porquê de cada regra, com a fonte, para quem lê poder discordar com conhecimento de causa.

As regras vieram do ERP e dos projetos pessoais que fui fazendo. Cada uma nasceu de algo que deu errado, e o Capítulo 4 conta uma por uma. O catálogo do projeto de origem (a lista das regras, com o erro que deu cada uma) está no repositório, sem nomes de empresas nem de pessoas.[^catalogo] Fiz assim de propósito, porque o que entra num repositório público não sai mais.

São catorze regras, dez para qualquer projeto e quatro proibições. Na lista, o dono é quem decide no projeto, o banco de dados é onde o sistema guarda os dados e o teste é um programa pequeno que confere se outro faz o que devia.

- Mudança grande começa por um plano e pelo “sim” do dono.
- Decisão no meio do trabalho vai ao dono.
- Guardar o trabalho não pede licença, publicar pede o “sim”.
- As barreiras automáticas não se pulam nem se desligam.
- O que já está errado não pode piorar.
- Aviso silenciado só com o motivo escrito.
- Erro corrigido traz o teste que o pega.
- Provar medindo, e dizer o que não foi verificado.
- Nomes únicos, que dá para pesquisar.
- O que tem de valer vira barreira.
- Nunca escrever no banco de produção sem o “sim”.
- Nunca pôr dados reais em testes ou exemplos.
- Nunca ler segredos nem mudar o que o agente pode fazer.
- Nunca guardar o trabalho de outra conversa.

Três das quatro proibições têm barreira de máquina. A do banco fica em texto, porque nenhuma máquina sabe se houve o “sim”. As skills ficam em seis assuntos.

| Assunto | Skill | Abre quando |
|---|---|---|
| Começar e planejar | `comecando-um-projeto` | um projeto começa, ou se abre um sem documentos |
|  | `pondo-o-plano-a-prova` | um pedido grande chega sem limites |
| As regras do agente | `escrevendo-regras-de-agente` | se escreve ou se muda o `AGENTS.md` ou uma skill |
| Conversas longas e várias | `orquestrando-sessoes` | o trabalho se divide entre várias conversas |
|  | `passando-o-trabalho` | se para, se retoma ou a conversa fica longa |
| O código e a prova | `codigo-legivel` | um arquivo ou uma função crescem demais |
|  | `testes-e-provas` | se corrige um erro ou se quer provar que funciona |
|  | `git-e-commits` | o agente vai guardar o trabalho |
| Telas e sites | `desenhando-telas` | se desenha ou revê uma tela de sistema |
|  | `desenhando-sites` | se desenha ou revê o site de uma empresa |
|  | `cuidando-da-acessibilidade` | é preciso ver se todos conseguem usar a tela (cor, letra, teclado) |
| Segurança e banco de dados | `auditoria-de-seguranca` | antes de publicar, ou quando se pergunta “isto é seguro?” |
|  | `sql-postgres` | o agente vai mudar o banco de dados |
|  | `supabase` | o projeto guarda o banco no Supabase, um serviço na internet |
|  | `nextjs-react` | o projeto usa Next.js e React, com que se fazem as telas na web |

As três últimas, `sql-postgres`, `supabase` e `nextjs-react`, só servem a quem usa essas tecnologias. Ao lado das skills ficam os modelos prontos a copiar para o projeto, que são a origem das barreiras, o resumo do livro de Akita e este livro.

A prova de que as regras servem é o uso real. Escrevi os números do uso e indiquei o que não contei.[^linha] Akita contradiz o Morg-laws em parte. Aconselha a não usar as skills dos outros, porque elas podem fazer no nosso computador tudo o que nós podemos, e publica as dele só para serem lidas.[^akitaskills] O Morg-laws é publicado para ser usado, e é por isso que vem com o porquê. Deve ser lido antes de instalado, como Akita quer que se leiam as skills dele. O Capítulo 6 mostra como instalar.

Se uma regra falhar, ou se o agente fizer o contrário do que ela diz, abre-se uma issue, que é um relato público no GitHub de um problema ou de uma sugestão. Os [formulários do repositório](https://github.com/Carlobks/Morg-laws/issues/new/choose) são três, para um problema numa regra, para uma sugestão e para uma correção de fonte, e cada um pede o que o agente devia fazer e o que fez. Um exemplo seria o agente trocar sozinho o nome de uma coluna da tabela de clientes (a tabela é a lista e a coluna é um campo dela), contra a regra de que a decisão é do dono. Como a issue também é pública, trocam-se nomes de empresas e de pessoas, e-mails, chaves (as senhas de acesso) e endereços de pastas do computador pelo que cada um é, como “o patrão” ou “projeto X”. Um problema de segurança vai pelo aviso privado da [política de segurança](https://github.com/Carlobks/Morg-laws/blob/main/.github/SECURITY.md), a página que diz como avisar de uma falha desse tipo.

> **Desafio.** Escolha uma coisa que falha em casa, como o comando da TV que às vezes não liga ou a torneira que pinga, e escreva-a como um relatório de erro. Ponha os passos para ver o defeito acontecer, o que você esperava, o que aconteceu e se acontece sempre ou só às vezes. Depois dê o papel a outra pessoa e veja se ela consegue repetir o defeito.[^mozilla]

Para usar o Morg-laws, faltam as ferramentas com que ele se usa e as palavras que o agente vai escrever na sua frente, e é disso que trata o próximo capítulo.

[^agentsmd]: Formato descrito em [agents.md](https://agents.md).
[^catalogo]: [Catálogo do projeto de origem](https://github.com/Carlobks/Morg-laws/blob/main/projetos/erp-de-servicos/README.md).
[^linha]: A pesquisa que guarda os números do uso, sem nomes, é a [linha de base do uso](https://github.com/Carlobks/Morg-laws/blob/main/pesquisas/2026-11-05-linha-de-base-do-uso.md).
[^akitaskills]: AKITA, 2026, no texto “Falando um pouco sobre minhas skills de IA”, de 17 de setembro de 2026.
[^mozilla]: Exercício do autor, adaptado do [guia de relatórios de erro da Mozilla](https://bugzilla.mozilla.org/page.cgi?id=bug-writing.html), que põe os passos para reproduzir como a parte mais importante.
