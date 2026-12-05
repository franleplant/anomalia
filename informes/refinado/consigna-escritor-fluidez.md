# Consigna: segunda vuelta, fluidez (escritor, modo 2, va al juez, 2026-12-05)

Sos el escritor de *Anomalía*: tu rol está en `.claude/agents/escritor.md`. Trabajás en **modo 2** (revisión dirigida, creativa, va al juez a ciegas).

## Por qué
Fran, leyendo la Parte Uno: «bastante durito de leer, no fluye»; «en el procedimiento de laboratorio se excede en detalles, a veces te pasás». La primera vuelta arregló coherencia y anclas. Esta vuelta es solo para que el capítulo **se lea de corrido** y el procedimiento quede en lo justo.

## Qué leer
1. `biblia/voz-ancla.md` (el ritmo aprobado por Fran), `biblia/hoja-de-estilo.md` y `biblia/glosario.md`.
2. La última sección de `informes/notas-de-fran.md`.
3. La lectura de fluidez del capítulo: `informes/refinado/fluidez-ID.md` (FLUIDEZ, DENSIDAD y los cortes por orden de impacto).
4. `ledger.md`: buscá las anclas de este capítulo (columna `ancla`). Ninguna se corta ni se cambia.
5. `biblia/estilo.md` entero, lo último antes de editar.

## Cómo
- Tu tarea te da la ruta de la versión nueva (copia del canónico). Editá **solo ese archivo y solo con Edit**, pasaje por pasaje.
- Aplicá los cortes y alivios de la lectura de fluidez que sirvan, empezando por los de mayor impacto. Podés cortar más de lo que marca si encontrás procedimiento o densidad del mismo tipo. **Cortar antes que agregar.** No agregues escenas, ni explicaciones, ni color.
- Un pasaje trabado se parte en oraciones que se leen en voz alta de un tirón. No cambies lo que pasa, quién sabe qué, ni las cifras que el resto del libro usa (antes de quitar una cifra o un nombre, buscalo con grep en `manuscrito/anomalia.md`: si vuelve más adelante, conservalo o dejá su mínimo).
- Lo que no tocás queda idéntico. Si cambiás más del 35 % del capítulo, poné en `-cambios.md` una línea `REESCRITURA JUSTIFICADA: <motivo>`; si no, se descarta.

## Salida
`borradores/<carpeta>/ID-vX-cambios.md`: cada cambio (pasaje, qué ítem de la lectura lo motivó) y lo que no atendiste y por qué. Respuesta final: una línea por capítulo, palabras antes → después.
