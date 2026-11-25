# cap-35 v15: continuidad (modo revisión)

Texto revisado: `borradores/parte-5/cap-35-v15.md` (3.635 palabras). Según `cap-35-v15-cambios.md`, v15 = v14 (canónico) con la corrección sin juez de `informes/pendientes.md` (lecturas completas de la alfa: compresión, el sobre de 1997 en página, la sesión de las 03.12, apertura en acción). Contra: ficha `escaleta/parte-5/cap-35.md` (manda el encabezado ‹Beta, 2026-11-24› donde contradiga el resto), `dossiers/cap-35.md`, `.trabajo/contexto-previo-cap-35.md`, `biblia/cronologia.md`, `biblia/glosario.md`, `ledger.md`, `biblia/sistema.md`, `biblia/historia-secreta.md` (HS-16) y, para las dependencias hacia adelante, `capitulos/cap-18.md`, `cap-28.md`, `cap-37.md`, `cap-38.md`, `cap-99.md`. No es versión ensamblada por el juez.

## 1. Reglas del objeto (punto 3)

Ningún uso con contacto en el capítulo. Lo que hay:
- **R15 en custodia:** «Los tengo así desde la primera noche» / «Dos se quedaron mirándolo y perdieron media hora sin enterarse.»; Lucía no lo mira: «Lucía la vio de reojo y apartó la cara.»
- **R8 en voz alta, una línea:** «Lejos de acá, se duerme —dijo Lucía.» (coincide con la Revelación de la ficha).
- **El video del cesio (P-080):** «En la pantalla del secretario, la aguja del contador estaba arriba, y en el cuadro siguiente estaba en cero.» Sin cifras, como pide el recordatorio.
- **La astilla, sin contacto:** «Pedro lo agarró con la mano izquierda y lo guardó en el cajón sin abrir el pañuelo.» y «Pedro dejó sobre la mesa el pañuelo de su padre, sin abrirlo».
- **R21, eco:** «23/7, 02.14. Dijo: Ya lo están mirando todos. Que no tengan miedo», con el reloj en «las dos y catorce».
- **Costo pasado:** «¿Cuánto me cobró el turno?» / «Una hora quince.»
- La carbónica nueva no toca el objeto ni revela una regla: el litio, R. E. y H-9 son de la historia secreta (HS-16, ‹La carbónica›, 2026-11-24) y nadie los comenta, como manda la ficha.

## 2. Datos, punto de vista, promesas y trama (puntos 1, 2, 4 y 5)

Sin bloqueantes.

- **El sobre de 1997 en página** coincide con HS-16 renglón por renglón: «Portador: C.C. P. Freire» (glosario: la constancia de 1997 dice ‹P. Freire, capitán de corbeta›), «Destinatario: Dr. O. Kreimer» (el apellido que Pedro recordó en cap-24), el litio, «R. E.: sin acceso a la sala desde la entrega», «H-9: se retira al archivo» y el precio. El índice de la tapa, «sobre CAB: entregado; constancia en poder del destinatario», es copia exacta de `capitulos/cap-18.md`, y «Pedro lo había fotografiado en junio» coincide con la cronología (sáb 20/6). El sello violeta «S.I.N.» corrido por la humedad coincide con el glosario (fila ‹S.I.N. (sello de las cajas)›). Las cajas de cartón llegan en el carro que trae Medina, junto con la de plomo «H-9 — 1997»: coherente con que la carbónica esté al lado de H-9 en el archivo.
- **El acta del 13 de julio:** «Preguntado por quién le impartió en 1997 la orden de entregar el sobre, se niega a responder» es copia exacta de `capitulos/cap-28.md`. Pedro dice el nombre por primera vez y el papel no lo tiene: P-518 sigue pagada como en v12/v14.
- **Las 03.12 (P-104):** «La sesión la cerré a las cuatro y cuarenta. El cuarto pozo lo hice yo, más hondo que los tuyos.» coincide con la cronología (mié 22/4, 03:12 a 04:40) y con cap-03 (el cuarto pozo, más hondo). Lucía sabe la hora de inicio desde cap-03 y la jueza la nombró en el galpón; no actúa sobre nada que no sepa.
- **P-520:** «Por el pedido de Estados Unidos fijé audiencia en septiembre.» no contradice cap-37 (‹la audiencia por ese pedido quedaba fijada para el lunes 21›).
- **Fechas:** viernes 24, sábado 25, lunes 27, miércoles 29, jueves 30, viernes 31 de julio; domingo 9, jueves 13 y sábado 29 de agosto de 2026: los días de la semana son correctos. «Ayer fue viernes» el sábado 29: correcto.
- **Punto de vista:** la sección de Lucía no entra en la cabeza de nadie más; la de Pedro tampoco (lee «R. E.» sin interpretarlo, y no sabe nada del relevo de Lucía). El tuteo de los dos coincide con A-12 de la foto de cap-34.
- **Anclas de siembra de cap-35 (`libro.py` sobre v15):** P-502 3/3, P-505 2/2 y P-506 3/3 siguen letra por letra. Las de P-024, P-083 y P-202 son del epígrafe y están en `epigrafes/parte-5.md`. **P-520 pierde la suya** (ver A-1).
- **Trama:** la deriva respecto de la historia secreta es la que ordena el encabezado beta de la ficha (Kreimer ya no dice lo de 1997; el contenido del sobre lo lee Pedro). No contradice HS-16, que ya trae la carbónica. Nada ROMPE.

## 3. AJUSTA

**A-1. Ledger: anclas y citas que cambian con v15** (para el cierre).
- **P-520:** el ancla de siembra ‹La jueza fijó audiencia en septiembre por el pedido de Estados Unidos› ya no está en página (salió la llamada del sábado 29). La nueva es «Por el pedido de Estados Unidos fijé audiencia en septiembre.», en boca de la jueza, en el galpón. Hay que cambiarla en el cierre, o `libro.py siembras` la va a dar por perdida.
- **P-505:** sale el progreso ‹Te van a decir que no.› / ‹Ya sé.› y la línea ‹El mío lo resuelve antes. Pedí la sesión con un testigo de cada parte y un cronómetro que no sea el mío.›. La siembra y el pago (cap-37) no cambian.
- **P-018:** suma el pago del contenido: la carbónica, citada arriba. Salen ‹El martes anterior, ante la comisión, había contado lo del sobre de 1997…› y la frase de Kreimer ‹Cuando llegó el sobre, elegí el Centro›.
- **P-104:** eco nuevo, «La sesión la cerré a las cuatro y cuarenta. El cuarto pozo lo hice yo, más hondo que los tuyos.»
- **P-004 y P-042:** sale la apertura de H-41 con ‹una fotocopia de 2003 con una firma y, debajo, a máquina, el nombre de Lucía›. P-004 no tiene cierre en cap-35 (queda pagada en cap-26). En P-042, el AJUSTA para cap-37 ya no aplica: Pedro no ve la fotocopia antes de la sesión.
- **P-080:** sale ‹Buscó con la uña entre las hojas hasta tocar la memoria.› y ‹La Lucía del video seguía sentada…›. Quedan «Puso la memoria al lado de la planilla.» y la aguja.
- **P-040:** sale ‹ni a meterse en el agua a las seis de la mañana, que es lo único que hacía desde que se retiró›. Queda «No vuelve a navegar.».
- **P-070 y P-009:** sale ‹La nota de Malena salió esa noche, con las voces de la playa…› (ver A-4).

**A-2. Cronología: filas que citan texto que ya no está.**
- La fila 104 (‹según Kreimer en cap-35›): Kreimer ya no lo dice. Hay que mover la fuente a HS-16 y a la carbónica (cap-35, jue 13/8, Pedro).
- Jue 23/7, Caroline (‹La señora que andaba con él cruzó el jueves.›): ya no está en página.
- El perito «el jueves», que ‹sacó fotos de todo›: queda «Vino un perito del juzgado», sin día.
- Vie 24/7, Hollis «el viernes»: queda ‹el hombre que Gendarmería había parado en Samoré›, sin día.
- Sáb 25/7: el oficio ya no lleva ‹la nota de la embajada abrochada›.
- Mié 29/7: salen el dulce de leche, 1997 y el parte de Samoré en la radio.
- Martes de agosto, la comisión: queda solo «Por lo que había dicho ante la comisión de Diputados le abrían un sumario.», sin el sobre ni ‹sin el nombre›.
- Agosto, la Armada: sale ‹Dejó vencer el plazo del descargo.›.
- Dom 9/8: sale ‹a Malena, Tampoco. Esto es de él.›.
- Jue 13/8: sale H-41 y entra la carbónica. Medina ya no alza el rótulo. Salen el desenvolver de las hojas y el ‹paño de cocina› del acta. Salen ‹Lo que le dijo la doctora Etchart› y ‹La constancia no se publica›.
- Salen enteras la nota de Malena del 13/8 noche y la llamada del sáb 29/8.
- Mié 26/8 (el defensor, el enlace de la nota del 13): queda «Ya me mandó a pedir que vaya. Le mandé la nota.», sin día ni defensor.
- Las cuatro primeras eran de v14; el resto sale con v15.
- Glosario: entran ‹la carbónica (de 1997)› o «copia carbónica», «papel cebolla» y «C.C. P. Freire» (grafía de la carbónica).

**A-3. Quién sabe qué.**
- Lucía ya no aprende de Kreimer, en cap-35, lo de la piedra a Raúl, la elección del Centro ni el informe en rojo.
- Pedro aprende en cap-35, el jue 13/8, el contenido del sobre: el litio, R. E. sin acceso, H-9 al archivo y el precio («la tenencia del material de la Armada se informará como del Centro»).
- Pedro ya no ve la fotocopia de 2003 ni oye de Lucía que pidió la sesión con testigos ni ‹Te van a decir que no.›.
- Comprobé `capitulos/cap-37.md`, `cap-38.md` y `cap-99.md`: ninguno pone en boca o en cabeza de Lucía lo de Kreimer y 1997, ni da por vista la fotocopia de Pedro.

**A-4. Cap-37 pierde un referente: ‹las declaraciones del 13 de agosto›.** La retractación de cap-37 dice que ‹las declaraciones del 13 de agosto› ‹obedecieron a un estado de agotamiento y confusión, del que la firmante se encuentra recuperada›. Su apoyo era la nota de Malena del 13/8, la que publica el testimonio de Lucía según el recordatorio de la ficha de cap-37. Esa nota sale en v15, y en página Lucía declara el sábado 25 de julio. El 13 de agosto es el día de Pedro en Mar del Plata. Un lector de cap-37 no encuentra qué dijo Lucía el 13 de agosto. Es corrección de cap-37, no de este capítulo, porque la salida de la nota la manda la ficha. Sugerencia para `informes/pendientes.md`: en cap-37, ‹las declaraciones del 25 de julio› o ‹sus declaraciones de julio›. Es NOTA, no AJUSTA, que el ‹—Un cronómetro que no sea el mío› de cap-37 pierda el eco de la llamada que salió: se lee solo.

**A-5. Cap-99 y P-070: los testimonios publicados ya no están en página.** Cap-99 dice que la nota de Windhoek salió ‹de los testimonios que había publicado una periodista argentina›, con ‹a bay in fog and an island of stone›. Antes de v15, la bahía y la isla salían en página en la nota de Malena del 13/8. Ahora solo están en cap-99, porque cap-33 tiene la señora que cantaba, sin bahía ni isla. No es contradicción: cap-99 se sostiene solo y P-070 sigue sembrada en cap-33. Pero RV-11 pierde una visibilidad (P-009, progreso), y la publicación de Malena pasa a fuera de página. Si se quiere recuperar, alcanza con media oración en la sección de Pedro (por ejemplo, en el auto: que la nota con las voces de la playa ya había salido). Si no, ajustar las notas de P-070 y P-009 en el ledger.

## 4. NOTAS (no bloquean)

- **«Le mandé la nota.»** (la Base): ya no hay en el capítulo una nota de Malena a la que referirse. Se entiende como ‹mi artículo›, y «verlo» se entiende por los almuerzos de los viernes con el padrino (cap-20). Si se quiere que la frase no tenga artículo definido sin antecedente, ‹Le mandé lo que publiqué›.
- **«el número de la causa que le había leído la secretaria»** (ancla de P-505): al salir ‹La secretaria lo leyó de una hoja…›, la página dice solo «Era la secretaría del juzgado federal». Se entiende, pero en el galpón hay un «secretario», y por un momento puede parecer la misma persona. No se toca, porque es ancla.
- **La memoria** aparece sin que se la saque («Puso la memoria al lado de la planilla.»). La ficha lo permite (‹aparece cuando la saca, sin historia›), y la planilla vuelve de las manos de Gastón, con la memoria entre las hojas desde cap-12.
- **Manos:** «Pedro apoyó la mano de la férula sobre su propio nombre.» La foto de cap-34 pedía descanso del motivo desde cap-35. Es un solo gesto y carga.
- Siguen las de v13: «anotando al margen» y la cuota devuelta a «otro».

BLOQUEANTES: 0
AJUSTA: 5
