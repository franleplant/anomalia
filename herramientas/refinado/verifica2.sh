#!/bin/bash
cd /Users/franguijarro/code/libro-anomalia && mkdir -p .trabajo/logs
id=$1; ver=$2; tramo=$3
f=$(ls borradores/*/$id-v$ver.md)
out=informes/refinado/verifica2-$id.md
diff -u capitulos/$id.md $f > .trabajo/diff-$id.txt
for try in 1 2; do
  timeout 1500 codex exec -m gpt-6.2-sol -s workspace-write --skip-git-repo-check \
    "Sos el agente continuidad de Anomalía (rol en .claude/agents/continuidad.md), en una verificación puntual. Se aplicó una vuelta de fluidez (cortes de procedimiento y alivio de pasajes trabados, según informes/refinado/fluidez-$id.md, elegidos pasaje por pasaje por un juez a ciegas, así que el texto nuevo es un ensamblado) al capítulo $id: el texto anterior es capitulos/$id.md, el nuevo es $f y el diff está en .trabajo/diff-$id.txt. El criterio de Fran está en la última sección de informes/notas-de-fran.md. Verificá solo lo que cambió: (1) costuras del ensamblado: pasajes nuevos y viejos que no pegan, algo que se nombra en un pasaje y se cortó en otro; (2) que ningún cambio rompió algo: costuras (una oración que dependía de lo cortado), contradicciones con el resto del capítulo o con capítulos anteriores (usá grep en manuscrito/anomalia.md), información que el lector necesita más adelante y que se cortó (buscá en los capítulos siguientes), saltos de punto de vista; (3) que las frases nuevas se lean de corrido. No juzgues gustos. Escribí solo $out con: una línea por problema '- BLOQUEANTE|AJUSTA · «cita exacta del texto nuevo» · problema · arreglo mínimo', y al final 'BLOQUEANTES: n' y 'AJUSTA: n'. Sin git." \
    < /dev/null > .trabajo/logs/v2log-$id.txt 2>&1
  grep -q '^BLOQUEANTES:' "$out" 2>/dev/null && { echo "$id $(grep -E '^(BLOQUEANTES|AJUSTA):' $out | tr '\n' ' ')"; exit 0; }
done
echo "$id FALLO"
