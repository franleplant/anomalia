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

Las frases de ejemplo de esta guía ("paciente herrumbre", "indiferente y exacto", "cigarrillo insomne" y las demás), las de `biblia/lecciones.md` y las de `biblia/voz-ancla.md` no se copian nunca en el libro: muestran una manera, no ofrecen frases.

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
- Todo lo que se describe pasa por la cabeza del personaje: lo que nota, lo que sabe, lo que su oficio le hace ver. El narrador no sabe más que el personaje dentro de la escena.

La misma sala, dos personajes:

> **Lucía:** Los frascos estaban rotulados a mano, con tinta que había virado al marrón. Alguien había usado plomo de baja calidad para el blindaje; lo delataban las manchas blancas de carbonato en las juntas.

> **Pedro:** La puerta tenía cerradura de cuartel, de las que la Armada dejó de comprar en los ochenta. Había una sola salida y estaba a espaldas de quien se sentara en el escritorio. Mal lugar para recibir a nadie.

### 3.2 Descripción visual concreta
- Cada escena establece dónde estamos, cuándo y quién está presente **antes de que el lector se pierda**: a veces en la primera línea, a veces después de un diálogo o de una acción que ya está en marcha. Si todas las escenas abren con lugar, hora y personaje, el molde se nota.
- Descripción por detalles específicos, no por categorías: no *muebles viejos* sino *una cómoda con un cajón que había que levantar para abrir*.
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
- Las aperturas de capítulo orientan pronto al lector, pero no siempre igual: en acción, en diálogo, en un documento, en una imagen quieta, en un salto de tiempo o continuando la escena anterior.
- Alternancia de puntos de vista entre capítulos para sostener la tensión entre hilos.
- Humor y calidez: la ficha dice dónde va el respiro. No todos los capítulos lo necesitan, pero ninguna Parte pasa dos capítulos seguidos sin uno. El humor es seco y nace del personaje (la manía, la réplica, la terquedad), nunca del narrador que guiña el ojo; una réplica con gracia no es una "frase de efecto" y no se corta como tal.
- Las manías de los personajes (el cronómetro de Lucía, los relojes de Tomás) aparecen cuando hacen algo en la escena, no como etiqueta en cada capítulo: una vez por capítulo, como mucho, salvo que la escena gire en torno a ella.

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
- **Raya (—) fuera del diálogo**: prohibida. Nada de incisos ni aposiciones con raya en la narración. Para incisos: comas, paréntesis (con moderación) o una frase aparte.
- La raya se usa **solo** para marcar diálogo, según la norma tipográfica española:
  > —Esto lo soldó alguien con apuro —dijo Lucía—. Mirá las juntas.
- **Punto y coma y dos puntos** sí; **puntos suspensivos**, casi nunca en narración.
- **Comillas**: latinas « » en primer nivel, inglesas “ ” dentro de ellas. Nunca comillas rectas. Títulos de libros, diarios y barcos en cursiva; palabras extranjeras no adaptadas (alemán, inglés) en cursiva.
- **Puntos suspensivos**: siempre el carácter …, nunca tres puntos.
- Nada de signos de exclamación en la narración.

### 6.2 Construcciones
En boca de un personaje, el contraste negado y las otras construcciones de esta lista se toleran de vez en cuando, porque la gente habla así; en la narración, nunca.

- **Contraste negado** ("No es X, es Y"; "No se trataba de X, sino de Y"; "Más que X, era Y"; "No X. Y."): prohibido como cierre de párrafo y como recurso para hacer un punto. Si hace falta afirmar algo, se afirma directamente.
  - Mal: *No era miedo lo que sentía. Era algo más antiguo.*
  - Bien: *Le temblaban las manos y no quiso mirarlas.*
- **Paraprosdokian** (frase que termina con un giro inesperado para causar efecto): prohibido.
- **Tríadas automáticas**: tres adjetivos, tres sustantivos o tres frases paralelas como reflejo. Una enumeración tiene el número de elementos que necesita.
- **Frase sentenciosa al final de párrafo o de escena** que resume la moraleja o el sentimiento: se borra. El párrafo termina en el hecho.
- **Párrafos de una sola línea para dramatismo**, en serie: como mucho uno por escena.
- **Preguntas retóricas del narrador**: prohibidas. Los personajes pueden preguntarse cosas en estilo indirecto libre, con mesura.
- **Nombrar la emoción** en lugar de mostrarla: *sintió miedo*, *una oleada de tristeza la invadió*. Se muestra por el cuerpo, la acción o el pensamiento.
- **Personajes que asienten, suspiran, tragan saliva o sueltan el aire** como acotación de relleno (si el gesto hace algo, ver 6.0).
- **Gestos de manual del modelo**: *ladeó la cabeza*, *apretó la mandíbula*, *dejó escapar una risa*, *sus labios se curvaron*, *se le cortó la respiración*, *su mente corría*, *una pequeña sonrisa*, *arqueó una ceja*, *entrecerró los ojos*. Uno en todo el capítulo, como mucho, y solo si no hay otro mejor.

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

Los símiles (*como si*, *como un*, *como una*) no están prohibidos, pero se gastan: `libro.py metricas` los cuenta por capítulo, y un capítulo muy por encima del promedio del libro se revisa. La comparación de molde *como quien…* o *con la cara (la lentitud, la honestidad) de quien…* es la que antes se vuelve tic: como mucho una por capítulo, y el símil nunca cierra un párrafo.

### 6.4 Verificación
El `corrector` en modo mecánico (modelo barato) recorre cada borrador: corrige la tipografía (rayas, diálogo, comillas, signos, espacios, separadores, nombres) y lista lo demás de esta sección (frases vetadas, contrastes, calcos, gestos, doblaje, voseo mezclado), distinguiendo uso literal de muletilla y narración de diálogo. `libro.py metricas` y `libro.py repeticiones` miden lo que se puede contar (largo de oraciones y párrafos, símiles, marcas de cautela, palabras de 1.2, ecos entre capítulos); sus alertas orientan a los editores y nunca bloquean. Ningún capítulo se cierra con ítems CORREGIR sin atender, salvo que quede `cerrado-con-pendientes` y anotado en `informes/pendientes.md`.

### 6.5 Prueba final de cada capítulo
Antes de dar por terminado un capítulo, el editor y el lector crítico se preguntan:
1. ¿Hay alguna frase que suene a resumen, a moraleja o a contratapa? Se borra.
2. ¿Hay dos párrafos seguidos que empiezan igual o con el mismo ritmo? Se varía.
3. ¿Algún personaje habla como el narrador? Se corrige.
4. ¿Algún detalle podría estar en cualquier novela? Se reemplaza por uno que solo pueda estar en esta.
5. ¿Algún personaje dice en voz alta lo que debería quedar debajo, o cede, cree o colabora demasiado rápido? Se le devuelve la resistencia.
6. ¿Algún párrafo explica lo que la escena ya mostró, o vuelca datos que la escena no necesita? Se corta.
