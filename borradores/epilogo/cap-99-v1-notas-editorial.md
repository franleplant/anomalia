# cap-99 v1: notas del editor editorial

Lectura a ciegas de `borradores/epilogo/cap-99-v1.md`, con `.trabajo/contexto-previo-cap-99.md` como único contexto. No hay informe `-mecanico.md` de esta versión.

**Anclas, puntuadas antes de leer.** Ancla de 5 limpia: prosa 5 (ritmo parejo, cada oración un gesto de catálogo, sin dueño). Ancla de 5 cargada: prosa 5 (inventario de bolsillos y relativas encadenadas; hay que releerla). Referencia: B2 y B3 de Borges, 9; S1 de Sanderson, 8 (la traducción pesa en el relativo *los cuales*). Lo más bajo que le doy a una referencia: 8.

**Extensión y densidad.** 2.859 palabras de prosa (sin título ni epígrafes): 900 en la escena de Keetmanshoop, 928 en el primer tramo de Los Tilos (hasta la llamada) y 1.031 en el segundo. Marcas claras abajo: 26 (las DUDA no cuentan). Densidad: 9,1 por cada 1.000 palabras, más de dos cada 1.000: `prosa` no pasa de 5.

**Alertas de `libro.py metricas`, miradas en el texto.**
- `oracion_media↓`, `oracion_cv↑`, `parrafo_media↓`: sí son un problema, pero no por cortas. La fiesta está bien en réplicas breves; lo que sobra son los párrafos de narración de una línea que hacen de pausa (en la escena de Los Tilos hay por lo menos siete: «Rosa miró a Lucía. Lucía le sostuvo la mirada.», «Abigail no se movió: eso ya lo tenía.», «Lucía no contestó.», «Rosa se acercó a los signos, que no sabía leer.», etc.). La regla es uno por escena. Y la variación alta sale de que esos párrafos sueltos conviven con tres oraciones largas trabadas (líneas 9, 169 y 191).
- `lexico_1k↓`: sí. Se repiten pocas palabras-ancla: *puerta* (10), *teléfono* (11), *tradujo/traducir* (7), *bolsillo* (5), *cuenta* (4), *chapa* (4), *piedrita* (4). Ver Muletillas.
- `mente_1k↓`: no es un problema; está bien que haya pocos adverbios en *-mente*.

## 1. Marcas de IA

Cada una con cita textual, tipo y corrección concreta. En orden de lectura.

**Primer tercio: Keetmanshoop**

1. «La chapa crujía con el calor.» y, dieciséis líneas abajo, «arriba de ella la chapa siguió crujiendo». Tipo: ambiente que vuelve como pausa (6.2) y eco. Corrección: dejar una sola chapa; la segunda va fuera y la lectura del canto queda sola: «Abigail lo leyó, las gotas en la chapa.»
2. «Abigail la había leído en inglés, después en el castellano de la línea entre paréntesis, que no sabía leer pero podía mirar, y ahora la pasaba al afrikáans para su abuela, que sacaba piedritas de un plato de porotos en el banco de la cocina, con la puerta abierta.» Tipo: frase trabada (dos relativas encadenadas, seis comas, sujeto que cambia en el medio). Corrección: partir. → «Abigail la había leído en inglés y miraba sin entender la línea en castellano. Se la pasaba al afrikáans a su abuela, que sacaba piedritas de un plato de porotos en el banco de la cocina.» Fuera *con la puerta abierta*.
3. «En el Servicio Geológico, cuando un perfil cuadraba con lo que todos querían, Abigail lo volvía a volar.» Tipo: andamio, párrafo suelto que interrumpe la réplica para fijar el método del personaje antes de que haga falta. Corrección: sacarlo de entre las réplicas; si se quiere, que sea su pensamiento en el momento del control (ver 4), en media frase.
4. «Abigail tardó un segundo en ver lo que le estaba pidiendo. Era un control. Si el nombre salía de la familia antes de que lo dijeran allá, cualquiera podía repetirlo, y entonces no probaba nada. La abuela lo había pensado antes que ella, sacando piedritas, sin haber pisado nunca un laboratorio.» Tipo: explicación redundante (2.6, 6.2). La abuela ya lo dijo mejor: «Si la vieron, van a saber cómo se llamaba. Lo tienen que decir ellos.» Y la última oración es frase de contratapa sobre la abuela. Corrección: dejar «Era un control.» unido a la línea del Servicio Geológico (→ «Era un control, de los que ella hacía con los perfiles.») y cortar el resto.
5. «una caída del campo a las dos y catorce, hora argentina, del 23 de julio, sin correlato regional; Hermanus no había registrado nada.» Tipo: volcado de investigación (cuatro datos en una línea que la escena no usa). Corrección: → «la nota técnica de un tal Gastón Quiroga, con una caída del campo la noche del 23 de julio que ninguna estación de la región había visto.»
6. «Escribió que su familia podía tener relación con la mujer de la casa. Escribió que quería hablar con la física que había sostenido la sesión. No escribió por qué.» Tipo: tríada refleja con negación de remate (6.2). Corrección: → «Escribió que su familia podía tener relación con la mujer de la casa y que quería hablar con la física que había sostenido la sesión.» Lo que calla se ve después, en la sala.
7. «Que había leído también, en otra nota, que una jueza le había negado a una física una sesión con el objeto, y que la resolución citaba la planilla de la física: fuera de la Anomalía, el objeto se duerme.» Tipo: recapitulación para el lector (2.6) puesta en el correo de Abigail. Lo que sirve es el último tramo. Corrección: → «Había leído también, en otra nota, la resolución de una jueza: fuera de la Anomalía, el objeto se duerme.»

**Segundo tercio: Los Tilos, hasta la llamada**

8. «con el bolso al hombro y una noche de ruta en la espalda.» Tipo: detalle de molde (la ruta en la espalda está en cualquier novela). Corrección: → «Lucía venía del micro de Bariloche, de una noche de ruta.» o el dato de ella que sirva (el bolso, que después se le da a Malena, alcanza).
9. «—Le escribí en diciembre —dijo Malena, bajo, antes de abrirle—. Que la oíste.» Tipo: claridad. No se sabe a quién le escribió ni quién es *la* hasta veinte líneas después. Corrección: → «—Le escribí a la namibia en diciembre —dijo Malena, bajo—. Que vos la oíste.»
10. «Lucía la vio buscar un número en la lista y supo, antes que nadie en la sala, a quién iba a llamar y en qué lengua le iban a contestar.» Tipo: el narrador anuncia (2.6) y se adelanta a la escena. Corrección: «Lucía la vio buscar un número en la lista.» El lector sabe a quién llama cuando contesta la abuela.
11. «Rosa miró a Lucía. Lucía le sostuvo la mirada.» Tipo: gesto de manual en párrafo de una línea, pausa de postura (6.2). Corrección: cortar; la tensión con Rosa ya está en «Hoy no, mi hijo.» y vuelve mejor con la birome.
12. «Habló en una lengua que no era el inglés: la de los chasquidos.» Tipo: relativa en *que no era* con la hendida que retiene el dato. Corrección: → «Habló en la lengua de los chasquidos.»
13. «—Le pregunté si lo había dicho ella —dijo Abigail en inglés, a nadie y a todos—.» Tipo: fórmula simétrica de molde. Corrección: «—dijo Abigail en inglés—».
14. «Preguntó lo de antes despacio, para que Malena lo pasara» Tipo: claridad; *lo de antes* no tiene referente. Corrección: → «Preguntó despacio, para que Malena lo pasara».

**Tercer tercio: el cuaderno, la pregunta, el cierre**

15. «Lucía no necesitó mirar la fecha. Tenía esa página fotocopiada desde mayo, y había sido lo primero que pidió al despertar en septiembre.» Tipo: recapitulación (2.6) con negación de apertura. El lector lo leyó en cap-38. Corrección: cortar las dos oraciones.
16. «En marzo Rosa había escrito «como para llamar a un caballo» porque no tenía con qué escribirlo.» y las dos oraciones que siguen («En octubre, Lucía había escrito…», «Ahora estaba escrito, en verde, con la letra de una mujer que en noviembre no lo sabía.»). Tipo: el narrador ata las siembras que la escena ya puso juntas (2.6), en tres oraciones del mismo molde; además *en noviembre no lo sabía* es falso o confuso (en noviembre Abigail lo aprendió). Corrección: cortar el párrafo entero. El renglón de Rosa abierto en la mesa y los dos signos en verde ya lo dicen.
17. «Lucía tenía esa palabra desde el último minuto antes de los once días, y no había buscado a nadie. Tenía razones, y eran verdaderas: la causa, la jueza, el pasaporte en la fiscalía. Esta mujer había cruzado un océano para encontrarla a ella, y ella había venido en micro para no tener que pedirle nada a nadie.» Tipo: rumiación y simetría de contratapa (el océano contra el micro), con lista de tres; el narrador juzga a Lucía en lugar de dejar que lo haga la escena. Corrección: una oración y un acto: → «Lucía tenía esa palabra desde septiembre y no había buscado a nadie.» Y que diga «La oí yo» enseguida.
18. «Sabía también, y eso no lo iba a decir, que Javier la había oído en 1945 en la rompiente, por los ojos de ese chico.» y, veinte líneas abajo, «la había visto en 1945, por los ojos de un chico». Tipo: la misma idea dos veces (2.6). Corrección: dejar solo la segunda, que está en el momento en que importa; la primera se va.
19. «Malena lo pasó al inglés sin buscar ninguna palabra. Lucía lo notó en la velocidad. Las tenía preparadas desde noviembre, y se las había guardado para que las dijera ella.» Tipo: acto con su explicación (6.2). Corrección: → «Malena lo pasó al inglés sin buscar ninguna palabra: las tenía preparadas.» El resto lo arma el lector.
20. «—Lo sé desde octubre —dijo Lucía.» seguido de «Malena tradujo eso también, apagó el teléfono y lo guardó en la cartera.» Tipo: claridad. No se entiende a quién le contesta Lucía ni qué teléfono apaga Malena (la llamada era en el de Abigail y la abuela ya había cortado). Corrección: si Malena grababa, decirlo cuando empieza; si no, «Malena tradujo eso también.» y nada más.
21. «Lucía la vio guardarlo como se guarda un dato que va a servir.» Tipo: comparación de molde (*como se…*). Corrección: «y lo guardó.»
22. «Al final preguntó lo único que había venido a preguntar.» Tipo: frase de contratapa que anuncia la réplica. Corrección: cortar; la pregunta entra sola.
23. «El único vivo que había visto esa cara de frente la había visto en 1945, por los ojos de un chico, y ahora tenía cien años y miraba la puerta. Pedro la miraba a ella. Le había visto esa cara en la cabaña, antes de cada cuenta.» Tipo: un pronombre y un sustantivo con dos referentes (*esa cara* es la de la mujer y después la de Lucía; *la* es la cara y después Lucía). Se relee. Corrección: → «Pedro la miraba a ella, como en la cabaña antes de cada sesión.» y la primera oración, sin *esa cara*: → «El único vivo que la había visto de frente tenía cien años y miraba la puerta.»
24. «La cara entera, solo con la mano en el núcleo, que estaba bajo el sello de una jueza que la había imputado por tocarlo, con Estados Unidos reclamándolo por la Cancillería.» Tipo: relativas encadenadas, fragmento sin verbo y recapitulación de la causa, que el lector tiene. Corrección: → «La cara entera, solo con la mano en el núcleo, y el núcleo estaba bajo sello.» El resto se va.
25. «La tele cambió de imagen dos veces. Javier no sacó los ojos de la puerta. El radiador, apagado desde diciembre, golpeó una vez en la pared.» Tipo: el ruido de la casa como pausa antes de la revelación (6.2), en oraciones del mismo molde, y *dos veces*. Corrección: dejar una sola, la del radiador, o ninguna.
26. «Lucía no contestó.» (párrafo suelto) y, después de la réplica de Abigail, «Tampoco contestó a eso. No dijo que no se podía y no prometió nada.» Tipo: negación en serie (6.2: lo que no pasa se dice una vez) y no contestar de Lucía dos veces, más el «Lucía no le preguntó» del tramo anterior: el máximo es uno. Corrección: cortar el párrafo «Lucía no contestó.» y dejar la réplica de Abigail encima del silencio; después, en lugar de las negaciones, el acto: «Lucía buscó el pañuelo en el bolsillo.»
27. «Lo dejó dicho, sin pedir nada: la geofísica y la nieta en la misma frase.» Tipo: el narrador glosa la réplica que acaba de leerse (2.6). Corrección: cortar.
28. «Lucía sabía algo que Abigail no sabía, y lo pensó como hipótesis.» Tipo: andamio que anuncia el pensamiento. Corrección: arrancar en el dato: «En la caleta, la única vez que lo vio, lo grabado se había mostrado entero en el lugar donde había pasado.»
29. «Lucía buscó el pañuelo en el bolsillo. El nudo era el de la caleta, duro, y para llegar a la piedra le faltaba desatarlo.» y «Lucía tenía la mano en el bolsillo, sobre la astilla, y la astilla estaba tibia.» Tipo: doble cierre (la segunda oración repite el gesto de la primera) y cierre en objeto con *tibia*, la imagen que cap-38 ya usó dos veces («Tibia.» «Tibia.»): monotonía entre capítulos y anadiplosis (*la astilla, y la astilla*). Corrección: terminar en el nudo, que es nuevo y dice la decisión pendiente: «Lucía buscó el pañuelo en el bolsillo. El nudo era el de la caleta, duro.» Si la astilla tiene que dar señal, que la dé en otra palabra y sin repetir el sustantivo.

**DUDA (no cuentan para la densidad)**
- «—Hoy no, mi hijo.» La resistencia de Rosa es buena, pero se disuelve con «Pedro dijo que sí con la cabeza, una vez.» y ella trae el cuaderno sin más. La birome que no da enseguida salva algo. Si se puede, que Rosa cobre su *no* en un acto antes de ceder.
- «Para Lucía eran clics secos y separados, cada uno con su silencio, como un contador con poca cuenta.» El símil sale del oficio de Lucía y está bien; lo marco solo porque es el único y está cerca de *cuenta* repetida tres veces más (ver Muletillas).

Marcas 1 a 29, menos las tres que fundí al contar (3 con 4, 23 con 18, 27 con 26 en el conteo de densidad): 26 claras.

## 2. Tres peores pasajes

1. **El párrafo de la culpa de Lucía** (marcas 17 y 18): «Esta mujer había cruzado un océano para encontrarla a ella, y ella había venido en micro para no tener que pedirle nada a nadie.» Es la simetría de contratapa que un lector de manuscritos ve desde la otra punta del escritorio: el narrador le dice al lector qué pensar de Lucía justo antes de que Lucía hable. Y la escena no lo necesita: «La oí yo», dos líneas después, hace todo el trabajo.
2. **La pausa antes de la respuesta que no llega** (marcas 23 a 26): de «Lucía miró a Javier.» a «Lucía no contestó.». Cuatro párrafos de recapitulación de la causa, la tele, la puerta y el radiador, para terminar en una negación suelta. Es el momento más fuerte del epílogo (la pregunta de Abigail) y el texto se para a mirar el decorado y a repasar el expediente. Dos párrafos de los cuatro se van enteros.
3. **El cierre** (marca 29): «Lucía tenía la mano en el bolsillo, sobre la astilla, y la astilla estaba tibia.» Último renglón del libro. Repite la imagen de cap-38, repite el gesto de la oración anterior y cierra con la frase de efecto sobre un objeto. El nudo de la caleta, una línea antes, era un final mejor y más de este libro.

## 3. Muletillas

- *la puerta* mirada por Javier: «Miraba la puerta detrás de ella», «ahora tenía cien años y miraba la puerta», «Javier no sacó los ojos de la puerta», «Javier, en su silla, miraba la puerta». Cuatro veces el mismo beat; además, según las voces, la puerta es de Pedro y Javier mira hacia el mar. Dejar una.
- *tradujo / pasó al inglés / tal como*: siete verbos de traducción, dos con la fórmula *tal como* («Malena lo tradujo al inglés tal como estaba», «Malena tradujo la última oración tal como era y no la suavizó»). La traducción es un dato una vez; después se da por hecha.
- *no contestó / no preguntó* de Lucía: cuatro («Lucía no le preguntó», «Lucía no contestó.», «Tampoco contestó a eso.», y el «No dijo que no se podía»). Máximo, uno.
- *cuenta*: «antes de cada cuenta», «La cuenta era corta.», «Era una cuenta que no podía hacer sin ir», más el símil del contador. Tres en ocho líneas.
- *bolsillo*: cinco, tres de ellos de Lucía con el pañuelo y la astilla (línea 79 y las dos últimas oraciones).
- *teléfono*: once; en el tramo de la llamada se pierde de quién es cada uno (ver marca 20).
- *chapa*: cuatro en la primera escena; *piedrita*: cuatro (la abuela tirando piedritas funciona dos veces, no tres).
- Párrafo de narración de una línea como pausa: al menos siete en la segunda escena (ver alertas).

## 4. ¿Lo publicarías?

La primera escena casi: la abuela es el mejor personaje del epílogo («Vos también lo decís mal. Y yo sé que es el mismo.», «Parecés de Windhoek.») y el control que impone tiene la inteligencia que el libro pide; lo arruina que el narrador vuelva a explicarlo. La fiesta empieza bien, con gente que hace cosas (Pedro paga el recibo con la izquierda, Malena canta fuerte para tapar a los residentes, la residente que pide más torta y nadie se la da) y el momento de Javier diciendo el nombre con la voz de un chico, con Rosa contestando «Acá estoy, mi hijo», es de verdad bueno. A partir del cuaderno el texto pierde la confianza en sí mismo: ata las siembras en voz alta, repasa la causa, pone a Lucía a pensar su culpa en forma de antítesis y llena el silencio con muebles. Tal como está no lo publicaría: el último tercio se lee como un modelo que no se anima a terminar sin explicar. Con las marcas 15 a 29 resueltas (casi todas son cortes, no reescrituras), el capítulo baja unas 300 palabras y pasaría.

## 5. Para las lecciones

- Cuando un personaje dice la idea con su voz (la abuela y el control, Abigail y la nieta-geofísica), el narrador no la repite en la oración siguiente: después de la réplica va el acto de quien escucha.
- En el pico de una escena, el silencio se sostiene con un solo gesto que hace algo (el pañuelo, la birome) y no con una serie de ruidos de la casa ni con una negación suelta (*no contestó*, *tampoco contestó*).
- Las siembras que se pagan se dejan juntas sobre la mesa y no se enumeran (*En marzo… En octubre… Ahora…*): el lector las ata. Y el último renglón de un capítulo no repite la imagen con que cerró el anterior.

ANCLAS: 5=5 ref=8
PUNTAJES: prosa=5
VEREDICTO: VUELVE
