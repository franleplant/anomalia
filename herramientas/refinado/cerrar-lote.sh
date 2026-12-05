#!/bin/bash
# uso: cerrar-lote.sh "mensaje" 04:48 05:44 ...  → siembras, cierre y commit de cada capítulo sano
cd /Users/franguijarro/code/libro-anomalia
msg=$1; shift; files=(estado.md informes/versiones-finales.md informes/bitacora.md); ok=()
for x in "$@"; do IFS=: read n v <<< "$x"; id=cap-$n
  r=$(python3 herramientas/consulta.py siembras-version $id $v 2>&1 | tail -1)
  if echo "$r" | grep -q '"perdidas":\[\]'; then
    python3 herramientas/libro.py cerrar $id v$v | tail -1; ok+=($id)
    files+=(capitulos/$id.md $(ls borradores/*/$id-v$v*.md) $(ls informes/refinado/*-$id.md 2>/dev/null))
  else echo "$id NO CIERRA: $r"; fi
done
[ ${#ok[@]} -gt 0 ] && git add "${files[@]}" && git commit -qm "$msg: ${ok[*]}

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>" && git log --oneline -1
