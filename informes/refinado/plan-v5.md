# Plan de refinado · Vuelta 4 (sobre manuscrito-v5)

**Arquitecto, 2026-12-05.** Sale de `informes/refinado/libro-entero-v5.md` (4 GRAVES, 10 MENORES) y del criterio de Fran (última sección de `informes/notas-de-fran.md`: procedimiento justo, estructura y cohesión por capítulo, que se lea de corrido; «se tiene que entender lo que decimos»). Las decisiones de diseño están abajo y en `decisiones.md` (2026-12-05, «Vuelta 4»).

**Balance estimado.** Unas −120 palabras en total. Cortes de procedimiento: cap-01 −45, cap-05 −35, cap-07 −35, cap-08 −30, cap-09 −5, cap-26 −75, cap-29 −25, cap-31 −35, cap-34 −20, cap-99 −30. Adiciones: cap-12 +20, cap-15 +20, cap-23 +25, cap-26 +45, cap-27 +15, cap-33 +55, cap-34 +20, cap-37 +15, y medias frases en cap-05, cap-11, cap-13, cap-20, cap-21, cap-30.

**Cómo se usa (escritor, modo 3, sin juez).**
- Un ítem numerado por cambio. Cada capítulo sale en una versión nueva (`libro.py nueva-version`).
- Las citas entre « » están copiadas de `capitulos/ID.md`. «→» separa el texto actual del propuesto. «De … a …» incluye las dos puntas. Lo que no se nombra no se toca.
- La frase propuesta se puede ajustar para que suene a la escena, sin agregar información ni largo.
- **Anclas.** Ningún ítem toca una frase de la columna de anclas de `ledger.md`. Donde un cambio mueve un pago, una siembra o una cita de progreso, se dice al final del ítem (continuidad lo asienta al cerrar).
- **Orden.** cap-26 antes que cap-30 (la anotación de la carbónica); cap-15 antes que cap-31 (la resistencia a traducir pasa de uno a otro); cap-27 antes que cap-99 (el apellido de Vogel); cap-12, cap-29 y cap-33 antes que cap-37 (la escala del costo). Los demás, en cualquier orden.

---

## Decisiones de diseño

1. **Escala común del costo (GRAVE 1).** No cambia `biblia/sistema.md` (regla de bolsillo, R18, R10); la página la dice con una sola comparación que el lector puede repetir:
   - el patrón es el de mayo: **un kilo, un minuto, con la astilla, veinticinco** (P-170, cap-09/cap-29);
   - la masa cobra por la raíz cúbica (cap-12: ocho veces la masa, el doble), así que **mil veces la masa cobra diez veces**;
   - **con el casco, todo cobra la décima parte**. Resultado: **una tonelada con el casco cuesta lo que un kilo con la astilla**. Despierto cobra menos: Lucía cuenta diez por minuto (vigilia 2,5 de `sistema.md`), y diez minutos de mano dan la hora y cuarenta que confirma el primero que vuelve (cap-33);
   - para **mostrar** la referencia es la cámara: cinco horas con el casco despierto; dormido (el cuatro de cap-29), veinte; lo que pide en septiembre es noventa y dos veces eso: setenta y siete días como techo (cap-37, que recupera la cifra de la decisión del 2026-12-02);
   - la **condición para seguir** ya está en página y queda: el kilo con el casco dormido tiene que dar dos y medio o menos (Nadia: «Si pasa de dos y medio, volvemos el sábado que viene»). El reparto entre ciento ochenta sigue dicho como no medido.
   - «Fuera de la Anomalía, se duerme» se completa con su consecuencia para el destino del casco: allá no se le puede pedir casi nada (el testimonio queda inalcanzable). Dormido dentro de la Anomalía, todavía cobra (la prueba del kilo lo muestra).
2. **El apellido de Vogel (GRAVE 2).** Lo dice Malena en cap-27, en el hospital, con la fotocopia del memo serial 17 en la mano, cuando Tomás cuenta que al viejo lo mataron en el 52: «E. Vogel, nacido en Lüderitzbucht». El lector junta solo ese nombre con el pasajero de la bitácora de cap-26 («Lüderitzbucht. Ahí nací»). Cap-99 deja de explicar el memo: queda la fecha que Lucía dedujo en octubre y su «Creo que el chico que la llamaba era Vogel…». Modifica en parte la decisión CG B-08 del 2026-12-02 (el apellido ya no llega solo en el epílogo); P-046 y P-206 no se tocan.
3. **La prueba que ata a Zubiría con los avisos (GRAVE 4).** La primera carbónica de agosto de 1945 tiene al pie, debajo de MARINO, una anotación a mano: «Entregado en mano, 13/8» (el memo serial 1 de la embajada es del 14 de agosto). Pedro la pone al lado del recibo de San Antonio Este, que lleva en la campera desde cap-24 y que escribió Zubiría (cap-02: «con la misma letra que había escrito el recibo»): es la misma letra. Lacre, letra y fecha: la oficina de Zubiría redactó y entregó los avisos. Malena publica eso, no más (cap-30).
4. **Por qué Lucía deja a Tomás (GRAVE 3).** Tomás es el único que está mirando la ladera, de espaldas al casco, desde que se metió al agua (cap-34 ya lo siembra: «Yo miro la ladera»). Muerto el seguro, Lucía necesita a alguien que vea venir la voladura, y él no se va a subir a la lancha. Lo dice en una línea. El costo queda en página después: los cuarenta y un minutos.
5. **Qué les pide a los del bosque (GRAVE 3).** Que miren el casco: mirado se despierta y cada turno cobra menos. Rompe en voz alta el acuerdo con Nadia («Se sientan y miran la vela, no eso», cap-31), y avisa el precio: mirar cuesta minutos, y el que no quiera mira la vela. Es la pregunta moral del libro en chico: cuánto se le puede pedir a otro que pague por lo que uno quiere.

**MENORES.** Se aplican 5 (cap-01, sin tocar el aparte de Kelvin), 6 (cap-05 y cap-07; cap-03 queda), 7, 8, 9, 10, 11, 12, 13 y 14 (cap-34). Rechazos al final de cada sección.

---

## cap-01 «El lote»

1. **El reactivo** (MENOR 5). Sale «Un reactivo mentiroso era el mejor problema que podía tener un catálogo: se anotaba y se seguía.» El párrafo termina en «Contaminación. Limpiar».». P-112 («Reactivo empobrecido, etiqueta no lo dice. Contaminación. Limpiar» y «El litio no estaba.») queda entera; continuidad saca la cita de progreso de P-112 que nombraba la frase cortada.
2. **Los blancos** (MENOR 5). «y la volvió a medir, con la resina sola de blanco antes y después.» → «y la volvió a medir.»
3. **El haz** (MENOR 5). «a intervalos tan regulares que revisó el haz antes que nada. Estaba bien.» → «a intervalos regulares.»
4. **El patrón** (MENOR 5). «Montó al lado de S-114 un alambre de iridio del cajón de los patrones, y la máquina le dio 0,592, a una milésima del valor de tabla, sin una sola capa.» → «Montó al lado de S-114 un alambre de iridio de los patrones: 0,592, el valor de tabla, sin una sola capa.» Las anclas de P-001 («Este venía en capas…» y «Sumó por separado…») no se tocan; continuidad actualiza la cita de progreso de P-001 que decía «a una milésima».

No tocar: el aparte de Kelvin (de «¿La platina quedó a 21 grados?» a «—Kelvin.»), que sostiene el ancla de P-016 en cap-03; las tres corridas, el 0,729 y «tres corridas; 15/4, 22.41» (los pozos de cap-03 y cap-05 y el recuadro de la filtración); la lapicera que tiembla.

Rechazados: MENOR 5 en lo de Kelvin (ancla de P-016, «Y decile al pibe de kelvin…», en cap-03).

## cap-05 «La física de los marcianos»

1. **La bomba, con su fecha** (MENOR 6). «La mandaron a mantenimiento y vuelve el sábado 2. Con la bomba puesta, el equipo tiene vacío para medir el domingo 3 a la noche.» → «Vuelve el sábado 2, y el domingo 3 a la noche puedo medir.» Queda entera «La pidieron el miércoles a la mañana, por un ruido en el rodamiento.»: es la pista de RV-05 (P-104), que se paga en cap-25.
2. **El informe** (MENOR 6). «Constituyentes no sabía que había capas y medía con otro método, con la muestra disuelta, y le había dado la misma proporción de iridio que a ella, dentro del error de sus tres corridas.» → «Con la muestra disuelta, sin saber de las capas, Constituyentes le había dado la misma proporción que sus tres corridas.» Continuidad actualiza la cita de progreso de P-001.
3. **La otra columna, a la vista** (MENOR 11). Después de «La figura de la compartida no lo tenía.» se agrega: «Desdobló la hoja del registro. En la fila de Gastón, la columna «Acción» decía «Cerrar».» Sigue «Abrió el PDF que le había mandado a Kreimer el miércoles.» sin cambios. Paga en el mismo capítulo «—Leé la otra columna.» (ancla de P-016, intacta); la versión de Gastón en cap-15 queda como confirmación.

No tocar: el termómetro en el aire, «Nicht ansehen», el recuadro «tres corridas; 15/4, 22.41», el cuarto pozo, «un usuario no decía quién estaba sentado».

## cap-07 «La faja»

1. **La preparación** (MENOR 6). «Les apuntó el termómetro de pistola. —La astilla está más caliente que la sala. La lámina, a temperatura ambiente. —Metió las dos en el equipo—. Lo primero que va a salir es la mano de su padre: la sal y la grasa de la superficie. Saco esa capa y mido la piedra.» → «Metió las dos en el equipo. —Lo primero que sale es la mano de su padre, la grasa de la superficie. Después, la piedra.»

No tocar: «—Era de él.» / «—Sigue siendo. Le saco la grasa, nomás.»; la faja 0031 y la fecha; el café que deja de temblar; la guardia de Pedro en la puerta.

## cap-08 «Lo que vio»

1. **El blanco del plomo** (MENOR 9). «El sábado temprano, Lucía pesó uno de los plomos que había traído Pedro, y él lo colgó de la viga con el nailon. Ella marcó en el poste el punto desde donde lo iba a soltar y le dio el cronómetro de su padre, que nunca había prestado. Lucía soltó el plomo. Pedro cronometró cuánto tardaba en dejar de oscilar.» → «El sábado temprano, Pedro colgó de la viga uno de los plomos con el nailon. Lucía le dio el cronómetro de su padre, que nunca había prestado, y soltó el plomo.»

No tocar: el renglón «Blanco, sin astilla: 4 min 10 s. Cronometró P. F.»; la explicación de Lucía «Un péndulo que se para se cronometra…» (es la única vez que se dice el método).

## cap-09 «En un parte no se redondea»

1. **La yerba** (MENOR 9). «Descartó el plomo como pesa: tachó su renglón sin borrarlo y colgó de la viga, con el mismo nailon, el paquete de yerba de la alacena, todavía cerrado.» → «Descartó el plomo: tachó su renglón sin borrarlo y colgó de la viga el paquete de yerba de la alacena, todavía cerrado.»

No tocar: «—Un kilo que pesó una fábrica —dijo—. Eso lo repite cualquiera.», el renglón de los cuarenta segundos y la pelea por no redondear (P-170).

## cap-11 «Cumplió»

1. **Quién firmó el recibo** (MENOR 10). «—¿Y el recibo de San Antonio Este, el que firmaste de testigo, ahora sí? —le dijo a su padre.» → «—¿Y el recibo de San Antonio Este, el que firmó el abuelo de testigo, ahora sí? —le dijo a su padre.» Continuidad actualiza las citas de progreso de P-050 y P-144.

## cap-12 «Ocho kilos»

1. **La masa, con la misma persona de referencia a la vista** (GRAVE 1). Queda «Ocho veces la masa y la mitad del tiempo.» (ancla de P-522). Lo que sigue en el párrafo, de «Si la masa sumara derecho» a «y dos es la raíz cúbica de ocho.», → «A ella, en esa misma cocina, el kilo durante un minuto le había costado diecisiete. Si la masa sumara derecho, los ocho kilos de Pedro tendrían que haber costado más de una hora, y habían costado lo mismo que el kilo de ella: ocho veces la masa, el doble de costo, y dos es la raíz cúbica de ocho. Era un solo ensayo, y con otra mano; por eso el signo de pregunta.» Continuidad actualiza la cita de progreso de P-522 (la otra ancla, «P. F., 8 kg, 30 s…», queda).

No tocar: el soplo, el lápiz, «No anula la inercia —dijo Lucía, para el teléfono—. La congela.» (P-175).

## cap-13 «La barranca»

1. **Mar del Plata con su nombre** (MENOR 9). «Un minuto de contacto, como en la cocina, y por el campo magnético de acá esperaba veintiuno y medio de ausencia.» → «Un minuto con el kilo, como en Mar del Plata, y por el campo magnético de acá esperaba veintiuno y medio de ausencia.»
2. «—En la cocina sobraba un minuto y medio —dijo—; acá, más de dos.» → «—En Mar del Plata sobraba un minuto y medio —dijo—; acá, más de dos.» Continuidad actualiza las citas de progreso de P-034 y P-174 (el ancla de P-174, «sobraba un minuto y medio», está en cap-12 y no se toca).

## cap-15 «Vos, pelá»

1. **Por qué no traduce las once hojas** (MENOR 12; pasa desde cap-31). Después de «Se las había mandado a su propio correo en abril, y la letra seguía sin dejarse leer.» se agrega: «No las había mandado a traducir: no quería ser la que rehabilitaba el fraude de la fusión en Huemul.» Mueve la cita de progreso de P-075 de cap-31 a cap-15; el ancla («había un sobre con once hojas…», cap-01) no se toca.

No tocar: la figura de la heladera y la versión de Gastón («El 29 de abril a las tres y veinte cerré el archivo…»), que ahora confirma lo que Lucía leyó en cap-05.

## cap-20 «Marino»

1. **La evasiva, reconocida** (MENOR 7). «Cuando me preguntaste de dónde había sacado el nombre, te contesté por el de ella, que lo pedí a prensa del Centro.» → «Cuando me preguntaste de dónde lo había sacado, te dije Prensa del Centro para no nombrarlo a él.»
2. **El eco igual a la siembra.** En «y de la voz de ella por teléfono: «De prensa del Centro».» → «De Prensa del Centro», con mayúscula, como el ancla de P-084 en cap-02 (que no se toca). Continuidad actualiza la cita de pago de P-084.

## cap-21 «La boca de agua»

1. **Once minutos, a ojo** (MENOR 8). «—De radio. El de la cocina marcaba once menos que los pitidos.» → «—De radio. Pero el reloj lo corro yo, a ojo, hasta donde me dice el cuerpo. Once, más o menos.»
2. «Ella subrayó algo.» → «Ella anotó «≈ 11, a ojo» y lo subrayó.»

No tocar: cap-06 entero (anclas de P-047 y P-060: «le corrió la aguja para atrás hasta donde sentía la tarde, sin mirar el número» ya dice que es una estimación).

## cap-23 «El acta»

1. **Dos respaldos** (MENOR 13). Antes de «Lo buscó por sus artículos de física, encontró un correo y escribió en castellano, con Pedro al lado.» se agrega: «Lo que había visto en la cámara no lo respaldaba ningún papel. Si el protocolo de Pfister anotaba a la chica del cartón, era el primero.» Con eso el mensaje a Dekker y el «Para probar de dónde salió el casco, falta una cosa» de Pedro, al final, son la misma búsqueda.

No tocar: «La estufa la apagué yo», el mensaje «Su protocolo tiene una operadora número 17. Yo la vi.», la escena de H-41.

## cap-26 «La mesa larga»

1. **La cuenta náutica, al resultado** (MENOR 13). De «—Al crepúsculo estaban acá —dijo, hacia la servilleta—.» a «Tachó una línea, escribió otra debajo y levantó la servilleta.», sale todo. La línea siguiente queda «—Cuatro horas y media sin nadie al timón —dijo, y levantó la servilleta—. Cuarenta millas a nueve nudos.» Queda antes el pedido de Pedro («¿Me pasa las dos posiciones?…») y las dos columnas y la flecha en la servilleta. Las citas de P-125 y P-201 («Cuatro horas y media sin nadie al timón») quedan.
2. **La letra de MARINO** (GRAVE 4). Después de «El aviso de noviembre de 1952 llegaba dos días después de la noche del Brazo.» se agrega: «La primera de agosto de 1945 tenía al pie, debajo de MARINO, una línea a mano: «Entregado en mano, 13/8». Pedro sacó de la campera el recibo de San Antonio Este y lo puso al lado. Era la misma letra, inclinada, con las mayúsculas de escuela.» Sigue sin cambios «De vuelta en su punta, Pedro copió…» y «Letra del parte: Zubiría». Siembra nueva para cap-30 (ver la entrada de `decisiones.md`; continuidad la asienta en P-022/P-151 como progreso de la identificación MARINO = Zubiría).

No tocar: «*Häftlinge*», «*Nicht ansehen*» y «sin ojos encima se duerme», el hilo blanco, «Dice: Lüderitzbucht. Ahí nací.» y «Es en Namibia. Entonces era África del Sudoeste Alemana.» (P-045), la lectura de los doce nombres.

## cap-27 «El último té»

1. **El apellido, al lado del memo** (GRAVE 2). «—¿En el 52? —Malena levantó la vista de la carpeta—. Un informe de la embajada dice que ese alemán se fue en barco en el 47.» → «—¿En el 52? —Malena abrió la carpeta en una fotocopia en inglés—. Un informe de la embajada tiene a uno así: E. Vogel, nacido en Lüderitzbucht, flaco, de anteojos. Dice que se fue en barco en el 47.»
2. «Ella dejó la carpeta cerrada.» → «Ella cerró la carpeta.»

Pago nuevo de P-045 en cap-27 (el epígrafe de cap-04 nombrado en escena y puesto al lado de la bitácora de cap-26); el ancla «E. Vogel, born Lüderitzbucht, SW Africa» del epígrafe no se toca, y el pago de cap-99 queda.

No tocar: «—Estaba ahí. Más al sur de lo que mira nadie. Acá abajo.», la grabación, «me fui para atrás».

## cap-29 «La taza»

1. **El cuatro, dicho como inferencia** (GRAVE 1). «Había partido de las veinte horas que la ronda de Capilla habría costado en el Brazo y las había dividido por diez, el número de la piedra de Capilla, que tocaban cada semana, porque creyó que las dos estaban igual de despiertas: dos horas previstas.» → «Había partido de las veinte horas que la ronda de Capilla habría costado en el Brazo y las había dividido por diez, como si el núcleo estuviera tan despierto como la piedra de Capilla, que tocaban cada semana.»
2. Después de «Veinte dividido cuatro daba las cinco horas que había pagado.» se agrega: «El cuatro no lo había medido: lo sacaba de esas cinco horas.»

Las anclas de P-515 («¿÷10? ¿menos despierto?», «2 h / 5 h») quedan; continuidad actualiza su cita de progreso. No tocar: la taza, el relevo de manos, «cobra menos cuanto más se la usa», la confesión de 2003.

## cap-30 «Vista al frente»

1. **Lo que prueba la nota** (GRAVE 4). «MARINO, el informante de la embajada, es el mismo que lacró H-41, la caja de las carbónicas firmadas MARINO: Zubiría.» → «MARINO, el informante de la embajada, es Zubiría. Lacró la caja de las carbónicas, y en la primera anotó la entrega a mano, con la letra del recibo del abuelo.» Paga la siembra nueva de cap-26. Continuidad actualiza las citas de P-012, P-022, P-129 y P-151.

No tocar: «Considerable baggage», los cincuenta y cuatro hombres, el bote que quedó en tierra.

## cap-31 «Las mantas»

1. **La resistencia, ya dicha** (MENOR 12). «Lucía le pasó el teléfono. En tres meses no había mandado a traducir once hojas para no ser la que rehabilitaba el fraude de la fusión en Huemul. Dekker abrió la primera foto.» → «Lucía le pasó el teléfono. Dekker abrió la primera foto.»
2. **Richter, sin repetir los epígrafes** (MENOR 12). Salen «Lucía puso la planilla del péndulo del otro lado.» y el «—Siga.» que sigue. El parlamento de Dekker que empieza «—Junto al cajón, los contadores de radiación se callan.» queda entero y va a continuación.

No tocar: «La bola de acero queda en el aire…» (P-032, P-179), «los contadores de radiación se callan» (pago de P-033), «Acá hay dos horas al margen…» (pago de P-182), «Lucía arrimó la planilla al teléfono…», *Aufhebung der Trägheit* y «Es palabra de Pfister» (PF-05 para Dekker, P-175), la hoja once con el 28 de agosto y el muelle, «La comisión tenía razón. Richter también vio algo», el croquis de la franja y «Él es el seguro».

## cap-33 «La guardia»

1. **La escala del costo** (GRAVE 1). «—Con el casco despierto, el patrón del kilo de mayo me da diez minutos de ausencia por cada minuto de mano: una hora y cuarenta. En mayo, con la astilla, un minuto con el péndulo de un kilo me costó veinticinco. Acá sostenemos todo el casco. La pieza grande cobra menos, y despierta todavía menos. Es una cuenta. La primera que vuelve la confirma.» → «—Una hora y cuarenta. El patrón es el de mayo: un kilo, un minuto, veinticinco. El casco pesa mil veces más, y eso cobra diez veces más; pero calculo que con la mano en el casco todo cobra la décima parte. Queda igual: una tonelada, un minuto, veinticinco. Despierto, menos; cuento diez, por las dudas. Diez minutos de mano, una hora y cuarenta. La primera que vuelve la confirma.» Hace eco de P-170 («Es un patrón: un kilo, un minuto, veinticinco.»).
2. **Lo que les pide a los del bosque** (GRAVE 3). Antes de «—¡Ustedes, miren el casco! ¡Que no se duerma!» se agregan tres réplicas:
   «—Los del bosque, que lo miren —le dijo Lucía a Nadia—. Si lo miran, se despierta, y cada turno cobra menos.»
   «—Quedamos en la vela.»
   «—Al que mira le cuesta minutos. Al que está en el agua le ahorra horas.»
   Y el grito: «—¡Ustedes, miren el casco! ¡Que no se duerma! —les gritó Lucía a las velas del bosque» → «—¡Ustedes, miren el casco! ¡Que no se duerma! ¡Cuesta minutos: el que no quiera, que mire la vela! —les gritó Lucía a las velas del bosque». El resto del párrafo («y a los que tenía cerca les dijo—: Ustedes no…») queda. La cita de pago de P-055 («¡Ustedes, miren el casco! ¡Que no se duerma!») queda literal.
3. **Por qué deja a Tomás** (GRAVE 3). «—Déjelo —dijo Lucía.» → «—Déjelo —dijo Lucía—. Es el único que está mirando la ladera.»

No tocar: «Él es el seguro» y «El seguro estaba ido», «¡A la lancha!», «A ella le faltan ocho minutos», «Me acuerdo de todo», el reloj de Anselmo vuelto hacia la ladera, «Hasta la piedra blanca».

Rechazados: el resto de la línea de cap-33 en el mapa del informe (las postas siguientes acumulan mandos): no es un GRAVE y cortar postas mueve horas de la tabla de usos de `sistema.md` §6.

## cap-34 «El alba»

1. **Dónde quedó cada cosa** (MENOR 14). «Por la franja ya no se pasaba: era una loma de tierra con raíces para arriba.» queda (cita de pago de P-503); se le agrega: «A la playa del costado se llegaba solo en la lancha, y Medina cargaba de este lado de la piedra blanca.»
2. **Un viaje menos** (MENOR 14). De «Pedro volvió a tierra por otro.» a «Las rodillas se le doblaron y se paró.» → «Pedro volvió por otro.» Sigue «Arriba de la cabeza tenía una piedra chata, quieta, del ancho de una pala.» sin cambios.

No tocar: «Las piedras las tiene él, y algunas las ve solo él», «Yo miro la ladera», el reloj parado, el rescate de Malena, «Al tiro, caballero», la playa del costado con Funes.

Rechazados: MENOR 14 en cap-32 («Siete de casco amarillo…»): es el parte de Pedro, de oficio, y fija a los tres viejos armados que actúan en cap-33 y cap-34.

## cap-37 «La puerta del pabellón»

1. **Qué quiere decir «se duerme»** (GRAVE 1). «—Fuera de la Anomalía, se duerme —dijo Lucía.» → «—Fuera de la Anomalía, se duerme —dijo Lucía—. Allá no le van a poder pedir casi nada.» La cita de la jueza («fuera de la Anomalía, se duerme») no cambia.
2. **El techo, con lo que se multiplica** (GRAVE 1). «Días de ausencia, como techo, con el casco dormido, para lo que pido: las primeras noches de papá, la comisión y la chica entera. Parto de las cinco horas que me cobró en la cámara y lo estiro al largo de lo que pido. Si lo miran, baja.» → «En la cámara vi una noche de papá y un muerto: cinco horas, con el casco despierto. Dormido, como está ahora, veinte. Lo que pido son las primeras noches de papá, la comisión y la chica entera: noventa y dos veces eso. Es el techo. Si lo miran, baja.» (92 × 20 h ≈ 77 días; decisión del 2026-12-02). Continuidad actualiza las citas de progreso de P-029 y P-515.

No tocar: la séptima parte y los once días, «los otros sesenta y seis días se los reparten ellos. Espero menos.», la lista de Nadia, el kilo con el casco («dormido, calculo la décima parte, dos minutos y medio»), «Si pasa de dos y medio, volvemos el sábado que viene.», «Uno cuarenta», «El reparto entre ciento ochenta no lo midió nadie.»

## cap-99 «Cien años»

1. **Sin la explicación retrospectiva** (GRAVE 2). «En octubre, en las fotocopias de Malena, Lucía había encontrado el informe de la embajada de 1947: «E. Vogel, born Lüderitzbucht», «Age about 45». Si Vogel tenía unos cuarenta y cinco años en 1947 y era el chico de cuatro o cinco que había visto, la escena podía situarse hacia 1906. En su registro había escrito entonces lo único que tenía: «26°38′S 15°09′E. 1906. Un nombre».» → «Con la edad que la embajada le daba a Vogel en 1947, en octubre Lucía había fechado la escena hacia 1906, y en su registro había escrito lo único que tenía: «26°38′S 15°09′E. 1906. Un nombre».» («Rosa cerró el cuaderno.» queda delante.)

No tocar: «Creo que el chico que la llamaba era Vogel, el pasajero del submarino que dijo que había nacido ahí.» (pago de P-045), «—Lo junté en octubre» (P-206), la pregunta por la cara.

---

## Rechazados del informe

- **MENOR 5, Kelvin** (cap-01): ancla de P-016 en cap-03.
- **MENOR 6, cap-03**: «Disuelven un pedazo y miden la proporción total, sin capas ni pozos.» es la única explicación del método independiente, y la escena es Kreimer, no el laboratorio.
- **MENOR 8, cap-06**: anclas de P-047 y P-060; la estimación ya está dicha.
- **MENOR 10, cap-02**: «La otra firma era la de su padre, de testigo.» ya es exacta; el traspié está en cap-11.
- **MENOR 14, cap-32**: ver cap-34.
- **GRAVE 1, cap-22**: la cuenta de la cámara queda como está (sus dos frases son anclas de P-515); la aclaran cap-29 y cap-37.

CAPITULOS: cap-01, cap-05, cap-07, cap-08, cap-09, cap-11, cap-12, cap-13, cap-15, cap-20, cap-21, cap-23, cap-26, cap-27, cap-29, cap-30, cap-31, cap-33, cap-34, cap-37, cap-99
