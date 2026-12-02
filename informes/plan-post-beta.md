# Plan post-beta

**Arquitecto, 2026-12-02.** Última revisión de fondo antes de la gamma. Sale de cuatro informes: `informes/continuidad-postbeta.md` (CP: B-01 a B-13, A-01 a A-19), `informes/lectura-completa-estructura-postbeta.md` (EP: ALTA 1-6, MEDIA 7-19, BAJA 20-22), `informes/lectura-completa-thriller-postbeta.md` (TP) y `informes/lectura-completa-fluidez-postbeta.md` (FP: cortes 1-16). También entran las líneas abiertas de `informes/pendientes.md`. Las decisiones están en `decisiones.md`, 2026-12-02, «Plan post-beta».

**Criterio.** Prioridad de Fran: que el libro avance, cortar antes que agregar, Borges como economía. Cada capítulo tocado cuesta una vuelta completa (escritor, correcciones y cierre; la prosa además pasa por el juez). Por eso entran los bloqueantes, los GRAVES que se arreglan con una línea y los cortes que el texto todavía tiene. Lo que pide agregar aritmética, siembras nuevas o escenas queda fuera, con su motivo, en «Fuera del plan». Balance previsto: unas −330 palabras en total y ninguna escena nueva.

**Cómo se usa (escritor).**
- Cada ítem es un capítulo y un tipo. **trama**: corrección, escritor en modo 3, sin juez. **prosa**: corte o compresión, escritor en modo 2, con juez.
- Si un capítulo tiene los dos tipos, el ítem *trama* se aplica primero. El ítem *prosa* se aplica sobre esa versión, y el juez compara solo lo que cambió en ese paso.
- Las citas entre « » están copiadas de `capitulos/ID.md` y verificadas con grep. Cuando el ítem pone «→», la cifra o la palabra de la derecha es la corrección mínima. Si el ítem describe un contenido sin dar palabras, la frase la escribe el escritor.
- Nada se agrega fuera de lo que el ítem nombra. Lo que no se nombra no se toca.
- **Continuidad, en el cierre de cada capítulo.** Actualiza en `ledger.md` las anclas y notas que citan frases cambiadas. Las conocidas son P-141 (cap-02), P-047 (cap-27 y cap-30), P-003 (cap-26), P-034, P-138 y P-146 (cap-29), P-503, P-518 y P-521 (cap-33 y cap-34), P-505 (cap-37), P-106 (cap-38) y P-045, P-046 y P-206 (cap-99). `libro.py siembras` tiene que dar 0 perdidas.

## cap-02

1. cap-02 · trama · ALTA
   - Sale «Ahí paró la cuenta.». El párrafo anterior termina en «¿Quién sabía que la vendía? La administradora. La inmobiliaria. Malena.», y el siguiente empieza en «La guardia de la Base estaba entre los favoritos del teléfono». No se agrega nada. Es lo único que queda de la ALTA 3 de la verificación de la alfa: el párrafo que explicaba la escalera y «—Por eso.» ya salieron, y el ancla de P-152 ya se movió a «Nadie de la Armada se había acordado de esa lata en ochenta años.» *(pendientes: cap-02, verificación de la alfa, ALTA 3)*
   - Los CORREGIR de `borradores/parte-1/cap-02-v46-mecanico.md`:
     - «La tapa estaba dura de óxido. Pedro la hizo saltar con el pulgar.» empieza igual que el párrafo anterior («La conocía.»). Se abre el párrafo con otro sujeto, por ejemplo Pedro, que hace saltar la tapa dura de óxido con el pulgar.
     - Sale «Nadie firmaba que lo hubiera quemado.». Queda «De su padre constaba una sola cosa, que había estado ahí, mirando.», porque es ancla. *(pendientes: cap-02, CORREGIR v46)*
   - No se tocan:
     - «se quedó firme, con la vista en un punto por encima de su cabeza»: es la posición de firme del subordinado (P-141).
     - «Él tenía el papel doblado en la mano.»: el «Él» marca el cambio de sujeto después de Malena.
     - Los CORREGIR de v15, v33 y v40 se cerraron así, con decisión registrada.

## cap-04

2. cap-04 · trama · BAJA
   - «—Eso me dijo por teléfono. ¿Cuántos más vienen detrás de usted?»: la primera oración se acota a lo que Pedro le dijo por teléfono en cap-03, que no venía por ella. Por ejemplo, «Que no venía por ella, eso me dijo por teléfono.». El parentesco recién lo dice en el porche. *(CP A-01)*

## cap-07

3. cap-07 · trama · MEDIA
   - Quién dice el nombre. Hoy «—Ana Levín, Breslau.» puede leerse como réplica de Pedro. El nombre lo dice Lucía, a continuación de «—Había una chica pelada. Decía nombres.», con atribución. Después viene el reconocimiento de Pedro: «Uno de esos nombres lo había leído de pie en el pasillo de Los Tilos, en la tinta verde de Rosa.» pasa a referirse a ese nombre. Las palabras se reordenan; no se agrega ninguna. *(CP A-02)*
   - Sale «Pedro vio que se le aflojaba la boca.». Es el segundo gesto de cara del capítulo. «Lucía parpadeó.» se queda porque es ancla. *(pendientes: cap-07, CORREGIR v33)*

## cap-12

4. cap-12 · prosa · MEDIA
   - Sale entero el párrafo de «Vieron el video de pie, inclinados sobre el teléfono.» a «…una mujer pasaba once minutos con los ojos abiertos, sin parpadear.». Repite lo que el lector acaba de ver: la aguja a cero y los once minutos. Sigue directo «—Con esto le devuelven el concurso —dijo Pedro.». Son unas −70 palabras. *(TP, «Arreglos» 1, el ritmo del medio; FP 11)*
   - No se tocan:
     - «Si la masa sumara derecho…», que es ancla de P-522.
     - La réplica de Iriarte «—Está en los papeles de los americanos: …Usted sabe quiénes.», que es siembra de PF-14 (P-020, P-173).
     - «—¡Holsenöy! ¿Me lo repite para el programa? Con la fecha.» (TP la deja).
     - La llamada a Susana.

## cap-19

5. cap-19 · trama · ALTA
   - «Le había pedido una sola cosa: que cuando ella volviera le sacara el cronómetro de la mano y anotara la hora de cada uno.» → «cuando **Nadia** volviera». Nadia está en la ronda, al lado del foco, y vuelve antes que Lucía. En media oración se dice que los que volvieran antes le dijeran la hora de su propio teléfono. No hace falta otro testigo. *(CP B-01)*

## cap-21

6. cap-21 · trama · BAJA
   - «Me lo contaba en el galpón, mientras.» → «en la lancha». Es donde el prólogo pone esa conversación («en un castellano de galpón», en la lancha de 1952). *(CP A-05)*

## cap-22

7. cap-22 · trama · ALTA
   - «Lo que había costado Capilla, más caro acá porque el campo era más fuerte, y dividido por diez, le daba dos horas.» → «más caro acá porque **la Anomalía era menos profunda**». El resto de la oración queda igual, y el divisor sigue aparte y sin medir, como ya dice el texto («El divisor no lo había medido nadie.»). Así la regla queda en el mismo sentido que en cap-10 («más adentro cuesta menos»), y el error de la proyección es de Lucía y no del lector. *(CP A-06; EP ALTA 1, la parte que procede)*

8. cap-22 · prosa · MEDIA
   - El párrafo de «Contó los días que lo había tenido apagado.» a «En el viernes perdió por dónde iba.» queda en una sola oración: que contó los días que había tenido el teléfono apagado y perdió la cuenta en el viernes. Es la culpa por Julián, y basta un renglón. Son unas −80 palabras. *(FP 10)*

## cap-25

9. cap-25 · trama · ALTA
   - «Lucía conocía ese despacho: la ventana al lago y la silla de las visitas más baja que la de él.»: Pedro todavía no dijo el apellido, así que Lucía piensa en un despacho que conoce. Es una sospecha y no un dato. El resto de la oración y la tesis en birome roja quedan igual. *(CP B-02)*
   - «—Ya sé —dijo Lucía.» → «—Lo sospechaba —dijo Lucía.». La escena pasa de la sospecha dicha a «—Lo sabía en mayo.», que queda. *(CP B-02; EP BAJA 20)*

## cap-26

10. cap-26 · trama · BAJA
    - «cosidas por el doblez» → «con las marcas de la costura en el doblez». En cap-24 Pedro cortó el hilo. *(CP A-07)*

## cap-27

11. cap-27 · trama · MEDIA
    - «En el Brazo, ese reloj se le atrasaba.» → «En el Brazo a veces le parecía atrasado.». El reloj de bolsillo no falla: es el que certifica las 02.14. *(CP A-08; EP MEDIA 13)*

## cap-28

12. cap-28 · prosa · MEDIA
    - Se aprieta el juzgado. Esto absorbe lo que quedaba sin aplicar de la línea de pendientes de la alfa, y al cerrarse se resuelve. *(FP 8; pendientes: cap-28, lecturas completas de la alfa)*
      - Sale «—La doctora habilitó horas —dijo—. Tienen hasta que terminen.».
      - La llamada por los buzos queda en una oración indirecta, de «La secretaria habló poco por teléfono, dictó el número del expediente y tapó el tubo.» a «Los tienen el jueves 23. Antes no.». Tiene que conservar que los buzos de apoyo se los piden a la Armada y que los tienen el jueves 23, porque Olaciregui lo cita en cap-30.
      - Salen «Señor Freire, ¿tiene abogado?», «—No.» y «—Como testigo no lo necesita. Si lo cita la fiscalía, sí. —Dejó que la secretaria terminara la línea—.». Queda «¿Va a declarar?».
      - Salen «—Nombre y grado —dijo la secretaria.» y «—Pedro Freire. Capitán de navío, retirado.».
      - Salen «—Eso no es un nombre, señor Freire, y la advertencia que le hice lo cubre a usted, no a quien le prestó la llave.» y «—Es lo que voy a decir de la llave.».
      - Son unas −120 palabras.
    - No se tocan:
      - Medina y el secreto militar, con «—Lo pensé en los dos aviones, doctora. No.» (P-051).
      - «¿Promete decir verdad?», «Prometo.», «Una declaración falsa o reticente es delito» y «De alguien que ya no tiene pase.» (P-518).
      - «Me niego.» y el acta «Preguntado por quién le impartió en 1997 la orden de entregar el sobre, se niega a responder».
      - «Notifíquese con un día de anticipación.» (manda la página; la cronología se alinea, CP A-09).

## cap-29

13. cap-29 · trama · ALTA
    - La anotación del sobre: «7/26. 0,62: promedio, sin capas. Capas: 0,731. Cierra. L. E.». La causa cambia a la mezcla de la inclusión con la roca de alrededor. Cualquier roca da 0,593 (cap-01) y la inclusión sola 0,731, así que 0,62 es una medición de las dos juntas. «Cierra» y la firma «L. E.» quedan. *(CP B-04)*
    - «Dos minutos después levantó los dedos.» → «**Un** minuto después». En «Yo, veinte: veintitrés menos mis tres.», el descuento dice que son los tres minutos desde que arrancó el cronómetro. Así queda la salida en 3:10 y el cambio en 1:10, como fija la cronología. *(CP B-05)*

## cap-30

14. cap-30 · trama · ALTA
    - En el regreso de Pedro, «Del montón donde había estado la cocina asomaba la caja del reloj de pared, derretida hacia un costado.» pasa a decir que, del lado del comedor, entre la ceniza, asomaba el péndulo del reloj de pared, torcido. En cap-23 la caja «se había ido con el resto». Más abajo, «…la nieve lisa sobre la ceniza y la caja del reloj.» → «y el péndulo». *(CP B-06)*

15. cap-30 · prosa · MEDIA
    - Una sola llamada al juzgado por día. En «Pedro colgó. A la noche, por el mismo teléfono, la secretaria le leyó el acta de los gendarmes…», queda «Pedro colgó.» y sale el resto del párrafo, hasta «…mientras durara lo de la columna en la ruta.».
    - En la llamada del lunes:
      - salen «—Esa gente trabaja de noche.» y «—Lo que usted dijo el sábado consta, señor Freire. Está agregado al expediente.»;
      - «—Gendarmería informó que no tiene efectivos. Se lo leí ayer, señor.» pasa a decir que no tiene efectivos para la noche, sin el «Se lo leí ayer».
    - Salen dos explicaciones que el lector ya sabe:
      - «Lo de los buzos lo había dicho la secretaria en la sala, delante de él, y Pedro no lo había unido hasta ahora.»;
      - «Lo que él dijera de la barcaza por el teléfono de ella lo iba a leer el padrino antes de la noche.». «—El lago.» ya lo muestra.
    - Son unas −130 palabras. *(FP 3 y 6)*

## cap-31

16. cap-31 · trama · MEDIA
    - «Desde el 28 la bola ya no se queda quieta» → «Desde el 28 **de agosto**». La hoja es de septiembre y el 28 es de agosto. *(CP A-12)*
    - «Gendarmería baja al alba.» → «Gendarmería baja **el jueves** al alba». *(CP A-13)*

## cap-33

17. cap-33 · trama · ALTA
    - Regla del objeto (R5). «El casco se corrió un dedo hacia lo negro. Lucía vio bajar el hombro de Pedro con él, y volver a su lugar.» pasa a decir que el casco no se movió, y que con el golpe de la faja bajó el hombro de Pedro y volvió a su lugar. Lo que Pedro pide quieto queda quieto. No se registra ninguna excepción y la ficha ya está corregida. *(CP B-07; pendientes: cap-33, REGLA DEL OBJETO)*
    - «la orilla quedaba para Ibarra, y lo de arriba también.» → «la orilla quedaba para **ese hombre**». Lucía nunca oyó el apellido, y el lector tampoco. *(CP B-08; TP «Qué me confundió» y «Arreglos» 2; FP 4)*

## cap-34

18. cap-34 · trama · ALTA
    - Geografía y hora, para el clímax:
      - La primera oración, «Pedro tenía a un ausente agarrado por debajo de los brazos…», lleva la hora delante («Pasadas las dos,»).
      - «—Con nevada no cruza nadie hasta la luz.» pasa a decir que «para allá», a la playa de la galería, no vuelve a cruzar nadie hasta la luz.
      - *(TP «Arreglos» 3, «Qué me confundió»; EP BAJA 21)*
    - «Miraba a la gente de la playa, debajo de la ladera, no a las piedras.» pasa a decir que Tomás miraba las piedras que caían sobre la gente de la playa. El pedido se lee antes de que pare el reloj, y el reloj solo certifica la hora. Lucía conserva su selección más chica (alumbra las piedras que quiere). *(CP B-10; EP ALTA 3, la parte que procede)*
    - El parte de Pedro. Después de «…el que tenían ellos entre dos gendarmes.» y antes de «—Por orden del contraalmirante retirado Ernesto Olaciregui —dijo.», Pedro le repite al oficial, con las mismas palabras, lo que Olaciregui le anunció en el muelle quemado de Tomás: «Si no se puede, lo cerramos con lo que haya adentro.». Una oración en estilo indirecto con la cita. Así el nombre se apoya en lo que oyó y no en lo que dedujo. «—Por orden del contraalmirante…» queda tal cual. *(EP ALTA 4; CP A-14)*
    - La elección del prefecto. Después de «—¿Él?» / «—Él.», el de más grado le dice al oficial de la libreta, en una réplica corta, que eso no va en un parte. El oficial lo escribe igual: sigue «Olaciregui tenía los ojos en el agua. El oficial escribió, y Pedro vio salir debajo del lápiz «contraalmirante (R)»…», sin cambios. Pedro lo ve. Es la elección anterior que paga cap-37. *(EP ALTA 6)*
    - Balance: unas +55 palabras.

## cap-35

19. cap-35 · trama · ALTA
    - «—Esa sesión no fue de él.» → «—El registro no dice quién abrió esa sesión.». La exoneración de Gastón por la filtración sigue igual. La confesión de Kreimer llega después, en su cama. *(CP B-11)*
    - «—¿Cuánto me cobró el turno? —preguntó Kreimer.» → «el turno **en la playa**». La hora quince es su relevo en el agua y no sale del registro del TOF-SIMS. *(CP A-15; EP MEDIA 16, la parte que procede)*
    - «por Hollis, el hombre que Gendarmería había parado en Samoré» → sin el nombre, que nunca se sembró. Pasa a ser el americano de la barranca, el del fusil, que Gendarmería había parado en el paso de Samoré. *(TP «Qué me confundió» y «Arreglos» 5)*
    - «Por lo que había dicho ante la comisión de Diputados le abrían un sumario.» → sin la comisión, que no está en página: por lo que había declarado le abrían un sumario. *(TP «Qué me confundió»)*
    - Extensión: se acepta el largo, unas 3.500. La ficha ya dice 3.500 y ninguna escena se va (ver «Fuera del plan», EP ALTA 5).

## cap-37

20. cap-37 · trama · ALTA
    - «—Un cronómetro que no sea el mío —dijo Lucía, y le dio el cronómetro de su padre a Gastón.» → «—Cronometrá vos —dijo Lucía, …». El resto de la oración queda. *(CP B-12)*
    - El prefecto. En «—El de la libreta, en la playa —dijo Pedro por el altavoz—. El que borró «derrumbe» y escribió «voladura». ¿Le van a avisar?», la segunda oración nombra la elección que se sembró en cap-34: el que escribió el nombre cuando su superior le dijo que eso no iba en un parte. «¿Le van a avisar?» y «—No le pedimos nada —dijo Lucía—. Que elija él.» quedan. *(EP ALTA 6)*
    - La cadena es una sola (R9). Después de «Susana entró del brazo de un voluntario, se sentó en la colchoneta de la izquierda del casco y estiró la mano.», va un gesto breve: los que encabezan las cuatro filas se toman de la mano hasta la de Susana. Media oración. *(CP A-16)*

21. cap-37 · prosa · MEDIA
    - En el párrafo de la resolución (desde «Nadia la sabía de memoria y empezó por el final: no ha lugar.»):
      - «Estados Unidos reclamaba el elemento por la Cancillería, la Cancillería pedía prudencia, y la audiencia por ese pedido quedaba fijada para el lunes 21.» queda en la audiencia por el pedido de Estados Unidos, fijada para el lunes 21. Ese dato es de P-520.
      - Sale «Los peritos médicos medían el riesgo para la vida de la solicitante con los números que Lucía les había dado.».
      - La cita «fuera de la Anomalía, se duerme» y «—Con la coma y todo…» quedan.
    - La nota técnica: «Según la nota, su colega de Hermanus no veía una caída equivalente el 23 de julio, y la de junio coincidía con actividad geomagnética. Gastón leía como local la de las dos y catorce, de su estación frente al Brazo, y no le encontraba causa natural.» se reduce a una oración: la de junio, geomagnética; la de las dos y catorce, local y sin causa natural. Quedan «su amigo de Hermanus» (P-504), «En la tercera hoja, el lóbulo de África…» (P-035) y «—Pudiste separarlas».
    - Unas −60 palabras. *(FP 2; TP, la mesa del plan)*
    - No se toca «Osvaldo, que en paz descanse…»: es la confirmación de la muerte de Kreimer.

## cap-38

22. cap-38 · trama · MEDIA
    - Sale «La Custodia había llegado a la casa de Tomás por lo que ella le contó a Gastón y Gastón le escribió a él, al teléfono que le leían.». La oración siguiente queda «A la mañana no le dijo que la había oído.», sin «y eso tampoco». La culpa del teléfono ya está en página donde pesa: en cap-20 («Las fotos de la carta y del sobre…»), en cap-23 («Los dos mensajes del domingo habían viajado por el mismo teléfono…») y en cap-27 (P-106). Acá era una explicación sin fuente. *(CP A-17; FP 3; TP «Pagos sin eco»)*

## cap-99

23. cap-99 · trama · ALTA
    - «con una edad que ponía al chico de la galería en 1906» → «**hacia** 1906». Es la estimación de Lucía por la edad del memo. El año exacto lo dice la abuela en la escena 1. El registro «26°38′S 15°09′E. 1906. Un nombre» queda como está, porque es el epígrafe del prólogo (P-046). *(CP B-13)*
    - «Después fue oficial de las SS.» pasa a decir de dónde lo sabe Lucía: el recuerdo del chico era de él de grande, del oficial con uniforme de las SS que tocó el casco una vez en Silesia. Ese oficial está en su planilla, en el epígrafe de cap-31. Una oración y no más. El apellido sigue saliendo del memo, que es lo que dice el párrafo de octubre. *(CP B-13; EP MEDIA 19)*
    - «—Lo sé desde octubre —dijo Lucía.» → dicho a Abigail («le dijo Lucía a Abigail»), para que no se lea como respuesta a su propia explicación. *(EP MEDIA 19)*
    - Después de «—Le escribí a la namibia en diciembre —dijo Malena, bajo—. Que vos la oíste.», media oración que diga que Lucía se lo había contado a Malena en el hospital, sin el nombre. *(CP A-18)*
    - Balance: unas +30 palabras.

## Epígrafes (epigrafista; continuidad actualiza el ledger)

Son tareas de `epigrafes/parte-4.md` y `epigrafes/parte-5.md`. No son ítems de capítulo.

- **E-1, cap-28** (`parte-4.md`). En el asiento del 4 de julio, «Desde la noche del aparejo duerme sentado en el pasillo de proa y no entra a la cámara de popa ni a buscar su ropa» → «Desde que entregamos a Adler al mar duerme…». En el asiento de cap-26, Brandt todavía le moja la boca a Adler en esa cámara. *(CP B-03; ancla de P-203)*
- **E-2, cap-30** (`parte-4.md`). «De Horten salimos 56, con 2 pasajeros.» → «De Horten salimos 56 de dotación y 2 pasajeros.». Así cierra el 54 que publica Malena. *(CP A-11; EP MEDIA 14; ancla de P-203)*
- **E-3, cap-34** (`parte-5.md`). «Contacto: la mano desnuda sobre la astilla de H-9, partida por él con una sierra de laboratorio.» → «Contacto: la mano desnuda sobre la astilla desprendida al serrar la piedra H-9.». La sierra corta la roca; la astilla no se deja cortar (`sistema.md` §1). *(CP B-09)*
- **E-4, cap-36 → cap-35** (`parte-5.md`). Prioridad ALTA. La entrada del oficial de 1984, que hoy está en `## cap-36` y no se imprime, pasa entera al final del epígrafe de `## cap-35`, después de «Nadie le separó la mano.». La sección `## cap-36` sale del archivo; su texto se guarda en `.thrash/epigrafes/parte-5-cap-36.md`.
  - Se ajusta una sola línea: «La galería del Brazo, la cámara. Inspección de mayo.» → «Misma cámara. Inspección de mayo.», como en la entrada de Brandt.
  - Quedan letra por letra las cinco anclas de P-077: «Un oficial, 1984. Joven. Solapas anchas.», «Lo grabado en esa cámara hasta entonces», «Dijo, con la palma todavía apoyada, hacia alguien fuera de la luz:», «Voz: pareja; baja al final.» y «Denuncia: no consta.».
  - Por qué cap-35: es el capítulo donde Pedro dice el nombre que esa planilla deja sin cara y sin denuncia («Ernesto Olaciregui. Era mi jefe.»), y la voz ya se pagó en cap-33.
  - Continuidad cambia la fuente de siembra de P-077 a «epígrafe parte-5 (cap-35)», y `libro.py siembras` tiene que dar 0. *(pendientes: epígrafe de cap-36)*

## Fuera del plan

- **EP ALTA 1, lo que suma.** Se descartan dos referencias nuevas en la planilla antes de la galería (+100 a 150 palabras de aritmética, lo que FP pide sacar). La regla ya está en página: cap-10 («más adentro cuesta menos»), cap-17 («Capilla: ¿13?», «la única lejos del mar») y Silesia en cap-26. Con «menos profunda» (ítem 7) el sentido queda inequívoco.
- **EP ALTA 2 (cap-30, la fecha de la maniobra).** El motivo de Olaciregui ya está en página: «Vos sos de los nuestros, Pedro. Por eso vine yo. Quedate lejos esta semana.» Le da la fecha a un hombre que todavía cree suyo, y ese error es su carácter. Además los buzos del jueves la hacen deducible. Tocar el gancho del capítulo («El miércoles a la noche lo hundimos…») cuesta más de lo que arregla.
- **EP ALTA 3, lo que suma.** No se siembra la selección por zonas en cap-22 ni en cap-29 (+90 a 150). Con B-10 (ítem 18) Tomás mira lo que aquieta, y la fórmula que el lector tiene, «Aquieta lo que alguien ve», alcanza para la selección de Lucía, que alumbra las piedras.
- **EP ALTA 5 y FP 1 (cap-35, −850 a −1.150; −20 a −25 %).** Se acepta el largo, unas 3.500, y la ficha dice 3.500. La alfa ya sacó 1.250 palabras. Lo que queda es una fila de cierres, cada uno de un arco con nombre (la Parte Cinco necesita caída real): Malena–Lucía, Lucía ante la ley, la Chola, Kreimer, Javier con el reloj de las 02.14 (P-057), la carbónica y el nombre (P-518), y la Base. Llegar a 3.100 exige sacar Los Tilos o la Base, que son pagos. La barrera del Centro no se corta: siembra P-502 y dice que el casco está en el pabellón viejo.
- **EP MEDIA 7 (cap-04 y cap-24 a cap-35, la garantía).** Suma de 40 a 80 palabras de trámite y FP pide lo contrario. El hilo se entiende: el certificado de junio, «con un certificado que decía lo que la médica veía» en cap-35.
- **EP MEDIA 8 y FP 11 (cap-12, Iriarte).** Lo que queda del museo es siembra (P-020, P-173) o el pago de Holsenöy. La coincidencia de Malena ya está sembrada en la misma escena («hoy viene la prensa, una chica de Buenos Aires, de *La Sonda*»). El corte que procede es el del ítem 4.
- **EP MEDIA 9 (cap-17).** La sesión del hostal ya se redujo en la alfa a la cifra y la columna.
- **EP MEDIA 10 (cap-20, «Seventeen minutes, in your kitchen»).** La página es coherente: en cap-12 Lucía copia a la memoria y borra el video del cesio, y el de la cocina sigue en el teléfono que roban en cap-13 («Los videos. Las fotos de las hojas. Todas.»).
- **EP MEDIA 11 (cap-22, 23.06 contra la marca de la planilla), MEDIA 12 (los fragmentos de H-9) y MEDIA 17 (los setenta y siete días).** Las tres agregan cuentas o inventario. H-9 cierra en página: la carbónica dice «H-9: se retira al archivo» y Medina lleva al juzgado la caja «H-9 — 1997». La cuenta de cap-37 se puede seguir en el dorso de la resolución.
- **EP MEDIA 15 (cap-32, la intención de Wade).** Ya la siembran la llamada de Dekker en cap-29 (las boyas) y la promesa de junio en cap-31 (hundirlo donde llegan los vehículos de la empresa).
- **EP MEDIA 18 y TP «Arreglos» 7 (cap-38, el almuerzo del domingo 11).** El párrafo corto de la beta se queda («Lo tapó con la mano mientras escribía.» siembra el renglón que cobra el epílogo, P-097) y la Parte cierra en Pedro («Había dormido de corrido.»). No se agrega escena: es cola, y FP pide menos cola. La línea de la verificación de la alfa que lo sacaba queda resuelta con esta decisión.
- **EP BAJA 22 (cap-37, la muerte de Kreimer).** «Con lo del páncreas» (cap-35), la cama vacía y «que en paz descanse» alcanzan. TP lo entendió.
- **TP «Arreglos» 1, fundir sesiones de cap-09 a cap-12.** Es una reestructura de la Parte Dos y la postbeta no la hace. La sesión del contador y la de los ocho kilos ya están en la misma escena de cap-12, y el recorte que procede es el del ítem 4.
- **TP «Arreglos» 4 (cap-31, la mesa de planes).** cap-31 ya se apretó en la alfa (−300); lo que queda (la franja rayada, «Ahí no se sienta nadie», la contingencia) es la geografía que TP pide para el clímax. cap-37 se aprieta en el ítem 21.
- **TP, antagonista y «el de los guantes».** Agregan escena. Olaciregui ya dice lo que pierde («mientras no lo mirara nadie»).
- **FP 3, el resto.** cap-20 y cap-23 son las dos veces que el teléfono intervenido tiene que decirse: en cap-20 Pedro lo deduce y en cap-23 actúa. cap-25 (la tarjeta y el clip) es un gesto con remate («*Embedded*») y no se toca.
- **FP 4, el intercambio de Gastón en cap-33** («—¿Y por qué no llevamos ahí a los que vuelvan?»). Explica por qué la gente se queda bajo la ladera, que es justo la geografía del clímax que TP no entendió.
- **FP 5 (cap-26), FP 7 (cap-29), FP 14 (cap-31).** Ya se apretaron en la alfa. La llamada de Dekker en cap-29 es respiro y siembra (las boyas).
- **FP 9 (cap-19).** El párrafo siembra «¿se despierta con el uso?» (P-174, P-034).
- **FP 12 (cap-13).** No es un resumen: hay una decisión con costo (Lucía elige la caleta sobre el micro a Bariloche) y la llamada a la madre.
- **FP 13 (cap-10), FP 15 (cap-99, el correo de Abigail) y FP 16 (cap-00, cap-04, cap-16, cap-24).** Son capítulos que no se tocan por otra causa, o el pasaje es ancla (el correo lleva P-504 y P-505). Una vuelta entera por una frase no compensa. Si la gamma pasa por ellos en pruebas, son candidatos.
- **CP A-03 (cap-07, cap-08 y el epígrafe de cap-38, «Pedido: medirla.»).** Es el registro seco de la planilla, y el efecto está en la línea siguiente («Al apoyar la mano, la mesa dejó de vibrar.»).
- **CP A-04, A-09 y A-10.** Son de `biblia/cronologia.md` (continuidad): A-04, de mié 3 a lun 29/6; A-09, notificación con un día de anticipación; A-10, el patrón de julio con la yerba de un kilo, el nailon y el clavo nuevo. Manda la página.
- **CP A-19 (la nota del autor anunciada en el preliminar).** Es de la gamma: el investigador revisa `capitulos/nota-del-autor.md` y la compilación final la incluye.
- **Pendientes que quedan abiertos.**
  - cap-38: las grafías Grünspan y Weisz contra Yad Vashem, que hace el investigador con web en la gamma. La ficha (el resultado de la escena 1 y el pasaporte) y el cálculo del dossier («Diez días y once horas», desde las 00.10 del domingo 20) ya se corrigieron.
  - cap-99: las coordenadas de P-046, que verifica el investigador con web en la gamma.
  - cap-99, P-194: la fila del ledger la ajusta continuidad en el cierre de cap-99 o en la gamma.
- **CORREGIR rechazados.**
  - cap-00, «—No viste nada.»: es deliberado. El padre tutea a Tomás por primera vez, y el ledger (P-082) lo registra.
  - cap-02, v15, v33 y v40: «se quedó firme… por encima de su cabeza» es la posición de firme (P-141); el «Él» marca el cambio de sujeto; «De su padre constaba una sola cosa…» es ancla.

CAPITULOS: cap-02, cap-04, cap-07, cap-12, cap-19, cap-21, cap-22, cap-25, cap-26, cap-27, cap-28, cap-29, cap-30, cap-31, cap-33, cap-34, cap-35, cap-37, cap-38, cap-99
TIPO cap-02: trama
TIPO cap-04: trama
TIPO cap-07: trama
TIPO cap-12: prosa
TIPO cap-19: trama
TIPO cap-21: trama
TIPO cap-22: ambos
TIPO cap-25: trama
TIPO cap-26: trama
TIPO cap-27: trama
TIPO cap-28: prosa
TIPO cap-29: trama
TIPO cap-30: ambos
TIPO cap-31: trama
TIPO cap-33: trama
TIPO cap-34: trama
TIPO cap-35: trama
TIPO cap-37: ambos
TIPO cap-38: trama
TIPO cap-99: trama

## Gamma: correcciones de trama

24. cap-22 · trama · ALTA
   - «Al fondo había un banco de roca seco, medio metro más alto, y contra la pared del banco estaba el casco, sobre lo que quedaba de un cajón.» → «Al fondo, la roca subía en gradas hasta un banco seco, más alto que ella, y contra la pared del banco estaba el casco, sobre lo que quedaba de un cajón.»
   - «Salió del agua por el lado opuesto al recostado y subió al banco.» → «Salió del agua por el lado opuesto al recostado, tiró arriba la bolsa y la manta y subió al banco por las gradas.»
   - Antes de «Una gotera daba en el borde del banco, al lado de una piedra con una veta blanca, y la alumbró.», una oración nueva: «Un palmo abajo del borde, la roca tenía una raya clara, pareja de punta a punta: hasta ahí había llegado el agua algún año.»
   - «Él bajó del banco y se fue por el agua hacia el túnel, de espaldas al casco.» → «Él bajó del banco por las gradas, de a una, y se fue por el agua hacia el túnel, de espaldas al casco.»
   - Nada más cambia: «banco» sigue siendo la palabra en todo el capítulo; «al pie del banco, en el agua baja» (Vogel), «cae contra la pared del banco y resbala hasta el agua» y «Cuando lo asientan en el banco» (el aparejo de 1952) ya concuerdan con un banco alto. Por qué: el lago sube hasta 3,40 m en los años altos (1985, 1995) y un banco a medio metro del piso se habría inundado; el recostado no seguiría «sentado contra la madera». Con el banco por encima de las crecidas, Brandt nunca estuvo sumergido y la raya del agua lo muestra sin explicarlo. Unas +40 palabras. *(dossier de cap-22, PROPUESTA 3 (a); `informes/pendientes.md`; `decisiones.md` 2026-12-02)*

## Gamma: bloqueantes finales

Sale de `informes/continuidad-gamma.md` (CG, B-01 a B-08) y de `informes/lectura-completa-estructura-gamma.md` (EG, ALTA 1 a 3). Criterio: el arreglo más chico que cierra la regla o la cuenta; ninguna escena nueva; ninguna frase ancla del ledger se toca. Balance: unas +140 palabras en ocho capítulos y un epígrafe. Lo que se descarta, con su cita, está en `decisiones.md` (2026-12-02, «Gamma: bloqueantes finales»).

25. cap-05 · trama · BLOQUEANTE (CG B-01; R17 de `biblia/sistema.md`)
   - «Cayó y rebotó contra la pata de la silla. Él tenía la mano estirada…» → entre las dos oraciones, una nueva: «La palma se le había ladeado, y la astilla resbaló a la mesa.» (la quietud ya se hizo con contacto; la ausencia empieza sin la mano encima).
   - «Cuando él parpadeó y cerró la mano sobre la astilla, escribió la segunda lectura…» → «Cuando él parpadeó y cerró la mano vacía, escribió la segunda lectura…»
   - «Él abrió la mano. La astilla estaba en la palma, donde la había puesto.» → «Él se miró la mano vacía y después la astilla, en la mesa.»
   - cap-09 **no** cambia: «23/4. Melipal, cocina. Mano. Sin pedido. Ausencia: 1 min 6 s» es la lectura de Lucía delante de Pedro, que no sabe del termómetro (A-2 de `cap-05-v13-continuidad.md`; PF-07). Ninguna ancla. **Biblia** (continuidad al cerrar): en la fila «Pedro y el termómetro» de `sistema.md` §6, agregar «la astilla se le resbala de la palma ladeada a la mesa al empezar la ausencia (R17)».

26. cap-29 · prosa · BLOQUEANTE (CG B-02)
   - «Yo, veinte: veintitrés menos mis tres.» → «Yo, veinte: veintitrés menos los tres que iban cuando solté.» Los veinte, el relevo al minuto y «un minuto diez» quedan. Ninguna ancla (el ledger cita la frase en P-038 como progreso sin ancla: continuidad actualiza la cita).

27. epígrafe parte-5 (`## cap-31`) · BLOQUEANTE (CG B-03)
   - «Contenido: nombres, uno detrás de otro, cada uno con la edad y el pueblo. En polaco, ídish, húngaro y alemán.» → «Contenido: nombres, uno detrás de otro, con el pueblo y a veces la edad. En polaco, ídish, húngaro y alemán.» Concuerda con cap-37 («A Rachela no le seguía ningún pueblo.») y con `quien-sabe-que.md` (cap-37: «nombres con pueblos y algunas edades»). **Ancla P-205** («Contenido: nombres, uno detrás de otro»): intacta, el cambio empieza después.

28. cap-32 · trama · BLOQUEANTE (CG B-04; el informe lo ubica en cap-31 a cap-33: la frase está en cap-32)
   - «Nadia iba entre ellos con un fardo de mantas plateadas, tirando una abajo y otra arriba de cada uno.» → «Nadia iba entre ellos con los cartones y un fardo de mantas plateadas: un cartón abajo y una manta arriba de cada uno.» Con ciento ochenta en la playa caben en doscientas sesenta y cuatro y sobra para el par de cada ausente (cap-33, cap-34: «una manta, otra encima»), y paga lo que cap-31 ya dijo («No alcanzan»; «Abajo aísla mejor que una manta»). cap-31 no cambia. Ninguna ancla.

29. cap-34 · trama · BLOQUEANTE + ALTA (CG B-05, B-06; EG ALTA 1)
   - «—¿Y su hijo? —preguntó.» → «—¿Y su padre? —preguntó.» (lo que se visita los domingos es Javier; «Usted tiene a quién ir a ver los domingos» ya concuerda). **quien-sabe-que.md** (continuidad): la fila de Tomás de cap-34 pasa a «Pedro ve a su padre los domingos y el padre ignora lo de la playa».
   - «Apoyó la palma en el casco. Miraba las piedras que caían sobre la gente de la playa, debajo de la ladera.» → «Apoyó la palma en el casco, y el casco dejó de correrse. Miraba las piedras que caían sobre la gente de la playa, debajo de la ladera.» (R3, R5, R14: el nuevo foco sostiene lo que Malena sostenía; concuerda con la fila de Tomás en `sistema.md` §6). El reloj y «Las piedras se pararon.» no se mueven (EG MEDIA 11 no entra).
   - Al final del párrafo que termina en «Le repitió, con las mismas palabras, lo que Olaciregui le había anunciado en el muelle quemado de Tomás: «Si no se puede, lo cerramos con lo que haya adentro».», una oración nueva: «Le aclaró al oficial que eso lo había oído y que lo que seguía lo deducía él, y que lo firmaba igual.» La línea siguiente, «—Por orden del contraalmirante retirado Ernesto Olaciregui —dijo.», queda **sin tocar** (es la cita de P-518 y P-074 en el ledger); la objeción del de más grado y «contraalmirante (R)» quedan. Ninguna ancla.

30. cap-35 · prosa · BLOQUEANTE (CG B-07)
   - «Arriba, en birome, alguien había escrito «Audiencia 4/8».» → «Arriba, en birome, alguien había escrito «Acta 13/5».» Lo que lee la jueza es el acta del secuestro (cap-10: «sin aportar datos de su identidad», firmada debajo de su respuesta); la indagatoria del 4/8 sigue por venir. `quien-sabe-que.md` ya dice «El acta de mayo» (fila de la jueza, cap-35): no cambia. Ninguna ancla.

31. cap-37 · trama · ALTA (EG ALTA 2)
   - Al final de la réplica que termina en «Con ciento ochenta, cada uno paga de seis a diez horas.», sin tocar lo anterior, dos oraciones más de Lucía: «Setenta y siete es el techo: la cuenta de la cámara, con el casco dormido. Mirado, baja.» (enlaza con la cascada de cap-22, cinco horas con el núcleo solo mirado, corregida en cap-29, P-515; R16).
   - «—Yo afuera de la cadena, con el suero, los once días. Y el que tiembla no entra.» → agregar al final: «Y nadie lo toca hasta que los que lo miran vuelvan en menos de un minuto.» (siembra el criterio que la escena de la noche ya cumple: «Cuando dos seguidos de la misma fila volvieron en menos de un minuto, escribió el renglón…»). Ninguna ancla; la cita de P-029 en el ledger sigue en página entera.

32. cap-38 · trama · ALTA (EG ALTA 3)
   - «Susana despertó antes que su hija. Se sentó en la colchoneta, buscó la mano de Lucía y no se la soltó más.» → «Susana despertó antes que su hija. Le dictó a Nadia lo primero que había oído: una sala con ventana al lago, un hombre de bigote que escribía, y su hija a los veintidós diciendo «confusión» y «de noche». Nadia lo anotó con la hora. Después Susana se sentó en la colchoneta, buscó la mano de Lucía y no se la soltó más.» (unas +40 palabras; cap-37 da el contenido: «los cuadernos de su padre mostraban confusión y que lo había visto tomar de noche»). La última visión de la mujer sigue siendo solo de Lucía. **quien-sabe-que.md** (continuidad): fila nueva de Nadia (y de la jueza, que recibe el cuaderno) en cap-38: lo que Lucía declaró en 2003, dictado por Susana. Ninguna ancla.

33. cap-99 · trama · BLOQUEANTE (CG B-08; EG MEDIA 14, que es el mismo punto)
   - «Rosa cerró el cuaderno. En octubre Lucía había encontrado en las fotocopias de Malena el renglón «E. Vogel, born Lüderitzbucht», con una edad que ponía al chico de la galería hacia 1906.» → agregar, antes de «Esa noche escribió…», sin tocar lo anterior: «Lo juntó con el pasajero de la bitácora que había reconocido esa bahía y con el uniforme de su ronda de Capilla.» (la identidad del oficial queda como lo que Lucía unió, no como prueba).
   - «—Lo sé desde octubre —le dijo Lucía a Abigail» → «—Lo junté en octubre —le dijo Lucía a Abigail». «*I wrote in November*» / «*I know*» quedan.
   - «El recuerdo era de él de grande, del oficial de las SS que tocó el casco una vez en Silesia.» **no cambia** (cita del pago de P-206 en el ledger). El epígrafe del prólogo («26°38′S 15°09′E. 1906. Un nombre.», **ancla P-046**) no cambia: «hacia 1906» ya marca la estimación, y el año de la abuela la confirma (decisión B-13 de la postbeta). El epígrafe de cap-31 no gana el apellido (P-206: el oficial no tiene nombre en el registro). **Biblia** (continuidad al cerrar): en `final.md`, escena 2 de cap-99, «que lo sabe desde octubre» → «que lo juntó en octubre».

34. `capitulos/personajes.md` (arquitecto, ya aplicado): «**Ewald Vogel**: oficial de las SS.» → «**Vogel**: alemán nacido en Lüderitzbucht, en el África del Sudoeste; la embajada de los Estados Unidos lo busca en 1947.» El nombre de pila no está en página (HS-02) y el grado adelantaba RV-11.

CAPITULOS: cap-05, cap-29, cap-32, cap-34, cap-35, cap-37, cap-38, cap-99
EPIGRAFES: parte-5
