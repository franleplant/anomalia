#!/bin/bash
# uso: cotejo.sh ID → coteja informes/refinado/frio-ID.md con el libro.
cd /Users/franguijarro/code/libro-anomalia && mkdir -p .trabajo/logs
id=$1; out=informes/refinado/cotejo-$id.md
for try in 1 2; do
  timeout 1800 codex exec -m gpt-6.2-sol -s workspace-write --skip-git-repo-check \
    "Leé informes/refinado/consigna-cotejo.md y seguila para el capítulo $id (capitulos/$id.md; informe del lector frío: informes/refinado/frio-$id.md). Escribí solo $out. No toques git ni otros archivos." \
    < /dev/null > .trabajo/logs/cotejo-$id.txt 2>&1
  grep -q '^ERRORES:' "$out" 2>/dev/null && { echo "$id $(grep -E '^ERRORES:' $out)"; exit 0; }
done
echo "$id FALLO"
