# Notas editoriales: cap-33 v3 («La guardia»)

Lectura a ciegas. Contexto: solo `.trabajo/contexto-previo-cap-33.md`. No hay `-mecanico.md` de la v3.

**Anclas, antes de leer.** Ancla de 5 limpia: prosa 5 (ritmo parejo, cada párrafo cerrado con prolijidad, emoción por gestos de catálogo). Ancla de 5 cargada: prosa 5 (inventario de bolsillos, «aparador venerable», «silla resignada»). Referencia más baja: S1 (Sanderson, *El imperio final*, traducción), prosa 8; B3 («Emma Zunz») 9.

**Extensión.** 4.399 palabras (`wc -w`). La alerta de extensión <70 % no es asunto de este informe; la página no se siente corta, y donde comprime («la noche se volvió turnos») comprime bien.

**Densidad de marcas claras:** 22 marcas claras (las DUDA no cuentan) en 4.399 palabras = **5,0 cada 1.000**. Más de dos cada 1.000: `prosa` no pasa de 5.

## Las alertas de `libro.py metricas`, en el texto
- **oracion_media↓ / parrafo_media↓ / parrafo_cv↑ / dialogo↑**: la oración corta y el párrafo corto sirven a la acción de la playa, y no las tocaría en el arranque ni en el final. Donde sí molestan es en el tramo del plan (§59 a §115 del archivo): diálogo de logística, réplica tras réplica, sin narración que lo corte; ahí la alerta de diálogo es real (ver marca 8).
- **similes_1k↓ / mente_1k↓**: no son problema; el capítulo no piensa de más y casi no compara. El único símil, «como un instrumento que registra sin aguja», sale del oficio de Lucía y se queda.
- **lexico_1k↓**: real. *piedra* 23 veces (con «piedra blanca», que es deliberada, más «canto rodado», piedras del fuego, piedra de Julián), *al lado de* 13, *miró* 12, *turno* 13, *palma* 12. La repetición de *palma* y *turno* es protocolo y se protege; *al lado de* y *miró* son muletillas (sección 3).

## 1. Marcas de IA

1. **Sujeto ambiguo** (4.1). «Estaba todavía al pie de la rampa, con el muchacho del buzo prendido de su manta.» Viene después de una oración cuyo último sujeto es el de los guantes: el lector lo lee a él al pie de la rampa. Corrección → «Ella seguía al pie de la rampa, con el muchacho del buzo prendido de su manta.»

2. **Réplica que se explica a sí misma.** «—Me faltan cuatro minutos —dijo—. Grabé cuatro minutos que no vi.» La segunda oración repite la primera. Corrección → «—Me faltan cuatro minutos —dijo.»

3. **Antagonista que informa al lector.** «Si se va al fondo, *my people* lo sacan en semanas. Con robots. A Huntsville. *It's my grandfather's work.*» Tres fragmentos sin verbo seguidos y una línea que le cuenta al lector el linaje de Caroline. Corrección → «Si se va al fondo, *my people* lo sacan en semanas, y lo llevamos a Huntsville.» El abuelo, si hace falta, en otro capítulo y en un acto.

4. **Remate en fórmula, y la fórmula en serie.** «Nadie solo.» cierra la consigna de Lucía, después de que Olaciregui dijo «Nadie preso.» y antes de «—Nadie toca solo.» Tres *Nadie* + sustantivo en una página. La réplica a Nadia es la buena. Corrección: cortar «Nadie solo.» del final de la consigna; queda «—Nadie toca solo.» como respuesta.

5. **La narración repite la réplica.** Dekker pregunta y Lucía contesta «—Se quiere que no se mueva. Nada más.»; dos páginas después, en el agua: «Quiso que no se moviera, nada más.» Corrección → «Quiso que no se moviera.» (o el acto sin la glosa: la palma y nada).

6. **Contraste negado.** «con los ojos en el papel y no en el casco, como en la cámara» Corrección → «con los ojos en el papel, como en la cámara».

7. **Objeto como pausa entre réplicas, cuatro veces.** El lápiz de Lucía: «puso el lápiz sobre la franja rayada del croquis», «Lucía corrió el lápiz por la orilla dibujada», «volvió a poner el lápiz en la franja de adentro», «Levantó el lápiz hacia la orilla». Corrección: queda solo el último, que señala a Olaciregui y es el dato («Y él, mientras esté parado ahí»); los otros tres se cortan o se vuelven réplica sola.

8. **Tramo de trámite que no avanza.** Gastón propone la playa del costado, Dekker propone el bote, Lucía refuta las dos con listas: «De noche, con nieve, por piedra suelta, con uno a cuestas entre cuatro.» Son unas 230 palabras de logística para llegar a «quedan acá», que el lector ya tenía con la piedra blanca. Corrección: una sola objeción (la de Gastón), una sola respuesta con el dato que importa («Para llegar hay que pasar por abajo de las cargas.») y la línea de Olaciregui como seguro. El bote entra en una frase de narración: lo guardan para el teléfono del vecino.

9. **El mismo objeto con dos nombres** (claridad). «El bote es chico.» / «—¡Al bote! —gritó—.» y en la misma escena «La teniente ya corría hacia la lancha del vecino». El lector no sabe si son dos embarcaciones. Corrección → «la lancha» en todos los casos («—¡A la lancha!»).

10. **Tic de otro capítulo.** «hasta que Ismael lo repitió en plural para los suyos» El plural de Ismael ya se usó en cap-32 («reza en plural»). Corrección → «hasta que Ismael lo repitió para los suyos».

11. ***Después* abriendo la oración que sigue al acto** (4.2). «Los primeros minutos el frío dolía. Después dejó de doler y empezó a quemar» Corrección → «Los primeros minutos el frío dolía; a los cinco dejó de doler y empezó a quemar».

12. **Contraste negado dentro de la visión.** «mira hacia el mar y no hacia ella» Corrección → «mira hacia el mar».

13. **Lo mismo, dicho dos veces.** Primero Lucía lo deduce de la planilla: «Si cada mano pagaba lo mismo, el número tenía que repetirse, y en cambio bajaba de a pocos minutos, turno tras turno.»; después la narración lo resume: «El que salía volvía antes que el anterior.» Corrección: queda la segunda, que es más corta y va en su lugar; de la primera queda «Más abajo, la columna de la derecha se achicaba un poco en cada renglón.» sin la cuenta.

14. **Personaje que entra con ficha, en la acotación.** «le preguntó a Lucía una mujer de unos setenta años, con un gorro de pompón y dos termos colgados en bandolera, que se había agachado al lado de Nadia con un mate en la mano.» Edad, gorro, termos, postura y mate en una cola de réplica. Corrección → «—¿Dulce o amargo, corazón? —le preguntó a Lucía una mujer con dos termos en bandolera.» El resto lo dice ella sola («Tengo un termo de cada uno»; «Yo soy de Cosquín»).

15. **Colas en *sin* por encima del máximo** (6.4: tres). «—Nada de eslingas —dijo Pedro, sin darse vuelta.»; «sin que la sacudieran»; «limpio, sin escándalo»; «le dijo, sin que ella preguntara»; «—Nadia —le contestó Lucía, sin levantar la vista de la planilla.»; más «sin que nadie se lo pidiera» y «sin levantar la voz». Corrección: cortar «sin que ella preguntara» (la réplica de Dekker ya llega sola) y «sin levantar la vista de la planilla» (queda «—Nadia —le contestó Lucía.»); con eso vuelve al máximo.

16. **El peor párrafo: análisis de contratapa y simetría.** «En la playa había tres grupos armados, y ninguno levantaba un arma. Para cortar el relevo bastaba con pegarle al que estaba en el agua: lo sabía ella y lo sabían ellos. Los viejos de Olaciregui tenían el frío, que trabajaba solo y antes del alba iba a romper el relevo.» Resume la situación como un narrador de solapa, con un quiasmo («lo sabía ella y lo sabían ellos») y un frío personificado que «trabajaba solo». La escena siguiente (Caroline, Funes) ya muestra que nadie dispara. Corrección: cortar el párrafo entero. Si hace falta el dato, uno solo, en el acto: «Nadie levantaba un arma.»

17. **Gesto de manual.** «La voz le salió ronca.» Corrección: cortar; la réplica → «—¿Quién tiene la guardia?» va sola, y el lector oye la ronquera en «se sentó de golpe».

18. **Cierre de escena en anotar** (máximo 1 por Parte) y *escribió* en serie. «Lucía tenía la planilla en las rodillas y llenó el renglón que tocaba.» cierra la escena de Wade, después de «Lucía escribió «00.30»», «Lucía escribió «00.44 P. F. vuelve.», «Lucía escribió «01.10 O. Kreimer» y pasó al renglón siguiente.» y «Lucía escribió «02.05 Malena».» Seis *escribió* en el capítulo. Corrección: la escena cierra → «El motor arrancó y se fue apagando hacia la boca del Brazo.»; de los renglones, que entren dos o tres como cita de planilla sin el verbo delante (el renglón solo, en párrafo aparte, como ya se hace en la escena de Gastón).

19. **Explicación del acto que el lector acaba de ver.** «Quedó de pie, con la mano cerrada sobre el brazo de Ismael. Ya no daba órdenes.» Corrección: cortar «Ya no daba órdenes.»

20. **Frase de efecto en el final de párrafo.** «Olaciregui siguió en el agua, con la mano cerrada sobre nada.» Corrección → «Olaciregui siguió en el agua, con la mano cerrada.»

21. **El punto de vista se explica la regla, y un pronombre con dos referentes.** «La orden de las cargas la daba el jefe en el lugar, y ahora la daba el que quedara. Por debajo de la ladera, a pie, Lucía no podía cruzar a nadie antes de que un hombre la subiera.» La primera oración glosa lo que «El seguro estaba ido.» ya dijo (y Lucía lo había fijado con «Y él, mientras esté parado ahí»); en la segunda, *la* puede ser Lucía o la ladera. Corrección → «El seguro estaba ido. Por debajo de la ladera, a pie, no iba a cruzar a nadie antes de que alguien subiera a la boca.»

22. ***Mirar* en serie en un párrafo.** «En la orilla, el de los guantes miraba a su jefe. Lo miró mientras cargaban a los dos primeros» … «Los tres viejos, a su lado, lo miraron hacerlo con los fusiles bajos.» Corrección → «En la orilla, el de los guantes no le sacaba la vista a su jefe mientras cargaban a los dos primeros…»; el último *miraron* se va → «Los tres viejos, a su lado, tenían los fusiles bajos.» El gesto del guante, que es el dato, queda.

### DUDA (no cuentan)
- «Hermanos, no lo dejemos solo en el agua, no nos quedemos mirando de lejos como si esto fuera de otros.» y la oración larga que sigue («para el Descenso, para que nos reciba…»): es la voz de predicador de Ismael y la protejo, pero la doble negación y los tres *para* encadenados rozan la frase armada.
- «Lucía conocía esa voz.» anuncia lo que el párrafo muestra enseguida. Se podría abrir → «Era una voz pareja y educada, que bajaba al final.»
- «—Dormido no lo mira nadie, doctora» repite el «no lo mira nadie» de su primera réplica. Puede ser el estribillo deliberado del villano; si no, cambiar uno.
- «Nadia soltó, y en ese instante Funes le agarró la muñeca mojada» y «Ismael soltó, y Olaciregui le agarró la muñeca mojada.» El mismo molde para el ensayo y para el golpe. Es Sanderson (la regla se enseña antes de pagarla), pero la letra idéntica le quita sorpresa al segundo; variaría la oración, no el acto.
- «Dekker entró al agua con la cara torcida por el frío. Se le cortó el aire y lo recuperó.» calca la entrada de Lucía («El agua le cerró la garganta en el primer paso.»).
- «agarró a otro de los tobillos con el brazo derecho doblado» se lee con dificultad (¿cómo agarra con el brazo doblado?).
- «Después de que se fue la lancha de Wade, la noche se volvió turnos.» Es una buena compresión de tiempo; la fórmula «se volvió turnos» está al límite de la frase de solapa.

## 2. Tres peores pasajes

1. **El párrafo de los tres grupos armados** (marca 16): «En la playa había tres grupos armados, y ninguno levantaba un arma. Para cortar el relevo bastaba con pegarle al que estaba en el agua: lo sabía ella y lo sabían ellos.» Es la única página del capítulo que suena a resumen de editorial, en un capítulo que por lo demás narra.
2. **El consejo de logística** (marcas 7, 8 y 9): de «—¿Y por qué no llevamos ahí a los que vuelvan? —dijo Gastón—.» a «Y él, mientras esté parado ahí.». Dos propuestas refutadas con listas, el lápiz como batuta y el bote que después se llama lancha. Frena el capítulo justo cuando el casco está en el borde.
3. **El golpe de Olaciregui explicado** (marcas 19, 20 y 21): «Ya no daba órdenes.», «con la mano cerrada sobre nada.» y «La orden de las cargas la daba el jefe en el lugar, y ahora la daba el que quedara.» El mejor giro del capítulo, rodeado de tres oraciones que le dicen al lector lo que acaba de ver.

Monotonía con el capítulo anterior: cap-32 abrió en acción, y la nota de continuidad pedía que este abriera distinto; abre con un grito y un hombre que baja a los saltos. El cierre (huellas hacia la ladera, «Arriba no había ninguna luz.») no es imagen de agua, y está bien.

## 3. Muletillas

| giro | veces | nota |
|---|---|---|
| *al lado de* | 13 | la mitad es el protocolo de la palma; el resto, posición por defecto |
| *miró* / *mirando* / *miraron* | 12 + 3 + 1 | marca 22; *miró* queda donde lo mirado es el dato |
| *escribió* (Lucía y Gastón) | 6 | marca 18 |
| colas en *sin* | 7 en narración y acotación | marca 15 |
| *se paró* | 6 | postura como pausa |
| *uno por uno* | 3 | «los turnos en voz alta, uno por uno», «los dedos uno por uno», «los dedos de cuero uno por uno»; dejar solo el de Olaciregui |
| *Nadie* + sustantivo | 3 | marca 4 |
| *sin que* | 3 | «sin que la sacudieran», «sin que nadie se lo pidiera», «sin que ella preguntara» |
| *muñeca* | 6 | la mitad, protocolo; «la muñeca mojada» dos veces en el mismo molde (DUDA) |
| *piedra* | 23 | la blanca es deliberada; las otras se pueden nombrar distinto o no nombrar |

## 4. ¿Lo publicarías?

Sí, con una pasada. Es un capítulo con idea propia, que es la guardia como protocolo, y casi todo lo bueno sale de ahí: la planilla de Gastón intercalada con las preguntas de Lucía, «—Las doce y catorce —dijo—. Te fuiste lo que dijiste.», la bolsa de suero «colgaba de la pala de un remo clavado entre las piedras, envuelta en un gorro de lana», el americano que «Dejó de masticar a mitad del chicle» y que vuelve a masticar cuando vuelve, Ismael que «Por primera vez desde que Lucía lo conocía, estuvo callado un turno entero.», y la mujer de Cosquín, que es el personaje más humano que vi en la Parte. «Desde 2003 quería el nombre de su padre limpio, sin escándalo.» resume una vida en una oración, como pide la guía. Lo que me haría devolverlo es otra cosa: el narrador no confía en sus mejores momentos. Cada vez que algo gira (Olaciregui atrapado, la playa armada que no dispara, la cuenta de la planilla), aparece una oración que lo explica. Y el consejo de logística de la primera mitad suena a reunión de producción. Sacando esas veinte frases, es un 7.

## 5. Para las lecciones

- **Después del giro, el acto siguiente; nunca la glosa.** Cuando un antagonista cae en su propia trampa, la escena pasa directo a lo que hace el punto de vista (aquí, «—¡Al bote!»): ni «Ya no daba órdenes» ni la regla del seguro repetida.
- **Un plan se discute con una objeción y una respuesta.** Si el punto de vista tiene que convencer a varios, una sola réplica en contra con su dato, y el resto en una frase de narración; el lápiz (o cualquier objeto) señala una vez, donde señalar es el dato.
- **El registro se cita, no se narra.** Una planilla o un cuaderno en escena entra con el renglón en párrafo aparte, sin «escribió» delante y sin cerrar la escena en la anotación.

ANCLAS: 5=5 ref=8
PUNTAJES: prosa=5
VEREDICTO: VUELVE
