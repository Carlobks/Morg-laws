# Qual é o meu trabalho, se a IA é quem faz?

As pessoas que me viam usando a IA achavam que eu estava só batendo papo. E eu, de início, estava.

Só que eu não escrevo código, e o que fiz com o agente foi construir um sistema inteiro, o ERP. Então, o que eu fazia naquele papo? A melhor resposta que achei é esta.

> Me sinto um mentalista, uma pessoa que vê uma realidade que quero construir e a tenha que descrever em palavras.

É como se eu estivesse dentro de um Megazord dos Power Rangers e precisasse descrever o que cada movimento dele deve fazer. Se toda hora eu fosse descrever todas as partes de que o Megazord precisa, eu ficava louco. Então fui em cada parte dele, entendi, e escrevi regras e skills. Assim posso falar menos, porque ele já está mais preparado.

![Figura · Quem faz o quê. À esquerda, eu: peço, aprovo e confiro. À direita, o agente: propõe e escreve. O que passa entre nós é sempre texto.](imagens/figura-da-introducao.svg)

Isso me pede duas coisas ao mesmo tempo. Preciso ser bem rígido, para não aceitar qualquer coisa, e extremamente flexível, para continuar aprendendo. De vez em quando descubro algo novo que melhora o que eu já tinha, ou jogo fora e começo de novo, como fiz com a skill de design.

## As cinco palavras para entrar

Se você nunca usou um agente nem o git, estas cinco palavras bastam por agora. As outras estão no glossário.

- **Sessão.** Uma conversa com o agente, com a memória do que ficou dito nela. Uma sessão nova começa sem essa memória.
- **Repositório.** A pasta do projeto que o git acompanha.
- **Git.** O programa que guarda cada versão do trabalho, para ver o que o agente mudou, voltar atrás e não perder nada.[^git]
- **Commit.** Um pacote de mudanças gravado no histórico, com uma mensagem que diz o que mudou e por quê.
- **Push.** O envio dos commits para o GitHub, onde os outros os veem. É o momento em que se publica, e aqui só sai com o seu “sim”.

Você não precisa saber mais do que isso para o próximo capítulo. Ele ensina o resto, e o pedido que você faz ao agente é este.

```pedido
Explique, com palavras simples e sem código, o que é cada coisa
nesta pasta do meu projeto e para que serve. Não mude nada.
```

Cole-o numa sessão aberta na pasta do seu projeto e leia a resposta devagar. Se uma palavra não fizer sentido, pergunte, porque o agente não cansa de explicar.

Mas para o agente trabalhar de verdade, a pasta precisa lembrar de tudo o que ele fez. Foi o que aprendi do jeito difícil, com um erro no meu primeiro commit.

[^git]: O livro oficial do git explica o [controle de versões](https://git-scm.com/book/en/v2/Getting-Started-About-Version-Control).
