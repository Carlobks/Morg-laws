# Testes isolados e paralelos: pasta própria, arquivos compartilhados e núcleos da máquina

Data: 2026-12-02. Revista no mesmo dia, depois da auditoria a frio da fase 1 (os 14 achados e o que se fez com cada
um estão no fim da «Conclusão»).

## Pergunta

Como se faz para que várias corridas de testes ao mesmo tempo, na mesma máquina e na mesma pasta (várias sessões de
agente), não apaguem o trabalho umas das outras, e para que cada corrida use os núcleos da máquina sem a sufocar? Em
detalhe:

1. Como cada ferramenta dá a cada teste uma pasta temporária própria (pytest, unittest, vitest e `node:test`,
   Playwright)?
2. Que outros arquivos fixos colidem entre corridas simultâneas (o `.coverage`, os caches, `test-results/`, portas,
   banco compartilhado) e como cada ferramenta os separa?
3. Como se paraleliza cada ferramenta (pytest-xdist, vitest, Playwright, `node:test`, Jest, Go) e quais são os riscos?
4. Com várias corridas na mesma máquina, como se limita o número de processos?
5. O que dizem as fontes de referência sobre testes herméticos, e como se prova que a ordem não importa?

A resposta sustenta a fase seguinte (medir num projeto Python) e a última (as regras em `testes-e-provas`, o item do
passo «0. Ler» da `comecando-um-projeto` e uma barreira em `modelos/testes/`).

## Fontes

Todas lidas em 2026-12-02 na própria página, baixadas com `curl` para uma pasta à parte e passadas por um extrator de
texto da biblioteca padrão do Python (nada de resumo por outro modelo). Cada uma tem a sua entrada no `FONTES.md`, na
seção «Testes isolados e paralelos».

- **pytest:** a pasta temporária — https://docs.pytest.org/en/stable/how-to/tmp_path.html —, o cache entre
  corridas — https://docs.pytest.org/en/stable/how-to/cache.html —, os testes `unittest` —
  https://docs.pytest.org/en/stable/how-to/unittest.html — e os testes instáveis —
  https://docs.pytest.org/en/stable/explanation/flaky.html
- **pytest-xdist:** a distribuição pelos núcleos — https://pytest-xdist.readthedocs.io/en/stable/distribution.html —,
  as receitas — https://pytest-xdist.readthedocs.io/en/stable/how-to.html — e os limites conhecidos —
  https://pytest-xdist.readthedocs.io/en/stable/known-limitations.html
- **pytest-cov com o xdist:** https://pytest-cov.readthedocs.io/en/latest/xdist.html
- **pytest-randomly:** https://github.com/pytest-dev/pytest-randomly
- **Python:** `tempfile` — https://docs.python.org/3/library/tempfile.html —, `unittest` —
  https://docs.python.org/3/library/unittest.html —, `os` (contagem de CPUs) —
  https://docs.python.org/3/library/os.html — e as variáveis de ambiente do interpretador —
  https://docs.python.org/3/using/cmdline.html
- **coverage.py:** o `run` — https://coverage.readthedocs.io/en/latest/commands/cmd_run.html —, o `combine` (com a
  seção «Parallel test runners») — https://coverage.readthedocs.io/en/latest/commands/cmd_combine.html — e a
  configuração — https://coverage.readthedocs.io/en/latest/config.html
- **Node.js:** `fs` (o `mkdtemp`) — https://nodejs.org/api/fs.html —, o executor de testes —
  https://nodejs.org/api/test.html — e as opções da linha de comando — https://nodejs.org/api/cli.html
- **Vitest:** o paralelismo — https://vitest.dev/guide/parallelism —, o `pool` — https://vitest.dev/config/pool —, o
  `maxWorkers` — https://vitest.dev/config/maxworkers —, o `fileParallelism` —
  https://vitest.dev/config/fileparallelism —, o cache — https://vitest.dev/config/cache —, a ordem —
  https://vitest.dev/config/sequence — e o guia de desempenho — https://vitest.dev/guide/improving-performance
- **Vite:** as opções comuns (a `cacheDir`) — https://vite.dev/config/shared-options
- **Jest:** a linha de comando — https://jestjs.io/docs/cli — e a configuração — https://jestjs.io/docs/configuration
- **Go:** o comando `go` (as opções de teste) — https://pkg.go.dev/cmd/go — e o pacote `testing` —
  https://pkg.go.dev/testing
- **Playwright:** o paralelismo — https://playwright.dev/docs/test-parallel —, o `TestInfo` —
  https://playwright.dev/docs/api/class-testinfo —, o `TestConfig` — https://playwright.dev/docs/api/class-testconfig —,
  o servidor de teste — https://playwright.dev/docs/test-webserver —, os relatórios —
  https://playwright.dev/docs/test-reporters — e a linha de comando — https://playwright.dev/docs/test-cli
- **PostgreSQL:** `CREATE DATABASE` — https://www.postgresql.org/docs/current/sql-createdatabase.html — e os bancos
  modelo — https://www.postgresql.org/docs/current/manage-ag-templatedbs.html
- **Limitar pelo sistema:** `taskset` — https://man7.org/linux/man-pages/man1/taskset.1.html —, `nice` —
  https://man7.org/linux/man-pages/man1/nice.1.html —, `systemd-run` —
  https://www.freedesktop.org/software/systemd/man/latest/systemd-run.html — e o `CPUQuota=` —
  https://www.freedesktop.org/software/systemd/man/latest/systemd.resource-control.html
- **Google:** o artigo do blog de testes sobre servidores herméticos —
  https://testing.googleblog.com/2012/10/hermetic-servers.html — e o livro *Software Engineering at Google*, cap. 11
  (visão geral dos testes) — https://abseil.io/resources/swe-book/html/ch11.html — e cap. 14 (testes maiores) —
  https://abseil.io/resources/swe-book/html/ch14.html
- **Martin Fowler:** *Eradicating Non-Determinism in Tests* — https://martinfowler.com/articles/nonDeterminism.html
- **Bazel:** a enciclopédia dos testes (o contrato entre o teste e quem o roda) —
  https://bazel.build/reference/test-encyclopedia
- **GNU make:** a execução em paralelo e o limite pela carga —
  https://www.gnu.org/software/make/manual/html_node/Parallel.html

## O que se mediu

### 1. Pasta temporária própria por teste

| Ferramenta | O que dá | O que as fontes dizem, em palavras nossas |
|---|---|---|
| pytest | `tmp_path` (por teste) e `tmp_path_factory` (de sessão, para fixtures caras) | Cada teste recebe uma pasta própria, um `pathlib.Path`. Sem `--basetemp`, as pastas ficam em `{temp}/pytest-of-{usuário}/pytest-{n}/{teste}/`, com `n` subindo a cada corrida e as 3 últimas guardadas (`tmp_path_retention_count`, `tmp_path_retention_policy`). A própria página diz que corridas simultâneas do mesmo teste só são suportadas **quando se configura** uma pasta-base única por corrida. Com `--basetemp=pasta`, ela é **esvaziada às cegas** antes de cada corrida e não há retenção: tem de ser uma pasta nova, só daquela corrida (`--basetemp="$(mktemp -d)"`). Com o xdist, os processos recebem sozinhos uma pasta-base debaixo da pasta da corrida. `tmpdir` é o nome antigo. |
| unittest (Python) | `tempfile.mkdtemp()` e `TemporaryDirectory()`; `addCleanup` e `enterContext` | O `mkdtemp` cria a pasta sem condição de corrida na criação, legível só pelo dono, e a limpeza fica com quem chamou. O `TemporaryDirectory` apaga sozinho na saída (o parâmetro `delete=False` deixa a pasta para depurar). No teste, `self.enterContext(TemporaryDirectory())` (3.11+) devolve o caminho e registra a limpeza, que roda mesmo se o `setUp` falhar. |
| `node:test`, vitest e Jest | `fs.mkdtemp(prefixo)` e, no Node 24.4+, `fs.mkdtempDisposable` | O Node junta seis caracteres aleatórios ao fim do prefixo, que é um caminho completo: `join(tmpdir(), 'nome-')` cria `/tmp/nome-XXXXXX`, dentro da pasta temporária; o prefixo `tmpdir()` sozinho cria `/tmpXXXXXX`, **ao lado** dela. O `mkdtempDisposable` devolve um objeto que apaga a pasta com `await using`. |
| Playwright | `testInfo.outputDir` e `testInfo.outputPath(nome)` | Cada teste tem uma subpasta própria dentro do `outputDir` (por padrão `test-results/` ao lado do `package.json`), garantida sem conflito entre testes em paralelo. O `outputDir` inteiro **é limpo no início de cada corrida**. A página do paralelismo dá a receita: escrever num caminho do `outputPath`, nunca num caminho fixo. |
| Go | `t.TempDir()` | Cada chamada devolve uma pasta nova, apagada quando o teste e os subtestes acabam. |
| Bazel (a referência) | `TEST_TMPDIR`, privado e vazio | O teste só cria arquivos nas pastas que o executor lhe dá. Se for obrigado a usar `/tmp` (por exemplo, um socket Unix com caminho curto), tem de usar nomes únicos para não colidir com outras corridas ao mesmo tempo e limpar o que criou. |

### 2. Arquivos fixos que colidem entre corridas simultâneas

| Recurso fixo | Onde fica por padrão | Como se separa |
|---|---|---|
| Dados do coverage.py | `.coverage` na pasta de onde se roda | **Entre corridas independentes:** cada corrida tem o seu nome-base, com `COVERAGE_FILE` (ou `[run] data_file`) numa pasta própria. A seção «Parallel test runners» da página do `combine` diz isto: o modo paralelo torna únicos os arquivos de cada medição, mas a junção e a limpeza com o mesmo nome-base ainda colidem; a receita dela, para o tox, é um `COVERAGE_FILE` por ambiente. **Dentro de uma corrida:** `-p` / `[run] parallel = true` acrescentam máquina, PID e um aleatório ao nome, para os subprocessos; o `combine` junta e apaga os parciais (salvo `--keep`), e desde a 7.14 os relatórios juntam sozinhos todos os `.coverage.*` da pasta. **`-p` sozinho não separa duas corridas** (ensaio abaixo). |
| pytest-cov com xdist | os processos gravam parciais com o nome-base `.coverage` e o controlador junta | No modo `load`, o relatório é a soma de todos os processos **daquela corrida**. A página não trata de duas corridas na mesma pasta, e o ensaio abaixo mostra que elas colidem: a separação é a mesma, um `COVERAGE_FILE` por corrida. |
| Cache do pytest | `.pytest_cache/` na raiz | Guarda as falhas da última corrida (`--lf`, `--ff`); duas corridas simultâneas gravam o mesmo arquivo. Desliga-se com `-p no:cacheprovider`; `--cache-clear` limpa. |
| Cache do vitest e do Vite | a `cacheDir` do Vite, por padrão `node_modules/.vite` | Guarda que arquivos falharam e quanto demoraram, para os pôr primeiro; muda-se com `cacheDir` (só no vitest com `process.env.VITEST`), `--no-cache` desliga. |
| Cache do Jest | `cacheDirectory`, por padrão uma pasta em `/tmp` | Guarda o mapa das dependências; muda-se com `cacheDirectory`. |
| `test-results/` do Playwright | ao lado do `package.json` | É **apagada no início** de cada corrida: uma segunda corrida na mesma pasta apaga os vídeos, traços e arquivos da primeira. Ali também fica o `.last-run.json` que o `--last-failed` lê. Separa-se com `outputDir` por corrida, ou com `--output <pasta>` na linha de comando, sem mexer na configuração. |
| `playwright-report/` | ao lado do `package.json` | O relatório HTML; muda-se com `outputFolder` do relator `html` ou com `PLAYWRIGHT_HTML_OUTPUT_DIR`. |
| Porta do servidor de teste | a do `webServer` | Com `reuseExistingServer`, a corrida aproveita o servidor que já está na porta; sem ele, falha se a porta estiver ocupada. O valor que a própria página sugere, `!process.env.CI`, faz uma sessão local usar **em silêncio** o servidor de outra sessão (que pode estar em outra versão do código): uma colisão do mesmo tipo da do coverage. A opção `wait` aceita ler a porta da saída do servidor, o que permite porta livre por corrida. |
| Banco compartilhado | — | Vitest: desligar o paralelismo de arquivos (`fileParallelism: false`) quando o recurso externo não aguenta acesso simultâneo. Playwright: dados por teste (`testInfo.testId`), por processo (`workerIndex`) ou travas com nome (`lock`). xdist: `worker_id` por processo, `testrun_uid` para um banco por corrida, `FileLock` (do pacote `filelock`, que não vem com o xdist) para preparar uma vez. Fowler: transação desfeita no fim de cada teste, ou cópia de um banco inicial. PostgreSQL: `CREATE DATABASE … TEMPLATE` copia um banco modelo, mas falha se houver outra conexão aberta ao modelo durante a cópia. |

**Ensaio 1, o coverage.py** (2026-12-02, coverage.py 7.17.2, Python 3.15.0, uma amostra de dois ramos e 9 linhas,
`scratchpad/exp/corrida.sh` e `corrida2.sh` na pasta de rascunho desta sessão). A corrida A só passa pelo ramo A
(sozinha dá 89 %); a corrida B só pelo ramo B. As duas rodam ao mesmo tempo na mesma pasta e **cada uma faz o seu
próprio `report`**, como faz o `scripts/testar.sh`:

| Modo | Resultado (3 repetições, todas iguais) |
|---|---|
| `.coverage` fixo, um `report` no fim | 89 %: a corrida que acabou por último **sobrescreveu** os dados da outra, sem aviso (vermelho falso). |
| `-p` nas duas, cada uma com o seu `report` | **A: 100 %, B: 100 %.** O `report` de A juntou também o arquivo de B (e apagou-o); o de B leu o resultado junto. As duas passariam num `--fail-under=100` sem cobrir o próprio ramo (**verde falso**). |
| `COVERAGE_FILE` numa pasta `mktemp -d` própria de cada corrida, com `-p` | A: 89 %, B: 89 %: cada uma vê só o que é seu; nenhum arquivo `.coverage*` sobra na pasta comum. |

**Ensaio 2, o pytest-cov com xdist** (pytest 9.2.0, pytest-xdist 3.8.0, pytest-cov 7.1.0, coverage 7.18.0, num venv à
parte; `scratchpad/exp/cx/corrida_cov.sh`). Duas corridas `pytest -n 2 --cov` ao mesmo tempo, A só testa o ramo A
(sozinha dá 75 %) e B só o ramo B:

| Modo | 4 repetições |
|---|---|
| Mesma pasta, sem nada | A/B = 75/0, 75/75, 100/75, 100/75: verde falso, perda total e o valor certo, ao acaso. |
| `COVERAGE_FILE` numa pasta própria por corrida | 75/75 nas quatro. |

**O próprio Morg-laws:** o `scripts/testar.sh` roda `coverage run` sem `-p` nem `COVERAGE_FILE` e depois
`coverage report --fail-under=100`, gravando o `.coverage` na raiz. Duas sessões que rodam o script na mesma pasta ao
mesmo tempo perdem cobertura uma da outra (vermelho falso). **Pôr só `-p` no script pioraria:** o `report` passaria a
juntar os arquivos da outra sessão e a barreira dos 100 % poderia passar sem cobertura (verde falso). A correção é um
`COVERAGE_FILE` numa pasta temporária por corrida, apagada no fim. Os testes já usam `mkdtemp` ou
`TemporaryDirectory` em 29 arquivos de `tests/` (30 contando `scripts/` e `modelos/`), e nenhum `.py` desses
lugares escreve num `/tmp` fixo (`git grep` em 2026-12-02).

### 3. Paralelismo dentro de uma corrida

| Ferramenta | Como se liga | O que dizem as fontes |
|---|---|---|
| pytest-xdist | `-n auto`, `-n logical`, `-n 4`, `-n 0` desliga; `--maxprocesses` põe um teto | A página diz que `-n auto` usa os núcleos físicos, mas o código (3.8.0, `pytest_xdist_auto_num_workers`) só os conta **com o `psutil` instalado**, que o xdist não traz; sem ele, usa `len(os.sched_getaffinity(0))`, os núcleos lógicos que o processo pode usar (ensaio 3). `--dist load` (padrão, qualquer teste a qualquer processo), `loadscope` (por módulo ou classe), `loadfile` (por arquivo), `loadgroup` (pela marca `xdist_group`, **que só tem efeito neste modo**), `worksteal` (bom com durações muito diferentes). `worker_id` (`gw0`, `gw1`… ou `master` sem xdist) e as variáveis `PYTEST_XDIST_WORKER`, `PYTEST_XDIST_WORKER_COUNT` e `PYTEST_XDIST_TESTRUNUID`. Uma fixture de sessão roda uma vez **por processo**; para rodar uma só vez, um `FileLock` (pacote `filelock`) na pasta-base comum. Limites: a coleta tem de ter a mesma ordem em todos os processos (parametrizar com um `set` quebra); `-s` e `--pdb` não funcionam. |
| `unittest` | não paraleliza sozinho | O pytest coleta as subclasses de `unittest.TestCase` sem mudar o código (o `load_tests` é a exceção) e a página lista a distribuição pelos núcleos com o xdist entre os ganhos. **Medido:** `pytest --collect-only tests` no Morg-laws coleta os mesmos 802 testes que o `unittest discover` roda. Não se mediu o tempo nem se todos passam em paralelo: fica para a fase 2. |
| vitest | arquivos em paralelo por padrão; `pool: 'forks'` (padrão) ou `threads`; `maxWorkers`; `fileParallelism: false`; `test.concurrent` dentro do arquivo | Cada arquivo roda isolado num processo filho (`forks`) ou numa *thread*; `threads` não deixa usar `process.chdir()` e algumas bibliotecas nativas quebram nele. Dentro de um arquivo os testes rodam em ordem; `concurrent` só ajuda quando os testes esperam (rede, arquivos). `isolate: false` acelera, mas só para quem não depende de efeitos colaterais. |
| Jest | `--maxWorkers` (número ou porcentagem); `--runInBand` (`-i`) roda tudo em série num processo | O padrão é o número de núcleos menos um; no *watch*, metade, para não travar a máquina. |
| Playwright | arquivos em paralelo por padrão; `workers`; `fullyParallel: true`; `test.describe.configure({ mode: 'parallel' })` | Cada processo tem o seu navegador e o seu contexto; não se comunicam. Um processo é desligado após uma falha. O modo `serial` existe mas não é recomendado: é melhor isolar os testes. Índices `workerIndex` e `parallelIndex` (`TEST_WORKER_INDEX`, `TEST_PARALLEL_INDEX`) para dividir dados por processo. |
| `node:test` | pela linha de comando, `node --test` e `--test-concurrency`; pela API, a opção `concurrency` do `run()` | Na linha de comando, o padrão do `--test-concurrency` é `os.availableParallelism() - 1` arquivos ao mesmo tempo (página da CLI). Na API, o `concurrency` do `run()` tem padrão `false` (um arquivo de cada vez) e `true` dá `os.availableParallelism() - 1`. Com isolamento por processo (padrão), cada arquivo roda num processo filho; com `--test-isolation=none` tudo roda num só processo, a concorrência é um e um teste pode mexer no estado global de outro. `context.workerId` (Node 25.8+), lido do `NODE_TEST_WORKER_ID` (1 a N), serve para dividir portas e conexões de banco. |
| Go | `-p n` (pacotes ao mesmo tempo) e `-parallel n` (testes com `t.Parallel()` dentro de um binário) | Os dois têm padrão `GOMAXPROCS`; passar desse número pode piorar por disputa de CPU. Separa duas coisas que as outras ferramentas juntam: processos e testes paralelos dentro de um processo. |

**Os riscos, segundo as fontes:** estado global e variáveis de módulo (Playwright, `node:test` e a página dos testes
instáveis do pytest: um teste que depende de outro passa em ordem e quebra em paralelo ou em outra ordem; quem muda
estado global em geral não pode rodar em paralelo); ordem da coleta (xdist); recurso externo compartilhado, sobretudo
o banco (vitest manda desligar o paralelismo de arquivos; o livro do Google diz que um teste não deve depender de um
banco compartilhado). Nenhuma fonte põe testes que escrevem num banco compartilhado (de teste ou não) a rodar em
paralelo: todas as receitas criam dados por teste, por processo ou por corrida. **Nenhuma fonte diz que o paralelismo
é obrigatório:** o livro do Google cita-o como uma técnica de rapidez, e vitest e Playwright têm formas próprias de pôr
em série o que disputa um recurso.

### 4. Várias corridas na mesma máquina

| Ferramenta | Padrão de processos | Como limitar |
|---|---|---|
| pytest-xdist | `-n auto` = núcleos físicos com `psutil`; sem ele, os lógicos permitidos pela afinidade | `-n` com número; `PYTEST_XDIST_AUTO_NUM_WORKERS` ou o gancho `pytest_xdist_auto_num_workers` mudam o que `auto` significa; `--maxprocesses` |
| vitest | sem *watch*: todos os núcleos disponíveis menos um; com *watch*: metade | `maxWorkers` com número ou porcentagem (`'50%'`) |
| Jest | núcleos menos um; no *watch*, metade | `--maxWorkers` com número ou porcentagem |
| Playwright | **metade** dos núcleos lógicos | `workers` com número ou porcentagem (`'50%'`); o exemplo da própria página usa um número menor no CI |
| `node:test` (CLI) | `os.availableParallelism() - 1` | `--test-concurrency` |
| Go | `GOMAXPROCS` | `-p` e `-parallel` |
| Python em geral | `os.cpu_count()` | `PYTHON_CPU_COUNT` (3.13+) muda o que `os.cpu_count()` e `os.process_cpu_count()` devolvem; o segundo respeita a afinidade de CPU. **Não muda o `-n auto` do xdist** (ensaio 3). |
| GNU make | sem limite de carga | `-l N` (`--max-load`): não começa outro trabalho enquanto a carga média estiver acima de N |
| O sistema (Linux) | — | `taskset -c` fixa a afinidade de CPU de um comando; `nice -n` baixa a prioridade (de −20, a mais favorável, a 19); `systemd-run --scope -p CPUQuota=200%` põe o comando numa unidade com um teto de tempo de CPU (200 % = dois núcleos). |

**Ensaio 3, o `-n auto` do xdist** (o mesmo venv, sem `psutil`, nesta máquina de 4 núcleos físicos e 8 lógicos):

| Comando | Processos criados |
|---|---|
| `pytest -n auto` | 8 (os lógicos, não os 4 físicos que a página promete) |
| `PYTEST_XDIST_AUTO_NUM_WORKERS=3 pytest -n auto` | 3 |
| `PYTHON_CPU_COUNT=2 pytest -n auto` | 8 (a variável do Python não muda nada) |
| `taskset -c 0,1 pytest -n auto` | 2 (o xdist sem `psutil` respeita a afinidade) |

Nenhuma fonte trata de várias corridas *independentes* disputando a mesma máquina; as ferramentas só contam os
núcleos, não o que outros processos já estão usando. Os padrões de «metade» (Playwright, *watch* do vitest e do Jest)
são para **uma** corrida dividindo a máquina com o editor e o navegador, não com outras corridas: três sessões com
metade de 8 cada são 12 processos em 8 núcleos lógicos. O que olha para a máquina inteira é o limite pela carga do
GNU make e os limites do sistema (`taskset`, `nice`, `systemd-run`). A enciclopédia do Bazel só garante um núcleo por
teste.

**Esta máquina:** 4 núcleos físicos e 8 lógicos (`lscpu`); `os.cpu_count()` e `os.process_cpu_count()` devolvem 8. O
`-n auto` do xdist dá 8 sem `psutil` (4 com ele, segundo o código, não medido); o padrão do Playwright daria 4 e o do
vitest daria 7.

### 5. Testes herméticos e a prova de que a ordem não importa

| Fonte | O ponto |
|---|---|
| *Software Engineering at Google*, cap. 11 | Todo teste deve procurar ser hermético: ter tudo o que precisa para montar, rodar e desmontar o seu ambiente, supor o mínimo do mundo de fora (inclusive a ordem dos testes) e não depender de um banco compartilhado. Os testes pequenos rodam num só processo, sem dormir, sem rede e sem disco (o disco é aceito se for uma implementação em memória); o que importa é rapidez e determinismo. Com 0,1 % de falhas intermitentes e 10 000 testes por dia, são 10 investigações por dia; perto de 1 % os testes perdem o valor. O paralelismo é uma das técnicas citadas para acelerar a suíte. |
| *Software Engineering at Google*, cap. 14 | Hermeticidade é o isolamento do sistema testado em relação a outros usos além do teste; um teste não hermético (que compartilha recursos) quase não pode ser determinístico. Um ambiente de *staging* compartilhado não escala com o número de pessoas e de serviços. |
| Google Testing Blog (2012) | Um servidor hermético é um «servidor numa caixa»: sobe inteiro numa máquina sem rede. As dependências entram por injeção (*flags*), os arquivos estáticos vão no binário e o armazenamento pode ser trocado por dados em memória. O custo: subida mais lenta e mais memória e CPU. |
| Martin Fowler | A falta de isolamento é causa comum de testes não determinísticos. Testes bem isolados rodam em qualquer ordem. Duas formas: reconstruir o estado inicial do zero (preferida, porque o teste que falha é o que tem o bug) ou limpar depois. Para bancos: transação desfeita no fim, ou cópia por arquivo de um banco inicial. |
| Bazel | Os testes devem ser herméticos: só acessam o que declararam. Escrevem só nas pastas privadas que o executor lhes dá, que começam vazias. |
| pytest, testes instáveis | Um teste instável depende de um estado do sistema que não está controlado; aparecer só em paralelo indica dependência da ordem. Recomenda os plugins que embaralham a ordem para expor esses testes (`pytest-randomly`, `pytest-random-order`); marcar um teste como falha esperada sem `strict` serve de quarentena, mas é perigoso deixar assim. |

**Como se prova que a ordem não importa** (a barreira que torna a regra verificável):

| Ferramenta | Como se embaralha | Como se repete uma falha |
|---|---|---|
| pytest | o plugin `pytest-randomly` embaralha módulos, classes e testes e funciona com o xdist | imprime a semente; `--randomly-seed=<n>` repete |
| vitest | `--sequence.shuffle` (arquivos e testes, ou só um dos dois) | `--sequence.seed=<n>` |
| Jest | `--randomize` (dentro de cada arquivo) | `--seed=<n>` |
| `node:test` | `--test-randomize` (Node 26.1+, ainda em desenvolvimento inicial) | `--test-random-seed=<n>` |

## O que não se verificou

- **O tempo:** não se mediu o ganho do `-n` nem o custo de 1, 2 e 3 sessões simultâneas com `-n` = 2, 4 e 8; o
  número certo do teto (e se `taskset`, `nice` ou `systemd-run` ajudam) fica para a fase 2.
- **A suíte do Morg-laws em paralelo:** só se confirmou que o pytest a coleta inteira (802 testes); não se rodou com
  `-n`.
- **A colisão do `tmp_path` sem `--basetemp`** entre duas corridas simultâneas (a retenção das 3 últimas pastas)
  não foi provocada aqui; a regra segue a página, que pede a pasta-base única. A fase 2 mede.
- **O `-n auto` com `psutil`:** dar 4 nesta máquina vem do código lido, não de uma corrida.
- **Vitest, Jest, Playwright e `node:test` não foram rodados** com duas corridas simultâneas; vale o que a
  documentação diz.
- **Desde quando existe a variável `NODE_TEST_WORKER_ID`:** a página da CLI não a cita; só se sabe que o
  `context.workerId` entrou no Node 25.8.
- **Portas:** além do `webServer` do Playwright, não se leu nada sobre a porta 0 (porta livre escolhida pelo
  sistema) nas outras ferramentas.
- **Outros caches fixos:** `__pycache__`, `.ruff_cache` (que o `testar.sh` também usa) e `.mypy_cache` não foram
  lidos nem testados com corridas simultâneas.
- **Testcontainers** (um banco descartável por corrida, em contêiner) não foi lido.

## Conclusão

As colisões entre corridas simultâneas vêm de dois lados: pastas temporárias com nome fixo e **arquivos fixos que as
ferramentas criam sozinhas** (`.coverage`, `.pytest_cache/`, `test-results/`, `playwright-report/`, a porta do
servidor). As pastas temporárias por teste já existem em todas as ferramentas; os arquivos fixos precisam de
configuração **por corrida**, e não só por processo. Os ensaios mostram o perigo de separar só por processo: o
`.coverage` fixo dá um vermelho falso, e o `-p` sozinho dá um **verde falso**, porque o relatório de uma corrida junta
os dados da outra. O paralelismo dentro de uma corrida é seguro só com testes herméticos, e cada ferramenta já tem um
índice de processo para separar dados e portas. Nenhuma ferramenta de teste olha para as outras corridas da máquina:
isso fica para um número explícito ou para o sistema.

### Regras candidatas para a `testes-e-provas`

1. **Cada teste escreve só na sua pasta temporária, e cada corrida tem a sua pasta-base:** `tmp_path` (pytest),
   `self.enterContext(TemporaryDirectory())` (unittest), `fs.mkdtemp(join(tmpdir(), 'prefixo-'))` (Node, vitest,
   Jest), `testInfo.outputPath()` (Playwright), `t.TempDir()` (Go); nunca um caminho fixo como `/tmp/saida.json`. Com
   várias sessões na mesma máquina, o pytest roda com `--basetemp="$(mktemp -d)"` (nunca uma pasta comum: ela é
   esvaziada às cegas). — pytest `tmp_path`; Python `tempfile` e `unittest`; Node `fs`; Playwright `TestInfo` e
   paralelismo; Go `testing`; Bazel.
2. **Nada de arquivo fixo compartilhado entre corridas:** o coverage (e o pytest-cov) de cada corrida usa um
   `COVERAGE_FILE` numa pasta temporária própria, apagada no fim; o `-p` fica para os subprocessos **dentro** da
   corrida e nunca serve sozinho; o `outputDir` (ou `--output`) e a pasta do relatório do Playwright são por corrida
   quando duas podem rodar na mesma pasta; o servidor de teste não é reaproveitado entre sessões. — coverage `run`,
   `combine` («Parallel test runners») e configuração; pytest-cov; Playwright `TestConfig`, relatórios, CLI e
   servidor de teste; os ensaios 1 e 2 desta pesquisa.
3. **Paralelo com processos, quando o ganho estiver medido:** `pytest -n` com xdist (que também roda os
   `unittest.TestCase`), o `pool: 'forks'` do vitest, os processos do Playwright. Um teste que falha só em paralelo é
   investigado como falta de isolamento e corrigido; o que de fato disputa um recurso vai para um grupo em série, com
   o motivo escrito ao lado. *A fase 2 mede o ganho.* — xdist; pytest `unittest` e testes instáveis; vitest `pool` e
   paralelismo; Playwright paralelismo; Fowler; SWE at Google cap. 11.
4. **Número de processos sempre explícito, nunca o `auto` sozinho:** `-n <N>` ou `PYTEST_XDIST_AUTO_NUM_WORKERS`,
   `maxWorkers`, `workers`, `--test-concurrency`, `--maxWorkers`; a soma de todas as corridas que podem rodar ao mesmo
   tempo na máquina não passa do número de núcleos lógicos. Os limites do sistema (`taskset`, `nice`,
   `systemd-run -p CPUQuota=`) são a forma de conter corridas independentes entre si. *O número e o meio certos saem
   da medida da fase 2.* — xdist (código e ensaio 3); vitest `maxWorkers`; Jest; Playwright `workers`; Node CLI;
   `taskset`, `nice`, `systemd-run` e `CPUQuota`; GNU make `-l`.
5. **O estado compartilhado entra pelo índice do processo:** porta, usuário de teste ou banco por processo com
   `worker_id` / `PYTEST_XDIST_WORKER`, `workerIndex` / `TEST_PARALLEL_INDEX` ou `context.workerId` /
   `NODE_TEST_WORKER_ID` (Node 25.8+); o que tem de ser preparado uma só vez usa o `FileLock` do pacote `filelock`
   (posto nas dependências de teste). — xdist receitas; Playwright `TestInfo` e paralelismo; Node `test`.
6. **Teste que escreve num banco compartilhado (de teste ou não) nunca roda em paralelo,** e o banco de produção nunca
   é banco de teste: o teste de banco usa um banco próprio por corrida (`testrun_uid`, ou uma cópia de um banco
   modelo com `CREATE DATABASE … TEMPLATE`) ou transação desfeita no fim; se o recurso não aguenta acesso simultâneo,
   esses testes rodam em série (`fileParallelism: false`, `xdist_group` **com `--dist loadgroup`**, `lock` do
   Playwright). — xdist receitas e distribuição; vitest paralelismo; Playwright paralelismo; PostgreSQL; Fowler; SWE
   at Google cap. 11.
7. **Testes herméticos e independentes da ordem, provados embaralhando:** cada teste monta o seu estado do zero, não
   depende de outro ter rodado, nem da rede, nem de um banco compartilhado; parametrizar com lista ordenada (nunca
   `set`). A prova é uma corrida com a ordem embaralhada no CI (`pytest-randomly`, `--sequence.shuffle`,
   `--randomize`, `--test-randomize`), com a semente no log para repetir a falha. — SWE at Google cap. 11 e 14;
   Google Testing Blog; Fowler; pytest testes instáveis; `pytest-randomly`; vitest `sequence`; Jest; Node `test`;
   xdist limites conhecidos; Playwright paralelismo.

### Item para o passo «0. Ler» da `comecando-um-projeto`

- **Testes isolados e paralelos:** antes do primeiro teste, ler esta pesquisa e decidir, por escrito no `AGENTS.md`
  do projeto: o comando de testes com um número explícito de processos (ex.: `pytest -n 4`, `maxWorkers: 4`); onde
  cada teste escreve (a pasta temporária da ferramenta) e a pasta-base por corrida; os arquivos fixos que a
  ferramenta cria (`.coverage`, caches, `test-results/`, `playwright-report/`, portas) e como cada corrida os separa
  (`COVERAGE_FILE` por corrida, não só `-p`); que testes tocam um banco ou serviço compartilhado e por isso rodam em
  série; e o comando que embaralha a ordem. — as fontes das regras 1 a 7.

### Os achados da auditoria a frio e o que se fez

| Achado | Gravidade | O que se fez |
|---|---|---|
| A1: `-p` e `combine` não separam corridas e dão 100 % falso | alta | Corrigido. Repetido aqui (ensaio 1, 3 de 3: as duas sessões deram 100 %) e no pytest-cov (ensaio 2); tabela 2 e regra 2 trocadas por `COVERAGE_FILE` por corrida, com a seção «Parallel test runners» da página do `combine`. |
| A2: a correção sugerida para o `testar.sh` troca vermelho falso por verde falso | alta | Corrigido no parágrafo «O próprio Morg-laws»: `-p` sozinho piora; a correção é `COVERAGE_FILE` numa pasta temporária por corrida. |
| A3: `-n auto` só conta os físicos com `psutil` | média | Corrigido. Lido no código 3.8.0 e medido (ensaio 3): 8 sem `psutil`, `PYTHON_CPU_COUNT` não muda, `taskset` limita. |
| A4: a regra 1 não pede a pasta-base por corrida | média | Corrigido na regra 1 (`--basetemp="$(mktemp -d)"`). |
| A5: a regra 3 vai além das fontes | média | Corrigido: «quando o ganho estiver medido», com o grupo em série e o motivo escrito. |
| A6: «metade dos lógicos» não resolve várias sessões | média | Corrigido: regra 4 com número explícito e a soma das corridas, e os limites do sistema lidos (`taskset`, `nice`, `systemd-run`, `CPUQuota`); o número fica para a fase 2. |
| A7: falta a prova da ordem | média | Corrigido: subseção «Como se prova que a ordem não importa» e regra 7 com a corrida embaralhada. |
| A8: como paralelizar `unittest` | média | Corrigido: o pytest coleta `TestCase` (página lida) e coletou os 802 testes do Morg-laws; o tempo fica para a fase 2. |
| A9: `xdist_group` só com `--dist loadgroup` | baixa | Corrigido nas tabelas e na regra 6. |
| A10: o `FileLock` é do pacote `filelock` | baixa | Corrigido nas tabelas e na regra 5. |
| A11: a frase do `mkdtemp` se contradiz | baixa | Corrigido na tabela 1. |
| A12: o padrão do `node:test` é da CLI | baixa | Corrigido: separados CLI e `run()`, com a página da CLI no `FONTES.md`. |
| A13: falta a versão do `workerId` | baixa | Corrigido (Node 25.8+); a versão da variável ficou em «O que não se verificou». |
| A14: contagem e detalhes | baixa | Em parte. A contagem 29 estava certa para o que a frase dizia («os testes»: `git grep` dá 29 em `tests/`; os 30 da auditoria incluem `scripts/` e `modelos/`); a frase agora dá os dois números. Acrescentados `playwright-report/`, `.last-run.json`, `--output` e a `cacheDir` padrão do Vite. A nota sobre o GNU make não muda o texto: a página foi baixada com o agente padrão do `curl`. |
