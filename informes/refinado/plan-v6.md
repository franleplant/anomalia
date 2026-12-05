# Plan de refinado · Vuelta 5 (sobre manuscrito-v6)

**Arquitecto, 2026-12-05.** Sale de `informes/refinado/libro-entero-v6.md` (3 GRAVES, 9 MENORES) y del criterio de Fran (última sección de `informes/notas-de-fran.md`: procedimiento justo, nada que aparezca de la nada, que se lea de corrido; «se tiene que entender lo que decimos»). Las decisiones de diseño están abajo y en `decisiones.md` (2026-12-05, «Vuelta 5»). `biblia/sistema.md` ya está actualizado (R18, §3 escala común, R10, §6 fila de la liberación, §10.6).

**Balance estimado.** Unas +80 palabras en total. Cortes: cap-01 −45, cap-05 −15, cap-25 −35, y en cap-37 salen cinco cifras (setenta y siete, veinte, noventa y dos, sesenta y seis, seis a diez). Adiciones: cap-06 +6, cap-12 +12, cap-15 +30, cap-30 +5, cap-33 +45, cap-34 +8, cap-37 +45, cap-38 +15, cap-99 +15. Las adiciones son las de los tres GRAVES: cada una reemplaza una cifra sin origen o un salto por una frase que el lector puede repetir.

**Cómo se usa (escritor, modo 3, sin juez).**
- Un ítem numerado por cambio. Cada capítulo sale en una versión nueva (`libro.py nueva-version`).
- Las citas entre « » están copiadas de `capitulos/ID.md`. «→» separa el texto actual del propuesto. «De … a …» incluye las dos puntas. Lo que no se nombra no se toca.
- La frase propuesta se puede ajustar para que suene a la escena, sin agregar información, cifras ni largo.
- **Anclas.** Ningún ítem toca una frase de la columna de anclas de `ledger.md`. Donde un cambio mueve un pago, una siembra o una cita de progreso, se dice al final del ítem (continuidad lo asienta al cerrar).
- **Orden.** cap-12 y cap-33 antes que cap-37 (las dos cuentas: sostener y mostrar); cap-33 antes que cap-34 (el aviso de Tomás); cap-37 antes que cap-38 (el trato de Nadia) y que cap-99 (el margen). Los demás, en cualquier orden.

---

## Decisiones de diseño

1. **El costo de mostrar, de raíz (G1).** Hay dos cuentas y la página las separa.
   - **Sostener** (lo que ya funciona y no se toca): el patrón del kilo de mayo, la raíz cúbica de la masa (cap-12), el casco a la décima parte (cap-33). Sirve para el relevo y para la prueba del kilo de cap-37.
   - **Mostrar** (lo nuevo, en una línea): **una noche de lo grabado, vista con el casco despierto, cuesta unas cinco horas.** Sale de la cámara (cap-22): Lucía vio una noche de su padre y la última de Brandt y paró una gota, y pagó cinco horas desde que tocó. Le pone cinco a **cada** noche, sabiendo que le sobra: ese es su margen hacia abajo. Lo que pide en septiembre son **unas noventa noches**: las primeras de su padre (un mes de cuaderno), la tarde de la comisión y la chica entera (el protocolo la tiene meses: le pone dos). Sola, con el casco como en la cámara, semanas. **Dormido del todo, hasta cuatro veces eso**: es el cuatro de cap-29 («Tachó el diez y puso un cuatro»), lo que la cámara tenía de despierta. Ese es su margen hacia arriba. **En la cadena, la séptima parte** (Ismael en Capilla): **de tres a once días** para ella, horas para cada uno. Cuanto más lo miren antes, más cerca de tres.
   - **La prueba del kilo mide otra cosa**: cuánto despertó el casco, no el pedido. Lucía lo dice en media línea. Con el casco dormido el kilo da dos y medio (el techo); 1 min 40 s dice que está por debajo.
   - **El resultado cae dentro del margen, no sobre la proyección.** Lucía vuelve en 10 días 11 h y los demás en 6 a 10 h (cap-38 y epígrafe, que no se tocan): dentro de «de tres a once días» y de «horas», cerca del techo, porque el reparto entre ciento ochenta «no lo midió nadie» (ya en página). Cap-99 hace lo mismo con el año: Lucía fechó «hacia 1906, con años de error para cada lado», y la abuela cae dentro.
   - Salen de cap-37: «setenta y siete días», «veinte», «noventa y dos veces», «los otros sesenta y seis días», «de seis a diez horas», «Es el techo», «Espero menos». La línea que el lector puede repetir: *cinco horas por noche vista, unas noventa noches, hasta cuatro veces si duerme, la séptima parte en la cadena*.
   - Modifica la decisión del 2026-12-02 («noventa y dos veces») y la escala común de la vuelta 4 en lo que toca a mostrar.
2. **Nadia y el límite del suero (G2).** Nadia fija el trato antes del contacto: el pabellón es una noche, porque a la mañana entra la policía; a la mañana, el que siga ido va al hospital, con sonda, y ella con él, aunque sean los once días. Pone una ambulancia en su lista. En cap-38 la jueza ordena lo que Nadia le pide.
3. **La franja con margen (G3).** En la cámara la gota se quedó quieta a tres pasos y la gotera siguió cayendo pasados los seis (cap-22, anclas de P-071, intactas). Lucía no usa los seis: se queda en cinco, donde está la piedra blanca, y acuesta a los ausentes contra el agua, lo más cerca del casco. Lo que calculó es esto: el que sostiene el casco puede parar las piedras que vea dentro del radio, si alguien le avisa (ya en página: «si pide que se queden quietas»). Para eso deja a Tomás: es el único que mira la ladera y está a un brazo de Malena. En cap-34 él le grita, la piedra le pega a ella antes de que pida, y poner él la mano es lo que Tomás improvisa.

**MENORES.** Se aplican M1 (cap-01, cap-05), M2 (cap-06, sin tocar las anclas), M3 (cap-15), M4 (cap-25), M5 (cap-30), M7 (cap-33), M8 (cap-33, en un punto) y M9 (cap-99). Se rechaza M6 (cap-31). Rechazos al final.

---

## cap-01 «El lote»

1. **Las tres corridas, en una pasada** (M1). De «Durmió cuatro horas. El miércoles anotó con el cuaderno sobre la rodilla, lejos de la mesa.» a «Eran las diez y cuarenta y uno.» → «El miércoles, un alambre de iridio de los patrones le dio 0,592, el valor de tabla, sin una sola capa, y un cráter del otro lado de la inclusión, 0,729. La tercera corrida la lanzó esa noche, con la sala vacía, y no miró el perfil mientras bajaba. Cuando la pantalla dejó de moverse, el cronómetro de su padre marcaba las diez y cuarenta y uno.»

No tocar: «0,731.» suelto, «tres corridas; 15/4, 22.41», las anclas de P-001 («Este venía en capas…», «Sumó por separado…») y de P-112, la lapicera que tiembla, el aparte de Kelvin.

## cap-05 «La física de los marcianos»

1. **Primero qué compara, después cuándo** (M1). De «—El equipo está sin la bomba turbomolecular —dijo Lucía—.» a «Y delante de alguien.» (fin de la réplica que empieza «—La quiero en la misma corrida…») → «—La quiero en la misma corrida que S-114, la muestra del lote que ya medí tres veces, para ver si las dos dan la misma proporción de iridio —dijo Lucía, y se sacó los guantes y los juntó en una bola—. El domingo 3 a la noche, cuando vuelva la bomba de vacío. La pidieron el miércoles a la mañana, por un ruido en el rodamiento. Y delante de alguien.» Sale «—¿Y el domingo qué mide?». Sigue «—¿De quién?» sin cambios.

La oración del rodamiento queda literal: es la pista de RV-05 que se paga en cap-25. No tocar: el termómetro en el aire, «Nicht ansehen», «¿Y cómo la mido sin mirarla?».

## cap-06 «La loza buena»

1. **Los doce minutos, a ojo** (M2). «Tomás hizo la cuenta.» → «Tomás hizo la cuenta, con la aguja que había corrido a ojo.»

No tocar: «Estaba doce minutos atrás.» y «Doce minutos era lo que la tarde le había sacado en la ventana.» (anclas de P-047 y P-060).

## cap-12 «Ocho kilos»

1. **De dónde sale el doble** (G1). En «Si la masa sumara derecho, los ocho kilos de Pedro tendrían que haber costado más de una hora, y habían costado lo mismo que el kilo de ella: ocho veces la masa, el doble de costo, y dos es la raíz cúbica de ocho.» → «Si la masa sumara derecho, los ocho kilos de Pedro tendrían que haber costado más de una hora, y habían costado lo mismo que el kilo de ella, en la mitad del tiempo: un minuto entero le habría costado el doble. Ocho veces la masa, el doble de costo, y dos es la raíz cúbica de ocho.» Continuidad actualiza la cita de progreso de P-522.

No tocar: «Ocho veces la masa y la mitad del tiempo.» (ancla de P-522), «Era un solo ensayo, y con otra mano; por eso el signo de pregunta.», el soplo, «La congela.».

## cap-15 «Vos, pelá»

1. **La carta y el video, atados** (M3). «Estiró la mano hacia el sobre, en la otra punta de la mesa, y la volvió a la planilla. —La piedra de Huemul.» → «Estiró la mano hacia el sobre, en la otra punta de la mesa, y releyó la posdata de los relojes que se atrasaban. Volvió a la planilla. —La piedra de Huemul.»
2. Después de «Si la de Ismael era otro pedazo de lo mismo, la isla no era la única piedra.» se agrega: «Y un pedazo cerca de ese puesto del Brazo le podía atrasar los relojes a un viejo.» Sigue «A las tres le contestó a Nadia.» sin cambios.

No tocar: «—Es un loco, Pedro.», «Venga sola.», el mensaje de Nadia, «¿Cuánto tiempo exactamente? ¿Quién lo vio volver?».

## cap-25 «La cámara de frío»

1. **La espera, más corta** (M4). «A Pedro lo habían esperado el domingo hasta la madrugada, con la ruta helada y sin un aviso de ningún teléfono; Facundo había dejado una cama hecha en el galpón y a la mañana la encontró igual.» → «A Pedro lo habían esperado el domingo hasta la madrugada, sin un aviso.»
2. Salen «—¿Qué cosa?» y «—Por teléfono no.»; a «Antes de dársela le tengo que hablar. A solas.» le sigue «—¿Dónde estuvo anoche?».

No tocar: «—Que espere —dijo Lucía.», el termo de Facundo, «Lugar a solas en esta casa hay uno solo, y es una heladera», el teléfono en el horno, y en cap-26 el desvío de la camioneta.

## cap-30 «Vista al frente»

1. **Lo probado y lo cruzado** (M5). «De lo otro que puse, nada: un tripulante declaró en el 45 que el bote que llevaba la caja con manivela y el carrete quedó en tierra, de noche, en la costa sur.» → «De lo otro que puse, nada: un tripulante declaró en el 45 que un bote quedó en tierra, de noche, en la costa sur, y a la embajada MARINO le describía ese bote con su equipo.» Sigue «¿El abuelo te habló alguna vez de un bote?».

Mueve el pago de P-124 y de P-062: ya no nombra la manivela ni el carrete; cruza la foja 6 con el memo («Source describes the boat and its equipment in some detail», ancla de P-124, intacta). Continuidad actualiza las dos citas de pago.

## cap-33 «La guardia»

1. **La franja con margen** (G3). De «Lucía contó los pasos de agua entre la orilla y la mano de Pedro,» a «del lado de adentro de la piedra.» → «Lucía contó los pasos de agua entre la orilla y la mano de Pedro, y caminó desde la orilla hacia la playa contando en voz baja, como en la cámara. Allá la gotera había seguido cayendo pasados los seis pasos. Se quedó en cinco, y en el quinto había una piedra blanca de cuarzo. En el croquis marcó a los ausentes contra el agua, lo más cerca del casco, y los fogones junto a la franja rayada, del lado de adentro de la piedra.»
2. «—Hasta la piedra blanca —dijo—. Los fuegos y los que vuelvan, de acá para adentro.» → «—Hasta la piedra blanca —dijo—. Los ausentes, acostados contra el agua. Los fuegos y los que vuelvan, de acá para adentro.»
3. **Qué espera de Tomás** (G3). «—Déjelo —dijo Lucía—. Es el único que está mirando la ladera.» → «—Déjelo —dijo Lucía—. Es el único que está mirando la ladera. Si arriba se mueve algo, se lo grita a Malena: está a un brazo.»
4. **Por qué Wade espera** (M7). De «Malena seguía filmando desde el borde del bosque: Wade necesitaba un accidente de obra,» a «que el relevo se rompiera solo antes del alba.» → «Malena seguía filmando desde el borde del bosque. Contra el tambor, Wade había tirado a un cable, y un cable cortado pasaba por accidente de obra; un peregrino golpeado delante de ese teléfono, no. Le convenía esperar: si el relevo se rompía solo antes del alba, el casco volvía al agua, al lado de sus lanchas. Los custodios también esperaban, con las armas bajas, al frío.»
5. **Quién sostiene cuando entra Kreimer** (M8). «apoyó la palma al lado de la de Gastón, que tenía el turno.» → «apoyó la palma al lado de la de Gastón, que le había dejado la planilla a Lucía para entrar a su turno.»

Pagos: P-071 sigue pagado acá («hasta la piedra blanca»), ahora con el margen a la vista; continuidad actualiza su cita de pago. No tocar: «—Una hora y cuarenta. El patrón es el de mayo…», «—Para llegar hay que pasar por abajo de las cargas. Si la ladera cae, el que tiene la mano en el casco puede parar las piedras que vea adentro del radio, si pide que se queden quietas.», «Él es el seguro» y «El seguro estaba ido», «¡A la lancha!», «A ella le faltan ocho minutos», «Me acuerdo de todo», el reloj vuelto hacia la ladera, «¡Ustedes, miren el casco! ¡Que no se duerma!».

Rechazado: el resto de M8 (marcar la mano en cada posta). La única posta que confunde es la de Gastón, que tenía la planilla; las demás ya nombran al que sostiene («Nadia, que terminaba su turno», «el peregrino de barba que tenía el turno», «el peregrino que sostenía»).

## cap-34 «El alba»

1. **El aviso calculado, antes de lo improvisado** (G3). Después de «Vino otro, y el tercero le subió por las piernas hasta los dientes.» se agrega: «—¡Arriba, piba! —le gritó Tomás a Malena—. ¡Mirá arriba!» Sigue «—¡Medina! —gritó Lucía.» sin cambios.

Con eso el lector ve el plan de Lucía en marcha (Tomás avisa, la que sostiene tendría que pedir) y que la piedra le pega a Malena antes; lo que sigue («Tomás dio un paso hacia lo hondo… Apoyó la palma en el casco») es de él. No tocar: «Yo miro la ladera», «Las piedras se pararon.», «Más allá de la piedra blanca, la ladera se vino abajo.», «Las piedras las tiene él, y algunas las ve solo él», la loma de la franja y la lancha de Medina, el reloj parado.

## cap-37 «La puerta del pabellón»

1. **La unidad y el margen** (G1). «—Sola son setenta y siete días, y me mata. —Lucía dio vuelta la resolución y escribió en el dorso—. En la cámara vi una noche de papá y un muerto: cinco horas, con el casco despierto. Dormido, como está ahora, veinte. Lo que pido son las primeras noches de papá, la comisión y la chica entera: noventa y dos veces eso. Es el techo. Si lo miran, baja.» → «Lucía dio vuelta la resolución y escribió en el dorso. —En la cámara vi una noche de papá y la última de Brandt, y paré una gota: cinco horas, con el casco despierto. Cuento cinco por cada noche que se ve, y me sobra. Lo que pido son unas noventa noches: las primeras de papá, un mes de cuaderno; la tarde de la comisión; y la chica entera, que en el protocolo está meses: le pongo dos. Sola, semanas. Dormido del todo, como puede estar ahora, hasta cuatro veces eso: el cuatro que me dio la cámara. Me mata.»
2. **La cadena, con rango** (G1). «—Y Ismael, que era el foco, pagó más o menos la séptima parte. Si con ciento ochenta se sostiene, a mí me tocan once días, y a cada uno de ellos de seis a diez horas. Si al foco le sigue tocando la séptima parte, digo; los otros sesenta y seis días se los reparten ellos. Espero menos.» → «—Y Ismael, que era el foco, pagó más o menos la séptima parte. Si con ciento ochenta se sostiene, a mí me tocan de tres a once días, y a cada uno de ellos, horas. Cuanto más lo miren antes, más cerca de tres.»
3. **El trato de Nadia** (G2). «Empezó una lista: veinte voluntarios, sonda, pañales de adulto. —Yo afuera de la cadena, con el suero, los once días.» → «Empezó una lista: veinte voluntarios, sonda, pañales de adulto, una ambulancia en la vereda. —Yo afuera de la cadena, con el suero. Acá nos dan una noche: a la mañana, el que siga ido va al hospital, con sonda, y yo con él, aunque sean los once.» Sigue «Y el que tiembla no entra.» sin cambios.
4. **Qué mide el kilo** (G1). «Si ya despertó, tiene que dar menos.» → «Si ya despertó, tiene que dar menos. No mide lo que voy a pedir: mide cuánto despertó.»

Continuidad actualiza las citas de progreso y pago de P-029 y P-515 (la del techo de 77 días sale) y la nota de recierre de cap-37 en `ledger.md`. No tocar: «¿Inmóvil cuántos días? —dijo Nadia—. Al tercero ya no alcanza con suero.», «En Capilla éramos veinticuatro», «Si pasa de dos y medio, volvemos el sábado que viene.», «Uno cuarenta», «El reparto entre ciento ochenta no lo midió nadie.», la cita de la jueza («fuera de la Anomalía, se duerme»), el ancla de P-520, el pedido en voz alta junto al casco.

## cap-38 «La herencia»

1. **El traslado es el de Nadia** (G2). «—A ella llévenla al hospital —dijo la jueza—. Ahora.» → «—La ambulancia está en el portón —dijo Nadia—. Ella y los que sigan idos, al hospital, como quedamos. / —Llévenla —dijo la jueza—. Ahora.» (dos párrafos).

No tocar: «Diez días y once horas.», «la habían dado vuelta cada dos horas durante once días», el suero que baja de la viga, «Doscientos once».

## cap-99 «Cien años»

1. **El año, con margen** (M9 y G1). «Rosa cerró el cuaderno. Con la edad que la embajada le daba a Vogel en 1947, en octubre Lucía había fechado la escena hacia 1906, y en su registro había escrito lo único que tenía: «26°38′S 15°09′E. 1906. Un nombre».» → «Rosa cerró el cuaderno. En octubre, con los cuarenta y cinco años que la embajada le daba a Vogel en 1947 y los cuatro o cinco que aparentaba el chico, Lucía había fechado la escena hacia 1906, con años de error para cada lado, y en su registro había escrito lo único que tenía: «26°38′S 15°09′E. 1906. Un nombre».»

El «En 1906» de la abuela queda: ahora cae dentro del margen de Lucía. No tocar: «26°38′S 15°09′E. 1906. Un nombre.» (ancla de P-046), «Creo que el chico que la llamaba era Vogel…» (P-045), «—Lo junté en octubre» (P-206), la pregunta por la cara.

---

## Rechazados del informe

- **M6, cap-31**: lo que propone abreviar son anclas (P-032 y P-179 «La bola de acero queda en el aire…», P-033 «los contadores de radiación se callan», P-182 «Acá hay dos horas al margen…», P-175 «Es palabra de Pfister»), y entre la primera foto y la hoja once hay seis réplicas. Cortarlas cuesta cuatro pagos y gana unas líneas.
- **M8, el resto** (cap-33): ver cap-33.
- **G1, cap-22 y cap-29**: no cambian. Las frases de la cuenta son anclas de P-515 («Lo que había costado Capilla…», «El divisor no lo había medido nadie.», «2 h / 5 h», «¿÷10? ¿menos despierto?»), y cap-29 ya dice de dónde sale el cuatro. La unidad nueva se dice en cap-37, con lo que el lector vio en cap-22.
- **G1, los resultados de cap-38 y del epígrafe** («10 días 11 h», «de 6 a 10 h»): no cambian. Cambia la proyección de cap-37, que ahora es un rango, y el resultado cae adentro.

CAPITULOS: cap-01, cap-05, cap-06, cap-12, cap-15, cap-25, cap-30, cap-33, cap-34, cap-37, cap-38, cap-99
