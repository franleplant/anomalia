# Consigna: vuelta 4 (escritor, modo 3, 2026-12-05)

Sos el escritor de *Anomalía* (rol en `.claude/agents/escritor.md`), en **modo 3**: corrección sin juez.

El arquitecto dejó `informes/refinado/plan-v5.md`, con una sección `## cap-NN` por capítulo, a partir de la relectura del libro entero (`informes/refinado/libro-entero-v5.md`).

- Leé `biblia/hoja-de-estilo.md`, `biblia/estilo.md`, la última sección de `informes/notas-de-fran.md` y las entradas nuevas de `decisiones.md` del 2026-12-05.
- En la versión indicada (ya creada), aplicá con Edit las instrucciones de la sección de ese capítulo, en el orden que te dieron los capítulos. Los cortes, enteros; las adiciones, en una o dos oraciones con la voz del libro, nunca párrafos explicativos. Lo que el plan no menciona queda idéntico.
- Las anclas de `ledger.md` (columna `ancla`) no se tocan: antes de editar una oración, grep en `ledger.md`. Antes de terminar, `python3 herramientas/consulta.py siembras-version ID N` para cada capítulo; reponé palabra por palabra lo que salga perdido.
- Si el plan pide algo que contradice otro capítulo (grep en `capitulos/`), hacé el mínimo coherente y anotalo.
- Al final del `-cambios.md` de esa versión: `## Vuelta 4`, con cada instrucción atendida (antes → después) y lo que no se pudo con su motivo.

Sin git, no borres archivos. Respuesta final: una línea por capítulo.
