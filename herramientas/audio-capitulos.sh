#!/bin/bash
# uso: audio-capitulos.sh ETIQUETA cap-21 cap-22 ...  → audio de esos capítulos (texto actual de capitulos/) a iCloud.
# Compila el manuscrito, encuentra la pista de cada capítulo por su título y la genera con la voz del libro.
cd /Users/franguijarro/code/libro-anomalia
tag=$1; shift
python3 herramientas/libro.py compilar >/dev/null
out=audiolibro-qwen-$tag
I="/Users/franguijarro/Library/Mobile Documents/com~apple~CloudDocs/Anomalía · capítulos nuevos ($tag)"
mkdir -p "$I" "$out"
for id in "$@"; do
  t=$(head -1 capitulos/$id.md | sed 's/^# //')
  n=$(cd herramientas && python3 -c "
import audiolibro as b,sys
ps=b.pistas(open('../manuscrito/anomalia.md').read())
print(next(i for i,(ti,_) in enumerate(ps) if ti.strip()==sys.argv[1]))" "$t")
  HF_HUB_DISABLE_XET=1 .venv-tts/bin/python herramientas/audiolibro_qwen.py manuscrito/anomalia.md $out herramientas/voz/narrador.wav herramientas/voz/narrador.txt --icloud "$I" --desde $n --hasta $n >> .trabajo/audio-$tag.log 2>&1
  echo "$id pista $n: $(ls "$I" | grep "^$(printf %02d $n) " )"
done
