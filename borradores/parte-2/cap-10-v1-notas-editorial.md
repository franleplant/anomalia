# cap-10 v1: notas del editor editorial

Lectura a ciegas. Contexto: solo `.trabajo/contexto-previo-cap-10.md`. No hay informe `-mecanico.md` de esta versión.

**Anclas, puntuadas antes de leer.** Ancla de 5 limpia (el laboratorio, el café, la planilla): prosa 5, ritmo parejo y párrafo cerrado con prolijidad. Ancla de 5 cargada (los bolsillos, «una silla resignada»): prosa 5, inventario y relativas encadenadas. Referencia B1/B2 (Borges, «Deutsches Requiem» y el arranque de *El jardín de senderos que se bifurcan*): prosa 9.

**Extensión y densidad.** El capítulo tiene unas 3.680 palabras. Marcas claras: 23 (las DUDA van aparte y no cuentan). Densidad: 6,3 cada 1.000 palabras. Como son más de dos cada 1.000, `prosa` no puede pasar de 5.

**Alertas de `libro.py metricas`, miradas en el texto.**
- *oración media ↓, párrafo medio ↓, cv de párrafo ↑*: en la mayor parte del capítulo no es un problema. El acta y el estacionamiento piden frase corta y el texto la usa bien («Quiso abrirla y no se abrió.»). El problema está en el pico, líneas 199 a 215: seis oraciones seguidas del mismo molde y dos párrafos de una línea en la misma escena (marcas 16 a 19).
- *diálogo ↑*: casi todo es diálogo que avanza (el comisario, Pedro). Donde sobra es en Gastón, que repite datos (marcas 8 y 9). Lo de Kreimer no es exceso de diálogo, es exposición (marca 5).
- *símiles ↓*: no es un problema. Hay un solo «como quien» (marca 15) y los demás símiles son de Gastón, en diálogo y con su voz («como las fotos de los cumpleaños»).
- *léxico ↓*: se nota en la repetición de sustantivos de objeto: mano (20), servilleta (11), campera y bolsillo (7 cada una). En la escena del guante, *mano* repetida es deliberada y funciona. *Bolsillo* y *campera* repetidos son lo que hace que el acta de apertura se lea como inventario de ropa.
- *mente ↑ / ref ↓*: solo hay dos (*justamente*, *solamente*), las dos en diálogo de Kreimer. No es un problema.

## 1. Marcas de IA

**Primer tercio (el registro)**

1. «y a las ocho, en Melipal, había raspado la escarcha del parabrisas con la tarjeta del seguro.» Detalle que no mueve nada, en el segundo párrafo de un allanamiento. La escarcha además vuelve dos veces más (líneas 181 y 207) y cap-09 ya cerró con *la escarcha intacta en el auto de Lucía*. **Corrección:** cortar la cláusula y dejar *La gerencia la había llamado a las siete y media para que estuviera en la sala a las nueve, “por la revisión”.*
2. «El comisario le miró la campera y después la copia que ella tenía en la mano, donde estaban los lugares.» El lector ya tiene «La orden decía laboratorio y pabellón. No decía campera.» seis párrafos antes; «donde estaban los lugares» lo vuelve a explicar. Es explicación redundante. **Corrección:** *El comisario le miró la campera y después la copia que ella tenía en la mano.*
3. «Cuando el comisario volvió, le dictó al agente otra cosa.» Vaguedad elegante en el único punto donde el lector quiere saber qué decidió la fiscalía: si la revisan o no. **Corrección:** decir el resultado: *Cuando el comisario volvió, le dictó al agente que no se procedía a la requisa personal.* (o lo que sea, pero dicho).
4. «El perito la miró por encima del contador. El agente agregó las dos palabras.» Repite el molde de «El agente lo anotó con guion.», dos réplicas antes: Lucía corrige y el acta obedece. La primera tiene gracia y la segunda la gasta. **Corrección:** quedarse con una sola. Si queda «Por hora», cerrar con «El perito la miró por encima del contador.» y cortar la oración del agente.
5. «sobre todo ahora, que la Fundación Pfister nos ofrece fondos para la custodia del material, justamente para que estas cosas no pasen.» Kreimer le habla a un comisario y la información va al lector. Es diálogo-exposición metido en la cola de una oración de casi cien palabras. **Corrección:** cortar la cláusula de Pfister. Si la ficha la necesita, que el comisario reaccione («¿Qué fundación?») y Kreimer no conteste.
6. «Kreimer miraba al comisario. Lucía le devolvió el acta al agente.» Ritmo uniforme: cinco oraciones seguidas de sujeto, verbo y objeto en el párrafo de la firma, y estas dos no mueven nada. **Corrección:** cortarlas. Pasar de «H-41 no estaba en ninguno de los renglones» a «El de Mantenimiento firmó debajo de ella con la lengua entre los dientes.»

**Segundo tercio (Gastón y la nota)**

7. «el trípode en tres patas sueltas, la batería en el piso, los cables enrollados y atados con alambre. Había un termo, un mate y un paquete de servilletas de papel al lado de la morsa.» Dos listas heterogéneas de tres seguidas (la cuenta permite una por capítulo) y un inventario de banco de trabajo. **Corrección:** *En el banco de trabajo estaba la estación magnética, desarmada.* El mate y las servilletas entran cuando él los agarra, que ya pasa más adelante.
8. «—Veinte dice la ESA, que mide desde arriba. Dieciocho es el mínimo desde el cuarenta y cinco.» La segunda oración repite el dato del párrafo anterior («Desde el cuarenta y cinco el mínimo se corrió unos dieciocho kilómetros por año»). Junto con la ESA, la segunda anomalía y África, el tramo se vuelve volcado de investigación: el cálculo de Lucía solo necesita que el campo es más flojo en Constituyentes y en Mar del Plata. **Corrección:** cortar «Dieciocho es el mínimo desde el cuarenta y cinco.» y quedarse con una de las dos curiosidades (los dos óvalos o la ESA), no con las dos.
9. «todo esto se viene corriendo y ahondando desde antes de que naciéramos» Es la tercera vez que Gastón dice que la mancha camina y se ahonda (líneas 121 y 129). **Corrección:** *¿Acá? Más campo. La mancha estaba más lejos. Lo que vos ves en la servilleta es una foto de este año, que el año que viene ya no sirve, como las fotos de los cumpleaños.*
10. «—Por nada no se pregunta por un año —dijo Gastón, y lo dejó pasar.» Réplica en eco que da vuelta la palabra del otro, justo lo que la voz de Gastón no hace. «Lo dejó pasar» repite además la línea 15 («la dejó pasar»). **Corrección:** que Gastón encadene en lugar de rematar, por ejemplo *—Nadie pregunta por un año por nada. El noventa y siete fue el de…*, y que se corte solo. O cortar la réplica entera y pasar al dedo sobre Mar del Plata.
11. «Ella lo tomó. Él no hizo otro chiste.» El narrador señala lo que el párrafo siguiente ya muestra (Gastón habla sin chiste del usuario). **Corrección:** cortar «Él no hizo otro chiste.»
12. «Afuera ladró un perro y otro le contestó más lejos.» Es un detalle que está en cualquier novela, puesto para medir el silencio. La oración siguiente ya lo mide mejor («Gastón esperó lo que se tarda en enfriar un mate.»). **Corrección:** cortarlo.
13. «Estaba ahí desde 2004, y ella lo había visto cada vez que le daba cuerda.» La frase plantea la pregunta (¿por qué nunca lo leyó?) y la deja sin respuesta, y así la siembra se ve demasiado. **Corrección:** o un acto que lo explique (*Desde 2004 le daba cuerda sin sacarlo.*), o solo «Estaba ahí desde 2004.»

**Tercer tercio (el estacionamiento y la cabaña)**

14. «Las columnas de esa punta daban luz blanca, salvo una, más vieja, que daba anaranjado. Los autos que habían pasado el día a la sombra del paredón ya tenían escarcha en el techo.» La columna anaranjada no se usa nunca (en la acción solo cuenta «la columna blanca») y la escarcha es la tercera. El párrafo entero es de lugar, antes de que pase algo. **Corrección:** *Lucía dejó el auto en el extremo, contra el paredón del fondo, bajo una columna de luz blanca.*
15. «Tenía sesenta y pico y la cara ancha, y Lucía le había visto esos guantes una vez» La ficha de edad y cara entra en plena acción, cuando ella está rodeando el auto. Lo que el punto de vista usa son los guantes. **Corrección:** «Lucía le había visto esos guantes una vez, detrás del vidrio de una cabina, mientras Pedro le decía bajo quién era.»
16. «Lo dijo sin levantar la voz, como quien lee.» Es la comparación de molde y explica una frase que ya suena a parte leído («Se procede a recuperar el elemento.»). **Corrección:** cortar la oración. Pasar directo a «Lucía metió la mano derecha en el bolsillo de adentro de la campera.»
17. «Le agarró la muñeca. La desnuda, entre el puño de la campera y el bolsillo.» El fragmento sin verbo está puesto para efecto, y *desnuda* tiene dos referentes: la mano de él acaba de quedar desnuda en el párrafo anterior. Hay que releer. **Corrección:** *Le agarró la muñeca con la mano desnuda, entre el puño de la campera y el bolsillo.*
18. «Le dolía la muñeca. Le temblaban las rodillas. Él no parpadeaba.» Emoción de manual (las rodillas) y tres oraciones del mismo molde en el pico. Lucía, según su percepción, se mira las manos para saber si el temblor es suyo: eso es de ella; las rodillas son de cualquiera. **Corrección:** *Le dolía la muñeca. La mano libre, contra la camioneta, le temblaba, y era la suya. Él no parpadeaba.*
19. «Se miraron.» Es el segundo párrafo de una línea en la escena (el primero, «Tiró.», es el que marca el giro) y es un gesto de catálogo. **Corrección:** cortar. «Ella aflojó primero.» ya marca el giro.
20. «En el mismo instante él parpadeó. Habían vuelto juntos.» La segunda oración explica lo que la primera mostró. **Corrección:** terminar en «En el mismo instante él parpadeó.»
21. «con la mano desnuda abierta y lejos del cuerpo» / «con la mano todavía separada del cuerpo» Repite la misma imagen en dos párrafos seguidos. **Corrección:** en el segundo, *Él se dio vuelta y se fue entre los autos, rápido.*
22. «Pedí que dejara de tirar, y la mano se quedó agarrada. Solté. Se vino conmigo.» Recapitula la escena que el lector acaba de leer, paso por paso. **Corrección:** *—Me agarró con la mano desnuda y se vino conmigo. Vimos lo mismo. La chica que dice nombres.*
23. «—A los barcos no.» / «—Si es el campo.» / «—Por eso hay que ir a medirlo.» Tres réplicas en eco seguidas, y la tercera abre con *Por eso*, que la cuenta permite una vez por Parte. Suena a esgrima armada. **Corrección:** dejar «—Si es el campo.» de Pedro y que Lucía conteste con el acto: *—Mar del Plata tiene un puerto y usted tiene un departamento.* O «—Hay que ir a medirlo.», sin *Por eso*.

**Menores, que van con la marca vecina:** «arrancó y se quedó en marcha» (línea 305) y «con el motor en marcha» (línea 311) repiten la imagen en tres párrafos; cortar la segunda.

**DUDA (no cuentan para el techo)**
- «Miraba a quien la miraba y no bajaba los ojos.» La simetría suena a fórmula, aunque es la frase de Hanna que el capítulo necesita. Probar *Miraba de frente y no bajaba los ojos.*
- «Llegó a la cabaña con la primera luz gris.» Roza el detalle genérico. Alcanza *Llegó a la cabaña al amanecer.*
- «—Porque anoche tenía un número. Ahora tengo tres.» Es una réplica armada para el oído, y no queda claro cuáles son los tres (¿los dos veinticuatro y la nota?, ¿la nota, la servilleta y los minutos?). Si queda, que el lector pueda contarlos.
- Claridad, para continuidad: el reloj de la entrada marca «las siete y cuarenta» al pagar y «las ocho y cuatro» al volver. Los veinticuatro minutos se cuentan desde la caja, no desde que él la agarró, y en el medio pasan el carrito, el baúl y la vuelta al auto. Lucía, que mide el blanco, no aceptaría esa cuenta. Hace falta una hora tomada en el momento del agarre, o que ella reste los minutos del carrito.

## 2. Tres peores pasajes

1. **El pico del estacionamiento (líneas 199 a 215).** «Él tenía la cara a un metro. El aliento le olía a café. La escarcha de la camioneta le mordía a ella la cadera a través del pantalón. Le dolía la muñeca. Le temblaban las rodillas. Él no parpadeaba.» Seguido de «Se miraron.» y de «Habían vuelto juntos.». Es la escena por la que existe el capítulo, y en el pico la prosa se pasa al catálogo: seis oraciones del mismo molde, una reacción corporal genérica, un gesto de catálogo en párrafo propio y una oración que explica la vuelta. Antes y después la escena es muy buena (el guante mordido, el anillo en la muñeca, el carrito que se va solo). Por eso el bajón se nota más.
2. **Gastón y los datos (líneas 117 a 151).** «Veinte dice la ESA, que mide desde arriba. Dieciocho es el mínimo desde el cuarenta y cinco.» La voz de Gastón está bien lograda (las digresiones cortadas, Hermanus «chochos», el semáforo), pero dice cuatro veces que la mancha camina y se ahonda, con dos cifras de deriva, una segunda anomalía en África y la ESA. De todo eso, Lucía solo necesita la servilleta de la costa. El lector tiene que separar el dato del ruido, y el ruido parece investigación puesta para que se note.
3. **Kreimer ante el comisario (línea 67).** «Comisario, Osvaldo Kreimer, asesor del directorio para este lote, y además, si me permite, el que dirigió la tesis y el doctorado de la doctora, de modo que conozco su trabajo desde que tenía veinte años» La oración larga es de su voz y se tolera. Lo que no se tolera es que la oración lleve, de paso, la Fundación Pfister y la custodia del material: dos datos de trama que nadie en la sala necesita oír y que entran por la cola de un parlamento. La respuesta del comisario («Eso lo dirá la fiscalía, doctor. Yo cumplo la orden.») está muy bien y deja en evidencia que el parlamento hablaba para afuera.

Sobre la monotonía entre capítulos: cap-09 cerró en peligro y en imagen; este cierra en una decisión y un traslado («—Usted maneja.»). No se repite. La escarcha sí se repite (ver marca 1).

## 3. Muletillas

| palabra o giro | veces | comentario |
|---|---|---|
| *mano* | 20 | En la escena del guante funciona. Fuera de ella, sobra en «con la mano todavía separada del cuerpo» y en la recapitulación a Pedro. |
| *servilleta(s)* | 11 | Es el objeto del capítulo. Se puede bajar numerándolas menos («la tercera servilleta», «la cuarta servilleta»). |
| *campera* | 7 | En el registro, cuatro en diez párrafos. Una vez que el lector sabe dónde está la astilla, alcanza con «el bolsillo de adentro». |
| *bolsillo* | 7 | Es el tic del ancla cargada (los bolsillos). Vigilarlo. |
| *el agente* + *anotar/escribir/dictar* | 6 + 6 | Es el motivo del acta y funciona hasta la tercera. Después, cada vez que el agente escribe algo, el lector ya sabe el chiste. |
| *escarcha* | 3 | Repite además el cierre de imagen de cap-09. |
| *ahondar* / *hondo* | 3 / 5 | Todas en Gastón y Lucía, en dos páginas. |
| *dejar pasar* | 2 | Líneas 15 y 155. |
| *en marcha* | 2 | Líneas 305 y 311. |
| *Por eso* | 2 | Una en réplica (línea 287), que la cuenta de la Parte permite una vez. |
| *renglón / renglones* | 3 | «debajo del renglón del 19/4, renglón por renglón». |

## 4. ¿Lo publicarías?

Sí, después de una pasada. El capítulo tiene más páginas de dueño que la media de lo que me llega: el «Te, o, efe, guion, ese, i, eme, ese» del acta, el «Era lo más rápido que había visto andar a la gerencia», la olla con «Fuego bajo. No hervir» y Lucía que come de pie «hasta que el guiso se enfrió», Gastón que se guarda las servilletas y deja el portón abierto, el guante mordido, «Fui a comprar yerba. La compré.». Eso no lo escribe una máquina en piloto automático. Pero la prosa no se sostiene en los dos lugares que más importan. En el pico de la escena del objeto se cae al catálogo corporal y a explicar lo que mostró. En los datos de Gastón, la voz de un personaje que habla de más se confunde con un autor que no se anima a cortar. Las marcas son chicas y muchas, unas seis cada mil palabras, y casi todas se arreglan tachando una oración. Hoy es un 5 alto: competente y con momentos propios, pero con suficientes frases que se podrían borrar como para que un editor atento lo note en la primera lectura. Con las 23 tachaduras, este capítulo está en 7.

## 5. Para las lecciones

- **En el pico, el cuerpo de este personaje y no el de cualquiera.** Cuando la escena llega al punto máximo, darle al punto de vista una sola percepción que sea suya (Lucía se mira las manos para saber si el temblor es de ella) en lugar de una serie de reacciones físicas genéricas en oraciones del mismo molde. Una sola oración de un solo renglón marca el giro.
- **Terminar en lo que se mostró.** Si la acción ya dejó ver algo (él parpadea en el mismo instante; el comisario mira la campera), la oración siguiente no lo dice («Habían vuelto juntos.», «donde estaban los lugares»). Lo mismo con el diálogo: un personaje no le recapitula al otro una escena que el lector acaba de leer.
- **El personaje que habla de más dice cosas distintas, no la misma cosa dos veces.** La digresión de Gastón vale cuando salta a Hermanus, al semáforo o a Facundo, y cansa cuando repite la cifra o el verbo. Una cifra por necesidad, una curiosidad de textura, y el resto en digresión que no informa.

ANCLAS: 5=5 ref=9
PUNTAJES: prosa=5
VEREDICTO: VUELVE
