# Guía de estilo — Anomalía

Esta guía gobierna toda la prosa del libro: capítulos, epígrafes y cualquier texto que llegue al lector. Ante una duda que la guía no resuelve, se elige la opción más sobria. Si `biblia/lecciones.md` contradice esta guía, manda esta guía. Las normas de forma (números, siglas, cursivas, lenguas extranjeras) están en `biblia/hoja-de-estilo.md`. La guía solo cambia con una entrada en `decisiones.md`.

La voz combina dos registros que se alternan según la escena. **La base es el claro**: la voz que se eligió en el piloto (cap-01) es seca, específica y áspera, y el culto entra sobre ella, no al revés.

- **Registro claro** (sección 3): prosa transparente, concreta, visual, con la geografía de la escena siempre legible. Es la voz por defecto del libro: manda en acción, en el uso del objeto, en el trabajo del personaje y en todo momento donde el lector necesite entender qué pasa y dónde está cada uno.
- **Registro culto** (sección 2): precisión de inventario, enumeración heterogénea, ironía seca, alguna frase larga bien construida y, con mucha menos frecuencia, una palabra antigua o un adjetivo inesperado. Pesa más en documentos y epígrafes, en la descripción de lugares y épocas y en los momentos en que el personaje tiene tiempo para mirar; en la narración aparece sobre todo como exactitud, no como adorno.

Una misma escena puede pasar de un registro al otro. La regla práctica: **cuanto más rápido ocurre algo, más clara es la frase; cuanto más tiempo hay para mirar, más rica**. Rica quiere decir más exacta y mejor ordenada antes que más ornamentada: el narrador mira con el oficio del personaje y no se luce.

---

## 1. Lengua

### 1.1 Variedad
- Español culto general, con tono argentino. La argentinidad está en la mirada, la ironía, los lugares, los objetos y el diálogo; no en el léxico de la narración.
- La narración usa un vocabulario más amplio que el del habla rioplatense actual: palabras correctas que el uso argentino fue abandonando y que el español culto y el peninsular conservan. Esa amplitud está, sobre todo, en la palabra exacta: la del oficio del personaje de punto de vista (el instrumento, el procedimiento, la pieza) y el nombre preciso de los objetos. La palabra antigua es la excepción, no la textura.
- Nunca peninsularismos coloquiales que rompan el mundo argentino: nada de *vale*, *tío*, *coche*, *ordenador*, *móvil*, *gafas*, *zumo*, *conducir*, *aparcar*. Para los objetos cotidianos se usa el nombre argentino o el término culto neutro: *anteojos*, *automóvil* o *auto*, *teléfono*, *manejar*, *estacionar*, *computadora*.

### 1.2 Ejemplos del registro (no es una lista para usar)
Muestran el tipo de palabra que cabe en el registro culto. Ninguna de estas palabras (ni sus conjugaciones y derivados: *aguardaba*, *columbró*, *urdido*) más de una vez por capítulo ni más de ocho veces en todo el libro; el libro tiene que encontrar sus propias palabras, no salpicar estas. Cambiar una palabra de la lista por su vecina del mismo registro (*acaso* por *tal vez*, *herrumbre* por *óxido*) no resuelve nada: lo que se evita es el tic. `libro.py metricas` cuenta estas palabras por capítulo y en el libro.

Las frases de ejemplo de esta guía ("paciente herrumbre", "indiferente y exacto", "cigarrillo insomne" y las demás), las de `biblia/lecciones.md`, las de `biblia/voz-ancla.md` y las líneas de voz de las fichas de `biblia/personajes.md` no se copian nunca en el libro, ni en el molde: muestran una manera, no ofrecen frases. Si una frase del capítulo repite la forma de un ejemplo aunque cambien las palabras (*más tibio que…*, *un ruido de … contra un plato*, la tapa que se limpia aunque estaba limpia), se cambia por una medida o por un detalle de la escena. La línea de voz de una ficha dice la manera del personaje; en página, el personaje dice otra frase con esa manera.

- Adverbios y nexos: *acaso*, *quizá*, *asimismo*, *apenas*, *harto* (por "bastante"), *otrora*, *de antiguo*, *a la sazón*, *sendos*, *no sin*, *antes bien*.
- Verbos: *aguardar*, *columbrar*, *entrever*, *urdir*, *conjeturar*, *acometer*, *consignar*, *rehusar*, *ignorar* (por "no saber"), *menguar*, *acaecer*, *arredrar*, *porfiar*, *zozobrar*.
- Sustantivos: *zaguán*, *umbral*, *alféizar*, *aljibe*, *herrumbre*, *crepúsculo*, *menester*, *pesquisa*, *ardid*, *desvelo*, *pormenor*, *escarmiento*, *ultraje*.
- Adjetivos: *vasto*, *ínfimo*, *pródigo*, *exiguo*, *aciago*, *baldío*, *indescifrable*, *minucioso*, *infame*, *pertinaz*, *lóbrego*.

Prohibido el arcaísmo de cartón piedra: *empero*, *mas* (por "pero"), *otrosí*, *vuestra merced*, *asaz*, salvo dentro de un documento de época que lo justifique.

### 1.3 Diálogo
- Los personajes argentinos vosean, porque así hablan. Su vocabulario es el de cada uno: Lucía habla como una física de cuarenta y tantos; Pedro como un marino formado en los años setenta; el padre de Pedro y el viejo de Villa La Angostura tratan de usted y hablan con giros de otra época.
- Lunfardo y modismos, con mesura: uno bien puesto vale más que diez. Nada de "boludo" como muletilla de cada línea.
- Los alemanes hablan un español traducido, formal, sin acento escrito fonéticamente. Los demás hablantes no argentinos y las lenguas extranjeras siguen `biblia/hoja-de-estilo.md`.
- Voseo coherente en cada parlamento (*vos sabés*, *tenés*, *mirá*), pretérito simple (*¿viste?*), *ustedes* y nunca *vosotros*, sin leísmo. Quien tutea, tutea siempre. Las formas exactas están en `biblia/hoja-de-estilo.md`.
- Los personajes no explican lo que ambos ya saben. Si el lector necesita un dato, se busca otra vía.
- Cada personaje debe ser reconocible sin acotación. Prueba: tapar los nombres y ver si se distinguen.
- **Subtexto.** En las escenas cargadas, los personajes hablan de otra cosa. La herida, la mentira y la necesidad que `biblia/personajes.md` le da a cada uno no se dicen nunca en voz alta ni se explican en la narración: se ven en lo que el personaje evita, en lo que cambia de tema, en lo que hace con las manos mientras habla de otra cosa.
- **Resistencia.** Cada conversación importante tiene una: alguien no quiere decir, no quiere creer o quiere otra cosa. Nadie acepta una afirmación extraordinaria a la primera. Los personajes regatean, mienten, se van por las ramas, se guardan información. *Tenés razón*, *de acuerdo* y *entiendo* son raros, y un conflicto planteado en una escena no se disuelve en el párrafo siguiente.
- **Los antagonistas no explican.** Actúan, amenazan con poco y mienten. Ningún villano cuenta su plan ni su filosofía en un parlamento largo; lo que el lector tiene que saber de ellos lo descubre por lo que hacen.
- **Español de doblaje**, fuera del diálogo y casi siempre dentro: *¿Qué sucede?*, *Maldición*, *Diablos*, *Demonios*, *Bien hecho*, *Vamos, vamos*, y *¿Estás bien?* o *Lo siento* como reflejo. Son traducciones del inglés; un argentino dice otra cosa o no dice nada.

### 1.4 Gramática y calcos (siempre se corrigen)
- Posesivo con partes del cuerpo: *levantó la mano*, nunca *levantó su mano*.
- Pronombre sujeto innecesario: en español el verbo ya marca la persona. *Ella abrió la caja* solo si hay ambigüedad.
- Calcos del inglés: *tomar lugar*, *hacer sentido*, *a nivel de*, *es por eso que*, *en base a*, *jugar un rol*, *aplicar para*, *asumir* (por "suponer"), *eventualmente* (por "finalmente"), *realizar* (por "darse cuenta").
- Gerundio de posterioridad: *cayó al suelo, rompiéndose la pierna* → *cayó al suelo y se rompió la pierna*.
- Pasiva con *ser* cuando hay agente natural: *la muestra fue analizada por Lucía* → *Lucía analizó la muestra*.
- Otros calcos de sintaxis: *estar siendo* + participio; *comenzó a* + infinitivo como muletilla; *su* repetido donde el artículo basta; cadenas de *el cual*; el adjetivo antepuesto a la inglesa (*la pequeña mujer*); *simplemente*, *literalmente*; *lucir* por "verse"; *a la luz de*, *en términos de*, *dar sentido*.

---

## 2. Registro culto: rasgos concretos

### 2.1 Adjetivo inesperado y escaso
Pocos adjetivos, y los que hay sorprenden: atribuyen a una cosa una cualidad que pertenece a otra (hipálage) o una cualidad moral a un objeto. Un adjetivo exacto reemplaza a tres previsibles.

> Fumaba un cigarrillo insomne frente a la paciente herrumbre de los muelles.

> El lago, indiferente y exacto, devolvía la isla.

Mal: *el viejo, oscuro y tenebroso edificio abandonado*.
Bien: *el edificio, que nadie había tenido la cortesía de demoler*.

La hipálage y el adjetivo moral se gastan rápido: unos pocos por capítulo, en los momentos quietos. Muchas veces el adjetivo mejor es el que mide (un color exacto, un tamaño, un estado: *cuarteado*, *gastado hasta el cemento*), y el detalle concreto hace el trabajo que haría el adjetivo inesperado.

### 2.2 Enumeración heterogénea
Listas que mezclan lo trivial, lo íntimo y lo inquietante, en un orden que parece casual y no lo es. El último elemento es el que importa.

> En la caja había tres cartas sin abrir, un manual de señales de 1943, la fotografía de una mujer que nadie supo nombrar y una llave que no correspondía a ninguna puerta de la casa.

### 2.3 Precisión de inventario
Fechas, nombres de oficinas, números de expediente, horas, medidas. La exactitud produce verosimilitud y, a veces, ironía: un documento oficial demasiado preciso es sospechoso.

> El parte consigna la hora de la rendición con una exactitud que ningún otro parte de esa semana se tomó la molestia de tener.

La precisión de inventario es un rasgo de la voz, no una licencia para volcar el dossier: ver 3.7.

Límite duro (ver `CLAUDE.md`): la precisión nunca convierte especulación en hecho. El narrador solo afirma lo que el dossier marca como HECHO o lo que es INVENCIÓN NUESTRA dentro de la ficción. Lo que es LEYENDA se atribuye a alguien: *según el FBI*, *dicen en Bariloche*, *Richter escribió*.

### 2.4 Cautela erudita y litote
La duda elegante es de los documentos, de los epígrafes y del pensamiento del personaje de punto de vista en estilo indirecto libre. El narrador en tercera limitada no opina ni duda por su cuenta (sección 3.1), así que nunca dice *creo*. Herramientas: *acaso*, *quizá*, *no es imposible que*, *no sin*, *no ignoraba*.

> No ignoraba que el informe mentía. Le faltaba saber a quién.

> Pedro releyó el parte. Acaso el capitán había creído que destruir la bitácora bastaba.

Dosis, una sola para toda la guía: en la narración de un capítulo, **no más de cuatro marcas de cautela en total**, y nunca dos en la misma página. Cuentan también las de todos los días: *tal vez*, *quizás*, *parecía*, *casi*, *de algún modo*, *algo así como*. Si cada frase duda, el narrador parece inseguro y no erudito. `libro.py metricas` cuenta las marcas por capítulo.

### 2.5 Ironía seca
Se dice lo terrible con calma. Se deja que el hecho juzgue. Nunca se subraya la ironía ni se le guiña el ojo al lector.

> La Comisión concluyó que no había existido fusión alguna. No dijo qué había existido.

Esta es la herramienta principal para la nota de tono: los nazis, Richter y los funcionarios que encubren no se condenan con adjetivos; se los describe con exactitud y el lector juzga.

### 2.6 Lo metafísico tratado como un trámite
El objeto graba, el tiempo se pierde, la memoria es un archivo. Esos temas se tratan con el tono de quien cataloga, no de quien se maravilla. El asombro lo pone el lector.

> Las grabaciones no distinguían entre lo importante y lo demás. Conservaban con igual minucia una ejecución y el ruido de una cuchara contra un plato.

### 2.7 Sintaxis
- Frases de largo variado. Predominio de la frase media y clara; cada tanto, una frase larga bien construida con subordinadas, seguida de una corta.
- Puntuación clásica: punto, coma, punto y coma, dos puntos. Los dos puntos sirven para la consecuencia o la enumeración.
- Nada de fragmentos sin verbo usados para efecto ("Silencio. Oscuridad. Nada."), salvo una vez por capítulo como mucho.

---

## 3. Registro claro: rasgos concretos

### 3.1 Punto de vista profundo
- Tercera persona limitada, en pasado.
- Un solo punto de vista por escena. El cambio de punto de vista exige corte de escena (línea en blanco con `* * *`).
- Todo lo que se describe pasa por la cabeza del personaje: lo que nota, lo que sabe, lo que su oficio le hace ver. El narrador no sabe más que el personaje dentro de la escena: lo que el personaje no puede saber (lo que el otro siente o comió, lo que tiene a la espalda, lo que no se lee a esa distancia) no se afirma; se pone lo que ve. Y lo que sabe, el lector lo lee entero: si el personaje oye una palabra, la página la escribe, en lugar de rodearla para traducirla después.

> «—*Hilfe*.» y, en el párrafo siguiente, «Tomás retrocedió un paso.»: la palabra está y nadie la traduce.

La misma sala, dos personajes:

> **Lucía:** Los frascos estaban rotulados a mano, con tinta que había virado al marrón. Alguien había usado plomo de baja calidad para el blindaje; lo delataban las manchas blancas de carbonato en las juntas.

> **Pedro:** La puerta tenía cerradura de cuartel, de las que la Armada dejó de comprar en los ochenta. Había una sola salida y estaba a espaldas de quien se sentara en el escritorio. Mal lugar para recibir a nadie.

### 3.2 Descripción visual concreta
- Cada escena establece dónde estamos, cuándo y quién está presente **antes de que el lector se pierda**: a veces en la primera línea, a veces después de un diálogo o de una acción que ya está en marcha. Si todas las escenas abren con lugar, hora y personaje, el molde se nota.
- Descripción por detalles específicos, no por categorías: no *muebles viejos* sino *una cómoda con un cajón que había que levantar para abrir*. El gesto, el detalle, la medida y la comparación salen de este personaje o de esta escena, no del repertorio de cualquier novela: la física mide en centímetros y micrones, no *del tamaño de una uña*; en el momento del prodigio o del cuerpo, nada de símil de diccionario (*lisa como un vidrio*, *el frío como un golpe*); el gesto de manual del que gana tiempo (limpiar los anteojos mirando la lluvia) se corta con un acto de la escena. En las transiciones (llegar, irse, manejar), un detalle que solo tiene ese lugar y no el clima de cualquier libro: ni la lluvia de fondo en cada escena, ni la ruta de noche como *túnel*, ni la fórmula del pueblo chico, ni el uniforme del agente del género. Así, de la Mitre queda «una casa de fotocopias al lado de una casa de cambio».
- Pocos sentidos por vez: uno o dos detalles sensoriales bien elegidos superan a cinco.
- Luz, temperatura y sonido según el dossier: el invierno de Bariloche, el viento de Mar del Plata, la sequedad de Capilla del Monte.

### 3.3 Acción legible
- El lector siempre sabe dónde está cada personaje y qué tiene en las manos.
- Una acción importante por frase. Causa antes que efecto.
- Las consecuencias físicas duran: el cansancio, el frío, una herida, el tiempo perdido.
- Durante la acción el registro culto se retira casi por completo. Vuelve cuando la escena respira.

> Lucía apoyó la palma sobre el fragmento. Estaba tibio, más tibio que su mano. Pensó en la cifra del espectrómetro, solo en eso, y la mesa dejó de vibrar. Afuera ya no había sol. El reloj de la pared marcaba las seis y diez; cuando entró eran las tres.

### 3.4 El sistema se muestra, no se explica
- Las reglas del objeto se aprenden en escena: un personaje prueba, falla, mide, prueba de nuevo.
- Nadie da clases sobre el objeto. Si hace falta explicación, sale de un personaje que tiene motivos para darla y un interlocutor que tiene motivos para no creerla.
- Cada uso del objeto muestra el costo en la página: la hora en el reloj, la luz distinta, una conversación que el personaje no recuerda.
- El objeto nunca resuelve un problema con una regla que el lector no haya visto antes (Primera Ley; ver `biblia/layout.md`).

### 3.5 Estructura de escena y capítulo
- Cada escena tiene un objetivo del personaje, un obstáculo y un resultado que cambia algo. El resultado más común es *sí, pero…* o *no, y además…*; un *sí* limpio, como mucho uno por capítulo.
- Cada capítulo hace al menos una promesa o paga una. Cierra con lo que pide la ficha: un peligro, una pregunta, una decisión, una imagen, un dato o una consecuencia sin gancho. No todos los capítulos terminan en una frase corta dramática; el tipo de cierre y el de apertura varían de un capítulo al siguiente (la ficha los fija).
- Antes de cerrar el capítulo se leen juntos los finales de las escenas y de los tramos dentro de cada escena. Si todos rematan igual (la réplica que se queda con la última palabra, el gesto mudo, la imagen quieta, la negación), al menos uno pasa a un acto en seco o a un trámite, y la cadencia de un cierre no se repite en el siguiente. El cierre del capítulo se lee contra el del anterior: si aquel guardó algo en un bolsillo o terminó en una mirada, este cierra en otra cosa. Cuando el capítulo tiene gancho, el gancho es la última línea: lo que el personaje guarda, ata o cierra va antes o en la apertura del capítulo siguiente (cap-01 termina en la cifra y en «Lucía no la apagó.», y nada después).
- Las aperturas de capítulo orientan pronto al lector, pero no siempre igual: en acción, en diálogo, en un documento, en una imagen quieta, en un salto de tiempo o continuando la escena anterior.
- Alternancia de puntos de vista entre capítulos para sostener la tensión entre hilos.
- Humor y calidez: la ficha dice dónde va el respiro. No todos los capítulos lo necesitan, pero ninguna Parte pasa dos capítulos seguidos sin uno. El humor es seco y nace del personaje (la manía, la réplica, la terquedad), nunca del narrador que guiña el ojo; una réplica con gracia no es una "frase de efecto" y no se corta como tal.
- Las manías de los personajes (el cronómetro de Lucía, los relojes de Tomás) aparecen cuando hacen algo en la escena, no como etiqueta en cada capítulo: una vez por capítulo, como mucho, salvo que la escena gire en torno a ella. Lo mismo con los demás rasgos de la ficha (la muletilla, el apodo, el objeto): uno o dos por capítulo, contados juntos antes de cerrar; si están todos, el lector ve la ficha. Ninguna escena se arma para que el rasgo salga, nadie entra a darle el pie, y el mejor uso es el que cambia de función: «—A ver —dijo, en voz alta, y se calló.», la muletilla con que Lucía frena a los otros, usada para frenarse ella. Si la manía ya hizo una mentira en un capítulo vecino, la siguiente es más corta o hace otra cosa. La hora anotada, la manía que es columna del libro, pesa cuando una sola hora decide algo («15.20 Gastón», la única con un nombre al lado): una por capítulo que cambie algo; las demás entran dentro de la acción y en las manos del personaje, no como arranque de cada párrafo ni como remate de cada escena.

### 3.6 Cómo se muestra la emoción
Prohibir nombrar la emoción (6.2) no alcanza: hay que saber qué hacer en su lugar. El cuerpo en piloto automático (el corazón que late, el nudo en el estómago) tampoco sirve. Lo que funciona:
- **La acción desplazada**: el personaje hace otra cosa con una atención excesiva (ordena papeles, limpia un instrumento que está limpio).
- **La percepción alterada**: lo que nota cambia; un detalle trivial se vuelve enorme, o deja de oír lo que le dicen.
- **La omisión**: lo que no se dice ni se mira; la narración esquiva justo lo que importa.
- **El ritmo**: las oraciones se acortan, o se alargan en una sola frase sin aire.
- **El objeto cargado**: algo que una escena anterior cargó de sentido vuelve, y el lector siente lo que el personaje no dice.

Cada escena de carga de la ficha (campo **Emoción**) usa alguno de estos medios, y el lector tiene que poder decir qué sintió el personaje sin que el texto lo nombre.

### 3.7 Exposición e investigación
- El dossier es para no equivocarse, no para usarlo entero. Una escena usa dos o tres detalles del dossier, los que el personaje de punto de vista notaría. Los datos NECESARIOS de la ficha entran; la TEXTURA, uno o dos por capítulo.
- Ningún párrafo de exposición de más de unas 120 palabras sin una acción, un conflicto o una reacción que lo corte.
- Los documentos dentro del capítulo se dan en fragmentos, intercalados con la reacción de quien los lee.
- Un personaje que vuelve después de varios capítulos se reactiva con un rasgo o un acto en escena, nunca con un párrafo de resumen ni con un diálogo entre dos que ya lo conocen.

---

## 4. Extensión

- **Capítulo**: entre 3.000 y 7.000 palabras; promedio buscado, unas 5.000. Los capítulos de acción pueden ser más cortos; los de convergencia, más largos.
- **Prólogo**: 3.000 a 6.000 palabras, puede tener varias escenas y épocas.
- **Epílogo** (si lo hay): 2.000 a 4.000 palabras.
- **Epígrafe**: entre 40 y 200 palabras cada uno. Uno por capítulo.
- **Escena**: rara vez menos de 800 palabras. Si una escena es más corta, que sea porque el golpe lo pide.

---

## 5. Epígrafes y documentos

- Los documentos (memos, notas, bitácoras, registros) usan el registro culto llevado al extremo propio de cada tipo de documento: burocracia exacta, jerga técnica de época, abreviaturas navales.
- Cada uno se lee solo y además suma a la segunda trama.
- Las tachaduras se indican como [TACHADO]; los fragmentos ilegibles, como [ILEGIBLE].
- Los registros del objeto (Parte Cinco) no imitan una voz humana: enumeran, fechan y describen sin adjetivos morales. Su neutralidad es lo que juzga.

---

## 6. Prohibiciones (marcas de texto generado)

El libro es para lectores humanos. Lo de 6.1 a 6.3 se corrige siempre; lo de 6.0 está bien y no se toca. Esta sección se lee al final, justo antes de escribir o corregir.

### 6.0 Lo que está bien
Una guía hecha solo de prohibiciones produce prosa sin cuerpo. Esto se usa sin culpa, con moderación:
- *dijo* y *preguntó* como verbos de habla por defecto; muchas veces, ninguno.
- Un gesto que hace algo en la escena: que revela, que interrumpe, que cambia lo que el otro va a decir. Asentir, encogerse de hombros o mirar por la ventana están bien cuando hacen eso; lo que se evita es el gesto de relleno entre parlamentos.
- La oración simple y declarativa. Una página de frases llanas bien elegidas no necesita adorno.
- Los nexos comunes, una vez: *en ese momento*, *y entonces*, *después de todo*, *a pesar de todo*, *por primera vez en mucho tiempo*. Uno por capítulo es español normal; tres son un tic (aviso, no prohibición).
- La repetición deliberada de una palabra cuando el sinónimo sería más torpe.

### 6.1 Puntuación
- **Raya (—) solo para el diálogo**, según la norma tipográfica española; fuera del diálogo, prohibida: nada de incisos ni aposiciones con raya en la narración. Para incisos: comas, paréntesis (con moderación) o una frase aparte.
  > —Esto lo soldó alguien con apuro —dijo Lucía—. Mirá las juntas.
- **Punto y coma y dos puntos** sí. **Puntos suspensivos**: casi nunca en narración, y siempre el carácter …, nunca tres puntos.
- **Comillas**: latinas « » en primer nivel, inglesas “ ” dentro de ellas. Nunca comillas rectas. Títulos de libros, diarios y barcos en cursiva; palabras extranjeras no adaptadas (alemán, inglés) en cursiva.
- Nada de signos de exclamación en la narración.

### 6.2 Construcciones
En boca de un personaje, el contraste negado y las otras construcciones de esta lista se toleran de vez en cuando, porque la gente habla así; en la narración, nunca.

- **Contraste negado y frases armadas para el oído** ("No es X, es Y"; "No se trataba de X, sino de Y"; "Más que X, era Y"; "No X. Y."; la simetría de dos miembros, *Había pedido de día, y era de día*; la antítesis de fórmula, *se oía y no se veía*; la hendida que retiene el dato para soltarlo al final, *Lo que salió fue iridio*): prohibidos como cierre de párrafo y como recurso para hacer un punto. Se dice el hecho, la cifra o el acto, de una vez. Prueba: si la oración tiene dos mitades que se miran, o un *lo que* que demora el sujeto, se queda la mitad que trae el dato.
  - Mal: *No era miedo lo que sentía. Era algo más antiguo.*
  - Bien: *Le temblaban las manos y no quiso mirarlas.*
- **Tríadas automáticas**: tres adjetivos, tres sustantivos, tres negaciones, tres *ni* o tres frases paralelas como reflejo (tres *Miró* seguidos). Una enumeración tiene el número de elementos que pide la cosa: dos, cuatro o uno que mida valen tanto como tres. Ante una tríada, se queda el elemento que hace el trabajo: «la aguja de velero y el carretel de hilo encerado», dos, porque eran dos.
- **Cierres de párrafo y de escena: terminar en el hecho.** Se borran la frase sentenciosa que resume la moraleja o el sentimiento, el paraprosdokian (la frase que termina con un giro inesperado para causar efecto) y la oración que interpreta lo que la escena ya mostró. Prueba: tapar la última oración; si se entiende igual, se va. Lo mismo con la cola que mide o justifica un gesto (*un rato más largo de lo que hacía falta*, *porque nadie la miraba*). Si la escena muestra una discrepancia, las dos cifras van en la página y la resta la hace el lector. Una pista que vuelve (una frase del prólogo en boca de Javier, un objeto sembrado) se muestra y nada más: sin *como había quedado*, sin *como en 1945*, sin el nombre que la ata a un sospechoso; si el personaje no hace la cuenta, el narrador tampoco. Cuando el personaje espera y mira, el párrafo termina en lo que mira. La negación de un acto como remate (*Lucía no lo dijo.*) va una o dos veces por capítulo, la que calla algo que el lector sabe y otro personaje no, nunca dos con el mismo molde y nunca con la cola en *tampoco* (*A Malena tampoco.*); la cola en *sin* (*sin mirar*, *sin frenar*) se deja donde lo que no pasa es el dato, y las demás oraciones terminan en lo que la mano sí hace. Una réplica con gracia no es frase de efecto (3.5).
  - Bien: «A las nueve y media sonó el teléfono.» y, cortada la llamada, «El pedido lo había firmado a las diez y cuarto.»: con las dos horas, la cuenta la hace el lector.
- **Párrafos de una sola línea y fragmentos sin verbo para dramatismo**: uno por escena, elegido, el que marca el giro («Javier se dio vuelta.»); los demás se pegan al párrafo vecino como última oración. Los fragmentos sin verbo, además, una vez por capítulo como mucho (2.7).
- **Preguntas retóricas del narrador**: prohibidas. Los personajes pueden preguntarse cosas en estilo indirecto libre, con mesura.
- **Nombrar la emoción** en lugar de mostrarla: *sintió miedo*, *una oleada de tristeza la invadió*. Se muestra por el cuerpo, la acción o el pensamiento (3.6).
- **Gestos de relleno entre parlamentos**: asentir, suspirar, tragar saliva, soltar el aire, encogerse de hombros, sonreír o reírse como reacción, tocarse algo para comprobar que sigue ahí. Entre dos parlamentos, si hace falta algo, que sea un acto con lo que el personaje tiene en las manos; si no hay acto, nada: el parlamento siguiente alcanza. «—El lunes es pronto. —Kreimer partió la medialuna en dos y le ofreció la mitad, que no agarró—.» Los gestos de manual del modelo (*ladeó la cabeza*, *apretó la mandíbula*, *dejó escapar una risa*, *sus labios se curvaron*, *se le cortó la respiración*, *su mente corría*, *una pequeña sonrisa*, *arqueó una ceja*, *entrecerró los ojos*), uno en todo el capítulo como mucho, y solo si no hay otro mejor. Si el gesto hace algo en la escena, ver 6.0.

### 6.3 Frases y palabras vetadas
Se buscan y se reemplazan siempre:

- *un tapiz de*, *una danza de*, *una sinfonía de*, *un testimonio de*, *un recordatorio de*
- *el aire estaba cargado de*, *el silencio era ensordecedor*, *como si el tiempo se hubiera detenido*
- *soltó un aire que no sabía que estaba conteniendo*, *no pudo evitar*, *sin poder evitarlo*
- *algo cambió en su mirada*, *sus ojos se oscurecieron*, *una sonrisa que no llegó a sus ojos*
- *una mezcla de X y Y*, *en un mundo donde*, *de alguna manera*
- *crucial*, *intrincado*, *fascinante*, *vibrante*, *resonar* (figurado), *eco* (figurado), *susurrar* (para cosas que no susurran)
- *navegar* (figurado), *desentrañar*, *profundizar en*, *sumergirse en*
- Metáforas de luz contra sombra para el bien y el mal.
- Las vecinas de estas frases también cuentan: *una combinación de*, *aquello no tenía forma de miedo*, *dejó escapar el aire*. Cambiar la palabra no cambia el tic.

Los símiles (*como si*, *como un*, *como una*) no están prohibidos, pero se gastan: `libro.py metricas` los cuenta por capítulo, y un capítulo muy por encima del promedio del libro se revisa. La comparación de molde (*como quien…*, *como se* + verbo, *con la cara (la lentitud, la honestidad) de quien…*, *la cara de alguien que…*) es la que antes se vuelve tic: una por capítulo, la mejor, y las demás se cambian por lo que hacen el cuerpo o el objeto; el símil nunca cierra un párrafo.

### 6.4 Verificación
El `corrector` en modo mecánico (modelo barato) recorre cada borrador: corrige la tipografía (rayas, diálogo, comillas, signos, espacios, separadores, nombres) y lista lo demás de esta sección (frases vetadas, contrastes, calcos, gestos, doblaje, voseo mezclado), distinguiendo uso literal de muletilla y narración de diálogo. `libro.py metricas` y `libro.py repeticiones` miden lo que se puede contar (largo de oraciones y párrafos, símiles, marcas de cautela, palabras de 1.2, ecos entre capítulos); sus alertas orientan a los editores y nunca bloquean. Ningún capítulo se cierra con ítems CORREGIR sin atender, salvo que quede `cerrado-con-pendientes` y anotado en `informes/pendientes.md`.

### 6.5 Prueba final de cada capítulo
Antes de dar por terminado un capítulo, el editor y el lector crítico se preguntan:
1. ¿Alguna frase suena a resumen, a moraleja o a contratapa, algún párrafo explica lo que la escena ya mostró o vuelca datos que la escena no necesita? Se corta. La imagen fuerte y el razonamiento van una sola vez, en el lugar y por el canal donde rinden: si lo va a decir un personaje, el narrador no lo adelanta ni lo explica después; si ya lo dijo el narrador (o un cuaderno, un cartel, un documento de la escena), el personaje no lo repite; si un acto ya es el razonamiento, nadie lo anuncia ni lo vuelve a contar («se las secó en el pantalón y se las volvió a lavar»: el segundo lavado dice lo que teme). Si una frase anticipa con las mismas palabras la imagen de un momento mayor, la primera se baja a un dato llano. Un motivo se muestra una vez, se recuerda una vez y se paga: la tercera es subrayado. El plan del personaje se cuenta una vez, y cuando se rompe alcanza con nombrarlo.
2. ¿Hay dos párrafos seguidos que empiezan igual o con el mismo ritmo? Se varía. Antes, se cuentan los motivos del capítulo: un gesto, un giro, un verbo o un nexo que vuelve se queda donde cambia algo en la escena; en los usos neutros se borra o se escribe el acto (el sinónimo no resuelve el tic, 1.2; la repetición deliberada de 6.0 sigue valiendo donde hace trabajo). El verbo de pausa (*se quedó*) y el de comienzo (*empezó a*) se cambian por lo que el personaje hace. Dos personajes no comparten el mismo gesto ni la misma marca de habla con las mismas palabras, salvo que el eco sea un dato; entre épocas, dos o tres ecos elegidos alcanzan, y la vuelta se dice con otras palabras. Las escenas del capítulo no abren todas con día y hora, dos llamadas de la misma escena no entran con el mismo molde (*El teléfono sonó. Era X.*), la misma idea dicha con otras palabras la segunda vez ya es tic, y la marca escrita de un personaje (el mensaje en minúsculas de Kreimer) es solo suya. Lo que es señal del sistema (el parpadeo lento de la atención) se queda donde marca atención o ausencia, y solo ahí.
3. ¿Algún personaje habla como el narrador? Se corrige.
4. ¿Algún detalle podría estar en cualquier novela? Se reemplaza por uno que solo pueda estar en esta (3.2).
5. ¿Algún personaje dice en voz alta lo que debería quedar debajo, o cede, cree o colabora demasiado rápido? Se le devuelve la resistencia.
