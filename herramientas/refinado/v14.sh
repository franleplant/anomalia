#!/bin/bash
# uso: v14.sh ID → vuelta 14, la investigación se cuenta como relato (informes/refinado/consigna-v14.md):
# reescritura de las escenas de investigación y trámite, con los resúmenes del libro y los vecinos → control mecánico (no más de 2% más largo, sin
# pérdidas) → verificación de continuidad → arreglos SOLO de BLOQUEANTES → cierre y commit (con candado).
# Relanzar retoma donde quedó.
cd /Users/franguijarro/code/libro-anomalia || exit 1
id=$1; R=informes/refinado; L=.trabajo/logs/v14-$id.txt; st=.trabajo/v14/$id; mkdir -p .trabajo/logs .trabajo/v14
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
  log "vuelta 14 v$v ($antes palabras)"
  escritor "Después leé \`informes/refinado/consigna-v14.md\` y seguila al pie de la letra. Capítulo: $id. Versión a editar en el lugar (copia del canónico): \`$f\`. Vecinos: $vecinos." && touch $st.editado || { log "pasada FALLO"; exit 1; }
fi
if [ ! -f $st.critica ]; then
  cr=$R/critica-v14c-$id.md
  for try in 1 2; do
    timeout 2400 claude -p --model fable --permission-mode acceptEdits --allowedTools "Read,Write,Glob,Grep" \
      -- "Repo: /Users/franguijarro/code/libro-anomalia (novela «Anomalía»). Leé \`informes/refinado/consigna-critica-v14-cap.md\` y seguila al pie de la letra. Capítulo: $id. Antes: \`capitulos/$id.md\`. Después: \`$f\`. Vecinos: ${ant:+resumenes/$ant.md }${sig:+resumenes/$sig.md}. Escribí tu informe en \`$cr\`. Sin git. Respuesta: una línea." \
      < /dev/null >> "$L" 2>&1 && grep -q '^NOTA_NUEVA' $cr && break
  done
  grep -q '^NOTA_NUEVA' $cr || { log "critica FALLO"; exit 1; }
  log "critica: $(grep -E '^(NOTA_VIEJA|NOTA_NUEVA|VEREDICTO):' $cr | tr '\n' ' ')"
  grep -q '^VEREDICTO: VIEJA' $cr && { log "NO CIERRA: el crítico prefiere la vieja"; exit 1; }
  touch $st.critica
fi
if [ ! -f $st.mejora ]; then
  cr=$R/critica-v14c-$id.md
  if grep -qE '^- (PAPELERÍO|ENTERRADO|CRÍPTICO|RESCATE|COSTURA|TENSIÓN)' $cr; then
    escritor "Es la vuelta 14 del libro (\`informes/refinado/consigna-v14.md\`, releela). Reescribiste \`$f\` y un crítico independiente lo leyó contra la versión vieja (\`capitulos/$id.md\`): su informe es \`$cr\`. Aplicá **solo la sección Arreglos**, una sola ronda, con Edit sobre \`$f\`. Cada arreglo cambia pocas oraciones; no agregues hechos ni manejo de papeles. Si un arreglo contradice la consigna, la trama o un ancla de \`ledger.md\`, no lo hagas y decí por qué. Lo que agregues lo pagás cortando: el capítulo no puede terminar más largo que $((antes * 102 / 100)) palabras. Agregá al \`-cambios.md\` de la versión \`## Arreglos del crítico (vuelta 14)\` con cada arreglo: hecho o no, y antes → después. Al terminar, \`python3 herramientas/consulta.py siembras-version $id $v\` sin pérdidas." \
      || { log "mejora FALLO"; exit 1; }
  fi
  touch $st.mejora
fi
despues=$(wc -w < $f)
[ "$despues" -le $((antes * 102 / 100)) ] || { log "NO CIERRA: creció $antes → $despues"; exit 1; }
s=$(python3 herramientas/consulta.py siembras-version $id $v 2>&1 | tail -1)
echo "$s" | grep -q '"perdidas":\[\]' || { log "NO CIERRA: siembras $s"; exit 1; }
if [ ! -f $st.verif ]; then
  out=$R/verifica-v14-$id.md; diff -u capitulos/$id.md $f > .trabajo/diff-v14-$id.txt
  for try in 1 2; do
    timeout 1500 codex exec -m gpt-6.2-sol -s workspace-write --skip-git-repo-check \
      "Sos el agente continuidad de Anomalía (rol en .claude/agents/continuidad.md), en una verificación puntual. En la vuelta 14 (informes/refinado/consigna-v14.md) el escritor reescribió las escenas de investigación y trámite del capítulo $id para contarlas como relato de descubrimiento, con trama fija: el texto anterior es capitulos/$id.md, el nuevo es $f y el diff está en .trabajo/diff-v14-$id.txt. Verificá solo lo que cambió: (1) que ningún descubrimiento, dato, fecha, nombre o cifra que el lector necesita en este capítulo o más adelante se haya perdido o cambiado (buscá en los capítulos siguientes con grep en manuscrito/anomalia.md y en resumenes/); (2) contradicciones con el resto del capítulo, con otros capítulos o con la biblia; (3) costuras: una oración que depende de algo que se sacó; (4) saltos de punto de vista; (5) que lo que saben los personajes al final sea lo mismo. No juzgues gustos. La reescritura cambia a propósito el orden de las revelaciones dentro del capítulo, pasa escenas a resumen y saca el manejo físico de papeles (planillas, márgenes, columnas, notas al margen): nada de eso es un problema, y nunca pidas devolverlo; si un dato se perdió, el arreglo es decirlo en una frase, no reponer el gesto. Escribí solo $out con: una línea por problema '- BLOQUEANTE|AJUSTA · «cita exacta del texto nuevo» · problema · arreglo mínimo', y al final 'BLOQUEANTES: n' y 'AJUSTA: n'. Sin git." \
      < /dev/null > .trabajo/logs/v14verif-$id.txt 2>&1
    grep -q '^BLOQUEANTES:' "$out" 2>/dev/null && break
  done
  log "verif: $(grep -E '^(BLOQUEANTES|AJUSTA):' $out 2>/dev/null | tr '\n' ' ')"; touch $st.verif
fi
if [ ! -f $st.arreglos ]; then
  if grep -q '^BLOQUEANTE' $R/verifica-v14-$id.md 2>/dev/null || grep -qE 'BLOQUEANTES: [1-9]' $R/verifica-v14-$id.md 2>/dev/null; then
    escritor "Es la vuelta 14 del libro (\`informes/refinado/consigna-v14.md\`). Continuidad verificó \`$f\` y dejó \`$R/verifica-v14-$id.md\`. Corregí **solo las líneas BLOQUEANTE** (contradicciones reales con otros capítulos o con la biblia), con Edit sobre \`$f\`. Cada arreglo es el cambio mínimo: cambiar un dato o, como mucho, una oración. Si una oración nueva hace falta, cortá otra que sobre. **Ignorá todos los AJUSTA.** No reintroduzcas manejo de papeles (planillas, márgenes, anotaciones, pasar hojas): si un dato hace falta, va dicho en una frase o en una réplica. Las anclas de \`ledger.md\` quedan palabra por palabra. Agregá al \`-cambios.md\` de la versión \`## Bloqueantes (vuelta 14)\` con antes → después. Al terminar, \`python3 herramientas/consulta.py siembras-version $id $v\` sin pérdidas." \
      || { log "arreglos FALLO"; exit 1; }
  fi
  touch $st.arreglos
fi
[ -n "$NOCIERRA" ] && { log "LISTO SIN CERRAR"; exit 0; }
until mkdir .trabajo/v14/candado 2>/dev/null; do sleep 5; done
log "$antes → $(wc -w < $f) · $(herramientas/refinado/cerrar-lote.sh "Vuelta 14 (la investigación como relato): cierre de" ${id#cap-}:$v 2>&1 | tr '\n' ' ')"
rmdir .trabajo/v14/candado
log "FIN"
