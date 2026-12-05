#!/bin/bash
cd /Users/franguijarro/code/libro-anomalia && mkdir -p .trabajo/logs
id=$1
out=informes/refinado/critica-$id.md
[ -s "$out" ] && grep -q '^ITEMS:' "$out" && exit 0
for try in 1 2; do
  timeout 1500 codex exec -m gpt-6.2-sol -s workspace-write --skip-git-repo-check \
    "Tu consigna está en informes/refinado/consigna-critica.md: leela entera y seguila. Tarea: criticá el capítulo $id (capitulos/$id.md). Escribí solo $out. No toques git ni otros archivos." \
    < /dev/null > .trabajo/logs/log-$id.txt 2>&1
  grep -q '^ITEMS:' "$out" 2>/dev/null && { echo "$id ok"; exit 0; }
done
echo "$id FALLO"
