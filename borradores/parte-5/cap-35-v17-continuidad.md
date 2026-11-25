# cap-35 v17: continuidad (modo revisión)

Texto revisado: `borradores/parte-5/cap-35-v17.md`. Según `cap-35-v17-cambios.md`, v17 es v16 con una sola corrección sin juez: vuelve la llamada de Lucía del sábado 29 para que el ancla de P-520 esté otra vez en página. `diff` contra v15: es la única diferencia (v16 no tuvo correcciones, `cap-35-v16-mecanico.md`, CORREGIR: 0). El resto del texto es el de v15, revisado en `cap-35-v15-continuidad.md` (BLOQUEANTES: 0). Lo cotejé contra la ficha `escaleta/parte-5/cap-35.md` (manda el encabezado ‹Beta, 2026-11-24›), `dossiers/cap-35.md`, `.trabajo/contexto-previo-cap-35.md`, `biblia/cronologia.md`, `biblia/glosario.md`, `ledger.md` (P-505, P-509, P-520), `biblia/sistema.md`, `decisiones.md` (2026-11-24, ALTA 2 y «Pedidos a continuidad») e `informes/pendientes.md` (línea de cap-35, «lecturas completas de la alfa», ítem 9). No es versión ensamblada por el juez.

## 1. Reglas del objeto (punto 3)

Ningún uso con contacto. La línea nueva no toca el objeto. Siguen como en v15:
- R15 en custodia: «Los tengo así desde la primera noche» / «Dos se quedaron mirándolo y perdieron media hora sin enterarse.»; «Lucía la vio de reojo y apartó la cara.»
- R8, una línea: «Lejos de acá, se duerme —dijo Lucía.»
- El video del cesio, sin cifras: «En la pantalla del secretario, la aguja del contador estaba arriba, y en el cuadro siguiente estaba en cero.»
- La astilla, sin contacto: «Pedro lo agarró con la mano izquierda y lo guardó en el cajón sin abrir el pañuelo.» y «Pedro dejó sobre la mesa el pañuelo de su padre, sin abrirlo».
- R21, eco: «23/7, 02.14. Dijo: Ya lo están mirando todos. Que no tengan miedo», con el reloj en «las dos y catorce».
- Costo pasado: «¿Cuánto me cobró el turno?» / «Una hora quince.»

## 2. Bloqueantes

**B-1. La llamada del sábado 29 vuelve contra la ficha y contra una decisión registrada.**
Cita: «—La jueza fijó audiencia en septiembre por el pedido de Estados Unidos —dijo Lucía, que llamó el sábado 29 a la mañana.»
Qué contradice:
- El encabezado beta de la ficha manda que salga la llamada del sábado 29: ‹salen la nota de Malena de esa noche y la llamada del sábado 29 (la audiencia de septiembre pasa a media oración de la jueza en el galpón)›. En «Promesas» dice: ‹P-520: el primer toque pasa al galpón, en boca de la jueza›.
- `decisiones.md` (2026-11-24, ALTA 2) también la saca, y en «Pedidos a continuidad» pide ‹P-520 con el primer toque en el galpón›. La salida de la siembra perdida es, entonces, cambiar el ancla en el ledger, no devolver el texto. Ya lo anotaba la A-1 de `cap-35-v15-continuidad.md`.
- `informes/pendientes.md`, ítem 9 de cap-35: ‹Salen enteros […] la llamada del sábado 29 (de «—La jueza fijó audiencia en septiembre…» a …)›.
- Un lector lo nota porque el dato aparece dos veces. Primero lo dice la jueza en el galpón: «Por el pedido de Estados Unidos fijé audiencia en septiembre.» Después lo repite la llamada, casi con las mismas palabras. La llamada no dice nada más, porque salieron ‹El mío lo resuelve antes› y ‹Te van a decir que no› / ‹Ya sé›. La línea queda como un dato suelto entre la vereda de Medina y la Base.
- Un detalle de lectura: la raya de Lucía sigue sin transición a «Buenas tardes, capitán.» de la vereda del 13. Por media oración, parece que Lucía está en la vereda de Mar del Plata, hasta que llega «que llamó el sábado 29».

Sugerencia:
1. Volver a la línea de v15/v16: ‹El sábado 29, a la tarde, lo pasó a buscar Malena.›
2. En el ledger, P-520 pasa a tener como ancla de cap-35 «Por el pedido de Estados Unidos fijé audiencia en septiembre.» (galpón, la jueza), en lugar de ‹La jueza fijó audiencia en septiembre por el pedido de Estados Unidos›. Lo hace continuidad en el cierre, o en un paso serializado antes de volver a correr `libro.py siembras`. Si el ancla no cambia antes de esa verificación, la siembra se va a dar otra vez por perdida y la corrección va a volver a esta misma línea.

Si la decisión es conservar la llamada (porque Pedro no estaba en el galpón), hace falta una entrada en `decisiones.md` que revierta esa parte de ALTA 2. Además, la línea de la jueza en el galpón tendría que salir, para que el dato no aparezca dos veces. Eso es edición creativa y pasa por el juez.

## 3. Datos, punto de vista, promesas y trama (resto)

- **Fechas:** el sábado 29 de agosto de 2026 es sábado. «Ayer fue viernes» sigue siendo correcto. Que Lucía llame «a la mañana» y Malena lo busque «a la tarde» no choca con nada.
- **Punto de vista:** la llamada se cuenta del lado de Pedro y no entra en Lucía.
- **Información:** Pedro no estuvo en el galpón, así que la llamada no le repite nada a él. La redundancia es solo para el lector (B-1).
- **Anclas de cap-35:** las de P-502, P-505 («Puso su nombre, su número de documento y el número de la causa que le había leído la secretaria.» y el escrito «Solicito una sesión…») y P-506 siguen letra por letra. P-509 sigue: «Lo que le iban a preguntar el 4 de agosto como imputada se lo estaban preguntando ahora, como testigo.»
- **Trama:** nada ROMPE. La audiencia de septiembre no contradice cap-37 (el lunes 21) ni cap-38 (suspendida).

## 4. AJUSTA

**A-1. Siguen abiertas las cinco AJUSTA de `cap-35-v15-continuidad.md`** (ledger, cronología, quién sabe qué, el referente ‹las declaraciones del 13 de agosto› de cap-37, P-070/P-009 y cap-99). Ninguna cambia con v17. Si B-1 se resuelve como sugiero, la parte de P-520 de la A-1 de v15 sigue igual: el ancla nueva va en el galpón. Si se conserva la llamada, la fila de P-520 tiene que anotar las dos apariciones.

## 5. NOTAS

- Siguen las NOTAS de v15: «Le mandé la nota.» no tiene antecedente, «la secretaria» puede confundirse con «el secretario», la memoria aparece sin que nadie la saque y la mano de la férula vuelve sobre el nombre.

BLOQUEANTES: 1
AJUSTA: 1
