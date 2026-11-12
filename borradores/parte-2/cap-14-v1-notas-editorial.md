# cap-14 v1: notas del editor editorial

Lectura a ciegas. Contexto: `.trabajo/contexto-previo-cap-14.md`. No había informe mecánico de esta versión.

**Extensión:** 2.924 palabras (sin el título). **Marcas claras:** 18 (las DUDA no cuentan). **Densidad:** 6,2 cada 1.000 palabras, por encima de 2: `prosa` no pasa de 5.

**Juicio general en una línea.** La escena del té (de la llegada del auto a la silla devuelta) es lo mejor que leí del libro en mucho tiempo: diálogo cortés con filo, el azucarero sobre la carta, la silla con sus marcas. Lo que la rodea, sobre todo la noche del sábado y la lancha del lunes, piensa en voz alta, explica lo que ya mostró y cierra párrafos con sentencia.

## Alertas de `libro.py metricas`

- **oracion_media↓, oracion_cv↑, parrafo_media↓, parrafo_cv↑.** No son problema en sí: el centro del capítulo es diálogo de réplicas cortas, y eso baja la media y sube la variación. El problema está en los picos: el párrafo 29 (109 palabras en una sola oración-lista con punto y coma) y el 31 (136 palabras de razonamiento). Son los dos bloques que hacen saltar la variación, y los dos sobran por motivos propios (marcas 1 y 3).
- **similes_1k↑.** Sí es problema. Siete *como*, y cinco son comparaciones: «como si nada», «se gastaba como una escalera de madera», «como si lo que decía Tomás fuera a quedar escrito en alguna parte», «como un dueño de casa», más la de molde «con el paso de los que traen un recado». La de la escalera sale del oficio de Tomás y puede quedar; las otras se van o se cambian (marcas 7, 8 y DUDA).
- **lexico_1k↓.** Real: *visitante* 26 veces (inevitable en parte, pero hay párrafos con tres sujetos *El visitante* seguidos), *en la mano* 7, *volvió a* + infinitivo 8, *dos veces* 4, *ladera* 7. Ver Muletillas.
- **cautelas_1k↑.** Pocas, pero una mal puesta: «Era verosímil» en la cabeza de un lanchero (marca 2). Los dos *casi* están bien.
- **mente_1k↓.** No es problema: la falta de adverbios en *-mente* es una virtud.

## 1. Marcas de IA

1. **Enumeración de las visitas (inventario, lo que la ficha de voz de Tomás prohíbe).** «El del visitante que no se sacó el sombrero en toda la tarde; el del que lloró en el baño y salió secándose las manos en el pantalón, como si nada; el del año de la guerra» … hasta «y este, en que el primer domingo no vino nadie.» Son seis mayos en una oración de 109 palabras con punto y coma: el catálogo del Aleph aplicado a un viejo. Además trae «como si nada», frase hecha. **Corrección:** un solo mayo, el que la escena usa después, o ninguno. Por ejemplo: *Con la puertita todavía abierta se le vino el mayo del brazo enyesado, cuando le había partido las masas en pedazos de comer con una mano. De este mayo se iba a acordar: el primer domingo no había venido nadie.* El resto se corta.
2. **Cautela erudita fuera de registro.** «Era verosímil que tuviera también los mayos, uno por uno». *Verosímil* es palabra del narrador culto, no de un lanchero que piensa en refranes. **Corrección:** *Lo más seguro era que tuviera también los mayos, uno por uno, porque la ladera estaba a la vista de la casa desde siempre*.
3. **Tramo de pensar sin actuar demasiado largo (§2.5).** Del párrafo que empieza «Con la puertita todavía abierta» al que termina «para qué lado se atrasaba un hombre de noventa años» van unas 340 palabras de recuerdo y razonamiento, con un solo acto (colgar el reloj). La ficha da un párrafo, unas 150. **Corrección:** quedarse con la idea de que la piedra guarda todo y las visitas sirven para que él olvide (es la mejor del capítulo), en un solo párrafo, y cortar la lista (marca 1) y la valoración (marca 4).
4. **Valoración que explica lo que la frase siguiente ya dice.** «Era un trabajo largo y bien pensado, y el visitante lo hacía con buenos modales.» La ironía está entera en «A la piedra nadie le servía té.» **Corrección:** borrar la oración del medio y dejar que la idea cierre en el té.
5. **Cierre sentencioso que interpreta el símbolo.** «Lo que se atrasaba en esa casa se atrasaba también en él, en las piernas y en la vista, y Tomás sabía para qué lado se atrasaba un hombre de noventa años.» Le explica al lector qué significan los relojes. **Corrección:** dejar solo «Colgó el reloj de la cocina en su clavo.» o cortar el párrafo entero.
6. **Ficha de personaje al entrar (§2.3).** «se bajó un hombre de unos sesenta años, ancho de cara, con el pelo gris cortado al ras y guantes de cuero.» Edad, cara, pelo y guantes: cuatro rasgos, y la escena usa uno (los guantes). **Corrección:** *Del otro lado del auto se bajó un hombre con guantes de cuero.* El resto lo dice lo que hace.
7. **Símil que cierra párrafo y explica.** «Siempre había escuchado así, como si lo que decía Tomás fuera a quedar escrito en alguna parte.» Ningún símil cierra un párrafo; y el párrafo ya tiene tres *El visitante* seguidos. **Corrección:** *El visitante escuchaba las respuestas enteras, como siempre.* o cortar la última oración.
8. **Comparación vacía.** «le puso una cucharada en la taza, como un dueño de casa, y lo devolvió a su lugar». Tomás es el dueño de casa: la comparación no compara. **Corrección:** *Levantó el azucarero, le puso una cucharada en la taza y lo devolvió a su lugar, encima del papel.*
9. **Negación de remate.** «Nadie dijo nada del bote.» Además, el bote del vecino aparece y no sirve: el vecino no sube, no se lo vuelve a nombrar, y Tomás le había dicho que no viniera. **Corrección:** si el bote es una advertencia (el vecino desobedece y espera abajo), que algo pase con él; si no, cortar las tres oraciones del bote y empezar el párrafo en la gata.
10. **Explicación de lo que la imagen ya mostró.** «No sabía en qué se le había ido ese rato.» El sol corrido sobre el lago ya dice que perdió tiempo, y lo dice mejor. **Corrección:** borrar. En el mismo párrafo, «Cuando Tomás volvió a sentir las piernas le dolían de estar parado» se traba sin coma: *Cuando volvió a sentir las piernas, le dolían de estar parado.*
11. **Párrafo que no mueve nada (recapitulación de cap-06).** «Se acordó del chofer del noventa y seis, el muchacho de uniforme que había traído al visitante y no se bajó del auto». El lector ya tiene al chofer; aquí aparece sin consecuencia y corta la escena de la lancha. **Corrección:** cortar el párrafo; si se quiere la sospecha de que son del visitante, que la diga un detalle de la lancha.
12. **Redundancia.** «Medían el fondo al pie de la ladera, de afuera hacia la tierra.» El párrafo de la lancha ya mostró el plomo que se baja «un poco más allá», y la oración anterior dice «más cerca de la ladera». **Corrección:** borrar.
13. **Acto con fórmula que lo vuelve involuntario (§6.2).** «la retuvo con el cabo en la mano, tirante, sin saber para qué la había soltado.» **Corrección:** *y él la retuvo con el cabo tirante.* El acto solo ya dice que pensó en ir y no fue.
14. **Apertura con una luz que se mueve en la oscuridad (máximo de la Parte: 0).** «Bajo los coihues no se veía nada más que lo que tocaba la linterna, y a la espalda, baja sobre el lago, la luna casi llena se estaba yendo.» Además, «La escarcha crujía en el ripio de la huella.» es detalle de cualquier novela. **Corrección:** abrir en la ruta: *El martes, antes de que aclarara, Tomás esperó el internacional al costado de la ruta, con el sobre en el bolsillo de la campera.* y que la escarcha quede, si queda, en los caños del guardaganado, que ya están.
15. **Detalles genéricos de colectivo.** «Frenó con un resoplido de aire, un poco más allá» (*resoplido de aire* es redundante) y «Los pasajeros dormían con la cabeza contra las ventanillas.» **Corrección:** *Frenó un poco más allá y la puerta se abrió. Adentro hacía calor y olía a café de termo.* y cortar a los pasajeros.
16. **Gesto de manual, y repetido con el sombrero.** «El chofer se rascó la cabeza por debajo de la gorra» y, al principio, «El vecino se sacó el gorro y lo volvió a poner». Dos hombres de servicio con el mismo gesto de gorra. **Corrección:** cortar el del chofer (la réplica «A la noche vuelvo, sí.» funciona sola).
17. **Procedimiento de relleno.** «Les corrió las agujas, primero a uno y después al otro, abriendo la puertita de vidrio con la uña.» *Primero a uno y después al otro* no dice nada y el gerundio traba. **Corrección:** *Abrió la puertita de vidrio con la uña y les corrió las agujas.*
18. **Oración trabada y repetida.** «Era una lancha gris, sin bandera ni nombre a la vista, anclada sobre el agua quieta frente a la parte de abajo de la ladera.» Repite *lancha* y *ladera* de la oración anterior y apila tres complementos de lugar. **Corrección:** *Era gris, sin bandera ni nombre, y estaba anclada frente al pie de la ladera.*

**DUDA (no cuentan para el techo):**
- «La Chola abrió un ojo y lo volvió a cerrar.» El gato que abre un ojo es de catálogo; aquí al menos responde al chiste. Si se cambia, que la gata haga algo que solo hace la Chola.
- «con el paso de los que traen un recado» es la comparación de molde del capítulo (se permite una). Si se cortan las otras, puede quedar.
- «La memoria de un viejo se gastaba como una escalera de madera, por donde más se pisa» es un aforismo, pero sale del oficio de Tomás y está en su manera de pensar en refranes. Queda si el párrafo se acorta alrededor.
- «—Usted sabe que se lo pregunto por usted. / —Y yo le contesto por mí.» El quiasmo roza la réplica de molde. Funciona porque es Tomás defendiéndose; no lo tocaría si no se repite en otro capítulo.
- «En esa casa no se festejaba un cumpleaños desde que había muerto su madre, y el único que lo sabía era él.» El remate hendido suena armado; *y nadie más lo sabía* lo dice llano.
- «—Hice ruido —dijo el visitante.» Hay que releer para entender que habla de la física en la tele (o de sí mismo). Puede ser una virtud; el juez decide.
- «Pasó la lengua por la goma y cerró el sobre.» Cierre callado sobre un objeto: la Parte tiene uno como máximo. Que lo cuente el corrector con los otros capítulos.
- «Al rato, los caños del guardaganado sonaron dos veces.» Eco simétrico de la llegada; es funcional (se fueron), pero es la cuarta vez que algo pasa *dos veces*.
- El contexto pedía que cap-14 no tuviera un gesto de manos con peso ni una vigilia nocturna con peso. El cabo «tirante» en la mano, los dedos que duelen con el nudo y las manos rojas en la estufa, más la voz de *Hilfe* en la noche del sábado, se acercan a las dos cosas. Es asunto de la ficha y de continuidad; lo dejo anotado.

## 2. Tres peores pasajes

1. **La lista de los mayos** («El del visitante que no se sacó el sombrero en toda la tarde; el del que lloró en el baño…»). Es exactamente lo que este libro prometió no hacer con Tomás: la enumeración de las visitas. Leído en voz alta, se pierde el hilo antes del cuarto punto y coma.
2. **El cierre del sábado** («Lo que se atrasaba en esa casa se atrasaba también en él, en las piernas y en la vista, y Tomás sabía para qué lado se atrasaba un hombre de noventa años.»). Un capítulo que confía en los objetos (la loza, la silla, el azucarero) termina una escena explicando su objeto principal. Es la frase de contratapa del capítulo.
3. **La lancha, del sol corrido al chofer** («No sabía en qué se le había ido ese rato.» seguido de «Se acordó del chofer del noventa y seis»). La escena tiene la mejor imagen del capítulo (el plomo que baja como el de su padre) y la desarma con una explicación, un recuerdo que no sirve y una redundancia sobre lo que miden.

## 3. Muletillas

- *El visitante* como sujeto: 26 apariciones de *visitante*; en el párrafo de la nieve, tres oraciones seguidas empiezan o giran en él. Alternar con el nombre de la acción o con nada.
- *en la mano* (con paquete, taza, repasador, pava, cabo…): 7. Y *la mano* en total: 10, en un capítulo que tenía que descansar de manos.
- *volvió a* / *lo volvió a* / *la volvió a* + infinitivo: 8 («lo volvió a poner», «lo volvió a cerrar», «lo volvió a tirar», «La volvió a doblar», «la volvió a poner en su lugar»…).
- *dos veces*: 4 (los caños, dos; la cuchara; la carta leída).
- *se quedó* (en la puerta, en el cajón, mirando, en la ventana): 4.
- *seguía*: 2 en párrafos seguidos («La taza seguía en su mano», «La carta a la física seguía debajo del azucarero»).

## 4. ¿Lo publicarías?

La escena del té, sí, tal como está: es de este libro y de nadie más. La cortesía de los dos viejos, el «Correcto» de un hombre que no se sienta, el bigote que nunca existió, «Que el pan está caro», el azucarero que Tomás levanta antes que el visitante y la silla devuelta a sus cuatro marcas sin errarle a ninguna hacen el trabajo de la tensión sin que nadie la nombre. La carta con «Venga sola» y el chofer que pregunta si es de amor cierran bien y con humor. Pero un lector de editorial que llegue al párrafo de los mayos en la página dos sospecha de la máquina, y el resto del sábado (el razonamiento sobre la piedra con su valoración, el cierre de los relojes) lo confirma antes de que llegue la mejor escena. Con las 18 correcciones, casi todas de borrar, el capítulo pierde unas 300 palabras y queda en un 7 largo. Hoy, no.

## 5. Para las lecciones

- **Un recuerdo, no la lista.** Cuando un personaje mira atrás una serie de años, elegir el único año que la escena va a usar y contarlo con un acto; el resto queda resumido en una cifra (*setenta y tres mayos*).
- **El objeto no se explica.** Si los relojes, la loza o la silla ya cargan el sentido, la escena termina en el objeto o en el acto, sin la oración que dice qué significa.
- **El acto sin su glosa.** Soltar la lancha y volver a atarla ya cuenta la tentación; no agregar «sin saber para qué», ni «No sabía en qué se le había ido ese rato» después de mostrar el sol corrido.

ANCLAS: 5=5 ref=9
PUNTAJES: prosa=5
VEREDICTO: VUELVE
