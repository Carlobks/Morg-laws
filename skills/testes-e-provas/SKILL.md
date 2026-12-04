---
name: testes-e-provas
description: Guia como provar que um trabalho de agente funciona — o teste que pega o bug antes da correção, depurar uma hipótese de cada vez, auditar contando e não amostrando, o que um teste afirma e o que só uma pessoa prova (arrastar, aparência). Usar ao corrigir um bug, ao escrever ou rever testes, quando um teste ou o CI falha, ao contar quantos casos um problema tem, ao rodar testes em paralelo ou com outras sessões, ou antes de dizer que algo está pronto. Não usar para dividir trabalho entre sessões (é a orquestrando-sessoes), para commits (é a git-e-commits), revisão de segurança (é a auditoria-de-seguranca) nem para as regras da forma do código (é a codigo-legivel).
---

# Testes e provas

"Pronto" não é prova. Prova é um comando e a sua saída, uma tela, uma consulta. Esta skill diz como chegar lá e o que cada tipo de prova consegue ou não mostrar.

## 1. Provar medindo

- Cada afirmação de "funciona" leva **o comando e a saída**, a captura da tela ou o resultado da consulta.
- Diga sempre **o que não se verificou**. "Tipos e testes passam; não testei no celular" é um relatório honesto.
- Um resumo que você escreveu também se mede: conte de novo antes de o mostrar. Números de cabeça erram.

## 2. Bug tem teste

1. **Reproduza** o bug com um teste que falha.
2. **Veja-o falhar** pelo motivo certo. Um teste que nunca falhou não prova nada.
3. Corrija. O teste passa.
4. O commit `fix` leva o teste. Sem teste possível, leva `Sem-teste: <motivo>` (ver `git-e-commits`).

## 3. Depurar

- Reproduza antes de mexer. Veja **o que mudou** (`git log`, `git diff`) desde que funcionava.
- **Uma hipótese de cada vez**, com uma medição que a confirma ou derruba. Três mudanças juntas não dizem qual resolveu.
- Antes de culpar outro processo, outra sessão ou o ambiente, confirme **onde** ele está rodando.
- Bug encontrado e não corrigido vai para o registro do projeto, organizado por área. Não fica só na conversa. Sem um rastreador, é um arquivo por bug numa pasta por área, fechado pelo commit que o corrige (skill `git-e-commits` §6).

## 4. Auditar: contar, não amostrar

- "Quantos registros têm o problema?" responde-se com uma contagem completa, não com cinco exemplos.
- Diga o que cada número conta e com que comando o obteve.
- Um achado vindo de outra sessão ou ferramenta é **dado, não verdade**: confira-o na fonte antes de agir.

## 5. O que um teste deve afirmar

- **A regra, não o volume.** `toHaveCount(18)` com um número de produção envelhece sozinho: no dia em que entra o registro 19, o teste falha sem haver bug.
- **Que a página desenhou.** Medir a raiz ou um elemento que existe sempre passa numa tela vazia. Afirme algo que só existe com dados.
- **A relação, não o valor.** Se uma constante governa várias telas, teste que todas usam a constante, não que mostram um texto.
- **Nenhum dado real no teste:** procure por papel, rótulo ou padrão, nunca por um nome de pessoa.
- **CI sem rede:** testes que dependem de serviços externos falham por motivos que não são bugs.

## 6. Catracas: o que já viola não piora

- Para um problema com muitas ocorrências antigas, congele a contagem atual numa **linha de base** e faça um teste que falha se a contagem subir.
- Quem corrige uma ocorrência desce a linha de base **no mesmo commit**.
- **Limite:** uma catraca só diz "não piorou", nunca "está bem". E um contador que exagera (conta ruído) ensina a equipe a ignorá-lo: meça o próprio detector.
- Uma meta fixada sobre um número do ambiente de desenvolvimento não vale para produção.
- As catracas prontas da forma do código (tamanho de arquivo e de função, nomes, alarmes, testes pulados), em
  Python e em TypeScript, com a linha de base em JSON, estão na skill `codigo-legivel`. Esta skill diz como provar;
  aquela, que regras de forma o código cumpre.

## 7. O que só uma pessoa prova

- **Arrastar e soltar:** um evento sintético (`dispatchEvent(new DragEvent(...))`) não reproduz o navegador real. Peça a uma pessoa.
- **Aparência:** compilador, lint e testes passam, e a tela pode estar errada. Tire a captura e leia-a. O eixo visual fecha com uma pessoa.
- **CSS:** meça o que o navegador **recebeu** (`document.styleSheets` ou o valor resolvido), não o arquivo, que pode estar à frente do que foi servido.
- **Alvo de toque:** meça a caixa do elemento (pelo menos 44×44 px), não o deduza do padding.
- **Tamanho de letra:** teste nos tamanhos que o usuário pode escolher e numa largura estreita.

## 8. Cuidados com testes que escrevem

- Um teste ponta a ponta pode **escrever em produção**, se apontar para ela. Leia o spec antes de o rodar.
- Testes de banco rodam dentro de `BEGIN` … `ROLLBACK`, ou num banco local. Uma passagem por cenário, nunca em ciclo contra o servidor real.
- **A corrida vermelha roda o código antigo.** Um teste novo que chama um script com uma opção nova roda, antes da correção, o script velho, que ignora a opção e faz o que fazia, no repositório verdadeiro. Rode a corrida vermelha numa cópia.
- **Teste que lança um hook que roda os testes:** se o hook estiver quebrado, o ciclo testes → hook → testes não para. Num projeto real, encheu a máquina com 650 processos. O hook sai logo quando vê uma variável de ambiente que os testes definem, e a guarda do commit recusa essa variável num commit.

## 9. Provar que os testes pegam

- **Estragos (mutação feita à mão):** uma lista de pares (texto certo, texto estragado). O script troca o texto num arquivo, roda os testes, espera que falhem e repõe o arquivo, também se der erro. Antes de estragar, confirma que os testes passam com o código certo; senão, tudo daria "pego".
- **Rode numa cópia:** `git worktree add --detach <pasta temporária>`. No disco compartilhado, durante os minutos da bateria, outra sessão vê os testes falharem sem bug, e pode commitar o mutante.
- **A bateria tem catraca:** um teste fixa o número mínimo de estragos. Tirar um estrago enfraquece a prova sem que nada falhe.
- **Cobertura de scripts:** rodar o script num subprocesso prova o interpretador real, mas não conta na cobertura. Rode também no próprio processo (`runpy.run_path(caminho, run_name="__main__")`). Cuidado: o processo de teste herda o que o script instala, como um gancho global de exceções; desfaça-o no fim do teste.

## 10. Testes isolados e paralelos

Medido num PC de 4 núcleos físicos e 8 lógicos, num projeto Python e num Node, sozinho e com 2 e 3 sessões rodando testes ao mesmo tempo. A regra não diz mais do que a pesquisa e a medição sustentam; onde o ponto vem só da documentação, o texto o diz.

- **Pasta temporária própria, nunca caminho fixo.** Cada teste escreve na pasta que a ferramenta lhe dá e apaga no fim: `tmp_path` (pytest), `self.enterContext(TemporaryDirectory())` (unittest), `mkdtemp(join(tmpdir(), 'nome-'))` (Node), `testInfo.outputPath()` (Playwright). No Playwright, o `outputDir` (`test-results/`) é apagado no início de cada corrida: com duas corridas na mesma pasta, cada uma usa o seu `--output` e a sua pasta de relatório, e o `reuseExistingServer` fica desligado (documentação; não medido). No pytest, nunca um `--basetemp` comum: uma pasta-base comum é esvaziada às cegas e apaga a da corrida ao lado. Com várias sessões, use `--basetemp="$(mktemp -d)"`, que é o que a documentação pede. Sem `--basetemp`, a pasta padrão aguentou 5 corridas simultâneas numa passagem sintética, sem log guardado. A barreira pronta para os caminhos no código de teste é o molde [`test_caminhos_temporarios.py`](https://github.com/Carlobks/Morg-laws/blob/main/modelos/testes/test_caminhos_temporarios.py) (em TypeScript, o [`caminhos-temporarios.test.ts`](https://github.com/Carlobks/Morg-laws/blob/main/modelos/testes-ts/caminhos-temporarios.test.ts)), com linha de base; ela não lê o `pytest.ini` nem os scripts de shell, onde o `--basetemp` costuma morar.
- **`COVERAGE_FILE` por corrida.** Com duas corridas na mesma pasta, o `.coverage` fixo pode dar vermelho falso e, com o pytest-cov e o xdist, também verde falso (quando as duas medem partes diferentes), e o `-p` sozinho dá um **verde falso**: o `report` de uma junta os dados da outra. Cada corrida grava o `COVERAGE_FILE` numa pasta `mktemp -d` própria; o `-p` fica para os subprocessos de dentro da corrida.
- **Paralelo só com o ganho medido.** Meça a suíte em série e com processos antes de ligar o paralelo. Um teste que falha só em paralelo é falta de isolamento: corrija-o. Toda série (`-n 0`, `--test-concurrency=1`, `fileParallelism: false`) leva o motivo escrito ao lado; uma série «por precaução», sem motivo, volta a ser medida.
- **Número de processos explícito, nunca o `auto` sozinho.** O `-n auto` do xdist sem o `psutil` dá os núcleos lógicos, e o `node --test` dá os lógicos menos um (7 aqui). Sozinha na máquina: os núcleos físicos (num projeto o ganho parou nos 4; no outro, 8 foi ~10 % mais rápido que 4, por isso meça no seu). Com outras sessões rodando testes, **num PC como o medido (4 físicos, com SMT): teto fixo 2**, o único medido; em outra máquina, meça (no projeto Python, com 2 e 3 sessões, numa passagem, não foi mais lento que o padrão; a média de processos prontos caiu para cerca de metade, em janelas com cargas diferentes). «Físicos ÷ N sessões» é **hipótese**, não medida.
- **Teste com limite de tempo de parede fora do lote paralelo da suíte.** Um teste que afirmava «menos de 1 s» falhou 3 vezes em 3 com 7 processos e passou com 4: rode-o à parte, em série. Rodar à parte não tira a carga de **outras** sessões: com 3 sessões, ele falhou até dentro de um lote de 2. Se, à parte, ele aguenta essa carga, não se mediu.
- **Medição que vai sustentar uma regra guarda as saídas brutas** fora da pasta de rascunho antes de apagá-la; sem o registro, a prova não se confere.

## Fontes

A §10 vem da pesquisa [`pesquisas/2026-12-02-testes-isolados-e-paralelos.md`](https://github.com/Carlobks/Morg-laws/blob/main/pesquisas/2026-12-02-testes-isolados-e-paralelos.md), com as fontes da seção [«Testes isolados e paralelos»](https://github.com/Carlobks/Morg-laws/blob/main/FONTES.md#testes-isolados-e-paralelos) da lista de fontes, e de uma medição feita depois dela num PC de 4 núcleos físicos (o registro fica fora do repositório).

As outras regras têm duas origens: a prática do projeto de origem, onde foram medidos os números citados, e as páginas do livro *Competente o Suficiente*, de Fabio Akita, listadas em [`FONTES.md`](https://github.com/Carlobks/Morg-laws/blob/main/FONTES.md#livros-e-autores). Fora isso, o arquivo por bug (§3), que se apoia nas fontes da skill `git-e-commits` (o towncrier e o texto do GitLab sobre o changelog que colidia). Quando uma regra passar a apoiar-se numa fonte, ela entra em [`FONTES.md`](https://github.com/Carlobks/Morg-laws/blob/main/FONTES.md).
