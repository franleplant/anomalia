# cap-23 v1: notas del editor editorial

Lectura a ciegas. Contexto: solo `.trabajo/contexto-previo-cap-23.md`. No hay informe `-mecanico.md` de esta versión.

**Anclas, puntuadas antes de leer.** Ancla de 5 limpia: prosa 5 (ritmo parejo, cada oración del mismo molde, el café y la taza de catálogo). Ancla de 5 cargada: prosa 5 (inventario de bolsillos, «aparador venerable», «silla resignada»). Referencia: B1 («Deutsches Requiem») prosa 9; S1 (prólogo de *El imperio final*) prosa 8.

**Extensión y densidad.** 4.321 palabras. Marcas claras (las que de verdad borraría o cambiaría): 27. Densidad: 6,2 por cada 1.000 palabras. Supera las dos por cada 1.000, así que `prosa` no puede pasar de 5. Las DUDA, aparte, no cuentan.

**Alertas de `libro.py metricas`, vistas en el texto.**
- *oracion_media↓, parrafo_media↓, parrafo_cv↑*: las oraciones cortas no son el problema; el diálogo seco es lo mejor del capítulo. Donde sí molestan es en la narración, en series de tres oraciones del mismo molde: «Antes de arrancar llamó a Malena. Sabía quién más oía esa llamada. La hizo igual.» y «Había dicho la federal. Había tardado un día.». La variación de los párrafos sale de mezclar réplicas de una línea con bloques de explicación (líneas 41 y 43). Se arregla cortando esos bloques.
- *dialogo↑*: está justificado. Los interrogatorios (el de seguridad, el guardaparque) avanzan réplica a réplica y cada pregunta gana algo. No hay que tocarlos.
- *similes_1k↓, mente_1k↓*: no son problema. El único símil que hay, el de Malena («como miraba los papeles»), sale del oficio de quien mira, como corresponde.
- *lexico_1k↓*: se nota en las repeticiones (ver Muletillas). Las de *huella*, *campera* y *mano* sí son un problema.

## 1. Marcas de IA

Primer tercio (llegada al Brazo y cocina del vecino)

1. «El ruido cruzaba el agua parejo y se cortaba de golpe, y volvía.» Es una **imagen ya usada**: el contexto la anota como gastada en cap-21 (*el compresor que corta y vuelve*). Además el compresor aparece cuatro veces en el capítulo. **Corrección:** borrar la oración y dejar solo *trabajaba un compresor* la primera vez. En el portón y en el párrafo del juez el compresor ya está dicho.
2. «Pedro tenía otra versión, y no era suya. El que había perdido la casa estaba sentado en esa piedra y no decía nada. Hablar por él delante de un policía era quitarle lo único que le quedaba esa mañana: decidir qué se contaba.» Son tres marcas: el **acto con su explicación**, una **frase de contratapa** («lo único que le quedaba») y el contraste armado («y no era suya»). En la seccional, además, Pedro dice lo mismo en réplica: «—Ayer no era mío para decirlo. Era la casa de otro, y el otro estaba sentado ahí.» Va contra 2.6: lo pensado en indirecto no vuelve en la réplica. **Corrección:** cortar las tres oraciones y dejar el acto: *Pedro cerró la boca, fue hasta la piedra de al lado y se sentó.* La razón la da él en la seccional, que es donde cobra.
3. «Dos semanas antes, en un archivo de la Base, Pedro había leído otro papel así, un parte a máquina con un periscopio que nadie había visto y la firma de su padre abajo.» Aquí el **narrador ata la coincidencia** (2.6): pone el acta falsa al lado del parte falso del padre para que el lector no se la pierda. **Corrección:** borrar la oración. Si hace falta, que el eco vuelva tarde y torcido, por ejemplo cuando Pedro firma *con el grado entero*.
4. «La cuenta la traía hecha desde el aeropuerto.» … «El que los leyera tenía el día de ella y el plazo de él, y le quedaba una noche en el medio.» Es una **recapitulación** de cap-20 (andén, tren, dos mensajes) y una cuenta narrada (2.5, 2.6). **Corrección:** reducir el párrafo a una oración con el dato nuevo, por ejemplo: *Los dos mensajes del domingo habían viajado por el mismo teléfono: el que los leyera sabía que ella llegaba antes que él.* Lo mejor es que vaya pegada al acta, no como párrafo propio.
5. «Era ropa de salir, puesta con tiempo. Pedro guardó el dato con lo demás.» Es **explicación redundante** y andamio: las botas con doble nudo y el barro hasta los muslos ya lo dicen. **Corrección:** borrar las dos oraciones.
6. «El olor le llegó antes que el calor: chapa, resina, trapo mojado.» y, en el mismo párrafo, «Entre los resortes había vidrio derretido, clavos, la hebilla de un cinturón.» Son **dos listas de tres** en un solo párrafo, y la segunda es inventario. **Corrección:** dejar un solo olor (*Olía a chapa quemada.*) y, de los resortes, el detalle que sirve: *Entre los resortes había vidrio derretido y la hebilla de un cinturón.* Borrar también *Lo miró entero, hasta el fondo, antes de enderezarse.*, que es un gesto de relleno.
7. «Entre el noventa y siete y la madre había un salto, y la frase lo cruzó sin apoyar el pie. Pedro lo oyó y lo dejó pasar.» El narrador **explica lo que la réplica ya mostró** («—Mi mamá tenía razón.»), con una metáfora de adorno de por medio. **Corrección:** borrar el párrafo entero. El salto lo hace el lector.
8. «Cabía todo en esa palabra: la cocina, el té, lo que el viejo le había contado de la lancha y del cajón, y las semanas que él se lo había guardado.» Es **explicación después de la réplica fuerte** («—Fui.»), más una lista. Es la marca más de máquina del capítulo. **Corrección:** borrarla. Después de *—Fui.*, el teléfono sobre la mesa.
9. «Pedro habló con los ojos en la pantalla.» Es una **pausa postural** de las que lista 6.2. **Corrección:** *—El vuelo aterrizó a las once —dijo Pedro.*
10. «Anotó los doce minutos de la mano cerca del casco y, al lado, los pasos: tres hasta donde la gota se había quedado quieta, seis hasta donde había vuelto a caer.» **Recapitula** la medición de cap-22, y la gota es imagen ya usada. **Corrección:** *Anotó en un renglón libre los doce minutos y los pasos.* Las cifras el lector ya las tiene.

Segundo tercio (Tomás, el portón, la seccional, El Cruce, la noche en la cabaña)

11. «El portón era la única entrada por tierra; la otra era el agua. Los guantes le trajeron otro, uno que Lucía le había puesto delante en mayo, con el cuero gastado en la palma.» Hay un **paralelismo sentencioso**, y «Los guantes le trajeron otro» **se traba**: ¿otro guante, otro hombre? Además el narrador vuelve a atar la coincidencia. **Corrección:** borrar la primera oración, porque la escena siguiente ya va al agua. La segunda puede quedar como *Pedro había visto esos guantes en una foto que Lucía le mostró en mayo.*, o cortarse.
12. «Lucía había dicho «la boca bajo la roca».» El **narrador ata** lo que el lector ya puso junto (2.6). **Corrección:** borrarla. El hombre del bote frente a la visera alcanza.
13. «—En archivos ajenos —dijo Pedro—. Escriba igual. / El otro no se rio.» Es una **risa negada que remata la réplica**, prohibida en 6.2. **Corrección:** *El otro escribió el nombre. Lo hizo hablar despacio.*
14. «El guardaparque lo miró un momento largo, y Pedro lo dejó mirar. El otro bajó la vista y escribió. Escribió todo, hasta el reflector,» Hay **anadiplosis** («escribió. Escribió»), *un momento largo* (vecino de *un rato largo*) y dos pausas de mirada. **Corrección:** *El guardaparque bajó la vista y escribió todo, hasta el reflector, y al final una línea que Pedro alcanzó a leer:*
15. «Nueve días antes, un comunicado de la Armada lo había llamado desorientado.» Es **recapitulación**: el lector lo acaba de oír («—Decían que se desorienta.»). **Corrección:** borrarla. *Pedro firmó con el grado entero.* cierra solo.
16. «Hubo un silencio en la línea.» Es un **detalle genérico** de cualquier novela. **Corrección:** borrarlo y pasar directo a *—Saco el del viernes a la tarde —dijo Malena—.*
17. «Lucía la leyó en voz alta, letra por letra.» Es una **imprecisión**: nadie lee una línea letra por letra. **Corrección:** *Lucía la leyó en voz alta.*
18. «Lo dijo la señora, en Capilla. El abuelo tenía protocolos.» La segunda oración **repite** la primera. **Corrección:** dejar *Lo dijo la señora, en Capilla.* y borrar la otra.
19. «Le interesaba el péndulo, no lo que me cobraba. Alguien en esa empresa sabe para qué sirve.» Es un **contraste negado** (tolerable en diálogo), y la deducción **se le resuelve al lector**. **Corrección:** cortar la réplica en *¿con un péndulo?* y que Pedro deje el cuchillo después de eso, no antes. El lector arma lo demás.
20. «—Le está diciendo que entró —dijo Pedro.» Es **diálogo que explica** lo que el mensaje ya dice («Yo la vi.»). **Corrección:** borrar la réplica y empezar el intercambio en *—¿Y si no existe?*.
21. «—Que lo sepa.» es un **eco armado** de «—Que lo sepan.», tres páginas antes, en la boca de Pedro. La simetría suena a fórmula. **Corrección:** en el segundo intercambio, Lucía hace algo en lugar de contestar (manda el mensaje); dejar una sola de las dos réplicas.

Tercer tercio (el juez en el portón, Malena, el lago, el croquis)

22. «mirando la ladera, los coihues, el lugar entre los árboles de donde venía el ruido del compresor. Lo miró hasta que el de la cámara le dijo algo.» Hay una **lista de tres**, el compresor por cuarta vez y un «Lo» con el referente **ambiguo** (¿la ladera?, ¿el lugar?). **Corrección:** *siguió parado en el portón, con las manos en los bolsillos, mirando hacia arriba, de donde venía el ruido, hasta que el de la cámara le dijo algo.*
23. «Se sacó la campera y los zapatos, después la ropa, hasta el short de baño que traía debajo, y lo dejó todo sobre una piedra seca.» Son **gestos de oficio en cadena** (2.4). **Corrección:** *Se desvistió sobre una piedra seca y entró sin parar, hasta que el agua le llegó al pecho.*
24. «Contuvo la respiración un momento, la soltó y dejó que el cuerpo se acomodara.» Es **gesto de manual** (vecino de *soltó el aire*) y un cuarto *un momento*. **Corrección:** borrarla. La oración siguiente, la de la escollera, ya tiene el frío.
25. «En junio era un dibujo sin lugar. Ahora tenía uno, y Lucía había salido de ahí el miércoles.» Es una **simetría** antes/ahora que resume lo que el lector ya armó. **Corrección:** borrar las dos oraciones. El croquis en la mesa, con Lucía al lado, lo dice.
26. «Malena sacó la regla de la mochila, la apoyó debajo del renglón escrito al pie del croquis y leyó en voz alta.» Es una **imagen ya usada**: el contexto de cap-20 anota «La regla debajo del renglón» como no repetible, y ya es un gesto firma. **Corrección:** *Malena agrandó la foto hasta el renglón del pie y leyó en voz alta.* Borrar también *Malena apoyó la regla sobre la mesa.*
27. «—Lo vio usted —siguió él—. En la caleta. Me lo contó: Zubiría se lo guardó en el capote, sin abrirlo.» Es **diálogo-exposición**: Pedro le cuenta a Lucía lo que ella le contó a él. **Corrección:** que pregunte en lugar de contar: *—Usted lo vio en la caleta. ¿Qué hizo Zubiría con el cuaderno?* / *—Se lo guardó en el capote.*

DUDA (no cuentan para la densidad)
- «Él dejó de remar ahí. Yo no.» Es un espejo de «Tomás me dijo que no parara». Funciona porque invierte los papeles, pero roza la simetría de fórmula.
- «—Estaba sobrio —siguió—. Solo. Anotaba la hora. Estaba contento.» Es la misma fórmula de cap-22 en boca de Lucía. Pedro no la sabía, así que es dato nuevo para él; para el lector, alcanzaría con «Estaba contento.»
- «Lo dijo en el orden en que había pasado, con sustantivos y sin adjetivos.» El «sin adjetivos» suena a narrador que habla de su propio estilo.
- ««NO ABRIR». Estaba sin abrir.» Es eco de efecto; tiene función, porque Malena no lo sabía.
- «—Está agitado desde el miércoles, mi hijo —dijo Rosa—.» El «mi hijo» se puede leer como Javier o como un vocativo para Pedro. Ambiguo a la primera lectura.
- «Lucía agrandó el croquis con dos dedos sobre la cámara, sin mirarlo.» Agrandar algo sin mirarlo es raro. Puede ser el dato (sabe dónde está), pero se lee como cola en *sin*.

## 2. Tres peores pasajes

1. **Las líneas 41 y 43, la llegada a la ceniza.** Del primer párrafo, «Hablar por él delante de un policía era quitarle lo único que le quedaba esa mañana: decidir qué se contaba.», y a continuación el párrafo de «La cuenta la traía hecha desde el aeropuerto.». Son dos párrafos seguidos en que la escena se detiene para explicar el silencio de Pedro, atar el acta con el parte del padre y repasar cap-20. Es el primer tramo largo del capítulo y lo frena justo cuando la imagen de la casa quemada había ganado al lector. Un editor que lee en diagonal marca acá el tono de máquina.
2. **El remate de «—Fui.»** Le sigue «Cabía todo en esa palabra: la cocina, el té, lo que el viejo le había contado de la lancha y del cajón, y las semanas que él se lo había guardado.», y ya venía de «la frase lo cruzó sin apoyar el pie». En la mejor escena del capítulo, el narrador le explica dos veces al lector lo que el diálogo hizo solo. Es exactamente el patrón que delata.
3. **El croquis, al cierre.** «En junio era un dibujo sin lugar. Ahora tenía uno», la regla bajo el renglón (gesto gastado de Malena) y «Me lo contó: Zubiría se lo guardó en el capote, sin abrirlo.» La escena que tiene que entregar el golpe final («—Kreimer se la llevó.») llega a él con personajes que se recuerdan cosas que ya saben.

## 3. Muletillas

- *igual* como remate de acto («Escriba igual», «dejó el billete sobre la barra igual», «La hizo igual», «se paró igual»): 4 en ese uso, 6 en total. Ya es la firma del capítulo. Dejar una.
- *un momento* («dejó pasar un momento», «un momento largo», «un momento de más», «Contuvo la respiración un momento»): 4.
- *mano/manos/palma/dedos*: unas 17 menciones. El contexto pide que el motivo de las manos descanse después del pico de cap-22.
- *huella*: 10. *campera*: 10. En la primera escena, *huella* y *camino de piedras* se turnan como estribillo.
- *compresor*: 4, siempre con el mismo verbo («trabajaba un compresor», dos veces).
- *quieto/a*: 4, dos en el mismo párrafo del bote frente a la visera («en el agua quieta», «quieto, con capucha»).
- *miró/mirando* como pausa: 11.
- La terna de fragmentos para explicar después de un acto («Era ropa de salir…», «Había dicho la federal. Había tardado un día.», «Sabía quién más oía esa llamada. La hizo igual.»): 3.

## 4. ¿Lo publicarías?

Todavía no, pero está cerca, y el problema es acotado. El capítulo tiene páginas de dueño. El diálogo es seco, con humor de los personajes: «—En archivos ajenos —dijo Pedro—. Escriba igual.», «—Es lo mismo en la cara, pa.», «—Lo que hicieron lo vi yo. —Tomás se acomodó la manta sobre las rodillas—. Filme la obra. Esa todavía está.». El norteamericano es cordial y amenazante sin decir una palabra de más («—*For the road, captain.*»). Las escenas avanzan y cada una gira: el portón, la seccional y el juez que llega al día siguiente. Lo que lo delata es el narrador, que no confía en esas réplicas. Después de cada línea buena aparece una oración que la explica, la ata con algo anterior o la recapitula. Hay que cortarla. No hace falta reescribir: con una pasada que borre las 27 marcas, el capítulo pierde unas 350 palabras y sube de nivel.

## 5. Para las lecciones

- **Después de una réplica fuerte, el acto siguiente, nunca su explicación.** Si un personaje dice «—Fui.» o «—Mi mamá tenía razón.», lo que sigue es lo que alguien hace con las manos o con un objeto, no una oración del narrador que cuente qué cabía en la palabra.
- **La razón de un silencio se dice una sola vez, y en boca del personaje cuando le sirve.** Lo de Pedro ante el policía la da él mismo en la seccional («Ayer no era mío para decirlo»). El narrador no la anticipa.
- **Las coincidencias las arma el lector.** Las imágenes que el contexto marca como gastadas (la regla bajo el renglón, el compresor que corta y vuelve, la gota a tres pasos) no vuelven, y el narrador no recuerda el parte del padre ni lo que Lucía dijo en otra escena. Si un eco tiene que volver, que vuelva en otra boca o en un acto.

ANCLAS: 5=5 ref=8
PUNTAJES: prosa=5
VEREDICTO: VUELVE
