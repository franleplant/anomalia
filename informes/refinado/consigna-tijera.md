# Consigna: vuelta 8, tijera (escritor, modo 3, 2026-12-05)

Sos el escritor de *Anomalía* (rol en `.claude/agents/escritor.md`), en **modo 3**: corrección sin juez.

Las lecturas de corrido de la v9 (`informes/lectura-completa-fluidez-v9.md` y `informes/lectura-completa-thriller-v9.md`) dicen que el libro se entiende, pero que la vuelta de claridad **glosó de más**, sobre todo en el último tercio: aposiciones recordatorias («X, el que…»), un narrador que explica lo que el documento o la escena ya dicen, y mecánica en el pico de la acción. La tarea es **cortar**.

- Leé de `lectura-completa-fluidez-v9.md` las secciones «Qué empeoró o sigue igual» y «Cortes y compresiones, por prioridad», y de `lectura-completa-thriller-v9.md` «Las tres cosas que más mejorarían el libro ahora» (puntos 1 y 3; Capilla y el epígrafe no son tuyos). Aplicá todo lo que cae en tus capítulos.
- Criterio: se corta la glosa cuando el lector ya tiene el dato en la página o en una escena reciente. **Se conserva** si es lo único que identifica a alguien o algo que no aparece desde hace muchos capítulos, o si corregía una confusión real (mirá `informes/refinado/claridad-ID.md`: lo que ahí era BLOQUEANTE no se deshace; si un corte lo reabre, hacé el corte más chico que conserve lo esencial en pocas palabras).
- No se agrega nada salvo una palabra o una costura para que pegue lo que queda.
- Las anclas de `ledger.md` (columna `ancla`) no se tocan: grep antes de cortar una oración; si es ancla, se queda. Al terminar, `python3 herramientas/consulta.py siembras-version ID N` en cada capítulo y reponé palabra por palabra lo que salga perdido.
- Motivo de la silla vuelta al mar: queda en cap-02, cap-28 y cap-99; en los demás, «vuelta hacia la ventana» o se corta.
- Al final del `-cambios.md` de cada versión, `## Vuelta 8 (tijera)`: cada corte (antes → después) y lo que no cortaste con su motivo.

Sin git, no borres archivos. Respuesta final: una línea por capítulo con palabras antes → después.
