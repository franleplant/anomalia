# cap-17 v37: cambios (escritor, modo 2)

REESCRITURA JUSTIFICADA: compresión de Capilla pedida por el lector de thriller y aprobada por Fran

Motivo: `informes/lectura-completa-thriller-v9.md`, «Qué tramo se arrastra» 1 y «Dónde lo dejaría» 1: el capítulo más lento del libro, sobre todo la llegada; «juntaría la vitrina y la primera ronda en una escena». Base: `capitulos/cap-17.md` (2.097 palabras). Resultado: 1.399 palabras, sin cortes de escena (`* * *`): una sola línea que va de la vitrina a la casa, el hostal y el cerro, con el tiempo dicho en media frase al abrir cada tramo («A media tarde», «En la pieza del hostal», «A las diez de la noche»).

Nota de método: el capítulo se rehízo de una vez con Write sobre la copia, y después se ajustó pasaje por pasaje; todo lo que queda es texto del canónico, recortado, salvo las costuras listadas abajo.

## Qué se fue
1. La llegada: el dorso de la mano en el vidrio frío; «Ya había medido el aire de la sala»; la campera de *jean* de Ismael.
2. El intercambio «—La piedra está viva, hermanos… Lo dice la física.» / «Lo dice un termómetro, en una sola medición» (el pasaje que cita el lector de thriller).
3. «Lo que trajeron los submarinos… La nave.» y «Para una nave, 3 grados es poco» (la creencia de la nave ya está sembrada en cap-08; el escepticismo de Lucía queda en «Que veintidós personas me hablaron de una señora»).
4. La nota «I. retira los dedos: queda quieto, ojos abiertos. Segundos» y «habló de la frecuencia del Umbral»: el gesto queda en la narración («se quedó unos segundos quieto, con los ojos abiertos»).
5. La campera de Central de Julián, las uñas de Nadia, «—Eso, Nadi. Es lo que dije.», el diálogo «¿Cuánto tiempo estuvo afuera?» (Nadia ya lo contó por correo en cap-15).
6. «Pase, hermano… La casa está abierta.»; los dos muchachos que cierran la fila; el chicle escupido en un papel.
7. En la subida: el guía, el frío por las suelas, el mantra en una lengua desconocida, el «Subimos» en párrafo aparte (va pegado al pedido), la nota «F. deja mochila, a un paso» (queda el acto, ancla de P-054).
8. En la ronda: «Frío. No me siento las manos» / «Antes. ¿Qué vio?», «¿Dónde?», «¿Cuál?» del primero que vuelve (su testimonio va en una sola réplica); la del gorro rojo que suelta la muñeca; Nadia sacando mantas.
9. Después: «Juli, ponete los guantes»; la piel gris en el haz rojo; «Alguien se puso a llorar, y alguien dijo gracias»; «¿Cuántos? / Todos los que me contestaron»; el diálogo de Julián en la piedra («Ahora está en un papel»); el «¿Usted? / Yo.» del pedido del foco.
10. La cuenta personal de Lucía se queda con la noche de noviembre de 1997, «casi un día» y «unas horas»; sale «de las que su padre había anotado en el papel del cronómetro y que ella había tomado por ausencias» (cap-19 vuelve a la noche de 1997).

## Costuras (nuevas o retocadas)
- «Desde la vereda, Funes miró doblar la *pick-up*.» (en lugar de «En la vereda, Funes miraba la esquina por donde había doblado»).
- «—Ismael buscó a Lucía con la vista—.» une el «Te la mandaron» con el pedido de que diga lo que midió.
- «Nadia volvió llorando, sin ruido, le dijo «Después» a Lucía y fue a tomarles el pulso…».
- «firmó el libro de la confitería del pie del cerro, abajo de veinticinco nombres, y subió con ellos…» (la subida en una oración).
- «Lucía escribió «señora» en la fila de Nadia y sumó las filas…» funde dos párrafos.

## Qué se conserva (anclas y siembras)
Todas las anclas del ledger con siembra en cap-17, palabra por palabra: P-002 (el teléfono a la altura del pecho; «El americano bajó el teléfono…»), P-029 (las tres), P-036 («Les pedimos ángeles y nos mandaron una madre.», «no inventa: lo que ve el que tiene más fuerte»), P-044 (Laboratorio 2, «porque estaba tibia», «El termómetro marcaba 3 grados sobre el aire de la sala.»), P-054 (la culata y el cierre; la mochila «a un paso»; el perímetro), P-099 («Yo le tomo el pulso a todo el mundo, doctora.», «Está bien, doctora.»), P-174 («Era la cifra más baja de la planilla, medida lejos del mar.», «Capilla: ¿13?»), P-511 («Es mi mamá.», «Era tu mamá, hijo. Te la mandaron.»). También las de progreso que el ledger cita: «Pregunto por la piedra», «Buenas tardes —dijo, con cada sílaba entera», «Un turista, maestro», «Volvió bradicárdico. Eso no lo dice el video.», «Que veamos a sus ángeles.», «Dio vuelta la mano y la piedra cayó en la cajita abierta a sus pies, sobre el terciopelo.», «Esta vez la vimos todos —dijo, más bajo.», «se cruza sin guantes» (P-028).
Lo que cap-19 retoma: «el jueves» (fecha de llegada), el hostal y la pesa, «Si se mete en la ronda, la saco yo», «Juli», la mujer del gorro rojo al lado de Ismael, la quietud de la ronda (el vapor como lo único que se mueve), la noche de noviembre de 1997, el pedido del foco para el sábado, Funes como el de la guardia (primera aparición: se conserva su presentación por Nadia).
`python3 herramientas/consulta.py siembras-version cap-17 37` → `{"perdidas":[]}`.

## Lo que no se atendió
- La explicación de Julián no dice en voz alta que el costo se reparte: lo descubre Lucía con la planilla (R10), como en el canónico; agregarlo a Julián adelantaría la cuenta.
- Cambio medido por difflib sobre palabras: ~28 % (el texto que queda es casi todo del canónico); la línea de REESCRITURA va igual por indicación de la tarea.
