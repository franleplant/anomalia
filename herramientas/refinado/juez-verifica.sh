#!/bin/bash
# uso: juez-verifica.sh ID VNUEVA → juez a ciegas contra el canónico y verificación del ganador.
# El informe de verificación anterior se archiva en .thrash/verifica2-anteriores/ (no se borra).
cd /Users/franguijarro/code/libro-anomalia
id=$1; b=$2
a=$(python3 - "$id" <<'P'
import sys,glob,filecmp,re
i=sys.argv[1]
vs=[]
for f in glob.glob(f'borradores/*/{i}-v*.md'):
    m=re.search(r'-v(\d+)\.md$',f)
    if m: vs.append((int(m.group(1)),f))
for v,f in sorted(vs,reverse=True):
    if filecmp.cmp(f,f'capitulos/{i}.md',shallow=False): print(v); break
P
)
[ -z "$a" ] && { echo "$id sin base"; exit 1; }
mkdir -p .thrash/juicios-anteriores; for f in borradores/*/$id-juez-v$a-v$b.md; do [ -f "$f" ] && mv "$f" .thrash/juicios-anteriores/$(basename $f .md)-$(date +%s).md; done
r=$(VEREDICTO=--nueva herramientas/refinado/juez.sh $id $a $b | tail -1)
g=$(echo "$r" | python3 -c 'import sys,json;s=sys.stdin.read();print(json.loads(s[s.index("{"):])["ganador"])')
# Vuelta 10: si las dos rondas prefieren la versión nueva en el veredicto global, entra entera (el ensamblado por pasajes rompe la cohesión).
jf=$(ls borradores/*/$id-juez-v$a-v$b.md 2>/dev/null | head -1)
grep -q "Veredicto global: ronda 1: v$b; ronda 2: v$b" "$jf" 2>/dev/null && g=$b
[ -f informes/refinado/verifica2-$id.md ] && mv informes/refinado/verifica2-$id.md .thrash/verifica2-anteriores/verifica2-$id-$(date +%s).md
v=$(herramientas/refinado/verifica2.sh $id $g x)
echo "$id base=v$a nueva=v$b ganador=v$g · $r · $v"
