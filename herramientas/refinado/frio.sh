#!/bin/bash
# uso: frio.sh ID ARCHIVO SALIDA → lector frío Codex sobre un solo capítulo (copiado aparte, sin contexto).
cd /Users/franguijarro/code/libro-anomalia && mkdir -p .trabajo/logs .trabajo/frio
id=$1; src=$2; out=$3
cp "$src" .trabajo/frio/capitulo-$id.md
for try in 1 2; do
  timeout 1500 codex exec -m gpt-6.2-sol -s workspace-write --skip-git-repo-check \
    "Leé informes/refinado/consigna-frio.md y seguila. El capítulo es .trabajo/frio/capitulo-$id.md: leé solo ese archivo. Escribí solo $out. No toques git ni otros archivos." \
    < /dev/null > .trabajo/logs/frio-$id.txt 2>&1
  grep -q '^GRAVES:' "$out" 2>/dev/null && { echo "$id $(grep -E '^(ITEMS|GRAVES):' $out | tr '\n' ' ')"; exit 0; }
done
echo "$id FALLO"
