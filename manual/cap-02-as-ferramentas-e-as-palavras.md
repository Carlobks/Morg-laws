# As ferramentas e as palavras do agente

O primeiro commit do Morg-laws, a primeira gravação do projeto, guarda o meu nome civil, e o nome continua lá. Descobri isso quando pedi ao agente que começássemos a criar proteções no git, de segurança. Ele viu o nome no histórico, e dali saíram regras. Para isto fazer sentido, é preciso saber o que cada ferramenta faz e o que cada palavra quer dizer. O que decidi sobre o nome fica para o fim.

A ferramenta que uso é o app Claude para computador, na aba Code. É ali que o agente trabalha numa pasta que eu escolho, e por baixo da aba corre o Claude Code, o programa do Claude que lê e escreve os arquivos. O agente mexe nessa pasta e só nela. Uso o app porque, com ele, não preciso digitar comandos. Cada conversa aberta na aba é uma sessão, que lembra o que foi dito nela e só nela. Numa pasta chamada `meu-projeto`, a sessão aberta lê e escreve ali, e uma sessão nova começa sem memória nenhuma.

Quem tem um computador da Apple tem o macOS, quem tem Linux sabe que é Linux, e o resto, quase sempre, é Windows. Os requisitos mínimos do app são estes.[^requisitos]

- Um plano pago do Claude, que pode ser Pro, Max, Ultra, Team ou Enterprise. O plano grátis não tem a aba Code.
- Windows 10 ou mais recente.
- macOS 13 ou mais recente.
- Linux, ainda em teste (beta): Ubuntu 22.04 ou Debian 12, que são distribuições, como o Omarchy que usei.

No Omarchy eu baixei o app normalmente, acredito que pelo site, e foi simples. É a minha experiência, e não prometo que funcione em qualquer Linux.

O git é o programa que guarda cada versão do trabalho numa pasta. Ele serve para ver o que o agente mudou, voltar atrás e não perder nada.[^git] Num pedido o agente pode mexer em vários arquivos, e sem o git ninguém sabe quais foram nem como estavam. Se eu pedir que ele corrija o botão Salvar do formulário de clientes, o git mostra que ele mudou duas linhas de um arquivo só. O conjunto de todas as versões é o histórico. Em cada versão o git escreve o nome e o e-mail de quem a fez, e isso volta no fim do capítulo.

O GitHub é o site onde os repositórios ficam guardados fora do computador. Serve de cópia segura, que outras pessoas podem ver se o dono quiser. Se o meu computador quebrar, o projeto não se perde. Uso o GitHub assim desde antes do Morg-laws, nos meus projetos e no sistema da empresa. A página do Morg-laws no GitHub é onde o Morg-laws mora, público, e cada arquivo dela tem o seu histórico. É dali que o agente o lê, como o Capítulo 6 mostra.

A aba não precisa do Node. Ele só entra no Capítulo 6, onde é o programa que deixa o agente baixar e instalar as skills do Morg-laws. Ninguém precisa abri-lo. Se ele faltar, o agente avisa, e o Apêndice B.2 tem o passo.

Agora as palavras que o agente vai escrever. Eu explicaria o repositório como um diário com textos e desenhos. O repositório é a pasta que o git acompanha, o diário inteiro. Cada página tem a data, o nome de quem a escreveu e uma mensagem do que mudou e por quê, e essa página é o commit. Antes de gravar uma página, o agente faz o add, que é escolher quais arquivos entram nela, como quem separa as folhas que vai colar. Se só mexeu no formulário de clientes, ele faz o add só desse arquivo e grava o commit “corrige o botão Salvar”.

![Figura 2.1 · O histórico como um diário: cada página é um commit, com a data, quem a escreveu e o que mudou; nenhuma página se arranca.](imagens/figura-2-1.svg)

O diff é a lista exata do que mudou entre duas versões, com a linha velha marcada por um “−”, em vermelho, e a nova por um “+”, em verde. No commit do botão Salvar, o diff mostra as duas linhas trocadas e mais nada. A branch é uma linha de commits ao lado da principal, para experimentar sem mexer no que funciona. Se o agente testa um formulário de clientes novo numa branch e dá certo, junta-se o trabalho à principal. Se não dá, larga-se a branch e a principal fica como estava.

O push é o envio dos commits para o GitHub. É o momento em que se publica, e por isso o agente só o faz com o meu “sim”. O pull é o caminho de volta, trazer para o computador os commits que estão no GitHub e ainda não estão no computador. A cópia inteira de um repositório, com o histórico, numa pasta nova, é o clone, e o agente faz um para ler o Morg-laws no Capítulo 6. O fork é a cópia do repositório de outra pessoa na própria conta do GitHub, para mudá-lo sem mexer no original. Quem quer regras próprias faz um fork do Morg-laws.

O git escreve em cada commit quem o fez, e o push publicou o primeiro commit com o meu nome civil dentro. Tirá-lo pediria reescrever o histórico, e eu não quis. O histórico serve de prova de que eu aprendo com os erros, é a história do projeto, e acho desonesto apagar. Os dados não me incomodam, então deixei. Do mesmo episódio nasceu a regra “sem dados reais”, porque o que entra num repositório público não sai mais, e nasceram as barreiras que o Capítulo 5 explica.

Quando o agente escrever “fiz o commit” ou perguntar “posso fazer o push?” no fim de um trabalho na aba Code, você sabe o que está aprovando. O histórico deixa você conferir depois o que o agente fez, sem ler código.

O passo a passo de instalar cada uma destas ferramentas está no Apêndice B.2; a que falta, o próprio Morg-laws, chega no Capítulo 6.

> **Desafio.** Abra o artigo da Wikipédia da sua cidade e clique em “Ver histórico”. Escolha duas versões e carregue em “Comparar as versões selecionadas”. Veja o que cada pessoa mudou, quando e com que nota. Procure uma mudança que alguém desfez.[^wikipedia]

[^git]: O livro oficial do git explica o [controle de versões](https://git-scm.com/book/en/v2/Getting-Started-About-Version-Control).
[^requisitos]: Segundo a [ajuda do Claude sobre o app para computador](https://support.claude.com/en/articles/10065433-install-claude-desktop), a [documentação do app em Linux](https://code.claude.com/docs/en/desktop-linux) e a [documentação de início do app](https://code.claude.com/docs/en/desktop-quickstart), lidas em 27 de novembro de 2026.
[^wikipedia]: Exercício do autor, a partir da ajuda da Wikipédia sobre o [histórico de uma página](https://en.wikipedia.org/wiki/Help:Page_history) e da [ajuda do MediaWiki em português](https://www.mediawiki.org/wiki/Help:History/pt).
