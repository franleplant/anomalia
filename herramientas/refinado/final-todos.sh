#!/bin/bash
# uso: final-todos.sh N → vuelta 13 sobre todos los capítulos (N a la vez), continuidad del libro
# entero (solo bloqueantes), manuscrito-v15 y el audiolibro completo en iCloud.
cd /Users/franguijarro/code/libro-anomalia
n=$1
grep -o 'cap-[0-9a-z]*' escaleta/orden.md | while read i; do grep -q FIN .trabajo/logs/final-$i.txt 2>/dev/null || echo $i; done | xargs -P "$n" -I{} herramientas/refinado/final.sh {}
echo "== sin cerrar:"; for id in $(grep -o 'cap-[0-9a-z]*' escaleta/orden.md); do grep -q FIN .trabajo/logs/final-$id.txt 2>/dev/null || echo "$id"; done
herramientas/refinado/continuidad-v15.sh
git add -A biblia borradores capitulos escaleta resumenes quien-sabe-que.md ledger.md informes/continuidad-refinado-v15.md informes/versiones-finales.md
git commit -qm "Vuelta 13 (pasada final): cierre de continuidad

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
python3 herramientas/libro.py compilar | tail -1
git add manuscrito/anomalia.md informes/metricas.md; git commit -qm "manuscrito-v15 (vuelta 13, pasada final)

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"; git tag manuscrito-v15
I="/Users/franguijarro/Library/Mobile Documents/com~apple~CloudDocs/Anomalía v15 (audiolibro)"; mkdir -p "$I"
HF_HUB_DISABLE_XET=1 .venv-tts/bin/python herramientas/audiolibro_qwen.py manuscrito/anomalia.md audiolibro-qwen-v15 herramientas/voz/narrador.wav herramientas/voz/narrador.txt --icloud "$I" > .trabajo/audio-v15.log 2>&1
python3 herramientas/audiolibro_m4b.py audiolibro-qwen-v15 --titulo "Anomalía" --icloud "$I" | tail -2
echo "TODOS FIN"
