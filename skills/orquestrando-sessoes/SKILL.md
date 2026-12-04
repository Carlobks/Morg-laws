---
name: orquestrando-sessoes
description: Antes de abrir qualquer sessão ou agente, diz como dividir — uma filha por pedaço independente, o modelo de cada uma, a leitura longa e várias sessões na mesma pasta. Usar ao seguir para a fase seguinte, ao implementar um plano aprovado, ao aplicar as correções de uma auditoria, ao abrir os itens de uma fase retomada do handoff (ler o handoff é da passando-o-trabalho) ou orquestradora que vive dias. Não usar para um item único e pequeno, nem para handoff ou compactar (é a passando-o-trabalho), para o conteúdo das regras (é a escrevendo-regras-de-agente) nem para o git do dia a dia (é a git-e-commits).
---

# Orquestrando sessões

Trabalho grande com agentes falha menos quando cada pedaço tem dono, contexto limpo e um resultado que alguém confere. Esta skill diz como dividir e como evitar que sessões estraguem o trabalho umas das outras.

## 1. Sub-agentes ou sessões novas: uma escolha, não uma lei

| | Sub-agente | Sessão nova |
|---|---|---|
| Quem vê o trabalho | Só o agente que o lançou recebe um resumo | O dono abre a sessão, lê tudo e corrige no meio do trabalho |
| Custo | Barato para buscas amplas e tarefas paralelas | Mais lento de abrir |
| Risco | O erro volta no mesmo tom confiante dos acertos; ninguém o vê a errar | Mais trabalho de coordenação |

**Quando escolher só sessões novas:** quando o dono do projeto quer ver e corrigir cada passo. Num projeto real, essa regra entrou porque um sub-agente não pode ser visto nem corrigido. Se escolher isto, escreva-o como regra do projeto e bloqueie a ferramenta nas permissões: no Claude Code, `"Agent"` na coluna `deny` (o [passo 8 da instalação dos moldes](https://github.com/Carlobks/Morg-laws/blob/main/modelos/README.md#como-instalar)).

**Quando sub-agentes servem:** buscas que leem muitos arquivos e só precisam da conclusão, ou tarefas independentes em paralelo, com o resultado conferido depois.

## 2. Leitura independente: auditoria numa sessão nova

Quem escreveu um trabalho não o consegue auditar bem: lê o que quis dizer, não o que escreveu.

- Abra uma **sessão nova**, sem a conversa que produziu o trabalho.
- Escreva um pedido **neutro**: o objetivo, os arquivos, as fontes contra as quais conferir e o formato do relatório. **Não** diga a sua conclusão. Um auditor que recebe a hipótese tende a confirmá-la.
- **Numa verificação repetida,** a sessão nova fecha e grava as suas contagens **antes** de ler a verificação anterior, e só depois compara. Lida antes, a anterior vira a resposta esperada.
- Peça um **veredito** no topo ("aprovado", "aprovado com correções", "refazer"), cada achado com o arquivo e a linha da fonte, e a lista do que não verificou.
- O relatório volta como **dado, não como verdade**. Antes de levar um achado ao dono, uma filha só de conferência confere cada afirmação na fonte (um `grep` por termo, a licença no original); antes de agir, pode conferi-la a filha que corrige. Marca à parte o que é juízo, que não se mede. A orquestradora lê só o veredito e o resultado dessa conferência (seção 4).
- Mudanças de risco (SQL que escreve em produção, permissões, segurança) passam sempre por uma auditoria destas antes do "sim" do dono.

### Uma leitura longa: uma parte de cada vez

Quando a filha tem muito para ler (um manual em várias partes, uma série de commits, vários relatórios), ela escreve enquanto lê, e não só no fim:

- **Uma parte de cada vez:** ler a parte inteira (saber antes o tamanho dela e, se a leitura veio cortada, com aviso ou sem, ler o resto antes de seguir), escrever logo a seção dela no relatório, gravado em disco, e só então abrir a seguinte. Nunca duas partes antes de escrever.
- **Antes de cada parte, reler o próprio relatório,** e não a parte anterior. O que não foi escrito no relatório se perde.
- **A opinião geral sai só das seções:** no fim, quem lê junta o que escreveu (o que mais pesou e a conclusão), sem reabrir as partes.
- **Uma leitura grande se divide em duas sessões,** e a segunda começa pelo relatório da primeira, não pelas partes que a primeira já leu. No projeto de origem, o limite é de 6 partes ou ~60 mil tokens de texto; os dois números são escolha do projeto, não de uma fonte: ajuste-os ao seu caso.
- **O plano diz o método:** o plano de uma fase de leitura diz como se lê (as partes, a ordem, onde fica a nota de cada uma), e não só o que se lê. O pedido da filha copia esse método.

Por quê: o agente pode ter lido só um pedaço de um arquivo (as leituras vêm em fatias e as saídas grandes são cortadas sem aviso) e responder como se tivesse lido tudo; e, numa conversa longa, a compactação pode perder instruções do começo, enquanto o que está gravado em disco continua lá para reler. Num projeto real, um leitor que leu 11 partes seguidas e só escreveu o relatório no fim errou a própria contagem.

## 3. Fases: uma de cada vez, cada uma curta

- **A fase seguinte só abre depois da auditoria da anterior** e das correções que ela pediu. Várias fases abertas ao mesmo tempo multiplicam as sessões vivas, e cada uma que acorda relê o contexto inteiro.
- **Cada filha cabe numa sessão curta,** abaixo do limiar de compactação da skill `passando-o-trabalho` (~150 mil tokens). O tamanho limita a filha; quem decide a divisão é a subseção abaixo.

### Dividir uma fase em filhas

Vale também no meio de um trabalho: ao seguir para a fase seguinte, ao implementar um plano aprovado, ao aplicar as correções de uma auditoria, ao retomar uma fase pelo handoff. Nenhum desses pedidos fala em dividir, e é neles que a divisão costuma ser esquecida.

1. **Liste os pedaços da fase** antes de abrir a primeira filha.
2. **Marque o que é independente:** um pedaço é independente quando não mexe nos arquivos de outro e não precisa do resultado de outro.
3. **Uma filha por pedaço independente,** abertas ao mesmo tempo. Os pedaços dependentes vão em sequência, na ordem em que um precisa do outro.
4. **Divida por independência e dificuldade, e não por tamanho.** Dois pedaços pequenos de dificuldades diferentes vão a filhas diferentes, cada uma com o seu modelo (seção 4). O tamanho só limita cada filha, pelo orçamento de leitura.
5. **Uma fase com vários itens nunca vai inteira para uma filha só,** nem fica com a orquestradora.

Por quê: numa linha de base com pedidos que não falavam em dividir, a sessão que recebeu a fase ficou com algum item em 6 de 6 corridas, mesmo com esta skill carregada em 3 delas. Na prática do projeto de origem, dividir só por tamanho já tinha deixado uma fase inteira numa filha.

### Um item só: ali mesmo

Um pedido que já é **um item único e pequeno** (uma linha numa tabela, uma troca de palavra), sem uma fase em curso, se faz na própria conversa, sem filha. Uma filha custa a carga fixa de uma sessão nova (seção 4) e um aviso a mais; para uma linha, custa mais do que o trabalho. Na mesma linha de base, as duas corridas do pedido de uma linha fizeram certo ali mesmo. Se a sessão já orquestra uma fase, vale a regra da seção 4: a correção vai para uma filha.

## 4. A orquestradora magra e diária

Num trabalho com várias fases, uma sessão orquestra: escreve o pedido de cada filha, recebe o resultado e decide o passo seguinte. Cada aviso de uma filha acorda a orquestradora, e cada vez que ela acorda relê o contexto inteiro. Viva vários dias, cada aviso fica mais caro que o anterior.

- **A orquestradora não executa:** escreve pedidos, lê vereditos e decide. Ler código, implementar, rodar a suíte, corrigir e auditar ficam nas filhas; corrigir, mesmo poucas linhas, também. A única exceção é o merge e o push, com o "sim" do dono; depois do merge, a suíte roda numa filha. O sinal de alarme: a orquestradora se pega abrindo um arquivo para editar ou rodando os testes. Para e escreve o pedido da filha. · *Com a skill carregada, a sessão que recebeu uma fase ainda ficou com itens: a suíte e as correções, que são das filhas.*
- **Lê só o veredito:** o topo do relatório, a lista do que ficou por verificar e o resultado da conferência, não o relatório inteiro nem os diffs. Antes de um achado ir ao dono, uma filha só de conferência confere cada afirmação na fonte; antes de agir sobre ele, pode conferi-la a filha que corrige.
- **As filhas avisam no fim da fase,** numa mensagem curta: o veredito, o commit e o que ficou por fazer. Um aviso no meio acorda a orquestradora sem decisão para tomar.
- **Renova-se todo dia:** no fim do dia, grava o handoff (skill `passando-o-trabalho`) e fecha; no dia seguinte, uma orquestradora nova o lê.
- **A filha tem um orçamento de leitura.** A carga fixa de uma sessão nova (sistema, ferramentas, lista de skills, plugins, MCP, AGENTS.md) conta primeiro: num projeto real, ~81 mil tokens antes de qualquer leitura. Mede-se no primeiro `usage` da filha ou com `/context`. Orçamento = janela do modelo da filha − carga fixa − margem para trabalhar e escrever o relatório; numa janela de 150 mil, a leitura vai até ~20–25 mil. O pedido manda ler trechos (uma seção, `grep -n`, offset e limit) e nunca "leia inteiros" os documentos grandes. Uma skill grande que a filha vai carregar entra na conta, e saídas grandes (HTML, SVG, diffs) vão para arquivo, não para a conversa. A filha confere o próprio uso depois de ler e, perto do limite, grava o relatório e para. · *Uma filha de 150 mil que nasceu com ~81 mil chegou a ~111 mil só lendo documentos inteiros, antes de escrever.*
- **O pedido da filha** leva o objetivo, os arquivos, o que já se descartou, como se prova e o modelo.
- **O modelo por pedaço é um passo obrigatório:** todo pedaço fora da conversa leva um modelo escrito no próprio pedido, escolhido pela dificuldade daquele pedaço, e não da fase. Conferências e auditorias também levam modelo. «Por mim ou com o pequeno» ou «se der, o médio» não são escolha: escolha um. A tabela:

| Tarefa da filha | Modelo |
|---|---|
| Buscas, contagens, leituras mecânicas, revisão de texto | O pequeno (Haiku) |
| Implementar um plano aprovado, escrever testes, aplicar as correções de uma auditoria | O médio (Sonnet) |
| Escrever um plano, auditar a frio, segurança, bug difícil | O maior (Opus) |

Os nomes entre parênteses são os do Claude Code; em outra ferramenta, use o modelo do mesmo tamanho. O modelo escolhe-se ao abrir a filha, e não no `settings.json`: um `model` fixo valeria para todas. Um modelo mais barato pode baixar a qualidade; por isso o plano e a auditoria ficam no maior. Uma segunda auditoria, em outro modelo ou em outra ferramenta, continua a valer.

### Quando a ferramenta limita

A ferramenta que abre as sessões pode trazer regras próprias sobre quando abrir, quantas e de que forma. Três casos:

- **A regra do projeto prevalece** sobre a sugestão da ferramenta. Se o projeto escolheu só sessões (seção 1) e a ferramenta sugere um sub-agente, a filha é uma sessão.
- **Num turno que não foi o dono quem abriu** (o aviso de uma filha, um evento), a ferramenta pode só deixar propor a sessão, e não abri-la. A orquestradora deixa a proposta com o pedido completo, o modelo incluído, e o dono a abre.
- **Se a ferramenta limita quantas sessões abrem,** as que faltam ficam propostas, e a orquestradora diz ao dono quais esperam. Nenhuma delas volta para a orquestradora por isso.

## 5. Passar o trabalho (handoff)

Escrever o handoff, compactar e retomar são da skill `passando-o-trabalho`.

## 6. Várias sessões na mesma pasta

Quando várias sessões (ou pessoas) trabalham na mesma pasta, o índice do git e a branch são compartilhados.

- **Commit sempre por caminho:** `git commit -F msg -- <arquivos>`. Um `git commit` sem caminhos leva tudo o que outra sessão deixou preparado.
- **O título diz o estado:** cada sessão se chama `ESTADO | ÁREA · assunto`, com um de quatro estados: `ATIVO` (trabalhando), `ESPERA` (esperando o dono ou outra sessão), `OK` (terminou, sem nada fora da branch principal) e `OFF` (parada de propósito); a área em maiúsculas e o assunto em poucas palavras, por exemplo `ESPERA | FINANCEIRO · folha de novembro`. A sessão filha leva o título inteiro em minúsculas (`espera | financeiro · folha de novembro`), para a mãe, em maiúsculas, se distinguir à primeira vista na lista. Cada sessão troca o próprio título quando muda de estado; quem orquestra troca o da filha que não acha o próprio id.
  Como renomear: na app de desktop do Claude Code, clicando no título da sessão, ou pedindo ao agente, que tem essa ação lá; no terminal do Claude Code e no CLI do Codex, com `/rename <título>`, que o dono digita (o agente não digita um comando de barra: pede ao dono, com o título pronto). Na extensão e na app do Codex a página do CLI não diz como se faz: o agente diz isso e escreve o título no topo da primeira resposta. Onde a ferramenta não tiver nenhuma forma, faz o mesmo.
- **Nunca `git stash`:** leva também os arquivos por commitar das outras sessões. Para comparar com o código antigo, troque só o seu arquivo, ou use `git worktree`.
- **Não commitar trabalho alheio.** O aviso de "arquivos por commitar" conta arquivos, não donos. Use `git log -1 -- <arquivo>` e a memória do que você mexeu.
- **Nada que estrague o disco compartilhado:** um script que troca arquivos por um tempo (testes de mutação, geradores) roda num `git worktree` à parte. Outra sessão que rode os testes ao mesmo tempo os vê falhar sem bug, e pode commitar o arquivo trocado.
- **Confirme o HEAD antes de pedir um reteste:** outra sessão pode ter mudado a branch, e o sintoma parece "a correção não funcionou".
- **`index.lock`:** o de outra sessão a commitar espera-se que saia, e nunca se apaga. Antes de culpar outro processo, veja **em que repositório** ele corre. Um lock seu, deixado por um comando interrompido, prova-se velho por três coisas: nenhum processo do git a correr, a hora do lock bate com a interrupção e o conteúdo do lock é o seu. Mesmo assim, renomeie-o em vez de o apagar.
- **Não lance um commit com hooks longos** enquanto a conversa está pedindo decisões ao dono: um "parar" no meio deixa o lock para trás.

## 7. Uma só branch: quando escolher

Trabalhar só na `main`, sem branches nem worktrees, simplifica a coordenação de muitas sessões numa pasta compartilhada. O custo é que tudo o que entra fica logo no caminho de todos, e por isso os hooks têm de ser fortes. É uma escolha de projeto: escreva-a como tal.

## 8. O plano que o dono lê

- Mudança que mexe na tela ou em mais de três arquivos leva um plano numa **página visual** (antes e depois, em linguagem simples), não só em texto técnico.
- Se uma refatoração é precisa para não piorar uma catraca, ela entra no plano às claras, não escondida no meio.
- A skill do assunto carrega-se **antes** de mexer. Um hook que avisa depois de escrever chega tarde.

## Fontes

Ver [`FONTES.md`](https://github.com/Carlobks/Morg-laws/blob/main/FONTES.md#git-e-contas): código do git sobre o `index.lock` (`lockfile.c`); e [`FONTES.md`](https://github.com/Carlobks/Morg-laws/blob/main/FONTES.md#uso-e-custo-de-agentes): as boas práticas e os custos do Claude Code (a conversa relida a cada pedido, o aviso que acorda uma sessão parada, o modelo pela tarefa) e a [linha de base do uso](https://github.com/Carlobks/Morg-laws/blob/main/pesquisas/2026-11-05-linha-de-base-do-uso.md). As regras de sessões, das fases e da orquestradora vêm da prática do projeto de origem. As páginas do livro *Competente o Suficiente*, de Fabio Akita, que a skill usa, estão em [`FONTES.md`](https://github.com/Carlobks/Morg-laws/blob/main/FONTES.md#livros-e-autores).

A leitura em partes vem da prática do projeto de origem; o porquê vem das pp. 33 e 124 do livro (as leituras em fatias e as saídas cortadas sem aviso) e da [`FONTES.md`](https://github.com/Carlobks/Morg-laws/blob/main/FONTES.md#compactação-da-conversa), seção «Compactação da conversa» (as instruções do começo da conversa, que podem se perder).
