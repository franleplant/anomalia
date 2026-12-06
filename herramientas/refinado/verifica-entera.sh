#!/bin/bash
# uso: verifica-entera.sh ID vB → la versión nueva entra entera (veredicto global consistente) y se verifica.
cd /Users/franguijarro/code/libro-anomalia
id=$1; b=$2
mkdir -p .thrash/verifica2-anteriores
[ -f informes/refinado/verifica2-$id.md ] && mv informes/refinado/verifica2-$id.md .thrash/verifica2-anteriores/verifica2-$id-$(date +%s).md
echo "$id entera=v$b · $(herramientas/refinado/verifica2.sh $id $b x)"
