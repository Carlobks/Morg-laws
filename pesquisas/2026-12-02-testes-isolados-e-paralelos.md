# Testes isolados e paralelos: pasta própria, arquivos compartilhados e núcleos da máquina

Data: 2026-12-02.

## Pergunta

Como se faz para que várias corridas de testes ao mesmo tempo, na mesma máquina e na mesma pasta (várias sessões de
agente), não apaguem o trabalho umas das outras, e para que cada corrida use os núcleos da máquina sem a sufocar? Em
detalhe:

1. Como cada ferramenta dá a cada teste uma pasta temporária própria (pytest, unittest, vitest e `node:test`,
   Playwright)?
2. Que outros arquivos fixos colidem entre corridas simultâneas (o `.coverage`, os caches, `test-results/`, portas,
   banco compartilhado) e como cada ferramenta os separa?
3. Como se paraleliza cada ferramenta (pytest-xdist, vitest, Playwright, `node:test`) e quais são os riscos?
4. Com várias corridas na mesma máquina, como se limita o número de processos?
5. O que dizem as fontes de referência sobre testes herméticos?

A resposta sustenta a fase seguinte (medir num projeto Python) e a última (as regras em `testes-e-provas`, o item do
passo «0. Ler» da `comecando-um-projeto` e uma barreira em `modelos/testes/`).

## Fontes

Todas lidas em 2026-12-02 na própria página, baixadas com `curl` para uma pasta à parte e passadas por um extrator de
texto da biblioteca padrão do Python (nada de resumo por outro modelo). Cada uma tem a sua entrada no `FONTES.md`, na
seção «Testes isolados e paralelos».

- **pytest:** a pasta temporária — https://docs.pytest.org/en/stable/how-to/tmp_path.html — e o cache entre
  corridas — https://docs.pytest.org/en/stable/how-to/cache.html
- **pytest-xdist:** a distribuição pelos núcleos — https://pytest-xdist.readthedocs.io/en/stable/distribution.html —,
  as receitas — https://pytest-xdist.readthedocs.io/en/stable/how-to.html — e os limites conhecidos —
  https://pytest-xdist.readthedocs.io/en/stable/known-limitations.html
- **pytest-cov com o xdist:** https://pytest-cov.readthedocs.io/en/latest/xdist.html
- **Python:** `tempfile` — https://docs.python.org/3/library/tempfile.html —, `unittest` —
  https://docs.python.org/3/library/unittest.html —, `os` (contagem de CPUs) —
  https://docs.python.org/3/library/os.html — e as variáveis de ambiente do interpretador —
  https://docs.python.org/3/using/cmdline.html
- **coverage.py:** o `run` — https://coverage.readthedocs.io/en/latest/commands/cmd_run.html —, o `combine` —
  https://coverage.readthedocs.io/en/latest/commands/cmd_combine.html — e a configuração —
  https://coverage.readthedocs.io/en/latest/config.html
- **Node.js:** `fs` (o `mkdtemp`) — https://nodejs.org/api/fs.html — e o executor de testes —
  https://nodejs.org/api/test.html
- **Vitest:** o paralelismo — https://vitest.dev/guide/parallelism —, o `pool` — https://vitest.dev/config/pool —, o
  `maxWorkers` — https://vitest.dev/config/maxworkers —, o `fileParallelism` —
  https://vitest.dev/config/fileparallelism —, o cache — https://vitest.dev/config/cache — e o guia de desempenho —
  https://vitest.dev/guide/improving-performance
- **Playwright:** o paralelismo — https://playwright.dev/docs/test-parallel —, o `TestInfo` —
  https://playwright.dev/docs/api/class-testinfo —, o `TestConfig` — https://playwright.dev/docs/api/class-testconfig —
  e o servidor de teste — https://playwright.dev/docs/test-webserver
- **Google:** o artigo do blog de testes sobre servidores herméticos —
  https://testing.googleblog.com/2012/10/hermetic-servers.html — e o livro *Software Engineering at Google*, cap. 11
  (visão geral dos testes) — https://abseil.io/resources/swe-book/html/ch11.html — e cap. 14 (testes maiores) —
  https://abseil.io/resources/swe-book/html/ch14.html
- **Martin Fowler:** *Eradicating Non-Determinism in Tests* — https://martinfowler.com/articles/nonDeterminism.html
- **Bazel:** a enciclopédia dos testes (o contrato entre o teste e quem o corre) —
  https://bazel.build/reference/test-encyclopedia
- **GNU make:** a execução em paralelo e o limite pela carga —
  https://www.gnu.org/software/make/manual/html_node/Parallel.html

## O que se mediu

### 1. Pasta temporária própria por teste

| Ferramenta | O que dá | O que as fontes dizem, em palavras nossas |
|---|---|---|
| pytest | `tmp_path` (por teste) e `tmp_path_factory` (de sessão, para fixtures caras) | Cada teste recebe uma pasta própria, um `pathlib.Path`. Sem `--basetemp`, as pastas ficam em `{temp}/pytest-of-{usuário}/pytest-{n}/{teste}/`, com `n` subindo a cada corrida e as 3 últimas guardadas (`tmp_path_retention_count`, `tmp_path_retention_policy`). A própria página diz que corridas simultâneas do mesmo teste só são suportadas se cada corrida tiver uma pasta-base única. Com `--basetemp=pasta`, ela é **esvaziada às cegas** antes de cada corrida e não há retenção: nunca apontar para uma pasta que outra corrida usa. Com o xdist, os processos recebem sozinhos uma pasta-base debaixo da pasta da corrida. `tmpdir` é o nome antigo. |
| unittest (Python) | `tempfile.mkdtemp()` e `TemporaryDirectory()`; `addCleanup` e `enterContext` | O `mkdtemp` cria a pasta sem condição de corrida na criação, legível só pelo dono, e a limpeza fica com quem chamou. O `TemporaryDirectory` apaga sozinho na saída (o parâmetro `delete=False` deixa a pasta para depurar). No teste, `self.enterContext(TemporaryDirectory())` (3.11+) devolve o caminho e registra a limpeza, que corre mesmo se o `setUp` falhar. |
| `node:test` e vitest | `fs.mkdtemp(prefixo)` e, no Node 24.4+, `fs.mkdtempDisposable` | O Node junta seis caracteres aleatórios ao prefixo; para criar dentro de `os.tmpdir()`, o prefixo tem de acabar no separador (`join(tmpdir(), 'nome-')`). O `mkdtempDisposable` devolve um objeto que apaga a pasta com `await using`. |
| Playwright | `testInfo.outputDir` e `testInfo.outputPath(nome)` | Cada teste tem uma subpasta própria dentro do `outputDir` (por padrão `test-results/` ao lado do `package.json`), garantida sem conflito entre testes em paralelo. O `outputDir` inteiro **é limpo no início de cada corrida**. A página do paralelismo dá a receita: escrever num caminho do `outputPath`, nunca num caminho fixo. |
| Bazel (a referência) | `TEST_TMPDIR`, privado e vazio | O teste só cria arquivos nas pastas que o executor lhe dá. Se for obrigado a usar `/tmp` (por exemplo, um socket Unix com caminho curto), tem de usar nomes únicos para não colidir com outras corridas ao mesmo tempo e limpar o que criou. |

### 2. Arquivos fixos que colidem entre corridas simultâneas

| Recurso fixo | Onde fica por padrão | Como se separa |
|---|---|---|
| Dados do coverage.py | `.coverage` na pasta de onde se corre | `COVERAGE_FILE` ou `[run] data_file` mudam o nome e a pasta; `-p` / `[run] parallel = true` acrescentam máquina, PID e um aleatório ao nome; o `combine` junta (desde a 7.14 os relatórios juntam sozinhos). O `combine` apaga os parciais, salvo com `--keep`. |
| pytest-cov com xdist | os processos gravam parciais e o controlador junta | No modo `load`, o relatório é a soma de todos os processos, sem passo à parte. |
| Cache do pytest | `.pytest_cache/` na raiz | Guarda as falhas da última corrida (`--lf`, `--ff`); duas corridas simultâneas gravam o mesmo arquivo. Desliga-se com `-p no:cacheprovider`; `--cache-clear` limpa. |
| Cache do vitest | a `cacheDir` do Vite | Guarda que arquivos falharam e quanto demoraram, para os pôr primeiro; muda-se com `cacheDir` (só no vitest com `process.env.VITEST`), `--no-cache` desliga. |
| `test-results/` do Playwright | ao lado do `package.json` | É **apagada no início** de cada corrida: uma segunda corrida na mesma pasta apaga os vídeos, traços e arquivos da primeira. Separa-se com `outputDir` por corrida. |
| Porta do servidor de teste | a do `webServer` | Com `reuseExistingServer`, a corrida aproveita o servidor que já está na porta (que pode ser o de outra corrida ou o de desenvolvimento); sem ele, falha se a porta estiver ocupada. A opção `wait` aceita ler a porta da saída do servidor, o que permite porta livre por corrida. |
| Banco compartilhado | — | Vitest: desligar o paralelismo de arquivos (`fileParallelism: false`) quando o recurso externo não aguenta acesso simultâneo. Playwright: dados por teste (`testInfo.testId`), por processo (`workerIndex`) ou travas com nome (`lock`) para os testes que tocam o mesmo recurso. xdist: `worker_id` por processo, `testrun_uid` para um banco por corrida, `FileLock` para preparar uma vez. Fowler: transação desfeita no fim de cada teste, ou cópia de um banco inicial. |

**Medido aqui** (2026-12-02, coverage.py 7.17.2, Python 3.15.0, uma amostra de dois ramos no rascunho da sessão):
duas corridas simultâneas do `coverage run` na mesma pasta, uma passando pelo ramo A e outra pelo B.

| Modo | Resultado |
|---|---|
| `.coverage` fixo | 89 % (8 de 9 linhas): a corrida que acabou por último **sobrescreveu** os dados da outra, sem aviso. |
| `-p` e depois `combine` | dois arquivos `.coverage.<máquina>.pid<n>.<aleatório>`, e 100 % depois de juntar. |

**O próprio Morg-laws:** o `scripts/testar.sh` corre `coverage run` sem `-p` nem `COVERAGE_FILE`, por isso grava o
`.coverage` na raiz do repositório; duas sessões que correm o script na mesma pasta ao mesmo tempo perdem cobertura
uma da outra, e o `--fail-under=100` pode falhar sem bug nenhum. Os testes já usam `mkdtemp` ou
`TemporaryDirectory` em 29 arquivos, e nenhum `.py` de `tests/`, `scripts/` ou `modelos/` escreve num `/tmp` fixo
(`grep` em 2026-12-02).

### 3. Paralelismo dentro de uma corrida

| Ferramenta | Como se liga | O que dizem as fontes |
|---|---|---|
| pytest-xdist | `-n auto` (núcleos **físicos**), `-n logical` (lógicos; precisa do `psutil`), `-n 4`, `-n 0` desliga; `--maxprocesses` põe um teto | `--dist load` (padrão, qualquer teste a qualquer processo), `loadscope` (por módulo ou classe), `loadfile` (por arquivo), `loadgroup` (pela marca `xdist_group`), `worksteal` (bom com durações muito diferentes). `worker_id` (`gw0`, `gw1`… ou `master` sem xdist) e as variáveis `PYTEST_XDIST_WORKER`, `PYTEST_XDIST_WORKER_COUNT` e `PYTEST_XDIST_TESTRUNUID`. Uma fixture de sessão corre uma vez **por processo**; para correr uma só vez, um `FileLock` na pasta-base comum. Limites: a coleta tem de ter a mesma ordem em todos os processos (parametrizar com um `set` quebra); `-s` e `--pdb` não funcionam. |
| vitest | arquivos em paralelo por padrão; `pool: 'forks'` (padrão) ou `threads`; `maxWorkers`; `fileParallelism: false`; `test.concurrent` dentro do arquivo | Cada arquivo corre isolado num processo filho (`forks`) ou numa *thread*; `threads` não deixa usar `process.chdir()` e algumas bibliotecas nativas quebram nele. Dentro de um arquivo os testes correm em ordem; `concurrent` só ajuda quando os testes esperam (rede, arquivos). `isolate: false` acelera, mas só para quem não depende de efeitos colaterais. |
| Playwright | arquivos em paralelo por padrão; `workers`; `fullyParallel: true`; `test.describe.configure({ mode: 'parallel' })` | Cada processo tem o seu navegador e o seu contexto; não se comunicam. Um processo é desligado após uma falha. O modo `serial` existe mas não é recomendado: é melhor isolar os testes. Índices `workerIndex` e `parallelIndex` (`TEST_WORKER_INDEX`, `TEST_PARALLEL_INDEX`) para dividir dados por processo. |
| `node:test` | `--test-concurrency`; a opção `concurrency` do `run()` | Com isolamento por processo (padrão), cada arquivo corre num processo filho; `concurrency: true` corre `os.availableParallelism() - 1` arquivos. Com `--test-isolation=none` tudo corre num só processo e um teste pode mexer no estado global de outro. `NODE_TEST_WORKER_ID` (1 a N) serve para dividir portas e conexões de banco. |

**Os riscos, segundo as fontes:** estado global e variáveis de módulo (Playwright e `node:test` dizem que um teste
que depende de outro passa em ordem e quebra em paralelo ou em outra ordem); ordem da coleta (xdist); recurso externo
compartilhado, sobretudo o banco (vitest manda desligar o paralelismo de arquivos; o livro do Google diz que um teste
não deve depender de um banco compartilhado). Um banco **real** compartilhado não aparece em nenhuma fonte como algo a
correr em paralelo: todas as receitas criam dados por teste, por processo ou por corrida, num banco de teste.

### 4. Várias corridas na mesma máquina

| Ferramenta | Padrão de processos | Como limitar |
|---|---|---|
| pytest-xdist | `-n auto` = núcleos físicos | `-n` com número; `PYTEST_XDIST_AUTO_NUM_WORKERS` ou o gancho `pytest_xdist_auto_num_workers` mudam o que `auto` significa; `--maxprocesses` |
| vitest | sem *watch*: todos os núcleos disponíveis menos um; com *watch*: metade | `maxWorkers` com número ou porcentagem (`'50%'`) |
| Playwright | **metade** dos núcleos lógicos | `workers` com número ou porcentagem (`'50%'`); a própria página sugere um número menor no CI |
| `node:test` | `os.availableParallelism() - 1` | `--test-concurrency` |
| Python em geral | `os.cpu_count()` | `PYTHON_CPU_COUNT` (3.13+) muda o que `os.cpu_count()` e `os.process_cpu_count()` devolvem; o segundo respeita a afinidade de CPU |
| GNU make | sem limite de carga | `-l N` (`--max-load`): não começa outro trabalho enquanto a carga média estiver acima de N |

Nenhuma fonte trata de várias corridas *independentes* disputando a mesma máquina; as ferramentas só contam os
núcleos, não o que outros processos já estão usando. O mais próximo é o padrão do Playwright (metade dos núcleos
lógicos), o do vitest em *watch* (metade) e o limite pela carga do GNU make. A enciclopédia do Bazel só garante um
núcleo por teste.

**Esta máquina:** 4 núcleos físicos e 8 lógicos (`lscpu`); `os.cpu_count()` e `os.process_cpu_count()` devolvem 8. Ou
seja, `-n auto` do xdist daria 4 processos e `-n logical` daria 8; o padrão do Playwright daria 4 e o do vitest daria 7.

### 5. Testes herméticos

| Fonte | O ponto |
|---|---|
| *Software Engineering at Google*, cap. 11 | Todo teste deve procurar ser hermético: ter tudo o que precisa para montar, correr e desmontar o seu ambiente, supor o mínimo do mundo de fora (inclusive a ordem dos testes) e não depender de um banco compartilhado. Os testes pequenos correm num só processo, sem dormir, sem rede e sem disco (o disco é aceite se for uma implementação em memória); o que importa é rapidez e determinismo. Com 0,1 % de falhas intermitentes e 10 000 testes por dia, são 10 investigações por dia; perto de 1 % os testes perdem o valor. O paralelismo é uma das técnicas citadas para acelerar a suíte. |
| *Software Engineering at Google*, cap. 14 | Hermeticidade é o isolamento do sistema testado em relação a outros usos além do teste; um teste não hermético (que compartilha recursos) quase não pode ser determinístico. Um ambiente de *staging* compartilhado não escala com o número de pessoas e de serviços. |
| Google Testing Blog (2012) | Um servidor hermético é um «servidor numa caixa»: sobe inteiro numa máquina sem rede. As dependências entram por injeção (*flags*), os arquivos estáticos vão no binário e o armazenamento pode ser trocado por dados em memória. O custo: subida mais lenta e mais memória e CPU. |
| Martin Fowler | A falta de isolamento é causa comum de testes não determinísticos. Testes bem isolados correm em qualquer ordem. Duas formas: reconstruir o estado inicial do zero (preferida, porque o teste que falha é o que tem o bug) ou limpar depois. Para bancos: transação desfeita no fim, ou cópia por arquivo de um banco inicial. |
| Bazel | Os testes devem ser herméticos: só acedem ao que declararam. Escrevem só nas pastas privadas que o executor lhes dá, que começam vazias. |

## O que não se verificou

- **O pytest e o xdist não estão instalados** no ambiente do Morg-laws; nada do que se diz deles foi corrido aqui. A
  fase 2 mede num projeto Python real: o tempo com e sem `-n`, e se duas corridas simultâneas sem `--basetemp`
  colidem na retenção das 3 últimas pastas.
- **Se `PYTHON_CPU_COUNT` muda o `-n auto` do xdist:** a página do xdist diz «núcleos físicos» e não diz que função
  usa; não se leu o código.
- **A pasta padrão do cache do Vite** (`cacheDir`) não está na página lida do vitest; não se confirmou onde fica.
- **Vitest, Playwright e `node:test` não foram corridos aqui** com duas corridas simultâneas; vale o que a
  documentação diz (a limpeza do `test-results/` no início está escrita na página do `TestConfig`).
- **Quanto se perde com várias sessões usando todos os núcleos ao mesmo tempo:** nenhuma fonte mede isto; o número
  «metade dos núcleos» vem só do padrão do Playwright e do *watch* do vitest, não de um estudo.
- **Portas:** só se leu o `webServer` do Playwright; não se leu nada sobre a porta 0 (porta livre escolhida pelo
  sistema) nas outras ferramentas.

## Conclusão

As colisões entre corridas simultâneas vêm de dois lados: pastas temporárias com nome fixo e **arquivos fixos que as
ferramentas criam sozinhas** (`.coverage`, `.pytest_cache/`, `test-results/`, a porta do servidor). As pastas
temporárias por teste já existem em todas as ferramentas; os arquivos fixos precisam de configuração. O ensaio do
`.coverage` mostrou a perda silenciosa: a última corrida ganha, sem erro. O paralelismo dentro de uma corrida é
seguro só com testes herméticos, e cada ferramenta já tem um índice de processo para separar dados e portas.

### Regras candidatas para a `testes-e-provas`

1. **Cada teste escreve só na sua pasta temporária:** `tmp_path` (pytest), `self.enterContext(TemporaryDirectory())`
   (unittest), `fs.mkdtemp(join(tmpdir(), 'prefixo-'))` (Node e vitest), `testInfo.outputPath()` (Playwright); nunca
   um caminho fixo como `/tmp/saida.json`. — pytest `tmp_path`; Python `tempfile` e `unittest`; Node `fs`;
   Playwright `TestInfo` e paralelismo; Bazel.
2. **Nada de arquivo fixo compartilhado entre corridas:** o coverage corre com `-p` (ou `parallel = true`) e junta no
   fim; o `--basetemp` do pytest, se usado, é uma pasta nova por corrida (ele é esvaziado às cegas); o `outputDir`
   do Playwright é por corrida quando duas podem correr na mesma pasta. — coverage `run`, `combine` e configuração;
   pytest `tmp_path`; Playwright `TestConfig`; o ensaio desta pesquisa.
3. **Paralelo por padrão, com processos e não com *threads*:** `pytest -n` com xdist, o `pool: 'forks'` do vitest, os
   processos do Playwright; a suíte que não passa em paralelo tem um bug de isolamento, que se corrige (não se tira o
   paralelismo). — xdist; vitest `pool` e paralelismo; Playwright paralelismo; Fowler.
4. **Teto de processos por corrida: metade dos núcleos lógicos** quando várias sessões compartilham a máquina
   (`-n` com número ou `PYTEST_XDIST_AUTO_NUM_WORKERS`, `maxWorkers: '50%'`, `workers: '50%'`, `--test-concurrency`).
   — padrão do Playwright `workers`; vitest `maxWorkers`; xdist; GNU make `-l` (a ideia de limitar pela carga).
   *A fase 2 mede se a metade é o número certo.*
5. **O estado compartilhado entra pelo índice do processo:** porta, usuário de teste ou banco por processo com
   `worker_id` / `PYTEST_XDIST_WORKER`, `workerIndex` / `TEST_PARALLEL_INDEX` ou `NODE_TEST_WORKER_ID`; o que tem de
   ser preparado uma só vez usa um `FileLock`. — xdist receitas; Playwright `TestInfo` e paralelismo; Node `test`.
6. **Teste que escreve num banco real nunca corre em paralelo,** e o banco de produção nunca é banco de teste: o
   teste de banco usa um banco de teste por corrida (`testrun_uid`) ou transação desfeita no fim; se o recurso não
   aguenta acesso simultâneo, esses arquivos correm em série (`fileParallelism: false`, `xdist_group`, `lock` do
   Playwright). — xdist receitas e distribuição; vitest paralelismo; Playwright paralelismo; Fowler; SWE at Google
   cap. 11.
7. **Testes herméticos e independentes da ordem:** cada teste monta o seu estado do zero, não depende de outro ter
   corrido, nem da rede, nem de um banco compartilhado; parametrizar com lista ordenada (nunca `set`). — SWE at Google
   cap. 11 e 14; Google Testing Blog; Fowler; xdist limites conhecidos; Playwright paralelismo.

### Item para o passo «0. Ler» da `comecando-um-projeto`

- **Testes isolados e paralelos:** antes do primeiro teste, ler esta pesquisa e decidir, por escrito no `AGENTS.md`
  do projeto, o comando de testes em paralelo com teto (ex.: `pytest -n 4`, `maxWorkers: '50%'`), onde cada teste
  escreve (a pasta temporária da ferramenta), os arquivos fixos que a ferramenta cria (`.coverage`, caches,
  `test-results/`, portas) e como se separam, e que testes tocam um banco ou serviço compartilhado e por isso correm
  em série. — as fontes das regras 1 a 6.
