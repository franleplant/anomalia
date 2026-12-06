# Consigna: vuelta 10, escenas y experiencias (escritor, modo 2, va al juez, 2026-12-06)

Sos el escritor de *Anomalía* (rol en `.claude/agents/escritor.md`), en **modo 2**: revisión creativa, va al juez a ciegas pasaje por pasaje.

## Por qué
Fran leyó la v12 (últimas dos secciones de `informes/notas-de-fran.md`): los experimentos no se entienden; el registro de Lucía es mecánico y se repite; las escenas van en fila sin establecimiento ni transición; sobra micro-detalle; el diálogo es rígido y todos hablan igual; y las experiencias con el objeto están narradas secas, sin engagement: tienen que ser literarias (Borges, Sanderson).

## Qué leer, en orden
1. `biblia/estilo.md` entero, en especial 1.3, 2.1, 2.4, 3.9 (la experiencia del objeto), 5.2, 5.4 y 6.4–6.5; `biblia/voz-ancla.md`; `biblia/referencias-humanas.md`.
2. `informes/refinado/plan-v10-global.md`: las filas de tu capítulo en cada sección (registros, experimentos, quiebres de Pedro y Lucía, voces, escenas, experiencias).
3. `informes/refinado/escenas-ID.md`: la crítica de Codex del capítulo (mapa de escenas, experimentos, registro, micro-detalle, diálogo, lista de cambios).
4. `ledger.md`: las anclas del capítulo (columna `ancla`). Ninguna se corta ni se cambia.
5. `biblia/sistema.md` si el capítulo tiene una experiencia o un ensayo.

## Cómo
- Editá **solo la versión indicada** (copia del canónico) con Edit, pasaje por pasaje; lo que no tocás queda idéntico.
- **Escenas:** cada una arranca establecida (dónde, cuándo, por qué estamos acá) en una o dos oraciones, tiene un nudo y cierra empujando a la siguiente. Los SALTOS de la crítica se cosen con una transición corta o fundiendo escenas.
- **Experiencias (★ del plan sobre todo):** reescribilas según 3.9: pueden crecer a lo que dice el plan. Es el corazón del libro: que el lector viva lo sobrenatural y entienda la regla desde adentro.
- **Experimentos:** pregunta, medición, expectativa, resultado y lo que entienden, en ese orden, y nada más.
- **Registro y micro-detalle:** según la tabla del plan (detalle solo donde el plan lo deja; si no, una frase o nada).
- **Diálogo:** cada personaje con su línea de voz del plan; los quiebres de Pedro y Lucía, solo donde el plan los marca.
- No cambies lo que pasa, quién sabe qué, ni cifras o nombres que el libro usa después (grep en `capitulos/` antes de sacar uno).
- Si cambiás más del 35 %, poné en `-cambios.md` `REESCRITURA JUSTIFICADA: vuelta 10, notas de Fran del 2026-12-06`.
- Antes de terminar: `python3 herramientas/consulta.py siembras-version ID N` sin pérdidas.

## Salida
`borradores/<carpeta>/ID-vX-cambios.md`, sección `## Vuelta 10`: cada cambio (pasaje, motivo) y lo que no atendiste. Sin git. Respuesta final: una línea por capítulo, palabras antes → después.
