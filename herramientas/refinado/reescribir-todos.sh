#!/bin/bash
# uso: reescribir-todos.sh N cap-24 cap-25 ...  → reescribir.sh sobre cada capítulo, N a la vez, en orden.
cd /Users/franguijarro/code/libro-anomalia
n=$1; shift
printf '%s\n' "$@" | xargs -P "$n" -I{} herramientas/refinado/reescribir.sh {}
git push -q origin main 2>&1 | tail -2
echo "TODOS FIN"
