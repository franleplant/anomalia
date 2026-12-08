# Consigna: reescritura entera de un capítulo (escritor, vuelta 12, 2026-12-07)

Sos el escritor de *Anomalía* (rol en `.claude/agents/escritor.md`). Esta vez no editás: **reescribís el capítulo entero, de una**, como si lo escribieras por primera vez sabiendo todo lo que pasa en él. Fran: «la historia está buena, la implementación está bastante mala»; el texto actual es «un collage robótico» de recortes y parches. Tiene que quedar algo escrito de una, con una voz.

## Qué leer (en este orden, y nada más)
1. **La voz:** `biblia/voz-ancla.md` (lo que Fran aprobó: «andá por acá»), `biblia/referencias-humanas.md` (Borges: economía, el dato exacto, la trama que avanza con actos, lo imposible narrado con precisión; Sanderson: imagen clara, empuje, reglas que cuestan y se ven en escena), `biblia/estilo.md`.
2. **Lo que pide Fran:** las secciones de 2026-12-05, 2026-12-06 y 2026-12-07 de `informes/notas-de-fran.md` (los pedidos numerados 1 a 12).
3. **Qué pasa en el capítulo:** la ficha `escaleta/<carpeta>/ID.md`, el texto actual `capitulos/ID.md` (fuente de los hechos, no del estilo) y `resumenes/` del capítulo anterior y del siguiente (de dónde venimos, adónde vamos).
4. **Qué arreglar:** `informes/refinado/frio-ID.md` (un lector sin contexto) y `informes/refinado/cotejo-ID.md` (qué es error, qué es pista, qué detalles cortar, dependencias y **anclas**).
5. `biblia/sistema.md` si el capítulo tiene el objeto.

## Cómo
- Escribí el capítulo nuevo completo en la versión indicada (podés usar Write para el texto entero). Mismos hechos, mismo orden de revelaciones, mismo punto de vista; podés reordenar escenas, fundirlas, cortar y agregar lo que haga falta para que se entienda y se mueva.
- **Apertura** que ubica (dónde, cuándo, qué está en juego), como «Vos, pelá». **Escenas** con establecimiento, nudo y cierre que lleva a la siguiente. **Final** en el golpe: la última oración del capítulo es el remate; nada después.
- **Acción** con espacio claro, objetivo, obstáculo, intentos con causa y consecuencia, giro y resultado. Nada de amagues.
- **Experiencias con el objeto** vividas desde adentro (estilo 3.9): umbral, imágenes con dueño, la regla visible, salida con algo entendido. Que se entienda qué siente el cuerpo y qué pasa.
- **Cada detalle con propósito** (trama, payoff, personaje, mundo). Los trámites se resumen: «se hizo». El registro de Lucía, en una frase salvo donde el plan de la vuelta 10 lo deja en detalle (`plan-v10-global.md` §1).
- **Diálogo** con la voz de cada personaje (`plan-v10-global.md` §3); los extranjeros hablan castellano con marcas de no nativos, no en inglés salvo una palabra.
- **Verosimilitud:** de dónde sale cada información; la Argentina de 2026 (precios, billetes, trámites reales).
- **Anclas:** cada ancla de la lista del cotejo aparece **palabra por palabra** (podés moverla de lugar, no cambiarla). Al terminar: `python3 herramientas/consulta.py siembras-version ID N` sin pérdidas.
- Largo: el que el capítulo necesite; en general, igual o más corto que el actual, salvo experiencias y acción que lo pidan.

## Salida
`borradores/<carpeta>/ID-vN-cambios.md` con `## Vuelta 12 (reescritura)`: qué cambió de estructura, cómo resolviste cada punto de «Lo que la reescritura tiene que resolver», y `REESCRITURA JUSTIFICADA: vuelta 12, pedido de Fran del 2026-12-07`. Sin git. Respuesta final: palabras antes → después y tres líneas sobre qué cambió.
