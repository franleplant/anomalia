#!/bin/bash
# Vuelta 10: crítica Codex de escenas, experimentos, registro y diálogo de un capítulo cerrado.
cd /Users/franguijarro/code/libro-anomalia && mkdir -p .trabajo/logs
id=$1; out=informes/refinado/escenas-$id.md
[ -s "$out" ] && grep -q '^GRAVES:' "$out" && exit 0
for try in 1 2; do
  timeout 1500 codex exec -m gpt-6.2-sol -s workspace-write --skip-git-repo-check \
    "Tu consigna está en informes/refinado/consigna-escenas.md: leela entera y seguila. Tarea: capítulo $id (capitulos/$id.md). Escribí solo $out. No toques git ni otros archivos." \
    < /dev/null > .trabajo/logs/elog-$id.txt 2>&1
  grep -q '^GRAVES:' "$out" 2>/dev/null && { echo "$id $(grep -E '^(ESCENAS|SALTOS|REGISTROS_MECANICOS|GRAVES):' $out | tr '\n' ' ')"; exit 0; }
done
echo "$id FALLO"
