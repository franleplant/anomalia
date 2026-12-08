#!/bin/bash
# uso: final.sh ID → vuelta 13, pasada final en limpio (informes/refinado/balance-vueltas.md):
# edición final que mejora setup, remate, línea narrativa, fluidez y detalles, con los resúmenes del libro y los vecinos → control mecánico (no más de 5% más largo, sin
# pérdidas) → verificación de continuidad → arreglos SOLO de BLOQUEANTES → cierre y commit (con candado).
# Relanzar retoma donde quedó.
cd /Users/franguijarro/code/libro-anomalia || exit 1
id=$1; R=informes/refinado; L=.trabajo/logs/final-$id.txt; st=.trabajo/final/$id; mkdir -p .trabajo/logs .trabajo/final
log() { echo "$(date +%H:%M) $id $*" | tee -a "$L"; }
escritor() {
  for try in 1 2; do
    timeout 3600 claude -p --model opus --permission-mode acceptEdits \
      --allowedTools "Read,Edit,Write,Glob,Grep,Bash(python3 herramientas/consulta.py:*),Bash(grep:*),Bash(wc:*)" \
      -- "Repo: /Users/franguijarro/code/libro-anomalia (novela «Anomalía»). Leé \`.claude/agents/escritor.md\` (tu rol). $1 Sin git. Respuesta: una línea." \
      < /dev/null >> "$L" 2>&1 && return 0
  done; return 1
}
carpeta=$(dirname $(ls borradores/*/$id-v*.md | head -1))
orden=($(grep -o 'cap-[0-9a-z]*' escaleta/orden.md))
ant=""; sig=""
for i in "${!orden[@]}"; do [ "${orden[$i]}" = "$id" ] && { [ $i -gt 0 ] && ant=${orden[$((i-1))]}; sig=${orden[$((i+1))]:-}; }; done
vecinos="${ant:+capitulos/$ant.md (anterior)}${ant:+${sig:+ y }}${sig:+capitulos/$sig.md (siguiente)}"
antes=$(wc -w < capitulos/$id.md)
if [ ! -s $st.v ]; then
  python3 herramientas/libro.py nueva-version $id | tail -1 | python3 -c "import json,sys;print(json.loads(sys.stdin.read()[5:])['v'])" > $st.v || { log "nueva-version FALLO"; exit 1; }
  echo $antes > $st.antes
fi
v=$(cat $st.v); f=$carpeta/$id-v$v.md; antes=$(cat $st.antes)
if [ ! -f $st.editado ]; then
  log "pasada final v$v ($antes palabras)"
  escritor "Después leé \`informes/refinado/consigna-final.md\` y seguila al pie de la letra. Capítulo: $id. Versión a editar en el lugar (copia del canónico): \`$f\`. Vecinos: $vecinos." && touch $st.editado || { log "pasada FALLO"; exit 1; }
fi
despues=$(wc -w < $f)
[ "$despues" -le $((antes * 105 / 100)) ] || { log "NO CIERRA: creció $antes → $despues"; exit 1; }
s=$(python3 herramientas/consulta.py siembras-version $id $v 2>&1 | tail -1)
echo "$s" | grep -q '"perdidas":\[\]' || { log "NO CIERRA: siembras $s"; exit 1; }
if [ ! -f $st.verif ]; then
  mkdir -p .thrash/verifica2-anteriores
  [ -f $R/verifica2-$id.md ] && mv $R/verifica2-$id.md .thrash/verifica2-anteriores/verifica2-$id-$(date +%s).md
  log "$(herramientas/refinado/verifica2.sh $id $v x)"; touch $st.verif
fi
if [ ! -f $st.arreglos ]; then
  if grep -q '^BLOQUEANTE' $R/verifica2-$id.md 2>/dev/null || grep -qE 'BLOQUEANTES: [1-9]' $R/verifica2-$id.md 2>/dev/null; then
    escritor "Es la pasada final del libro (vuelta 13, \`informes/refinado/consigna-final.md\`). Continuidad verificó \`$f\` y dejó \`$R/verifica2-$id.md\`. Corregí **solo las líneas BLOQUEANTE** (contradicciones reales con otros capítulos o con la biblia), con Edit sobre \`$f\`. Cada arreglo es el cambio mínimo: cambiar un dato o, como mucho, una oración. Si una oración nueva hace falta, cortá otra que sobre. **Ignorá todos los AJUSTA.** Las anclas de \`ledger.md\` quedan palabra por palabra. Agregá al \`-cambios.md\` de la versión \`## Bloqueantes (vuelta 13)\` con antes → después. Al terminar, \`python3 herramientas/consulta.py siembras-version $id $v\` sin pérdidas." \
      || { log "arreglos FALLO"; exit 1; }
  fi
  touch $st.arreglos
fi
until mkdir .trabajo/final/candado 2>/dev/null; do sleep 5; done
log "$antes → $(wc -w < $f) · $(herramientas/refinado/cerrar-lote.sh "Vuelta 13 (pasada final): cierre de" ${id#cap-}:$v 2>&1 | tr '\n' ' ')"
rmdir .trabajo/final/candado
log "FIN"
