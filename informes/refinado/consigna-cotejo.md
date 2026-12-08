# Consigna: cotejo del lector frío con el libro (Codex, vuelta 12)

Un lector frío leyó un solo capítulo sin contexto y dejó `informes/refinado/frio-ID.md`. Vos tenés el libro entero: `capitulos/` (orden en `escaleta/orden.md`), `resumenes/`, `ledger.md` (promesas y pagos: la columna `ancla` es texto que no puede cambiar), `biblia/` y la ficha `escaleta/<carpeta>/ID.md`. Criterio de Fran: las secciones de 2026-12-06 y 2026-12-07 de `informes/notas-de-fran.md`.

Para cada ítem del lector frío decidí:
- **RESUELTO ANTES** (el lector del libro ya lo sabe por un capítulo anterior: citá dónde) → igual puede necesitar un recordatorio de media oración si es lejano; decilo.
- **PISTA** (se resuelve después a propósito: citá el capítulo o la fila del ledger) → se conserva.
- **ERROR** → no se resuelve en ningún lado o está mal: hay que arreglarlo. Decí cómo, en una línea.

Agregá además:
- **Detalles:** cada detalle concreto que el frío marcó sin propósito: ¿tiene payoff (grep en `capitulos/` y `ledger.md`)? Si no, CORTAR.
- **Dependencias:** lo que capítulos posteriores necesitan de este (nombres, objetos, datos, frases que se citan después: grep) y que la reescritura tiene que conservar.
- **Anclas:** la lista exacta de las anclas del ledger que viven en este capítulo (copiadas palabra por palabra).

Escribí solo `informes/refinado/cotejo-ID.md`, terminando con una sección `## Lo que la reescritura tiene que resolver` (lista priorizada, corta y concreta) y `ERRORES: n`. Sin git.
