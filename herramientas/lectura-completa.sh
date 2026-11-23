#!/bin/bash
# Lectura del libro entero de una vez, con una sesión de Claude Code aparte de 1M de contexto.
# Read tiene un tope de texto por turno, así que el libro se lee en varios turnos de la misma
# sesión (--resume) y el informe se escribe en el último, con todo el libro en contexto.
#
# Uso: herramientas/lectura-completa.sh <agente> <informe.md> "<tarea>"
#   agente: nombre de .claude/agents/<agente>.md (editor-estructural, lector-thriller, ...)
#   informe: ruta del informe que escribe (la única escritura permitida)
#   tarea: qué tiene que juzgar y qué escribir
# Compila antes el borrador (libro.py compilar --borrador). Termina con una línea JSON.
set -euo pipefail
cd "$(dirname "$0")/.."
AGENTE="$1"; INFORME="$2"; TAREA="$3"
LIBRO=manuscrito/anomalia.md
TRAMO=2300
python3 herramientas/libro.py compilar --borrador >/dev/null
TOTAL=$(wc -l < "$LIBRO" | tr -d ' ')
LOG=".trabajo/lectura-completa-$(basename "$INFORME" .md).log"
mkdir -p .trabajo
run() { claude -p --model 'opus[1m]' --allowedTools "$1" --output-format json "${@:2}"; }
sid() { python3 -c "import json,sys;print(json.load(sys.stdin)['session_id'])"; }
res() { python3 -c "import json,sys;d=json.load(sys.stdin);it=d['usage'].get('iterations') or [{}];i=it[-1];print('[contexto', i.get('cache_read_input_tokens',0)+i.get('cache_creation_input_tokens',0)+i.get('input_tokens',0), ']', d['result'])"; }

INICIO="Sos el agente \`$AGENTE\` de la novela *Anomalía*: leé \`.claude/agents/$AGENTE.md\` solo para saber tu rol y tu criterio. No leas ningún otro archivo (ni biblia, ni fichas, ni informes) hasta terminar el libro: el contexto es para el libro. Vas a leer el libro entero, \`$LIBRO\` ($TOTAL líneas), de corrido y en varios turnos, solo con Read (allow_large; si una lectura se rechaza por tamaño, partila). No escribas nada hasta el último turno. En este turno leé las líneas 1 a $TRAMO. Respondé solo «leídas 1-N»."
OUT=$(run "Read" "$INICIO"); SID=$(echo "$OUT" | sid); echo "$OUT" | res >> "$LOG"
DESDE=$((TRAMO + 1))
while [ "$DESDE" -le "$TOTAL" ]; do
  HASTA=$((DESDE + TRAMO - 1))
  if [ "$HASTA" -ge "$TOTAL" ]; then
    PROMPT="Seguí: leé con Read las líneas $DESDE a $TOTAL (el final). Ya tenés el libro entero en contexto. Tarea: $TAREA Escribí el informe en \`$INFORME\` (es lo único que podés escribir). Cada cita entre « » es copia exacta del texto. Respondé en no más de cinco líneas."
    OUT=$(claude -p --resume "$SID" --model 'opus[1m]' --allowedTools "Read" "Write($INFORME)" --output-format json "$PROMPT")
  else
    OUT=$(run "Read" --resume "$SID" "Seguí: leé con Read las líneas $DESDE a $HASTA. Respondé solo «leídas $DESDE-N».")
  fi
  echo "$OUT" | res >> "$LOG"
  # Si el turno no llegó hasta HASTA, el siguiente sigue desde donde quedó.
  N=$(echo "$OUT" | python3 -c "import json,sys,re;r=json.load(sys.stdin)['result'];m=re.findall(r'le[ií]das\s*\d+\s*[-–]\s*(\d+)',r);print(m[-1] if m else '')")
  if [ -n "$N" ] && [ "$N" -lt "$HASTA" ] && [ "$N" -ge "$DESDE" ]; then DESDE=$((N + 1)); FALLAS=$((${FALLAS:-0} + 1)); else DESDE=$((HASTA + 1)); fi
  [ "${FALLAS:-0}" -gt 6 ] && { echo "JSON: {\"informe\":\"$INFORME\",\"ok\":false,\"motivo\":\"lectura trabada\"}"; exit 1; }
done
echo "$OUT" | res
[ -s "$INFORME" ] && echo "JSON: {\"informe\":\"$INFORME\",\"sesion\":\"$SID\",\"ok\":true}" || { echo "JSON: {\"informe\":\"$INFORME\",\"ok\":false}"; exit 1; }
