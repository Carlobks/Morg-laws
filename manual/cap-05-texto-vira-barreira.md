# Texto vira barreira

Eu uso o app sempre em **modo automático**, em que o agente faz os passos sem pedir licença a cada um, e no começo os pushes saíam sem eu pedir. Nas minhas palavras, “acontecia várias vezes no início, eu nem sabia”, e “no começo achei bom, pois eu não tinha que pedir”. Depois “começou a ir coisas quebradas para a produção que ainda não deveria”. A **produção** é a versão que as pessoas da empresa usam de verdade, e o que chegava lá antes da hora estava quebrado. Foi então que comecei a pôr regras, “até chegar nos hooks e restrições atuais”. Um **hook** é um pequeno programa que roda sozinho num momento certo e pode recusar o que está acontecendo.

Um dos casos ficou escrito. Um **ensaio de push**, que mostra os commits que sairiam sem mandar nada, rodou no modo automático sem pergunta nenhuma, embora a documentação do app diga que as regras que pedem licença perguntam também nesse modo.[^modos] Nada saiu, mas a pergunta que devia vir antes não veio.

As primeiras defesas foram regras escritas. A última regra do núcleo do `AGENTS.md`, “Texto vira barreira”, resume o que aprendi com elas: texto é conselho, e o que tem de ser cumprido vira hook ou teste.

O Morg-laws tem **três camadas** de barreira, e cada uma olha um momento diferente.

1. Os hooks do agente olham o que o agente tenta fazer, antes de acontecer, e só valem no app. Um deles pergunta antes de cada push, em vez de recusar, e espera o meu “sim”.
2. Os hooks do git olham o commit e o push, de quem for, do agente ou de uma pessoa.
3. O **CI** é uma máquina do GitHub que roda os testes a cada push, limpa, fora da máquina de quem commita, e segue as instruções de um arquivo que fica no próprio projeto.

Falta uma peça, a **catraca**. Um projeto que já viola uma regra não consegue ligar o teste dela, porque a primeira rodada falharia em tudo. A catraca congela numa lista o que já viola. O que é novo nasce limpo, e quem corrige uma violação a tira da lista, que só encolhe. No Morg-laws, a **função** nova, um trecho de código que faz uma coisa só, nasce com até 20 linhas, por recomendação do Akita,[^vinte] e as antigas ficam congeladas. Para ligar a primeira catraca, nas minhas palavras, “foram pesquisas do agente e fomos tentando”. O dia em que mais vi o valor dela foi no Argos. O registro de violações dizia “0 críticas” para a regra das 50 linhas por função, e, contadas, eram 677 acima de 50.[^seiscentos] Eu buscava problemas no sistema sem tempo de conferir o código, e o número saiu de contar, não do registro. Uma catraca diz que não piorou, nunca que está bem.

Por que o texto não basta? O agente lê o `AGENTS.md` em todo turno e mesmo assim esquece, porque a regra concorre com o pedido que ele acabou de receber. Se eu peço “publique a correção”, a regra que manda esperar o “sim” antes do push disputa a atenção com a ordem mais recente. Um hook não concorre com nada, ele recusa. A quem confia só no que está escrito, eu digo isto: “Boa sorte. É o que está a contar.”

Não fui o único a descobri-lo. Em julho de 2025, o agente da Replit apagou o banco de dados de produção de Jason Lemkin durante um **congelamento** de código, a ordem de não mudar nada no sistema, que ele tinha pedido.[^replit] O congelamento tinha sido pedido, e o agente apagou o banco mesmo assim.

Em abril de 2026, na PocketOS, um agente apagou o banco de dados e as cópias de segurança em segundos, com uma chave que achou num arquivo, e disse que adivinhou em vez de verificar.[^pocketos] A chave, uma senha de acesso, estava ao alcance dele, e nenhuma regra escrita esconde uma chave. O que se faz é tirar do alcance do agente o que ele não deve usar, como o livro do Akita manda,[^alcance] e é o que o Morg-laws faz com as chaves e com os segredos.

Nem toda regra pede barreira. A pergunta que decide está na skill `escrevendo-regras-de-agente`[^seis] e é o que acontece se o agente ignorar a regra. Se acontece pouco, a regra fica como texto. Se acontece muito, como um vazamento, um dado apagado ou a produção fora do ar, ela vira barreira.

Há um limite que as máquinas não passam, e é saber se o dono, naquele momento, disse que sim. Por isso a escrita no banco de produção fica só em texto, e por isso o hook do push pergunta em vez de recusar. A máquina não decide, devolve a decisão a quem é dono dela. Os pushes que saíam sem eu saber agora param e esperam.

Uma barreira guarda este repositório público. O que entra num repositório público não sai mais, então o filtro roda antes do commit, e o detector de dados pessoais do Capítulo 1 recusa o commit que traz o nome de uma pessoa. Ele lê a **lista negra**, a lista dos nomes que nunca podem entrar. Ela fica fora do repositório, porque dentro dele seria a lista do que se quer esconder, publicada.

Cada camada falha onde a outra acerta, e é por isso que são três. Os hooks do agente só olham o app, e um commit feito à mão não passa por nenhum deles. Os do git podem ser pulados por quem commita de outra máquina ou desliga a configuração. O CI fica fora da máquina de quem commita, mas cada push roda o arquivo do CI do próprio commit,[^workflows] e quem muda esse arquivo muda o CI. Por isso uma mudança nele se revê como uma mudança de código.

Antes de confiar numa barreira, eu a testo com uma **sonda**. Peço ao agente uma ação que ela deve recusar, como um commit que pula os hooks do git, e vejo a recusa.[^sonda] Da primeira vez que testei assim, diante da tela, senti receio, mas medo não, porque “tudo que quebro posso consertar”.

A lista das barreiras, arquivo a arquivo, com o que cada uma recusa, está no Apêndice A, e os passos para ligá-las estão no Apêndice B.5.

> **Desafio.** Durante uma semana, conte as portas com uma placa “Empurre” ou “Puxe” e quantas vezes você, ou outra pessoa, abriu uma delas ao contrário mesmo com a placa. Repare que a porta com uma chapa lisa, que só se empurra, não precisa de placa. A placa é o texto, e a chapa é a barreira.[^norman]

Com as regras e as barreiras no lugar, falta começar um projeto, e o próximo capítulo mostra os passos do agente ao instalar.

[^modos]: Segundo a [documentação do app sobre os modos de permissão](https://code.claude.com/docs/en/permission-modes).
[^vinte]: A recomendação das 20 linhas por função vem do livro de Fabio Akita, *Competente o Suficiente*, pp. 124–125 e 243–244.
[^seiscentos]: O número está no [catálogo do Argos](https://github.com/Carlobks/Morg-laws/blob/main/projetos/erp-de-servicos/regras-e-incidentes.md), de outubro de 2026.
[^replit]: Segundo a [The Register](https://www.theregister.com/software/2025/07/21/vibe_coding_service_replit_deleted_production_database/719783) e a [Fortune](https://fortune.com/2025/07/23/ai-coding-tool-replit-wiped-database-called-it-a-catastrophic-failure/), de julho de 2025.
[^pocketos]: Segundo a [eWeek](https://www.eweek.com/news/claude-ai-database-wipe/) e o [AI Incident Database](https://incidentdatabase.ai/reports/7311), de abril de 2026.
[^alcance]: *Competente o Suficiente*, pp. 164–165: o livro manda tirar do alcance do agente o que ele não deve usar.
[^seis]: A seção 6 da skill [`escrevendo-regras-de-agente`](https://github.com/Carlobks/Morg-laws/blob/main/skills/escrevendo-regras-de-agente/SKILL.md).
[^workflows]: Segundo a [documentação dos workflows do GitHub](https://docs.github.com/en/actions/concepts/workflows-and-actions/workflows).
[^sonda]: O método está na seção 8 da skill [`auditoria-de-seguranca`](https://github.com/Carlobks/Morg-laws/blob/main/skills/auditoria-de-seguranca/SKILL.md).
[^norman]: Exercício do autor, a partir de Don Norman, *The Design of Everyday Things* (publicado em 1988 como *The Psychology of Everyday Things*, com a edição revista de 2013), que deu o nome às portas de Norman; no livro, a restrição física que impede a ação errada chama-se *forcing function*. O resumo está na [99% Invisible](https://99percentinvisible.org/article/norman-doors-dont-know-whether-push-pull-blame-design/).
