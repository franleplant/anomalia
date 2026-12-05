#!/bin/bash
cd /Users/franguijarro/code/libro-anomalia && mkdir -p .trabajo/logs
id=$1; out=informes/refinado/fluidez-$id.md
[ -s "$out" ] && grep -q '^FLUIDEZ:' "$out" && exit 0
for try in 1 2; do
  timeout 1500 codex exec -m gpt-6.2-sol -s workspace-write --skip-git-repo-check \
    "Tu consigna está en informes/refinado/consigna-fluidez.md: leela entera y seguila. Tarea: capítulo $id (capitulos/$id.md). Escribí solo $out. No toques git ni otros archivos." \
    < /dev/null > .trabajo/logs/flog-$id.txt 2>&1
  grep -q '^FLUIDEZ:' "$out" 2>/dev/null && { echo "$id $(grep -E '^(FLUIDEZ|DENSIDAD):' $out | tr '\n' ' ')"; exit 0; }
done
echo "$id FALLO"
