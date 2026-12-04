#!/bin/sh
# Comando único de testes do Morg-laws: unittest com cobertura de linhas e ramos a 100 % dos modelos em Python
# (hooks do agente, portões do git, changelog e o molde dos caminhos temporários fixos), da barreira de projetos/
# (tests/dados_do_catalogo.py) e da limpeza do
# texto que vem de fora (scripts/limpar_texto_de_fora.py e o vizinho detectores_do_texto_de_fora.py), do comando da
# ortografia do manual (scripts/ortografia_do_manual.py; ele próprio fica fora do testar.sh), os testes-modelo
# nos projetos de exemplo Python e TypeScript, as duas línguas com o mesmo veredito e o ruff.
# Python: MORG_PY, ou py (Windows), ou python3. Sem -I aqui: o coverage e o ruff vivem nos pacotes do usuário;
# os testes rodam cada modelo com -I.
# Precisa de: coverage, ruff e pyyaml (pip install coverage ruff pyyaml),
# e do Node (a versão de tests/exemplo-ts/.nvmrc) com o npm.
# Rodar da raiz: sh scripts/testar.sh
raiz=$(cd "$(dirname "$0")/.." && pwd) || exit 1
cd "$raiz" || exit 1
py=${MORG_PY:-$(command -v py || command -v python3)}
# Os testes usam unittest.TestCase.enterContext, que pede o Python 3.11 (o CI fixa o 3.11.9).
"$py" -c 'import sys; sys.exit(sys.version_info < (3, 11))' || { echo "FALHOU: o Python daqui é anterior ao 3.11 (ou não existe): use um Python 3.11 ou mais, por MORG_PY." >&2; exit 1; }

echo "== Cópias instaladas das skills (só avisa: editar skills/ antes de reinstalar é o fluxo normal)"
"$py" -I scripts/conferir_copias_das_skills.py || echo "AVISO: reinstale a cópia atrasada (npx skills add Carlobks/Morg-laws, com o sim do dono)." >&2

echo "== TypeScript (npm ci no projeto de exemplo, só se o package-lock.json mudou)"
exemplo=tests/exemplo-ts
node_fixado=v$(tr -d '[:space:]' < "$exemplo/.nvmrc")
node_daqui=$(node --version 2>/dev/null)
if [ "$node_daqui" != "$node_fixado" ]; then
  echo "AVISO: o Node daqui é ${node_daqui:-nenhum} e o fixado em $exemplo/.nvmrc é $node_fixado; o CI usa o fixado." >&2
fi
# Limite conhecido, sem correção: dois testar.sh ao mesmo tempo com o package-lock.json mudado rodariam dois `npm ci` na
# mesma pasta (cada um apaga o node_modules e o refaz). Duas corridas simultâneas foram tentadas ao corrigir a auditoria
# da fase 3 e o problema não se reproduziu; o caso (lockfile mudado e duas sessões ao mesmo tempo) é raro. Sem correção
# por isso: se acontecer, rode o script de novo.
if [ ! -f "$exemplo/node_modules/.package-lock.json" ] || [ "$exemplo/package-lock.json" -nt "$exemplo/node_modules/.package-lock.json" ]; then
  (cd "$exemplo" && npm ci --ignore-scripts --no-audit --no-fund) || { echo "FALHOU: npm ci do exemplo." >&2; exit 1; }
fi

echo "== Python (unittest + coverage)"
# Os dados do coverage numa pasta só desta corrida, apagada no fim: com o .coverage fixo na raiz, duas sessões que
# rodam o script ao mesmo tempo sobrescrevem os dados uma da outra; com o -p sozinho, o report juntaria os da outra.
# A pasta some por trap no fim, no Ctrl-C e no kill; um kill -9 ou a falta de luz não passam pelo trap e deixam
# um /tmp/tmp.* (sem risco para as outras corridas): apague-o à mão.
pasta_da_cobertura=$(mktemp -d) || { echo "FALHOU: mktemp -d." >&2; exit 1; }
trap 'rm -rf "$pasta_da_cobertura"' EXIT
trap 'exit 1' INT TERM
export COVERAGE_FILE="$pasta_da_cobertura/.coverage"
"$py" -m coverage run --branch --include='modelos/claude/hooks/*,modelos/git/portoes/*,modelos/changelog/*,modelos/testes/test_caminhos_temporarios.py,tests/dados_do_catalogo.py,tests/verificador_do_manual.py,tests/dados_do_manual.py,scripts/limpar_texto_de_fora.py,scripts/detectores_do_texto_de_fora.py,scripts/ortografia_do_manual.py,scripts/conferir_copias_das_skills.py' -m unittest discover -s tests || {
  echo "FALHOU: testes." >&2; exit 1; }
"$py" -m coverage report --show-missing --fail-under=100 || { echo "FALHOU: cobertura abaixo de 100 %." >&2; exit 1; }

echo "== Lint (ruff)"
"$py" -m ruff check modelos tests scripts/limpar_texto_de_fora.py scripts/detectores_do_texto_de_fora.py scripts/ortografia_do_manual.py scripts/conferir_copias_das_skills.py || { echo "FALHOU: ruff." >&2; exit 1; }

echo "OK: todos os testes passaram."
