# Plan de refinado · Vuelta 6 (sobre manuscrito-v7)

**Arquitecto, 2026-12-05.** Sale de `informes/refinado/libro-entero-v7.md` (2 GRAVES, 8 MENORES) y del pedido de Fran («se tiene que entender lo que decimos»; el procedimiento no se excede). Decisión de diseño en `decisiones.md` (2026-12-05, «Vuelta 6»). `biblia/sistema.md` ya está actualizado (§3 escala común, §6 «Lo que esto vuelve inevitable», filas de la cascada y de la liberación, §10.6), y también `escaleta/plan-general.md` §21.5 y las fichas de cap-29 y cap-37.

**Cambio de estrategia.** Las cuentas sobrevivieron tres vueltas porque cada arreglo agregaba una precisión que después había que justificar. Esta vuelta hace lo contrario: **ninguna decisión depende de que la cuenta sea exacta**. Donde Lucía no midió, lo dice, y lo que hace aceptable el riesgo es una salvaguarda que funciona aunque la cuenta falle (la regla de Nadia en la playa, el trato de Nadia en el pabellón). Salen cifras, no entran.

**Balance estimado.** Unas −60 palabras. Salen cifras: «cuento diez», el «una hora y cuarenta» como estimación, «unas noventa», «un mes», «le pongo dos», «hasta cuatro veces», «el cuatro que me dio la cámara», «de tres a once días», «más cerca de tres», «los once»; en cap-29, el cuatro y la división. Entran: dos réplicas cortas en cap-33 (la medición y la regla que no se afloja) y una oración de orden de magnitud en cap-37.

**Cómo se usa (escritor, modo 3, sin juez).**
- Un ítem numerado por cambio. Cada capítulo sale en una versión nueva (`libro.py nueva-version`).
- Las citas entre « » están copiadas de `capitulos/ID.md` y cotejadas con grep (una sola aparición cada una). «→» separa el texto actual del propuesto. Lo que no se nombra no se toca.
- La frase propuesta se puede ajustar para que suene a la escena, **sin agregar cifras, información ni largo**.
- **Anclas.** Ningún ítem toca una frase de la columna de anclas de `ledger.md` (cotejado: las de P-001, P-071, P-112, P-170, P-515 y P-029 quedan intactas). Donde un cambio mueve una cita de pago o de progreso, se dice al final del ítem.
- **Orden.** cap-29 antes que cap-37 (el cuatro sale primero de donde nace); cap-33 antes que cap-37 (el peor caso y la medición, antes del pabellón). Los demás, en cualquier orden. cap-38 y cap-99 no se tocan.

---

## Decisiones de diseño

1. **La guardia, con el peor caso (G2).** Lucía no rebaja nada antes de medir: cuenta con lo peor que sabe, el patrón de mayo (un kilo, un minuto, veinticinco; una tonelada con la mano en el casco, lo mismo). Diez minutos de mano, **unas cuatro horas**. «Despierto, menos» queda como esperanza, sin cifra. Nadia acepta los turnos con ese peor caso: sus condiciones (suero tibio, cartón, el que tiembla no entra, el que volvió no entra dos veces) ya están en página y ahora pesan más. El primer regreso (Lucía, 22.34.20 → 00.14, en la planilla de Gastón, sin tocar) **mide menos de la mitad**: Lucía lo lee como que el casco despertó, y Nadia no afloja su regla. La medición corrige a favor; la estimación no «acierta».
2. **El pabellón, en órdenes de magnitud (G1).** El cuatro de cap-29 sale de la página: en cap-29 Lucía tacha el diez y no pone otro número, porque su único dato son las cinco horas de una sola mano. En cap-37 conserva lo que tiene antecedente legible (cinco horas por noche vista, de la cámara, «y me sobra»; la séptima parte de Ismael) y dice el resto como lo que es: **meses de noches; sola, semanas; dormido, más, y cuánto más no lo midió; en la cadena, días, y más de una semana si sigue dormido.** Lo que hace aceptable la orden de empezar es el trato de Nadia, ya en página, que funciona con cualquier duración: una noche en el pabellón, a la mañana el que siga ido va al hospital con sonda, y ella con él, **lo que dure**. El resultado de cap-38 (diez días y once horas) cae en «más de una semana» y no confirma ninguna cifra exacta.
3. **Lo que no cambia.** Cap-22 (anclas de P-515: el diez, «El divisor no lo había medido nadie», «2 h / 5 h») y cap-23 («¿÷10? ¿menos despierto?»): son el error que Lucía comete y anota, y siguen siendo el pago de P-515 en cap-29. La prueba del kilo de cap-37 (dos minutos y medio dormido; «Uno cuarenta»; «No mide lo que voy a pedir: mide cuánto despertó») queda: es un umbral, no una proyección. Cap-38 («Diez días y once horas», «once días»), el epígrafe de cap-99 («10 días 11 h», «de 6 a 10 h») y el año con margen de cap-99 quedan.

**MENORES.** Se aplican M1 (cap-01, cap-05, como cortes), M3 (cap-31, solo el corte), M4 (cap-33), M5 (cap-31), M6 (cap-34), M7 (cap-27) y M8 (cap-26). Se rechazan M2 y la reordenación de M3. Rechazos al final.

---

## cap-01 «El lote»

1. **El perfil, sin explicar dos veces** (M1, corte). «Lanzó un perfil en profundidad: el haz iba a ir comiendo la inclusión y midiendo el iridio a cada profundidad. Iba a tardar.» → «Lanzó un perfil en profundidad, que iba a tardar.» Lo que hace el perfil lo dice dos párrafos después «En la pantalla, el perfil empezó a bajar por la inclusión.», que no se toca.

No tocar: «Sumó por separado la señal de cada isótopo a lo largo del perfil y dividió el total de 191 por el de 193. Le dio 0,731.» y «Este venía en capas…» (anclas de P-001), «El litio no estaba.» (ancla de P-112), la lapicera que tiembla.

## cap-05 «La física de los marcianos»

1. **La bomba, una sola vez** (M1, corte). «El domingo 3 a la noche, ya con la bomba de vacío. La pidieron el miércoles a la mañana, por un ruido en el rodamiento. La mandaron a mantenimiento y vuelve el sábado 2.» → «El domingo 3 a la noche, cuando vuelva la bomba de vacío. La pidieron el miércoles a la mañana, por un ruido en el rodamiento.»

La oración del rodamiento queda literal: es la siembra de RV-05 que paga cap-25. Cap-07 («La bomba volvió el sábado.») sigue cubriendo el regreso. No tocar: «—La quiero en la misma corrida que S-114…», «Y delante de alguien.», «¿Y cómo la mido sin mirarla?».

## cap-26 «La mesa larga»

1. **Quién baja del bote** (M8). «escrita en el bote, antes de bajar.» → «escrita en el bote, antes de que Dalldorf bajara.»

El encabezado del epígrafe de cap-29 («6 de julio. En el bote, antes de bajar.») no se toca: con esta línea se lee como la bajada del que escribe, mientras Brandt ya está en el agua. No tocar: «Hablaba de un muchacho argentino con un farol, metido en el agua.»

## cap-27 «El último té»

1. **Malena por lo que hace** (M7, corte). «Malena, la hija de Pedro, el marino, bajó el teléfono» → «Malena bajó el teléfono»

El parentesco queda donde pesa: «decía mayo de 1996, y después «Freire», el apellido del marino» y «—El chofer del 96 era su padre de usted —dijo, sin mirarla—.», que no se tocan.

## cap-29 «La taza»

1. **El diez tachado, sin otro número** (G1). «Tachó el diez y puso un cuatro. Veinte dividido cuatro daba las cinco horas que había pagado. El cuatro no lo había medido: lo sacaba de esas cinco horas.» → «Tachó el diez y no puso otro número. Para saber cuánto menos dividía tenía solo esas cinco horas, y eran de una sola mano.»

Mueve la cita de pago de P-515 (no su ancla, que está en cap-22 y cap-23): el renglón «2 h / 5 h. ¿÷10? ¿menos despierto?» se cierra tachando el diez; la columna de pago de la fila dice hoy «÷4»; continuidad la actualiza. No tocar: «El renglón de la galería decía «2 h / 5 h. ¿÷10? ¿menos despierto?».», «Ahora sospechaba que al núcleo lo tocaban mucho menos: estaba menos despierto y dividía menos.», «Cuánto aguanta una mano», «—Lo de abajo está poco despierto —dijo—. Me cobró cinco horas por una mano.», «le mostró las dos filas y el renglón tachado».

## cap-31 «Las mantas»

1. **Un gesto menos en la mesa** (M3, corte). Sale entero el párrafo «Lucía arrimó la planilla al teléfono, hasta que el borde del papel tocó la pantalla.» A «Acá hay dos horas al margen… los dos relojes la cuentan igual.» le sigue «—Pfister escribe *Aufhebung der Trägheit* —dijo Dekker—.» sin cambios.
2. **La condición de la voladura, la de Olaciregui** (M5). «y las cargas son para cuando el casco quede a la vista.» → «y las cargas son para si no pueden hundir el casco.»

Repite la condición que Olaciregui acaba de dar en cap-30 («El miércoles a la noche hundimos el casco. Si no se puede, cerramos la galería con lo que haya adentro.»), que no se toca. No tocar: «Olaciregui va a estar acá abajo, dando órdenes, con trescientas personas y una cámara enfrente. Él es el seguro.», la lectura de Richter, «Es palabra de Pfister.», el «¿boyas?».

## cap-33 «La guardia»

1. **El peor caso** (G2). «—Una hora y cuarenta. El patrón es el de mayo: un kilo, un minuto, veinticinco. El casco pesa mil veces más, y eso cobra diez veces más; pero calculo que con la mano en el casco todo cobra la décima parte. Queda igual: una tonelada, un minuto, veinticinco. Despierto, menos; cuento diez, por las dudas. Diez minutos de mano, una hora y cuarenta. La primera que vuelve la confirma.» → «—Cuento lo peor que sé. El patrón es el de mayo: un kilo, un minuto, veinticinco. El casco pesa mil veces más, y eso cobra diez veces más; pero con la mano en el casco todo cobra la décima parte. Queda igual: una tonelada, un minuto, veinticinco. Diez minutos de mano, unas cuatro horas. Despierto, menos; cuánto, lo dice el primero que vuelva.»

   Sigue «—Todo ese tiempo mojados hasta la cintura, acostados en la nieve, sin temblar —dijo Nadia…» y todo el intercambio de Nadia sin cambios: ahora acepta con el peor caso a la vista.
2. **La medición corrige a favor** (G2). «—Las doce y catorce —dijo—. Te fuiste lo que dijiste.» → «—Las doce y catorce —dijo—. Una hora cuarenta. Menos de la mitad de lo que dijiste.» Y a continuación, dos párrafos nuevos antes de «La letra de Gastón llenaba la hoja…»: «—Despertó —dijo Lucía.» / «—Igual nadie entra dos veces —dijo Nadia.»

   La hora de salida («22.34.20 L. E. sale. O. D. entra») y la de vuelta quedan como están: la cifra la da la planilla de Gastón, no la estimación.
3. **Wade, sin el accidente** (M4, corte). Sale «Contra el tambor, el americano había tirado a un cable, y un cable cortado pasaba por accidente de obra; un peregrino golpeado delante de ese teléfono, no.» A «Malena seguía filmando desde el borde del bosque.» le sigue «A Wade Meridian le convenía esperar: si el relevo se rompía solo antes del alba, el casco volvía al agua, al lado de sus lanchas.» sin cambios.

Pagos: P-170 se sigue cobrando con «un kilo, un minuto, veinticinco» (ancla en cap-09, intacta). P-514 (se despierta con el uso) gana un progreso en «—Despertó —dijo Lucía.»; continuidad lo asienta. No tocar: «Diez minutos por mano. Es lo que aguanta el cuerpo en el agua.», «—El que tiembla no entra —dijo Nadia—. Y el que volvió no entra dos veces.», «Así me quedo sin gente antes del alba.», los cinco pasos y la piedra blanca (P-071), «Kp 2. Noche de sobra quieta», «Él es el seguro», «A ella le faltan ocho minutos».

## cap-34 «El alba»

1. **Quién sostiene en la lancha** (M6). «—¡Dos por viaje! —gritó Lucía—. ¡Dos y uno que sostenga!» → «—¡Dos por viaje! —gritó Lucía—. ¡Y uno que los sostenga en la lancha!»

No tocar: «—Lo relevo.» / «—Todavía no.», «Las piedras las tiene él, y algunas las ve solo él», «La teniente arrancó con dos ausentes y un peregrino abrazado a los dos.», los cuarenta y un minutos, el reloj parado.

## cap-37 «La puerta del pabellón»

1. **Lo que pide, sin cifra inventada** (G1). «Lo que pido son unas noventa noches: las primeras de papá, un mes de cuaderno; la tarde de la comisión; y la chica entera, que en el protocolo está meses: le pongo dos. Sola, semanas. Dormido del todo, como puede estar ahora, hasta cuatro veces eso: el cuatro que me dio la cámara. Me mata.» → «Lo que pido son meses de noches: las primeras de papá, la tarde de la comisión y la chica entera. Sola, con el casco despierto, semanas. Dormido, como puede estar ahora, más, y cuánto más no lo medí nunca. Me mata.»

   Queda la primera mitad de la réplica: «—En la cámara vi una noche de papá y la última del alemán que se murió ahí, y paré una gota: cinco horas, con el casco despierto. Cuento cinco por cada noche que se ve, y me sobra.»
2. **La cadena, en orden de magnitud** (G1). «Si con ciento ochenta se sostiene, a mí me tocan de tres a once días, y a cada uno de ellos, horas. Cuanto más lo miren antes, más cerca de tres.» → «Si con ciento ochenta se sostiene, a mí me tocan días, y a cada uno de ellos, horas. Si sigue dormido, más de una semana. Cuanto más lo miren antes, menos.»
3. **El trato sostiene la decisión** (G1). En «Acá nos dan una noche: a la mañana, el que siga ido va al hospital, con sonda, y yo con él, aunque sean los once.» → «… y yo con él, lo que dure.»

   Con eso la pregunta de Nadia («¿Inmóvil cuántos días? —dijo Nadia—. Al tercero ya no alcanza con suero.», que no se toca) tiene respuesta que no depende de la cuenta: la sonda del hospital.

Continuidad actualiza las citas de progreso y pago de P-029 y P-515 en `ledger.md` (salen «unas noventa noches», «hasta cuatro veces», «de tres a once días»), la nota de cierre de cap-37 y las filas de `quien-sabe-que.md` de Nadia y Pedro sobre la cuenta. No tocar: «—En Capilla éramos veinticuatro —dijo Nadia.», «Y Ismael, que era el foco, pagó más o menos la séptima parte.», la lista de Nadia («una ambulancia en la vereda»), «Y el que tiembla no entra.», la prueba del kilo entera («dormido, calculo la décima parte, dos minutos y medio. Si ya despertó, tiene que dar menos. No mide lo que voy a pedir: mide cuánto despertó.», «Si pasa de dos y medio, volvemos el sábado que viene.», «Uno cuarenta», «El reparto entre ciento ochenta no lo midió nadie.»), el ancla de P-520, el pedido en voz alta junto al casco.

---

## Rechazados del informe

- **M2, cap-33 (los cinco pasos como apuesta)**: la página ya muestra el margen (la gotera siguió cayendo pasados los seis; ella se queda en cinco) y el plan de emergencia (Tomás a un brazo de Malena). Agregar duda en la boca de Lucía suma una frase a una escena que ya tiene la suya, y el pedido de esta vuelta es sacar cálculo, no comentarlo.
- **M3, la reordenación de la lectura de Richter (cap-31)**: las líneas que repasa son pagos (P-032, P-033, P-175, P-179) y la consigna de esta vuelta es cortar, no mover. Se aplica solo el corte del gesto de la planilla.
- **G1, cap-22**: no cambia. «Lo que había costado Capilla…», «El divisor no lo había medido nadie.» y «2 h / 5 h» son anclas de P-515 y son el error de Lucía; la página ya dice que el diez era una estimación.
- **G1, cap-38 y cap-99**: no cambian. «Diez días y once horas» es un resultado, no una confirmación; cap-37 ya no da un rango que tenga que acertar. El epígrafe de cap-99 queda.

CAPITULOS: cap-01, cap-05, cap-26, cap-27, cap-29, cap-31, cap-33, cap-34, cap-37
