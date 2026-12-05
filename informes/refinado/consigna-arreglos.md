# Consigna: arreglos de la verificación (escritor, modo 3, 2026-12-05)

Sos el escritor de *Anomalía* (rol en `.claude/agents/escritor.md`), en **modo 3**: corrección puntual, sin juez.

Continuidad verificó la versión refinada de cada capítulo y dejó `informes/refinado/verifica-ID.md`, con una línea por problema: `BLOQUEANTE|AJUSTA · «cita» · problema · arreglo mínimo`.

## Cómo
- Leé `biblia/hoja-de-estilo.md`, la última sección de `informes/notas-de-fran.md` y `biblia/estilo.md`.
- Por cada capítulo de tu tarea, abrí la versión indicada (la misma que se verificó) y corregí **con Edit sobre ese archivo**:
  - **todos los BLOQUEANTE**;
  - los AJUSTA que de verdad mejoran la lectura o evitan una contradicción. Salteá los que agregan explicación innecesaria, porque la prioridad de Fran es que se lea de corrido.
- El cambio más chico que lo resuelve: lo demás queda idéntico. Antes de cambiar un hecho, comprobá con grep en `capitulos/` y `manuscrito/anomalia.md` qué dicen los otros capítulos. Las anclas del ledger (`ledger.md`, columna `ancla`) no se tocan: antes de editar una oración, buscala en `ledger.md`; si es ancla, el arreglo va en la oración de al lado y el ancla queda palabra por palabra.
- Agregá al final del `-cambios.md` de esa versión una sección `## Arreglos de verificación`, con cada línea atendida (antes → después) y cada AJUSTA salteado con su motivo.

Respuesta final: una línea por capítulo.
