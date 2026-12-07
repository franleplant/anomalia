# Plan de refinado · Vuelta 11 (sobre manuscrito-v13)

**Arquitecto, 2026-12-07.** Sale de las tres lecturas del libro entero sobre v13: `informes/lectura-completa-thriller-v13.md` (8/10, PASA), `informes/lectura-completa-fluidez-v13.md` (FLUIDEZ 8, AVANCE 8) y `informes/refinado/libro-entero-v13.md` (Codex, 3 GRAVES, 10 MENORES). La decisión de diseño está en `decisiones.md` (2026-12-07, «Vuelta 11»). `biblia/sistema.md` §3 ya está actualizado («En página, una sola formulación» y el techo de Nadia), y también la fila del epígrafe de cap-16 en `biblia/revelaciones.md`.

**Qué es esta vuelta.** Es una vuelta corta y de bisturí. Las tres lecturas coinciden en una sola cosa grande: la regla del casco dormido. Todo lo demás son cortes y algún cambio de una línea. Salen cifras y repeticiones, y no entra ninguna escena.

**Balance estimado.** Unas −300 palabras. Entran cuatro frases nuevas: el techo de Nadia (cap-37), el origen del diez (cap-29, en lugar de dos oraciones), la fecha del ahumadero (cap-15, dos palabras) y la línea del chofer (cap-21).

**Cómo se usa (escritor, modo 3, sin juez).**
- Un ítem numerado por cambio. Cada capítulo sale en una versión nueva (`libro.py nueva-version`).
- Las citas entre « » están copiadas de `capitulos/ID.md` y cotejadas con grep: cada una aparece una sola vez. «→» separa el texto actual del propuesto. Lo que no se nombra no se toca.
- La frase propuesta se puede ajustar para que suene a la escena, **sin agregar cifras, información ni largo**. Ninguna adición pasa de una oración.
- **Anclas.** Ningún ítem toca una frase de la columna de anclas de `ledger.md`. Quedan intactas, entre otras, las de P-001, P-007, P-029, P-070 («una chica sin pelo que decía nombres»), P-071, P-097, P-170, P-503, P-514, P-515 y P-520. La única excepción es el epígrafe de cap-16 (ancla de P-017), que se cambia a propósito y se trata aparte. Cuando un cambio mueve una cita de pago o de progreso, se dice al final del ítem para que continuidad la actualice.
- **Orden.** cap-29 va antes que cap-33, y cap-33 antes que cap-37: el diez se explica donde se tacha, el peor caso se dice en la playa y el pabellón lo repite. cap-08 no se toca y cap-10 se alinea con él. Los demás capítulos van en cualquier orden. El epígrafe de cap-16 lo cambia el epigrafista en `epigrafes/parte-3.md`; no es un capítulo de `capitulos/`.

---

## Decisiones de diseño

1. **El casco dormido, una sola formulación (las tres lecturas; G03 y G02 de Codex).** Hoy cap-33 dice «Para el casco dormido cuento lo mismo» y cap-37 dice «la misma quietud cobra la décima parte si está dormido». En el fondo del diseño las dos frases cierran: es la compensación de masa y pieza de `sistema.md` §3 (una tonelada con el casco cuesta lo mismo que un kilo con la astilla). Pero el lector no tiene esa compensación, y lo que lee es una contradicción. Además, la «décima parte» suena al diez que Lucía tachó en cap-29. **Formulación única en página, como estimación de Lucía y sin cifras nuevas: con la mano en el casco dormido, cuenta lo mismo que la astilla en mayo; despierto, menos.** En la playa vale para diez minutos de mano (unas cuatro horas, el peor caso). En el pabellón vale para el kilo: el peor caso serían veinticinco minutos. Los **2 min 30 s** dejan de ser una cuenta de Lucía: son el **techo que pone Nadia** para esa noche, y lo dice ella. La cronología ya se lo atribuía, y ahora la página también. «Uno cuarenta» queda muy por debajo de los dos topes y prueba que el casco despertó. Lo que sostiene las dos decisiones no cambia: el peor caso dicho en voz alta, las reglas de Nadia en la playa y su trato en el pabellón (vuelta 6). En cap-29, el diez tachado dice de dónde salía (la piedra del Umbral), así queda claro que no es una propiedad del casco.
2. **Qué oyó Lucía el 3 de mayo (G01).** La oyó. Cap-07 («Había una chica pelada. Decía nombres. Ana Levín, Breslau.») y cap-08 («después el que mira da un paso y se oye todo») quedan como están, porque sostienen P-007. Se corrige cap-10: aquella noche la oyó de lejos y de perfil, y en el supermercado la tiene de frente, cuenta los pares y hay un segundo testigo.
3. **La plantilla de salida (fluidez).** El orden completo de los sentidos queda solo en cap-08, que es la primera vez, y en cap-22, por la gotera. En cap-09, cap-10, cap-19 y cap-33 se sale con un solo sentido. La «pizarra que no moja» queda solo en cap-08.
4. **La muchacha en la Parte Cinco (thriller).** Antes del pabellón, el lector la *ve* una sola vez en la Parte Cinco: en la visión de Lucía en la playa. Esa visión pierde la imagen (la cabeza rapada, el cartón, el vapor) y se queda con una voz que dice nombres a un brazo de distancia. También sale la frase de «algo que no tiene ojos le toma nota», que repite el «alguien me lee». Los testimonios de la playa quedan: el párrafo de «una chica sin pelo que decía nombres» es ancla de P-070, y la línea de Funes es cita de P-054. La sesión de cap-37 recupera la imagen entera, desde adentro.
5. **Los cierres después de la playa (thriller, fluidez).** Se poda sin sacar escenas, porque cada una cierra una relación con nombre y paga algo. En el montaje de septiembre de cap-37 salen tres frases. El almuerzo del domingo 11 queda en una oración más las dos anclas de P-097. En cap-38 sale la anticipación del nombre con chasquidos de la apertura; la escena de Rosa en Los Tilos queda, porque lleva citas de P-010 y P-133. En cap-99 salen «Até esos cabos en octubre.» y el intercambio de noviembre. La línea de las coordenadas y la del pasajero quedan, porque son pagos de P-046 y P-045 y el lector las necesita para leer «26°38′S».
6. **El epígrafe de cap-16 (thriller).** Pasa a «el C.N.», sin apellido. El ledger lo permite: lo que siembra P-017 es que Pedro fue el chofer del té con el anciano, no el nombre del jefe. El nombre llega en la página, por Pedro («El té lo tomaba con Olaciregui, su jefe de entonces.»). La segunda línea del epígrafe ya dice «El C.N. entró…».

**MENORES de Codex.** Se aplican M03 (cap-09), M05 (cap-15, cap-21), M08 (cap-33), M09 (cap-37) y M10 (cap-33). Se rechazan M01, M02, M04, M06 y M07; las razones están al final. **Frases opacas de fluidez** que se resuelven en una línea: «En Silesia no tenía base» (cap-26), «Para la muchacha pasa un nombre.» (cap-37) y el radio de cinco pasos (cap-33).

---

## cap-09 «En un parte no se redondea»

1. **El antecedente equivocado** (M03, corte). «Si cobra por tocarla, cobra poco. Usted, en mi cocina, se fue un minuto.» → «Si cobra por tocarla, cobra poco.»
   El minuto de la cocina fue con un pedido (el termómetro) y no sirve de blanco. Lucía todavía no sabe del minuto del Puerto (lo sabe en cap-17).
2. **Dónde va la astilla** (M03). «le apoyó la palma con la astilla y el paquete se clavó en el aire» → «le apoyó encima la palma, con la astilla entre la mano y el paquete, y el paquete se clavó en el aire»
   Repite la forma de cap-29 («con la astilla entre la mano y el paquete»).
3. **Salida con un sentido** (plantilla). «El ruido de la estufa se le fue primero; la cara de Lucía, enfrente, tardó un poco más.» → «La cara de Lucía, enfrente, se le borró.»

No tocar: «Es un patrón: un kilo, un minuto, veinticinco.» y «En un parte no se redondea.» (anclas de P-170), el cuatro corregido, «Yo a él no lo conocí antes de que fuera mi padre», la experiencia del fósforo.

## cap-10 «Se procede»

1. **Lo que oyó en mayo** (G01). «Lucía la vio mover los labios la noche del tres, en el laboratorio, sin oírla. Ahora la oye.» → «La noche del tres, en el laboratorio, la había oído de lejos y de perfil. Ahora la tiene de frente.»
   Lo que sigue («La voz es baja y no se apura… Lucía cuenta: cuatro nombres, cuatro números.») no se toca.
2. **Salida con un sentido** (plantilla). «El ruido de la avenida se fue primero, como un motor que se aleja. La luz de la playa tardó un poco más. Lo último que quedó de este lado fue la mano de él en la muñeca, cerrada y caliente.» → «De este lado le quedó solo la mano de él en la muñeca, cerrada y caliente.»
   La mano es la regla del capítulo (la piel al soltar) y se queda.

No tocar: «—¿Quién es la femenina?», «Él la tenía agarrada, piel con piel, cuando ella soltó.», «La chica pelada, la de los nombres. Él vio la misma.».

## cap-12 «Ocho kilos»

1. **La pizarra, una sola vez** (corte). Sale «La piedra tenía en la mano la humedad de una pizarra que no moja.» La frase anterior («…pidió que se parara lo que salía del disco, eso solo.») sigue con «El traqueteo se cortó de un golpe, sin bajar…».

No tocar: el contador en cero, «×8 masa: ×2. ¿∛?», las anclas de P-023, P-058, P-080, P-107, P-173, P-174, P-175, P-510 y P-522.

## cap-15 «Vos, pelá»

1. **La fecha en el ahumadero** (M05). «Lucía había vuelto de la costa el miércoles a la tarde» → «Lucía había vuelto de la costa el miércoles 3 de junio, a la tarde»

Es la fecha de la cronología (fila del mié 3/6/2026) y despega este miércoles del miércoles 27 del accidente.

## cap-16 «El muchacho del auto» (epígrafe, `epigrafes/parte-3.md`)

1. **Sin el apellido** (thriller). «> 5.5.96. Acompañé al C.N. Olaciregui a tomar el té con un anciano en Villa La Angostura. No me dejaron entrar.» → «> 5.5.96. Acompañé al C.N. a tomar el té con un anciano en Villa La Angostura. No me dejaron entrar.»

Lo hace el epigrafista. Es **ancla de P-017** (columna de anclas: «Acompañé al C.N. Olaciregui a tomar el té con un anciano en Villa La Angostura. No me dejaron entrar.»). Continuidad la reemplaza por el texto nuevo. La siembra no cambia: Pedro de chofer, el té, el anciano, la puerta cerrada. `biblia/revelaciones.md` ya está actualizado, y `epigrafes/parte-3-pistas.md` habla de «el C.N.» y no necesita cambios. No tocar la línea del paquete de confitería ni nada del capítulo. El capítulo nombra a Olaciregui en «El té lo tomaba con Olaciregui, su jefe de entonces.».

## cap-19 «La ronda del solsticio»

1. **Salida con un sentido** (plantilla). «Esos dedos fueron lo primero que se borró: el cronómetro le quedó en la mano sin nadie alrededor. La presión de Julián en la muñeca duró un poco más, y cuando se fue, se llevó la muñeca.» → «Cuando la presión de Julián en la muñeca se fue, se llevó la muñeca.»

No tocar: «Sintió que Julián le apretaba la muñeca… debajo de los dedos de Nadia.», la mano con cal, la mano de Raúl, «lo que le había achacado al mar no era del mar».

## cap-21 «La boca de agua»

1. **Cómo llegó la respuesta** (M05, una oración). Después de «que decía «Voy. Sola. L. E.» en letra de imprenta. Nadie se bajó en la huella.» entra una oración del chofer: «—Me la dio una señora en la terminal de Bariloche —dijo el chofer.» El escritor la ubica antes de «Nadie se bajó en la huella.» si suena mejor.

Explica la precaución sin teléfono y no agrega información nueva: el chofer es el mismo de la carta (cap-14).

## cap-22 «La galería»

1. **La pizarra, una sola vez** (corte). «Estaba liso, sin poro, y parecía mojado sin mojarle la mano.» → «Estaba liso, sin poro.»

No tocar: la salida («El ruido de la gotera se fue alejando… antes que el de las piernas.»: es la que queda entera con cap-08), «*La cascada*, pensó.», las anclas de P-515 («Lo que había costado Capilla…», «El divisor no lo había medido nadie.», «2 h / 5 h») y de P-071.

## cap-26 «La mesa larga»

1. **Frase opaca** (fluidez). «—En Silesia no tenía base —dijo Lucía—.» → «—En Silesia, fuera de la Anomalía, no tenía fundamento —dijo Lucía—.»
   Responde a «Sin fundamento experimental» con la misma palabra. Sigue «Frente a Brasil, sí. Mirarlo cobraba.» sin cambios.

Mueve una cita de progreso de P-008 («En Silesia no tenía base»). Continuidad la actualiza. No tocar: «*Nicht ansehen*», «El objeto no se mira. Sin fundamento experimental; norma de seguridad», «En Silesia daba poco».

## cap-29 «La taza»

1. **De dónde salía el diez** (decisión 1; fluidez). «Dos horas era lo que había previsto para el casco: lo de Capilla, más caro en el Brazo porque allá la Anomalía era menos profunda, y dividido por diez porque lo creía tan despierto como la piedra del Umbral. Cinco, lo que tardó de verdad en volver.» → «El diez lo había sacado de la piedra del Umbral, que tocaban cada semana.»
   La cuenta ya está en cap-22 (ancla) y el renglón citado justo antes la resume («2 h / 5 h. ¿÷10? ¿menos despierto?»). Queda dicho que el diez es de la piedra y no del casco.

No tocar: «El renglón decía «2 h / 5 h. ¿÷10? ¿menos despierto?».», «Si cada pieza se despertaba con su propio uso, el casco y la piedra no tenían por qué estar igual de despiertos.», «Tachó el diez, que no lo había medido nadie, y no puso otro número.», «Cuánto aguanta una mano», «Lo de abajo está despierto, pero menos que la piedra de Capilla», «Desde que apoyé la mano hasta que volví pasaron cinco horas.» (pago de P-515).

## cap-33 «La guardia»

1. **El peor caso, en la formulación única** (decisión 1). «Para el casco dormido cuento lo mismo.» → «Con la mano en el casco dormido, cuento lo mismo que la astilla.»
   La réplica queda así: «—Cuento lo peor que sé. El patrón es el de mayo: un kilo, un minuto, veinticinco minutos de ausencia. Con la mano en el casco dormido, cuento lo mismo que la astilla. Diez minutos de mano, unas cuatro horas. Despierto, menos; cuánto, lo dice el primero que vuelva.» Mueve una cita de pago de P-170 (no su ancla, que está en cap-09).
2. **El radio, con margen** (fluidez; M08). «Se quedó a cinco pasos del casco, donde había una piedra blanca de cuarzo, y la eligió de marca.» → «Se quedó a cinco pasos del casco, uno menos por las dudas, donde había una piedra blanca de cuarzo, y la eligió de marca.»
   Mueve una cita de pago de P-071. La piedra blanca a cinco pasos sigue igual.
3. **Sin garantía de alcance** (M08). «puede parar las piedras que vea adentro del radio» → «puede parar las piedras que vea cerca del casco»
   Cuánto alcanza lo confirma el derrumbe en cap-34. Mueve una cita de P-503 (no sus anclas: «Ahí no se sienta nadie.», «Él es el seguro.», «Entonces no hay seguro.»).
4. **La mirada como inferencia** (M10). «Si lo miran, se despierta, y cada turno cobra menos.» → «Si lo miran, creo que se despierta, y cada turno cobra menos.»
5. **Salida con un sentido** (plantilla). «Primero se le fue el calor de la palma. El frío de las piernas tardó un poco más, y el crujido de los fuegos fue lo último en irse.» → «Se le fue el calor de la palma.»
6. **La muchacha, solo voz** (decisión 4). «Está sentada en un piso de tablas, con las rodillas contra el pecho, y las rodillas no son las suyas: son dos huesos debajo de una tela gris, y le duelen de otra manera. Nieva sobre un techo bajo de madera, y por una rendija entra un hilo de nieve que nadie barre. A un brazo, una muchacha rapada, con un cartón colgado del cuello, dice nombres en voz baja. Un apellido, un número, un pueblo, en una lengua que Lucía no sabe, y otro apellido. La que mira con estos ojos sí la sabe. Mueve los labios detrás de cada nombre de la muchacha, y Lucía siente en una boca que no es la suya consonantes que no podría pronunciar. A la muchacha le sale vapor con cada nombre, y entre uno y otro no toma aire.» → «Está sentada en un piso de tablas, con las rodillas contra el pecho, y las rodillas no son las suyas. Nieva sobre un techo bajo de madera. A un brazo, alguien dice nombres en voz baja, y la boca que Lucía tiene puesta los repite sin sonido.»
   Mueve una cita de progreso de P-007 («Una muchacha rapada, con un cartón colgado del cuello…»). El progreso de la Parte Cinco sigue en el testimonio de los que vuelven.
7. **Sin «alguien me lee»** (decisión 4, corte). «Entre una cosa y otra, algo que no tiene ojos le toma nota a ella, de la palma para adentro, lo que piensa y lo que es, como un instrumento que registra sin aguja. Vuelve el piso de tablas. La muchacha dice otro nombre.» → «Vuelve el piso de tablas, y la voz, con otro nombre.»

No tocar: el muchacho del farol (pago de cap-00), «Muchacho con farol, rompiente», «Los demás que habían vuelto contaban otra cosa, todos la misma: una chica sin pelo que decía nombres.» (ancla de P-070), «La del protocolo. La del cartón», «oyó a Nadia decir «la chica de los nombres»» (P-054), las reglas de Nadia («El que tiembla no entra…», «Suero tibio a cada uno…»), «Diez minutos por mano. Es lo que aguanta el cuerpo en el agua.», «Al que mira le cuesta minutos. Al que está en el agua le ahorra horas.», «Él es el seguro», la planilla de Gastón y el primer regreso («—Despertó —dijo Lucía.», «—Igual nadie entra dos veces —dijo Nadia.»).

## cap-37 «La puerta del pabellón»

1. **Montaje de septiembre: la blusa queda para la sesión** (thriller, corte). Sale «Lo había dicho con la blusa planchada.». Queda la oración anterior («En 2003, delante de una comisión interna, Lucía había dicho que los cuadernos de su padre mostraban confusión.»), que es el eco de P-042. La blusa llega nueva en la sesión («Le pica el cuello de la blusa.»). Mueve una cita de pago de P-042 («Lo había dicho con la blusa planchada.»).
2. **Montaje, cortes** (thriller). Sale «Salió de a pie, por el molinete.», y la escena del gerente cierra en «—Ya la tenía —dijo.» (pago de P-502). Sale también «En veinte años, el Centro nunca me citó así. », y la réplica queda: «—Con la coma y todo —dijo Lucía—. Y Bariloche queda adentro. No apelo.» (pago de P-505).
3. **La prueba del kilo, en la formulación única** (decisión 1). «Con la mano en el casco, la misma quietud cobra la décima parte si está dormido: dos minutos y medio de ausencia, desde que suelto. Es una cuenta de partida. Si despertó, tiene que dar menos.» → «Con la mano en el casco dormido, cuento lo mismo que la astilla, como en el lago. Despierto, menos.»
   La réplica queda: «—El kilo de yerba, frenado un minuto. En mayo, con la astilla, ese minuto me costó veinticinco. Con la mano en el casco dormido, cuento lo mismo que la astilla, como en el lago. Despierto, menos. No mide lo que voy a pedir: mide cuánto despertó.»
4. **El techo es de Nadia** (decisión 1; G03). «—Si pasa de dos y medio, volvemos el sábado que viene.» → «—Yo pongo el techo: dos y medio —dijo Nadia—. Si pasa, volvemos el sábado que viene.»
   Así «—Uno cuarenta —dijo Nadia, alto, para las filas—. Menos de dos y medio.», que no se toca, cierra contra un límite dicho, y nadie tiene que hacer la cuenta. Mueve citas de progreso de P-514. Continuidad ajusta la fila de la cronología («Lucía estima que, con el casco dormido, el mismo ensayo le cuesta la décima parte del de mayo» sale).
5. **Dónde dobla la cadena** (M09). «Las cuatro filas se unieron por las puntas en una sola cadena.» → «Las cuatro filas se unieron por las puntas, de cola a cola y de cabeza a cabeza, en una sola cadena.»
   Mueve una cita de P-028.
6. **Frase opaca** (fluidez, corte). «Los pueblos cambian de lengua a mitad de una frase. Para la muchacha pasa un nombre.» → «Los pueblos cambian de lengua a mitad de una frase.»

No tocar: «Sola, con el casco despierto, semanas. Me mata.», «Cuento cinco horas por noche, y es grueso.», «Dormido, como puede estar ahora, más, y cuánto más no lo medí nunca.» (dormido cobra más, igual que en la formulación única), «Y Ismael, que era el foco, pagó más o menos la séptima parte.», «Si sigue dormido, más de una semana.», el trato de Nadia («…el que siga ido va al hospital, con sonda, y yo con él, lo que dure.»), «Ya fuiste a la indagatoria, sabés lo que es.» (P-509), «Caroline se sacó el guante derecho… Facundo apagó la tele.» (P-053), las anclas de P-520, el renglón del poncho en el cuaderno de Raúl, «Veintitrés años se acordó de esa tarde con la voz quebrada. Lo decía bien.», «A Rachela no le sigue ningún pueblo.», «Es schreibt mit», el cierre de la galería y los chasquidos.

## cap-38 «La herencia»

1. **El nombre no se anticipa** (fluidez, corte). Sale «Su padre decía de noche una palabra con chasquidos que Rosa no sabía escribir, y Pedro esperaba oírla en alguna de esas bocas. Nadie la dijo.» Al párrafo de las cruces de Nadia le sigue «Ismael despertó de costado en su colchoneta…».
2. **El almuerzo, en una línea** (thriller). «El domingo 11 Pedro almorzó en Los Tilos con su padre, como antes, y esa vez fueron también Lucía y Malena. Malena llegó última, con el sobre de papel madera lleno de señaladores, y se sentó al lado de él.» → «El domingo 11 Pedro almorzó en Los Tilos con su padre, como antes, y fueron también Lucía y Malena.»
   Siguen sin cambios las dos anclas de P-097: «Rosa sacó el cuaderno de tapa azul de la cartera y la birome verde, y escribió un renglón.» y «Lo tapó con la mano mientras escribía.». «como antes» queda (P-041).

No tocar: «Su padre dijo bajo una palabra con chasquidos, y Rosa cruzó la pieza…» y «Así me llama de noche. La dice desde marzo.» (P-010, P-133), el muro de la Base entero, «Todas. Publicalas.», «Había dormido de corrido.», la caleta («—Es tuya.»), «Diez días y once horas».

## cap-99 «Cien años»

1. **Sin la cuenta de meses** (thriller). «—Le contesté a la namibia en diciembre —dijo Malena, bajo—.» → «—Le contesté a la namibia —dijo Malena, bajo—.»
2. **La coda de fechas** (fluidez, thriller, corte). Sale «Até esos cabos en octubre.», y la réplica de Lucía termina en «Y el casco se lo guardó.». Salen también «Malena tradujo también eso.», «—*I wrote in November* —dijo Abigail.» y «—*I know* —dijo Lucía, en inglés, antes que Malena.». A «Y el casco se lo guardó.» le sigue «Abigail no preguntó nada sobre Vogel.».
   Que Lucía llegó antes que el correo ya lo prueba el registro de octubre, que queda.

Quedan, y son el mínimo: «En octubre Lucía había anotado en su registro: «26°38′S 15°09′E. 1906. Un nombre». Las coordenadas marcaban la isla de la bahía de Lüderitzbucht, y Vogel tenía, según el informe del 47, unos cuarenta y cinco años.» (pago de P-046; sin esa línea el lector no puede leer las coordenadas ni de dónde sacó Lucía el 1906) y «—Creo que el chico era Vogel —dijo—. El pasajero del submarino dijo que había nacido en Lüderitzbucht.» (pago de P-045). «Si era él, se acordó de ella al tocar el casco en Silesia, ya de grande, con el uniforme de las SS.» (P-206) queda: es el juicio del testigo sobre Vogel.

No tocar: el nombre que dice Javier, «—Acá estoy, mi hijo», el renglón «11/10, 13.30…» (pago de P-097), «28/3, 03.40…», la pregunta por la cara, el nudo, la astilla tibia.

---

## Rechazados del informe

- **M01 (cap-01, cap-05).** Ya se resolvió en la vuelta 6 (`plan-v7.md`). «Sumó por separado… dividió el total de 191 por el de 193» es ancla de P-001, y la oración del rodamiento es la siembra de RV-05 que paga cap-25.
- **M02 (la ficha de cap-38 y el pedido de cap-08).** El epígrafe es el registro del objeto, no la experiencia de Lucía: anota el contacto y el pedido como los guarda el testigo. «Medirla» y «quiso saber qué era eso» no se contradicen. Alinearlos le suma una explicación a un epígrafe.
- **M04 (el mar en cap-19).** Es una pista falsa de diseño (`sistema.md`, «El mar lo despierta»: se desarma en cap-19). Dejar abierta una contribución del mar le devuelve vida a una hipótesis que el libro necesita cerrada.
- **M06 (el golpe de Brandt en cap-22).** «Pedido: no consta» es deliberado. Ponerle a Brandt una sensación de pérdida le atribuye un pedido que nadie conoce, que es justo lo que Codex dice querer evitar.
- **M07 (la traducción de Richter en cap-31).** Se rechazó en la vuelta 6 por la misma razón: las líneas que repasa son pagos (P-032, P-033, P-175, P-179), y esta vuelta corta, no mueve.
- **G02, el acuerdo nuevo para el lago.** Con la formulación única, la réplica de Lucía ya dice que las cuatro horas son una cuenta de peor caso y no una derivación. Las reglas de Nadia (suero tibio, cartón, el que tiembla no entra, el que volvió no entra dos veces) están en página antes de la primera mano, y el primer regreso mide. Sumar un plan de contingencia es otra escena de procedimiento en el capítulo más cargado del libro.
- **Fluidez, cap-12 (la raíz cúbica), cap-20, cap-30, cap-10 (relleno de entrada), retrospectivas de cap-13 y cap-34, la seguidilla de cap-33, «*La cascada*» y el tuteo de Malena.** Son arrastres de v10 que ninguna de las otras dos lecturas marca, y esta vuelta es corta: quedan para una pasada de prosa si Fran la pide. La única excepción es la recapitulación del divisor en cap-29, que entra porque toca la regla del punto 1.
- **cap-38, la segunda mención de los chasquidos (Rosa en Los Tilos).** Es cita de P-010 y P-133 y la única escena donde Rosa dice que es un llamado. Sale solo la de la apertura.

CAPITULOS: cap-09, cap-10, cap-12, cap-15, cap-19, cap-21, cap-22, cap-26, cap-29, cap-33, cap-37, cap-38, cap-99
