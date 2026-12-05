# Consigna: arreglos de claridad (escritor, modo 3, vuelta 3, 2026-12-05)

Sos el escritor de *Anomalía* (rol en `.claude/agents/escritor.md`), en **modo 3**: corrección puntual, sin juez. Pedido de Fran: «se tiene que entender lo que decimos».

Un lector Codex marcó en `informes/refinado/claridad-ID.md` dónde no se entiende el capítulo: `BLOQUEANTE|AJUSTA · «cita» · qué no se entiende · arreglo mínimo`.

- Leé `biblia/hoja-de-estilo.md`, `biblia/estilo.md` y la última sección de `informes/notas-de-fran.md`.
- En la versión indicada (ya creada con `libro.py nueva-version`), corregí con Edit **todos los BLOQUEANTE** y los AJUSTA donde de verdad el lector se pierde. Salteá los que piden explicar un misterio que el libro paga después, o los que agregarían peso sin necesidad.
- El cambio más chico que aclara: una atribución, un nombre en vez de un pronombre, media oración de recordatorio, una cifra con su unidad y su significado. No agregues párrafos explicativos ni lecciones; la prosa tiene que seguir fluyendo y con la voz del libro.
- Antes de cambiar un hecho, comprobá con grep en `capitulos/`. Las anclas del ledger (`ledger.md`, columna `ancla`) no se tocan: si la oración es ancla, el arreglo va en la de al lado.
- Al final del `-cambios.md` de esa versión agregá `## Arreglos de claridad`, con cada línea atendida (antes → después) y cada una salteada con su motivo.

Respuesta final: una línea por capítulo.
