# cap-14 v1: notas del editor editorial

Lectura a ciegas. Contexto: `.trabajo/contexto-previo-cap-14.md`. No hay informe `-mecanico.md` para esta versión.

**Anclas, puntuadas antes de leer.** Ancla de 5 limpia: prosa 5 (ritmo parejo, un párrafo de gestos de catálogo, cierre prolijo). Ancla de 5 cargada: prosa 5 (inventario de bolsillos, adjetivos que personifican, relativas en cadena). Referencias: B1 a B4, prosa 9; S1 a S3, prosa 8 (traducción con algún «el cual» y gerundios, limpia y rápida). La más baja que le di a una referencia es 8.

**Extensión y densidad.** Unas 2.060 palabras de texto. Marcas claras (las que de verdad cambiaría, sin contar las DUDA): 16. Densidad: 7,8 cada 1.000 palabras. Pasa de dos cada 1.000, así que el techo de `prosa` es 5.

**Alertas de `libro.py metricas`.**
- `oracion_media↓` y `parrafo_media↓`: en general no son un problema. La oración corta es la voz de Tomás y la escena del azucarero vive de eso. El problema está en la escena del muelle y la carta, donde las oraciones cortas salen todas con el mismo molde: «Lo miró. No lo deshizo.», «No la firmó. La volvió a doblar en tres.», «Lo dio vuelta.». Ahí la oración corta deja de ser voz y se vuelve tic (ver la marca 13 y las muletillas).
- `parrafo_cv↑`: el largo de los párrafos varía por el diálogo y por el párrafo de una línea del azucarero. Está bien y no hay que tocarlo.
- `lexico_1k↓`: el léxico llano es de Tomás («al tiro», «fíjese», «mijo»). No es un problema. Que no haya palabra culta de adorno es una virtud.
- `mente_1k↓`: no es un problema.

## 1. Marcas de IA

Están en orden de aparición. Las marcadas DUDA no cuentan para la densidad.

1. «Setenta y tres años de té eran setenta y tres años de alguien que bajaba a ver si el viejo se iba olvidando.» **Simetría, frase armada para el oído** (X eran X). Corrección: decir el hecho una vez. *Setenta y tres años alguien había bajado a ver si el viejo se iba olvidando.*
2. «Al de abajo nadie le preguntaba nada. A la piedra nadie le servía té.» **Paralelismo y cierre sentencioso** que remata el párrafo con una fórmula. Además *nadie* ya va cinco veces en el capítulo. Corrección: cortar las dos oraciones. El párrafo termina mejor en «Era una compañía indigna, y la había extrañado el mes entero.», que es la mejor línea del tramo y dice lo que importa.
3. DUDA. «Lo que estaba debajo de la ladera se acordaba de ese mayo, acaso mejor que él.» Hay un *acaso* (cautela erudita, que va una vez cada dos capítulos) y una construcción que retiene el sujeto. En Tomás la cautela puede ser voz. Si el capítulo anterior de su punto de vista ya usó *acaso*, se cambia: *Lo de abajo de la ladera se acordaba de ese mayo mejor que él.*
4. «Los relojes andaban bien, pensó al colgar el de la cocina. Se atrasaba él.» **Contraste armado y explicación de la siembra.** El capítulo da la idea dos veces: aquí y en la posdata («Al principio pensé que eran los relojes.»). La posdata la dice mejor, con su dueño y en documento. Corrección: cortar el párrafo entero (ver 5) y dejar una sola formulación, la de la carta.
5. «Como el agua a los pilotes de un muelle, la muerte le iba comiendo la tarde por abajo.» **Símil que cierra el párrafo y vaguedad elegante.** *La muerte le iba comiendo la tarde* suena profundo y le resuelve al lector lo que pierde Tomás antes de que la escena del lunes lo muestre con la luz. Corrección: cortar. El lunes ya lo cuenta («el sol se había corrido»).
6. «No había nada que ver. Era la voz sola, cerca, en la pieza.» **No X. Y.** Corrección: «Era la voz sola, cerca, en la pieza.»
7. «Lo dijo con cariño. Tomás le conocía ese cariño desde hacía cuarenta años, y nunca le había sonado a mentira.» **Explicación del tono y una ironía subrayada.** La réplica «Usted es el único al que le creo» ya es irónica. Las dos oraciones le explican al lector cómo leerla. Corrección: «Tomás le conocía ese cariño desde hacía cuarenta años.» Así termina en el hecho y el lector pone la mentira.
8. «Nadie dijo nada.» **Silencio de manual**, una pausa que no hace nada. El motor que se apaga ya es el silencio. Corrección: cortar.
9. «Medía el fondo. Lo medía pegado a la costa, debajo de la ladera, donde un lanchero no tiene nada que buscar.» **Anadiplosis.** Corrección: *Medía el fondo pegado a la costa, debajo de la ladera, donde un lanchero no tiene nada que buscar.*
10. «Tomás se acordó del chofer de aquel mayo del noventa y seis: un muchacho de uniforme que esperó en el auto, con la trompa hacia la casa y el motor en marcha, mirándolo por el parabrisas.» **Recapitulación.** Es el chofer de cap-06 casi con las mismas palabras (*lo estuvo mirando por el parabrisas*). Además es el segundo «se acordó de un mayo» del capítulo (el primero es el brazo enyesado). La idea es buena, porque el recuerdo es lo que le roba el tiempo, pero tiene que volver cambiada. Corrección: un solo dato nuevo de ese chofer que cap-06 no dio, en media línea, o un recuerdo de otro mayo.
11. «El brillo que estaba sobre la lancha estaba ahora a la izquierda, sobre las piedras de la punta.» **Eco** (*estaba… estaba*), una frase que se traba. Corrección: *El brillo se había ido de la lancha a las piedras de la punta.*
12. «Cuando tuvo la gaza afuera, la lancha empezó a tirar despacio hacia el agua abierta, con el cabo agarrado por él.» **Cola en pasiva torpe.** Corrección: *…la lancha empezó a tirar despacio hacia el agua abierta, y él la tuvo del cabo.*
13. «Lo miró. No lo deshizo.» **Negación de remate**, parte de un tic del capítulo (ver muletillas: *No la entró*, *No lo deshizo*, *No la firmó*, *no lo tocó*, *sin abrirlo*). Corrección: cortar «Lo miró.» y dejar la negación en una de las dos escenas, no en todas. Aquí funciona mejor que nada: el nudo de turista ya está nombrado y el lector sabe qué haría el padre.
14. «de los que su padre le hacía deshacer de chico cada vez que veía uno en un muelle» **Relativas en cadena**, con un sujeto de *veía* ambiguo (el padre o el chico). Corrección: partir. *Su padre, cuando veía uno en un muelle, se lo hacía deshacer.*
15. «La huella estaba blanca de escarcha y el ripio crujía. Bajo los coihues la linterna alumbraba un pedazo de camino y nada más.» **Transición dramatizada y detalle genérico.** El ripio que cruje y la linterna que alumbra un pedazo de camino podrían estar en cualquier novela. Además, la apertura de escena con una luz que se mueve en la oscuridad tiene tope 0 por Parte. Corrección: llegar con él a la ruta en una frase, *Esperó el internacional al costado de la ruta, con el sobre adentro del saco*, y guardar la linterna para el gesto de pararlo.
16. «Tomás se la dio.» **Pronombre sin referente.** Lo último nombrado es «el sobre» (masculino) y *la carta* no aparece desde la escena anterior. Corrección: «Tomás se lo dio.»
17. «Ahora las marcas estaban a la vista.» **Subraya la siembra.** Que la silla corrida deje a la vista las marcas lo dice la oración anterior. Esta le avisa al lector que va a importar, y el pago (la silla vuelve «cada pata sobre su marca clara») pierde la sorpresa. Corrección: cortar.
18. DUDA. «El suyo estaba partido en dos» Se entiende con relectura: *el suyo* puede ser el platito de Tomás. Corrección: *El de esa taza estaba partido en dos*.
19. DUDA. «La gata abrió un ojo y lo volvió a cerrar.» Es el gato de cualquier novela, pero la réplica de antes («Usted mañana se porta») lo salva a medias. Si se cambia: un gesto de esta gata, no de cualquier gata.
20. DUDA. «que camina como si estuviera en cubierta» Comparación de molde. Se tolera porque está en el diálogo y la dice un marino viejo.
21. DUDA. «Una mujer joven, que mide todo lo que toca.» Suena a etiqueta de contratapa de Lucía. En boca de Olaciregui puede ser su manera de medir a la gente. Si se cambia, que sea un dato que solo él sabría.
22. DUDA. «—Hice ruido.» No queda claro quién lo dice ni qué quiere decir. Al releer se entiende que es el visitante («Lo dijo hacia la pantalla»), pero el lector thriller lo pasa de largo. Si es pista (M-5), que la atribución esté pegada: *—Hice ruido —dijo, hacia la pantalla.*
23. DUDA. «Lo dio vuelta.» En la escena del sobre se encadenan gestos de oficio (doblar, escribir adelante, dar vuelta, escribir atrás). Se puede quedar en «Atrás, con letra de imprenta, puso su nombre».

## 2. Tres peores pasajes

1. **El párrafo de los relojes**: «Los relojes andaban bien, pensó al colgar el de la cocina. Se atrasaba él. Como el agua a los pilotes de un muelle, la muerte le iba comiendo la tarde por abajo.» Es la idea central del capítulo dicha en aforismo, con un símil de cierre, y la posdata la repite. Es la página que me haría sospechar.
2. **El cierre del párrafo de lo de abajo**: «Setenta y tres años de té eran setenta y tres años de alguien que bajaba a ver si el viejo se iba olvidando. Era una compañía indigna, y la había extrañado el mes entero. Al de abajo nadie le preguntaba nada. A la piedra nadie le servía té.» Tiene una gran oración en el medio, entre una simetría y un remate en espejo. Es la misma tentación que el pasaje anterior, en el mismo tramo nocturno: el capítulo piensa dos párrafos seguidos en fórmulas justo antes de actuar.
3. **La caminata al internacional**: «La huella estaba blanca de escarcha y el ripio crujía. Bajo los coihues la linterna alumbraba un pedazo de camino y nada más.» Es un traslado acompañado con un detalle de catálogo y una luz en la oscuridad. La escena empieza bien en su primera oración (la sobrina de la panadera) y se cae en la segunda.

## 3. Muletillas

- Negación como golpe de párrafo, «No + pronombre + verbo»: 5 («No la entró.», «No lo deshizo.», «No la firmó.», «y no lo tocó», «no preguntó por qué»), más «sin abrirlo» y «sin tomar». Es el tic del capítulo. Que quede una, la mejor («No la entró.»).
- *nadie*: 5 («nadie se lo pidió», «la que no usaba nadie», «Nadie dijo nada», «nadie le preguntaba», «nadie le servía»).
- *setenta y tres* / *setenta*: 4. Cap-06 ya dio la cuenta. Aquí basta una vez, la de «En setenta y tres mayos», que trae el dato nuevo (antes preguntaba en la puerta y ahora sentado).
- *debajo* / *abajo*: 10. Una parte es deliberada (lo de abajo de la ladera), pero se gasta.
- *encima*: 5. *volvió a* / *volver a*: 6.
- *se acordó de un mayo* / *se acordó del chofer de aquel mayo*: el mismo recurso dos veces.
- *platito*: 4. Está bien, es el objeto de la escena.

## 4. ¿Lo publicarías?

Lo publicaría después de una pasada, y no lo diría de la mayoría de los capítulos que leo. La escena del domingo es de una persona: el azucarero que Tomás levanta antes que el visitante y vuelve a dejar «encima del papel», la silla de cuñas de ciprés que el de los guantes devuelve a sus cuatro marcas, «Mayo todavía es, fíjese. Hasta esta noche.», y el «Venga sola.» que contesta, sin que nadie lo diga, al «Puede que venga con una señora del Centro Atómico». Ahí no hay una frase de más y el villano entra cordial. Lo que me haría sospechar está concentrado en el tramo de la noche del sábado, cuando el capítulo deja de mirar a Tomás y empieza a pensar por él en aforismos. Después hay un tic de negaciones de remate en la escena del muelle y unos cuantos descuidos de oración que se corrigen en una tarde. La densidad de marcas manda a 5, pero el piso del capítulo está más alto que eso: con las marcas 1, 2, 4, 5, 10, 13 y 15 corregidas, esto es un 7.

## 5. Para las lecciones

- **La idea del capítulo, una vez y en su mejor boca.** Si un documento del personaje (la posdata) va a decir la idea, la narración no la anticipa en aforismo. Hay que dejar que el acto o el documento la digan solos.
- **El tramo de pensar termina en un acto, no en una fórmula.** Al párrafo de reflexión lo cierra lo mejor que tiene adentro o lo que el personaje hace después («Tomás se levantó a oscuras»), nunca un par de oraciones en espejo.
- **La negación de remate se gasta en una sola escena.** Para el resto de los golpes, un acto positivo con lo que el personaje tiene en las manos.

ANCLAS: 5=5 ref=8
PUNTAJES: prosa=5
VEREDICTO: VUELVE
