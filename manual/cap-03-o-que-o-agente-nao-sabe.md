# O que o agente não sabe

O arquivo de regras do Argos chegou a 328 KB, e não eram só regras. KB é a sigla de quilobytes, a unidade do tamanho de um arquivo, e esses 328 equivalem a cerca de 130 páginas deste livro.[^paginas] Além das regras, estavam lá as tarefas já concluídas e uma cópia do changelog, a lista das mudanças de cada versão do sistema. A explicação que tenho para isso é que “provavelmente foi uma medida de segurança que o agente me sugeriu e eu aceitei”. O agente lia tudo isso a cada pedido que eu fazia.

Percebi o tamanho do problema ao ler o livro do Fabio Akita, e nas minhas palavras “ele explicou lá o porquê”.[^akitalivro] Este capítulo mostra o que o agente vê, onde isso se perde, quando ele inventa e o que se vê dele pensando. Depois vem o que isso muda no arquivo de regras.

Tudo o que o agente tem à vista numa conversa é a **janela de contexto**: as regras, o pedido, os arquivos que ele abriu e o que já se disse. Ela tem um tamanho que acaba. O que não está na janela o agente não sabe, e o que está nela ocupa lugar. Quem lê a janela é o **modelo**, o programa por trás do agente, que escreve as respostas. No Argos, os 328 KB ocupavam a janela antes da primeira palavra do meu pedido.

Estar na janela também não garante que o modelo use bem o que está lá. A **atenção** é a forma como ele pesa cada parte do que tem à vista, e num texto longo ela não é igual para tudo. Liu e outros mediram isso em 2024: o modelo encontra melhor o que está no começo e no fim do texto e pior o que está no meio, e piora quando o texto cresce.[^liu] O desenho disso é uma curva em U. Pelo que esse estudo mostra, qualquer regra que ficasse no meio dos 328 KB tinha mais chance de se perder.

> **Desafio.** Peça a alguém que leia em voz alta vinte palavras soltas, uma por segundo, sem repetir nenhuma. Sem olhar, escreva as que lembrar, em qualquer ordem, e depois marque na lista original quais acertou. Quase sempre sobram as primeiras e as últimas, e as do meio somem.[^desafio]

O agente também inventa. A **alucinação** é quando o modelo inventa, com a mesma certeza com que acerta. Nas minhas palavras, “o agente foi feito para alucinar”, e duas fontes explicam como isso acontece. A OpenAI explica que o **treino**, a fase em que o modelo aprende antes de chegar a quem o usa, e as provas a que ele é submetido premeiam o palpite mais do que o “não sei”.[^openai] A Anthropic viu que o modelo Claude tende a não especular, e que inventa quando um sinal de “isto eu conheço” dispara por engano, como quando reconhece um nome, mas não sabe mais nada sobre ele.[^anthropic]

Muitos agentes mostram um **raciocínio**, o rascunho que o modelo escreve antes de responder. Nos modelos Claude de hoje, no **modo adaptativo**, o próprio modelo decide quanto pensa. O nome antigo, *extended thinking*, ficou marcado como legado.[^pensar] O raciocínio continua se chamando raciocínio. O que mudou foi quem decide quanto. E o que se vê nem sempre conta tudo o que pesou na resposta.[^rascunho]

O mesmo agente também não faz sempre igual. Na prova que o Fabio Akita repete com vários modelos, um teste de desempenho dado a todos eles, o mesmo modelo fez 100 pontos numa rodada e 91 em outra,[^prova] e por isso acertar uma vez não basta.

Com isso se entende por que um arquivo de regras que cresce piora o agente. Ele ocupa a janela, põe as regras no meio, onde se perdem, e, na minha leitura, dá ao modelo mais por onde adivinhar. No Argos, o agente relia a cada pedido as tarefas concluídas, de que não precisava para nada. Estudos de hoje mostram o custo do contexto, sem dizer qual é o tamanho certo. Um deles, no **arXiv**, um arquivo público de artigos científicos, achou que os arquivos de contexto em geral não melhoram a taxa de tarefas resolvidas e aumentam o custo em mais de 20%.[^arxiv] Outro, da **AAIF**, a fundação que cuida do formato aberto do `AGENTS.md`, fez cinco execuções do agente num só repositório e viu um `AGENTS.md` de 12 linhas deixar o agente mais rápido e mais barato. O autor dele chama o resultado de um único ponto de dados.[^aaif]

As skills também pesam. Cada skill a mais disputa a atenção do agente, e a lista delas também ocupa lugar na janela.[^skills]

Por isso o arquivo de regras fica curto de propósito. O limite é de 100 linhas, e um teste do Morg-laws confere. O `AGENTS.md` do próprio Morg-laws fica em 60, com uma barreira que confere. No Argos, cortei o arquivo de 328 KB até as 100 linhas, li o resultado, pedi a leitura de uma outra conversa e conferi. A leitura independente é assunto do Capítulo 13.

As skills ajudam a manter o arquivo curto, porque só abrem quando se precisa delas. No começo de uma conversa, o agente lê apenas o nome e a descrição de cada skill, e abre o resto quando o assunto aparece.[^skills] O que saiu das 100 linhas não se perdeu, foi para a skill do seu assunto. A skill `desenhando-telas`, por exemplo, só abre quando se desenha uma tela, e no resto do tempo só a sua descrição ocupa lugar.

Antes disso eu tinha medo do agente, porque ele “toda hora estava quebrando o sistema”. Com os testes automáticos, que o Capítulo 16 explica, e com os arquivos divididos em arquivos pequenos, “ficou extremamente melhor”. Hoje, nas minhas palavras, “Não tenho medo do agente, ele faz o que peço. E eu confiro.” A conclusão seguinte é minha, não das fontes: quanto menos o modelo tem de adivinhar, menos inventa, e o Capítulo 7 parte daí. Ficaram as regras que cabem em cem linhas, e cada uma delas nasceu de um erro, que é o que o próximo capítulo conta.

[^paginas]: A maior versão do arquivo de regras tinha 41 641 palavras, em 26 de agosto de 2026. A cerca de 320 palavras por página, dá 130 páginas.
[^akitalivro]: O livro é *Competente o Suficiente*, de Fabio Akita. As pp. 30–32 e 124 dizem que a janela cheia custa dinheiro, tempo e atenção, e que a atenção cai à medida que ela enche.
[^liu]: Segundo o [estudo de Liu e outros](https://aclanthology.org/2024.tacl-1.9/), publicado em 2024 na revista da associação de linguística computacional, o desempenho dos modelos desenha “a distinctive U-shaped performance curve” quando a informação muda de lugar num texto longo.
[^desafio]: Exercício do autor, adaptado do efeito de posição na lembrança de listas, resumido [na Wikipédia](https://en.wikipedia.org/wiki/Free_recall) a partir de um estudo de 1962, e da curva em U do estudo de Liu e outros, na nota anterior.
[^openai]: Segundo a [OpenAI](https://openai.com/index/why-language-models-hallucinate/), em 5 de setembro de 2025.
[^anthropic]: Segundo a [pesquisa da Anthropic](https://www.anthropic.com/research/tracing-thoughts-language-model), de 2025.
[^pensar]: Segundo a [documentação da Anthropic sobre como guiar o pensamento do modelo](https://platform.claude.com/docs/en/build-with-claude/thinking-steering-and-cost).
[^rascunho]: Segundo a [pesquisa da Anthropic](https://www.anthropic.com/research/reasoning-models-dont-say-think), de 2025.
[^prova]: A medição é do Akita, na [atualização da prova dele de 28 de outubro de 2026](https://akitaonrails.com/2026/10/28/llm-benchmark-v4-gemini-4-argon-gpt-sol-6-1-terra-kimi-k3-1-pro-claude-sonnet-5-5/).
[^arxiv]: O [estudo no arXiv](https://arxiv.org/abs/2602.11988), lido em 30 de outubro de 2026.
[^aaif]: O [texto da AAIF](https://aaif.io/blog/measuring-agents-md-what-five-runs-show-that-one-doesn-t), de 22 de julho de 2026, lido em 29 de outubro de 2026.
[^skills]: Segundo o [texto do Akita sobre as skills dele](https://akitaonrails.com/2026/09/17/falando-um-pouco-sobre-minhas-skills-de-ia/), de 17 de setembro de 2026.
