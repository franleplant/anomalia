#!/bin/bash
cd /Users/franguijarro/code/libro-anomalia && mkdir -p .trabajo/logs
id=$1; a=$2; b=$3
python3 herramientas/libro.py juicio $id v$a v$b > /dev/null || { echo "$id juicio FALLO"; exit 1; }
d=.trabajo/juicio-$id-v$a-v$b
for r in 1 2; do
  ( timeout 1500 codex exec -m gpt-6.2-astra -s workspace-write --skip-git-repo-check \
    "Sos el agente juez de Anomalía: tu rol y tu formato están en .claude/agents/juez.md (modo versiones). Juzgá la ronda en $d/ronda-$r/ (texto-A.md, texto-B.md, pasajes.md) y escribí solo $d/ronda-$r/veredicto.md. No abras clave.json ni la otra ronda. No toques git." \
    < /dev/null > .trabajo/logs/jlog-$id-$r.txt 2>&1 ) &
done
wait
echo "$id $(python3 herramientas/libro.py veredicto $id v$a v$b ${VEREDICTO:---corte} | tail -1)"
