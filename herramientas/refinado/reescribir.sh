#!/bin/bash
# uso: reescribir.sh ID ["notas de Fran para este capítulo"]
# Vuelta 12 completa sobre un capítulo, sin intervención: lector frío → cotejo → reescritura entera
# (escritor, claude -p) → lector frío sobre la versión → arreglos → verificación de continuidad →
# arreglos → cierre y commit (con candado, porque corren varios capítulos a la vez).
# Cada paso que ya dejó su informe se saltea, así que relanzar retoma donde quedó.
cd /Users/franguijarro/code/libro-anomalia || exit 1
id=$1; notas=${2:-}
R=informes/refinado; L=.trabajo/logs/reescribir-$id.txt; mkdir -p .trabajo/logs .trabajo/reescribir
log() { echo "$(date +%H:%M) $id $*" | tee -a "$L"; }
escritor() {  # $1 = tarea; corre al escritor en una sesión aparte
  for try in 1 2; do
    timeout 3600 claude -p --model opus --permission-mode acceptEdits \
      --allowedTools "Read" "Write" "Edit" "Glob" "Grep" "Bash(python3 herramientas/consulta.py:*)" "Bash(python3 herramientas/libro.py:*)" "Bash(grep:*)" "Bash(wc:*)" \
      "Repo: /Users/franguijarro/code/libro-anomalia (novela «Anomalía»). Leé \`.claude/agents/escritor.md\` (tu rol). $1 Sin git. Respuesta: una línea." \
      < /dev/null >> "$L" 2>&1 && return 0
  done; return 1
}
carpeta=$(ls -d borradores/*/ | while read d; do ls "$d$id-v"*.md >/dev/null 2>&1 && echo "$d"; done | head -1); carpeta=${carpeta%/}
st=.trabajo/reescribir/$id   # versión nueva de esta vuelta
# 1-2. lector frío y cotejo sobre el canónico
[ -s $R/frio-$id.md ] && grep -q '^GRAVES:' $R/frio-$id.md || log "frio $(herramientas/refinado/frio.sh $id capitulos/$id.md $R/frio-$id.md)"
[ -s $R/cotejo-$id.md ] && grep -q '^ERRORES:' $R/cotejo-$id.md || log "cotejo $(herramientas/refinado/cotejo.sh $id)"
# 3. versión nueva y reescritura entera
if [ ! -s $st.v ]; then
  v=$(python3 herramientas/libro.py nueva-version $id | tail -1 | python3 -c "import json,sys;print(json.loads(sys.stdin.read()[5:])['v'])") || { log "nueva-version FALLO"; exit 1; }
  echo $v > $st.v
fi
v=$(cat $st.v); f=$carpeta/$id-v$v.md; t=$(head -1 capitulos/$id.md | sed 's/^# //')
if [ ! -f $st.reescrito ]; then
  log "reescritura v$v"
  escritor "Después leé \`informes/refinado/consigna-reescritura.md\` y seguila al pie de la letra. Capítulo: $id «$t». ${notas:+Notas de Fran para este capítulo: $notas }Versión a escribir (ya creada, copia del actual que vas a reemplazar entera): \`$f\`. Informes: \`$R/frio-$id.md\` y \`$R/cotejo-$id.md\`." \
    && touch $st.reescrito || { log "reescritura FALLO"; exit 1; }
fi
# 4. lector frío sobre la versión nueva y arreglos
[ -s $R/frio2-$id.md ] && grep -q '^GRAVES:' $R/frio2-$id.md || log "frio2 $(herramientas/refinado/frio.sh $id $f $R/frio2-$id.md)"
if [ ! -f $st.frio2 ]; then
  escritor "Después leé \`informes/refinado/consigna-arreglos-frio.md\` y seguila. Capítulo: $id; versión a corregir: \`$f\`; informe: \`$R/frio2-$id.md\`. Es una reescritura entera de la vuelta 12: no la vuelvas collage ni reintroduzcas trámites cortados; el final queda en el golpe." \
    && touch $st.frio2 || { log "arreglos-frio FALLO"; exit 1; }
fi
# 5. verificación de continuidad y arreglos
[ -f $st.verif ] || { log "$(herramientas/refinado/verifica-entera.sh $id $v)"; touch $st.verif; }
if [ ! -f $st.arreglos ]; then
  escritor "Después leé \`informes/refinado/consigna-arreglos.md\` y seguila, con estas diferencias: es la vuelta 12 (el capítulo se reescribió entero, de una: no lo vuelvas collage; cambios mínimos y en la voz del texto; no reintroduzcas trámites cortados; el final queda en el golpe); el informe es \`$R/verifica2-$id.md\`; la versión a corregir es \`$f\`; la sección del -cambios.md se llama \`## Arreglos de verificación (vuelta 12)\`. Corregí los BLOQUEANTE y los AJUSTA que mejoran la lectura. Al terminar, \`python3 herramientas/consulta.py siembras-version $id $v\` sin pérdidas." \
    && touch $st.arreglos || { log "arreglos FALLO"; exit 1; }
fi
# 6. cierre y commit, de a uno
until mkdir .trabajo/reescribir/candado 2>/dev/null; do sleep 5; done
log "$(herramientas/refinado/cerrar-lote.sh "Vuelta 12 (reescritura): cierre de" ${id#cap-}:$v 2>&1 | tr '\n' ' ')"
rmdir .trabajo/reescribir/candado
grep -q "^$id " .trabajo/reescribir/cerrados 2>/dev/null || { [ "$(git log -1 --format=%s)" != "${id}" ] && git log -1 --format=%s | grep -q "$id" && echo "$id v$v" >> .trabajo/reescribir/cerrados; }
log "FIN"
