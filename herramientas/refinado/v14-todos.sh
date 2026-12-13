#!/bin/bash
# uso: v14-todos.sh N → vuelta 14 sobre todos los capítulos (N a la vez), continuidad del libro
# entero (solo bloqueantes), manuscrito-v16, push y el audiolibro completo en iCloud.
cd /Users/franguijarro/code/libro-anomalia
n=$1
grep -o 'cap-[0-9a-z]*' escaleta/orden.md | while read i; do grep -q FIN .trabajo/logs/v14-$i.txt 2>/dev/null || echo $i; done | xargs -P "$n" -I{} herramientas/refinado/v14.sh {}
git push -q origin main
echo "== sin cerrar:"; sin=$(for id in $(grep -o 'cap-[0-9a-z]*' escaleta/orden.md); do grep -q FIN .trabajo/logs/v14-$id.txt 2>/dev/null || echo "$id"; done); echo "$sin"
[ -n "$sin" ] && { echo "HAY SIN CERRAR: no sigo"; exit 1; }
herramientas/refinado/continuidad-v16.sh
git add -A biblia borradores capitulos escaleta resumenes quien-sabe-que.md ledger.md informes/continuidad-refinado-v16.md informes/versiones-finales.md
git commit -qm "Vuelta 14 (la investigación como relato): cierre de continuidad

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
python3 herramientas/libro.py compilar | tail -1
git add manuscrito/anomalia.md informes/metricas.md; git commit -qm "manuscrito-v16 (vuelta 14, la investigación como relato)

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"; git tag manuscrito-v16
git push -q origin main --tags
I="/Users/franguijarro/Library/Mobile Documents/com~apple~CloudDocs/Anomalía v16 (audiolibro)"; mkdir -p "$I"
HF_HUB_DISABLE_XET=1 .venv-tts/bin/python herramientas/audiolibro_qwen.py manuscrito/anomalia.md audiolibro-qwen-v16 herramientas/voz/narrador.wav herramientas/voz/narrador.txt --icloud "$I" > .trabajo/audio-v16.log 2>&1
python3 herramientas/audiolibro_m4b.py audiolibro-qwen-v16 --titulo "Anomalía" --icloud "$I" | tail -2
echo "TODOS FIN"
