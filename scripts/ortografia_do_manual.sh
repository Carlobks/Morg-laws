#!/bin/sh
# A ortografia e a gramática da prosa do livro novo, com o LanguageTool. Um comando à parte: uma vez por capítulo novo.
# Não entra no testar.sh nem nos hooks (demora de 20 a 45 s). Sem o `languagetool` instalado, avisa e sai com 0.
# Python: MORG_PY, ou py (Windows), ou python3. Rodar da raiz: sh scripts/ortografia_do_manual.sh
raiz=$(cd "$(dirname "$0")/.." && pwd) || exit 1
cd "$raiz" || exit 1
py=${MORG_PY:-$(command -v py || command -v python3)}
exec "$py" -I scripts/ortografia_do_manual.py
