#!/bin/bash
# uso: reveredicto.sh ID vA vB → recalcula el veredicto con --nueva sobre los juicios ya hechos y verifica el ganador.
cd /Users/franguijarro/code/libro-anomalia
id=$1; a=$2; b=$3
mkdir -p .thrash/juicios-anteriores .thrash/verifica2-anteriores
for f in borradores/*/$id-juez-v$a-v$b.md; do [ -f "$f" ] && mv "$f" .thrash/juicios-anteriores/$(basename $f .md)-$(date +%s).md; done
r=$(python3 herramientas/libro.py veredicto $id v$a v$b --nueva | tail -1)
g=$(echo "$r" | python3 -c 'import sys,json;s=sys.stdin.read();print(json.loads(s[s.index("{"):])["ganador"])')
[ -f informes/refinado/verifica2-$id.md ] && mv informes/refinado/verifica2-$id.md .thrash/verifica2-anteriores/verifica2-$id-$(date +%s).md
v=$(herramientas/refinado/verifica2.sh $id $g x)
echo "$id ganador=v$g $(echo $r | grep -o '"aceptados":\[[^]]*\],"total":[0-9]*') · $v"
