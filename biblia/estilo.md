# Guía de estilo — Anomalía

Esta guía gobierna toda la prosa del libro: capítulos, epígrafes y cualquier texto que llegue al lector. Si `biblia/lecciones.md` contradice esta guía, manda esta guía. Las normas de forma (números, siglas, cursivas, lenguas extranjeras, documentos insertos) están en `biblia/hoja-de-estilo.md`. La guía solo cambia con una entrada en `decisiones.md`.

**La vara es `biblia/referencias-humanas.md`.** Cada rasgo de esta guía sale de un pasaje de Borges o de Sanderson copiado ahí, y se cita por su número (B1, B2, B3, S1, S2, S3). Ante una duda que la guía no resuelve, se elige la opción que más se parezca a esos pasajes; entre dos que se parecen igual, la más clara. La opción más neutra no es la más segura: un capítulo correcto y chato no cumple esta guía.

## La voz

Fran pidió (decisión del 2026-11-04, que revierte la elección de voz del piloto): **tono argentino, vocabulario culto y amplio, Borges y Sanderson, y un libro que no se pueda soltar.**

- **De Borges** (sección 2): el adjetivo inesperado, la enumeración heterogénea, la precisión de inventario, la falsa erudición, la ironía seca, lo metafísico tratado como un trámite y un narrador que, en momentos elegidos, mira por encima del hombro del personaje y dice algo que el personaje no diría.
- **De Sanderson** (sección 3): la claridad visual, la geografía de la escena siempre legible y las reglas del objeto aprendidas en escena por alguien que quiere algo ya y lo paga caro. El empuje: cada escena tiene un deseo, un reloj y un costo.
- **Argentina** en la ironía, en el diálogo, en los lugares y objetos, en el humor y en la manera de desconfiar de las instituciones. Esa desconfianza tiene dueño (2.5): es de Lucía y de los documentos, y cada punto de vista se ríe a su manera.

Las dos maneras se alternan según el pulso de la escena. **Cuanto más rápido ocurre algo, más clara es la frase (Sanderson); cuanto más tiempo hay para mirar, más Borges.** Más Borges quiere decir más rico de verdad: el adjetivo que nadie esperaba, la lista que junta un mar y una baldosa, la frase larga con punto y coma, la ironía de un expediente. Un capítulo que solo tiene la mitad clara está a medio escribir; las dosis mínimas de cada rasgo están en 2.12. Más rico tampoco quiere decir más fórmulas: una marca borgeana que vuelve con la misma sintaxis en cada capítulo (el Estado que «reserva», «no era imposible que», el adjetivo moral pegado a un objeto) deja de sorprender, y el lector atento ya prevé la siguiente; por eso 2.12 y 6.4 ponen también máximos por Parte.

---

## 1. Lengua

### 1.1 Variedad
- Español culto, con tono argentino. La argentinidad está en la mirada, la ironía, los lugares, los objetos y el diálogo.
- La narración usa un vocabulario más amplio que el habla rioplatense de hoy: palabras correctas que el uso argentino fue dejando y que el español culto conserva, el término exacto del oficio de cada personaje (el instrumento, el procedimiento, la pieza, la maniobra) y el nombre preciso de cada cosa. La palabra rara o antigua tiene su lugar en las ventanas del narrador (2.9), en los documentos (2.10) y en los momentos quietos; en la acción, se retira. La amplitud se mide por la variedad: un capítulo rico usa muchas palabras distintas y no repite ninguna rara.
- Nunca peninsularismos coloquiales que rompan el mundo argentino: nada de *vale*, *tío*, *coche*, *ordenador*, *móvil*, *gafas*, *zumo*, *conducir*, *aparcar*. Para los objetos cotidianos se usa el nombre argentino o el término culto neutro: *anteojos*, *automóvil* o *auto*, *teléfono*, *manejar*, *estacionar*, *computadora*.

### 1.2 Ejemplos del registro (no es una lista para usar)
Muestran el tipo de palabra que cabe en el registro culto. Ninguna de estas palabras (ni sus conjugaciones y derivados: *aguardaba*, *columbró*, *urdido*) más de una vez por capítulo ni más de ocho veces en todo el libro; el libro tiene que encontrar sus propias palabras, no salpicar estas. Cambiar una palabra de la lista por su vecina del mismo registro (*acaso* por *tal vez*, *herrumbre* por *óxido*) no resuelve nada: lo que se evita es el tic. `libro.py metricas` cuenta estas palabras por capítulo y en el libro.

Las frases de ejemplo de esta guía, las de `biblia/lecciones.md`, las de `biblia/voz-ancla.md`, los pasajes de `biblia/referencias-humanas.md` y las líneas de voz de las fichas de `biblia/personajes.md` no se copian nunca en el libro, ni en el molde: muestran una manera, no ofrecen frases. Si una frase del capítulo repite la forma de un ejemplo aunque cambien las palabras (*más tibio que…*, *un ruido de … contra un plato*, *vio todos los espejos y ninguno*), se cambia. La línea de voz de una ficha dice la manera del personaje; en página, el personaje dice otra frase con esa manera.

- Adverbios y nexos: *acaso*, *quizá*, *asimismo*, *apenas*, *harto* (por "bastante"), *otrora*, *de antiguo*, *a la sazón*, *sendos*, *no sin*, *antes bien*.
- Verbos: *aguardar*, *columbrar*, *entrever*, *urdir*, *conjeturar*, *acometer*, *consignar*, *rehusar*, *ignorar* (por "no saber"), *menguar*, *acaecer*, *arredrar*, *porfiar*, *zozobrar*.
- Sustantivos: *zaguán*, *umbral*, *alféizar*, *aljibe*, *herrumbre*, *crepúsculo*, *menester*, *pesquisa*, *ardid*, *desvelo*, *pormenor*, *escarmiento*, *ultraje*.
- Adjetivos: *vasto*, *ínfimo*, *pródigo*, *exiguo*, *aciago*, *baldío*, *indescifrable*, *minucioso*, *infame*, *pertinaz*, *lóbrego*.

Prohibido el arcaísmo de cartón piedra: *empero*, *mas* (por "pero"), *otrosí*, *vuestra merced*, *asaz*, salvo dentro de un documento de época que lo justifique.

### 1.3 Diálogo
- Los personajes argentinos vosean, porque así hablan. El vocabulario es el de cada uno (`biblia/personajes.md`): Lucía habla como una física de cuarenta y tantos; Pedro como un marino formado en los años setenta; el padre de Pedro y Tomás tratan de usted y hablan con giros de otra época.
- Lunfardo y modismos, con mesura: uno bien puesto vale más que diez. Nada de "boludo" como muletilla de cada línea.
- Los alemanes hablan un español traducido, formal, sin acento escrito fonéticamente. Los demás hablantes no argentinos y las lenguas extranjeras siguen `biblia/hoja-de-estilo.md`.
- Voseo coherente en cada parlamento (*vos sabés*, *tenés*, *mirá*), pretérito simple (*¿viste?*), *ustedes* y nunca *vosotros*, sin leísmo. Quien tutea, tutea siempre. Las formas exactas están en `biblia/hoja-de-estilo.md`.
- Los personajes no explican lo que ambos ya saben. Si el lector necesita un dato, se busca otra vía.
- Cada personaje es reconocible sin acotación. Prueba: tapar los nombres y ver si se distinguen. Además del léxico, se distinguen por la **velocidad** (Malena dispara preguntas cerradas; Tomás contesta con otra pregunta y tarda), por **lo que no oyen** (cada uno contesta a lo que le importa, no a lo que le dijeron) y por **cuánto hablan**.
- **Atribución.** El parlamento sin acotación es del último que habló o del último nombrado; si entre medio se nombró a otro, la acotación lleva el nombre. Dos réplicas seguidas del mismo personaje van en un solo párrafo. Lo mismo con el sujeto de una oración que abre párrafo: si el verbo solo puede ser de dos, va el nombre («Lucía la había dicho dos veces.», en un párrafo de Pedro, para que la cifra no pase a ser de él). Si el lector sabe quién habla solo gracias a una frase que lo explica (*era la primera vez que lo tuteaba*), la atribución se resuelve antes, con el nombre o con un acto, y la explicación se va. (Consolidada de L-14: cap-00, cap-03, cap-07.)
- **Subtexto.** En las escenas cargadas, los personajes hablan de otra cosa. La herida, la mentira y la necesidad que `biblia/personajes.md` le da a cada uno no se explican en la narración: se ven en lo que el personaje evita, en lo que cambia de tema, en lo que hace con las manos mientras habla de otra cosa. Subtexto no quiere decir calma: alguien puede gritar por una taza para no gritar por su padre.
- **Resistencia.** Cada conversación importante tiene una: alguien no quiere decir, no quiere creer o quiere otra cosa. Nadie acepta una afirmación extraordinaria a la primera. Los personajes regatean, mienten, se van por las ramas, se guardan información, se interrumpen, se enojan. *Tenés razón*, *de acuerdo* y *entiendo* son raros, y un conflicto planteado en una escena no se disuelve en el párrafo siguiente.
- **Temperatura.** El diálogo sube y baja (3.8): hay quien levanta la voz, quien dice una tontería, quien habla de más porque está nervioso, solo o borracho, y quien corta al otro a mitad de frase.
- **Eco.** La réplica que repite la del otro (*—Seca y cara. —Seca y cara.*) es un recurso fuerte y de un solo uso: **uno por capítulo**, el que cambie algo (una palabra que el otro corrige, una ironía que da vuelta el sentido). Los demás se escriben como respuesta. La palabra repetida con «Eso ya lo dijo» también es eco.
- **La frase cortada no se retoma igual.** Retomar la frase interrumpida con la raya y los puntos suspensivos (*—…que…*, *—…como si…*) es de Kreimer (tabla de 3.1), una vez por capítulo donde está: en la Parte Uno lo hacían también Malena y Susana, y se volvió el dispositivo de cualquier locuaz. Los demás, cortados, dejan la frase sin terminar, empiezan otra o contestan a la interrupción.
- **El chiste no tiene molde.** Una réplica con gracia de forma reconocible (*Eso no es una respuesta. Es un…*; la palabra del otro corregida por otra de una sola palabra) va una vez en el libro: la segunda ya es plantilla. La ocurrencia es de Lucía, y aun en ella va una por escena como mucho y no en todas: las otras veces contesta seco, contesta mal o no contesta.
- **Ping-pong.** La réplica corta contra réplica corta (una pregunta de tres palabras, una respuesta de una, y otra vez) no es la manera por defecto de discutir: en la Parte Uno todos los personajes discutían igual. En al menos la mitad de las conversaciones del capítulo alguien interrumpe, contesta otra cosa o habla de más, con un parlamento largo y mal ordenado.
- **Los antagonistas no explican.** Actúan, amenazan con poco y mienten. Ningún villano cuenta su plan ni su filosofía en un parlamento largo; lo que el lector tiene que saber de ellos lo descubre por lo que hacen.
- **Español de doblaje**, fuera del diálogo y casi siempre dentro: *¿Qué sucede?*, *Maldición*, *Diablos*, *Demonios*, *Bien hecho*, *Vamos, vamos*, y *¿Estás bien?* o *Lo siento* como reflejo. Son traducciones del inglés; un argentino dice otra cosa o no dice nada.

### 1.4 Gramática y calcos (siempre se corrigen)
- Posesivo con partes del cuerpo: *levantó la mano*, nunca *levantó su mano*.
- Pronombre sujeto innecesario: en español el verbo ya marca la persona. *Ella abrió la caja* solo si hay ambigüedad.
- Calcos del inglés: *tomar lugar*, *hacer sentido*, *a nivel de*, *es por eso que*, *en base a*, *jugar un rol*, *aplicar para*, *asumir* (por "suponer"), *eventualmente* (por "finalmente"), *realizar* (por "darse cuenta").
- Gerundio de posterioridad: *cayó al suelo, rompiéndose la pierna* → *cayó al suelo y se rompió la pierna*.
- Pasiva con *ser* cuando hay agente natural: *la muestra fue analizada por Lucía* → *Lucía analizó la muestra*.
- Otros calcos de sintaxis: *estar siendo* + participio; *comenzó a* + infinitivo como muletilla; *su* repetido donde el artículo basta; cadenas de *el cual*; el adjetivo descriptivo antepuesto a la inglesa por reflejo (*la pequeña mujer*, *el oscuro pasillo*); *simplemente*, *literalmente*; *lucir* por "verse"; *a la luz de* en sentido figurado (*a la luz de los hechos*; la luz de la luna o de una lámpara no es calco), *en términos de*, *dar sentido*. El epíteto antepuesto que valora o sorprende es del español culto y de Borges (*memorables ojos*, *el populoso mar*, B1 y B3) y no es calco: ver 2.1.

---

## 2. Borges: rasgos concretos

### 2.1 Adjetivo inesperado
Base: B1 (*memorables ojos*, *piel cetrina*) y B3 (*el populoso mar*, *convexos desiertos*, *la violenta cabellera*). Pocos adjetivos, y los que hay sorprenden: atribuyen a una cosa una cualidad que pertenece a otra (hipálage), una cualidad moral a un objeto, o un juicio que el narrador no se molesta en justificar. Un adjetivo así reemplaza a tres previsibles.

> Tomaron en la cocina el café apurado de las siete.

> El depósito conservaba con avaricia el frío de 1953.

Mal: *el viejo, oscuro y tenebroso edificio abandonado*.
Bien: *el edificio, que nadie había tenido la cortesía de demoler*.

El adjetivo que mide (un color exacto, un estado: *cuarteado*) sigue siendo el de la acción y el del oficio. El inesperado va en los momentos quietos, en las ventanas (2.9) y en la primera mirada a un lugar o a una persona; nunca dos en la misma oración, y nunca el mismo molde dos veces en el capítulo. Dosis en 2.12.

**Variar la clase.** En la Parte Uno el adjetivo inesperado se volvió un solo mecanismo, un sustantivo abstracto con un adjetivo moral o institucional pegado a un objeto (*tacañería municipal*, *lozanía administrativa*, *cordialidad reglamentaria*, *frío viudo*, *persiana insomne*), y aparecía en cada página. Un capítulo usa al menos dos clases distintas (la hipálage, que pasa a la cosa la cualidad de quien la usa; el epíteto antepuesto que valora; el juicio sin justificar; el verbo o el adverbio que juzgan, como *con avaricia*), y el adjetivo moral pegado a un objeto va como mucho tres veces por capítulo. Ningún adjetivo inesperado se repite en la Parte (*insomne* dos veces ya es fórmula). La forma *de un/una + sustantivo abstracto + adjetivo institucional* («de una sobriedad diocesana», «de una tacañería municipal», «de una lozanía administrativa») está gastada en el libro: la Parte Uno la usó en cap-01, cap-02 y cap-04, y desde la Parte Dos no vuelve. Antes de escribir un adjetivo inesperado se busca su forma en los capítulos cerrados y, si está, se rota a otra clase: la hipálage pegada al sustantivo («un cantero de malvones obedientes»), el adjetivo de oficio suelto entre comas («un numerador de palanca, de bronce, ocioso»), el adjetivo en posición de predicado, o el hecho que hace el trabajo del adjetivo («un sobretodo azul abotonado hasta el último ojal»). Así, la clase cambia también de un capítulo a otro.

**El adjetivo ilumina, no guiña.** La Parte Uno volvió el adjetivo inesperado una personificación de objetos en serie: un adjetivo de ánimo o de carácter pegado a una cosa (*cuatro facturas resignadas*, *la venerable esponjita*, *un timbre de bronce jubilado*, *el sedán era blanco, paciente*, *linóleo verde, meticuloso*). Suelto, sirve; en serie, le guiña al lector y le pone al objeto una cara de chiste. Esa clase va **una vez por capítulo como mucho** (dentro de los tres del adjetivo moral), y las palabras que la Parte Uno ya gastó así (*resignado*, *venerable*, *paciente*, *meticuloso*, *jubilado*) no vuelven pegadas a un objeto. Prueba: si el adjetivo dice algo que el punto de vista ve o sabe de la cosa (su uso, su edad, quién la cuidó), queda; si solo la vuelve graciosa, se cambia por el hecho.

### 2.2 Enumeración heterogénea
Base: B1 (*un rostro, una palabra, una brújula, un aviso de cigarrillos*) y B3. Listas que mezclan lo trivial, lo íntimo, lo histórico y lo atroz, en un orden que parece casual y no lo es. El elemento que hiere va al final o cerca del final, y se dice con la misma voz que los otros.

> En la caja había tres cartas sin abrir, un manual de señales de 1943, la fotografía de una mujer que nadie supo nombrar y una llave que no correspondía a ninguna puerta de la casa.

La enumeración tiene el número de elementos que pide la cosa: cuatro, siete o doce, casi nunca tres (6.2, tríadas). Su lugar natural son las visiones (2.8) y la página de testigo (2.6). Fuera de ellas, como mucho una por capítulo y no en todos: en la Parte Uno había un inventario heterogéneo en cada capítulo (el aparador, la sala de espera, los bolsillos, la carga de la lancha) y para el último ya se leía como un formulario. Una descripción común no enumera: elige (3.2).

### 2.3 Precisión de inventario
Base: B2 (*las nubes australes del amanecer del 30 de abril de 1882*). Fechas, nombres de oficinas, números de expediente, horas, medidas. La exactitud produce verosimilitud y, a veces, ironía: un documento oficial demasiado preciso es sospechoso.

> El parte consigna la hora de la rendición con una exactitud que ningún otro parte de esa semana se tomó la molestia de tener.

La precisión es un rasgo de la voz, no una licencia para volcar el dossier ni para enumerar sin jerarquía: un inventario elige (3.2, 3.7).

Límite duro (ver `CLAUDE.md`): la precisión nunca convierte especulación en hecho. El narrador solo afirma lo que el dossier marca como HECHO o lo que es INVENCIÓN NUESTRA dentro de la ficción. Lo que es LEYENDA se atribuye a alguien: *según el FBI*, *dicen en Bariloche*, *Richter escribió*. Lo que el dossier marca NO VERIFICADO (el medio, la hora, la presencia de una persona real en un hecho público) el narrador no lo fija, ni en una ventana: el personaje ve u oye lo que tiene delante y el dato queda dentro de su escena. «El sábado 24, a la hora del almuerzo, la radio de la cocina estaba prendida.» reemplaza a «el país entero iba a aprender el nombre de la isla por la radio», con la transmisión radial sin verificar.

### 2.4 Cautela erudita y litote
Base: B1 (*si bien pertenecía*, *no permití que me ablandaran*). La duda elegante es de los documentos, de los epígrafes, de las ventanas del narrador (2.9) y del pensamiento del personaje en estilo indirecto libre. Herramientas: *acaso*, *quizá*, *no es imposible que*, *no sin*, *no ignoraba*, *si bien*, la conjetura atribuida (*según Dörr*, *dicen que*).

> No ignoraba que el informe mentía. Le faltaba saber a quién.

> Acaso el capitán creyó que quemar el cuaderno bastaba, error en el que la Armada iba a perseverar con una constancia digna de mejores causas. Firmó el acta de destrucción a las once y diez.

Dosis, una sola para toda la guía. Hay dos clases de cautela y se cuentan aparte:
- **Erudita** (*acaso*, *quizá*, *no es imposible que*, *no sin*, *si bien*, *no ignoraba*, la conjetura atribuida; la locución *por si acaso* es de todos los días y no cuenta como *acaso*, ni aquí ni en 1.2): de una a tres por capítulo en la narración, puestas donde el narrador sabe que no sabe, y repartidas entre herramientas distintas. *Acaso* y *no es imposible que* (también *no era imposible que*) van, cada una, **como mucho una vez cada dos capítulos** de la Parte: en la Parte Uno *acaso* estaba en todos los capítulos menos el prólogo y *no era imposible que* en cinco, y la cautela se oía como tic. Esto manda sobre el tope de 1.2 para esas dos.
- **De todos los días** (*tal vez*, *parecía*, *casi*, *de algún modo*, *algo así como*): no más de cuatro por capítulo. Si cada frase duda, el narrador parece inseguro y no erudito.

Nunca dos marcas de cautela en el mismo párrafo. El narrador nunca dice *creo*. `libro.py metricas` cuenta todas juntas (*acaso*, *quizá*, *tal vez*, *parecía*, *casi*, *creo*); el total de un capítulo no pasa de ocho.

### 2.5 Ironía seca
Base: B1, donde un nazi se describe a sí mismo como severo y justo, y sus propias palabras lo condenan. Se dice lo terrible con calma y se deja que el hecho juzgue. Nunca se subraya la ironía ni se le guiña el ojo al lector.

> La Comisión concluyó que no había existido fusión alguna. No dijo qué había existido.

> El informe elogia la disciplina de los operadores, que nadie había tenido ocasión de poner en duda.

Es la herramienta principal de la nota de tono: los nazis, Richter y los funcionarios que encubren no se condenan con adjetivos; se los describe con exactitud, se los deja hablar con su vocabulario de oficina, y el lector juzga. La ironía también es de los personajes frente a las instituciones de 2026 (la CNEA, la Armada, la prensa), y del humor argentino frente a lo solemne. Al menos dos por capítulo (2.12).

**El aparte institucional tiene dueño.** El aparte irónico sobre una institución, con su forma de generalización más sorna (*proporción que las instituciones eligen cuando todavía no saben de qué se trata*, *con la confianza de toda planilla en que el que entra sale*), estuvo en todos los capítulos de la Parte Uno y en la cabeza de todos: Javier, Tomás, Lucía y Pedro ironizaban igual sobre las oficinas, y el lanchero de noventa años pensaba como un columnista. Desde ahora es **de Lucía y de los documentos** (Teague, el suscripto de 1953, un acta, un parte): **uno por capítulo como mucho**, en el punto de vista de ella o dentro de un papel citado. Los demás se ríen a su manera (`biblia/personajes.md`, líneas **Voz**): Pedro, humor de cámara de oficiales, dicho en diálogo y por lo bajo; Tomás, cortés y dicho; Javier, ninguno. El narrador no ironiza por encima del punto de vista. En los capítulos de Pedro, Tomás y Javier las dos ironías del mínimo salen de otras fuentes: el hecho que juzga solo (el viejo que en la cámara quiere un comprobante), lo que un documento consigna u omite, una réplica de diálogo.

**La institución concreta, no el Estado.** La ironía sale de la oficina que está en la escena (la Gerencia, el registro, la residencia, la biblioteca de la Base) y de lo que su papel consigna u omite, no de una abstracción. La Parte Uno gastó un solo molde, *el Estado* como sujeto de una generalización irónica («con la diligencia que el Estado reserva para…», «Desde que el Estado descubrió…», «una puntualidad que el Estado no había conseguido extender»), nueve veces en ocho capítulos. Desde la Parte Dos, *el Estado* como sujeto de una ironía del narrador va **una vez por Parte**, y la forma *que el Estado (o la Armada, o la institución) reserva para* no vuelve. Dos ironías del mismo capítulo no comparten sintaxis.

### 2.6 Lo metafísico tratado como un trámite
Base: B2 (*cada reconstrucción había requerido un día entero*). El objeto graba, el tiempo se pierde, la memoria es un archivo. Esos temas se tratan con el tono de quien cataloga, cobra o archiva, no de quien se maravilla. El asombro lo pone el lector.

> Las grabaciones no distinguían entre lo importante y lo demás. Conservaban con igual minucia una ejecución y el ruido de una cuchara contra un plato.

> El objeto no hacía diferencias de rango: grabó al contraalmirante con la misma minucia que al chofer, y a los dos les cobró en horas.

En todo capítulo donde aparece el objeto o el tiempo perdido, al menos una vez.

**La página de testigo.** Una vez por Parte (la ficha dice dónde), lo metafísico se despliega en una página entera: el objeto como testigo que no olvida y que, sin hablar, juzga lo que grabó. Es el lugar de la vertiginosidad de Borges, el que la Parte Uno no tuvo: la idea se piensa hasta el final y abre un abismo, en vez de quedarse en un adjetivo raro. La piensa el punto de vista con su manera (Tomás con la lancha y los minutos que el objeto le fue cobrando, Lucía con un instrumento sin cero), sin reglas nuevas del objeto (`biblia/sistema.md`) y sin moraleja al final (6.2). Puede enumerar (2.2).

### 2.7 Sintaxis
Base: B1 y B2, con su período largo y su punto y coma, y S1, con su frase corta de apertura.
- Frases de largo muy variado. En los momentos quietos, una frase larga bien construida (cuarenta palabras o más, con subordinadas y punto y coma, que ordena lo que se ve de lo general a lo que importa) seguida de una corta. En la acción, frases cortas y una acción por frase (3.3).
- Puntuación clásica: punto, coma, punto y coma, dos puntos. Los dos puntos sirven para la consecuencia, la enumeración y la vuelta irónica.
- La generalización a la manera de Borges (*no hay cosa en el mundo que no sea germen de un Infierno posible*) es bienvenida en las ventanas (2.9): dice algo del mundo, de una institución o de una época, nunca la moraleja de lo que siente el personaje, y va en medio del párrafo, no como su última oración (6.2, cierres).
- Fragmentos sin verbo usados para efecto ("Silencio. Oscuridad. Nada."): una vez por capítulo como mucho (6.4).
- Variar el molde: el capítulo no se apoya en una sola forma (*Hizo X, sin Y*; *Lo dijo Z, con W*; sujeto-verbo-objeto en todas). Si tres oraciones seguidas tienen la misma forma, una cambia.

### 2.8 Las visiones del objeto: a la manera del Aleph
Base: B3. Cuando el objeto le muestra a alguien lo que grabó (`biblia/sistema.md`: solo a los ausentes, y solo lo que grabó por los ojos de quien lo tocó), la visión se escribe como una **enumeración heterogénea larga**: el testigo lo anotó todo y lo devuelve todo junto, sin jerarquía aparente, y el lector siente el vértigo de la cantidad.

- **Extensión.** Una visión mayor (una ausencia larga, el núcleo, una cadena), de 120 a 350 palabras, en una o dos oraciones largas con punto y coma. Una visión menor (una astilla, minutos), de 40 a 120 palabras; también enumera.
- **Mezcla.** Lo vasto y lo ínfimo (una bahía entera y la costura de una manga), lo histórico y lo doméstico, lo atroz dicho con la misma voz que lo trivial; épocas y lugares que se tocan sin aviso.
- **Concreción de Sanderson.** Cada elemento se puede ver o tocar: un objeto, un gesto, una cifra, un sonido que se siente en el cuerpo, un nombre escrito. Nada de *algo*, *figuras*, *sin ojos*, *una presencia*. Cada elemento es de alguien: el lector tiene que poder adivinar, a veces, por los ojos de quién se ve.
- **La paradoja.** Una vez por visión mayor, un elemento que da vuelta la cuenta (en B3, *vi todos los espejos del planeta y ninguno me reflejó*): lo que el testigo no pudo grabar, o lo que grabó desde todos los ángulos menos uno.
- **El final.** El elemento que hiere va último o penúltimo, y es lo que el personaje se lleva al volver.
- **Las reglas mandan.** La lista solo contiene lo que alguien que tocó el objeto vio; las pistas que entran en una visión respetan la visibilidad de `biblia/revelaciones.md` en ese capítulo (O-19). Una visión no resuelve nada sola.
- **Variar la forma.** La anáfora (*vio…, vio…, vio…*) es la marca del Aleph y se usa como mucho una vez por capítulo; otras visiones enumeran con *había*, con el punto y coma solo o en presente. Dos visiones del mismo capítulo no empiezan igual.
- **Entrada y salida.** La visión entra en medio de un pedido con urgencia (3.4) y se corta en seco con el costo: el reloj, el cuerpo, la luz cambiada.

> Vio una caleta con la marea bajando y las botas de seis hombres que no miraban el agua; vio el fondo de una taza de loza, con una guinda pintada; vio escarcha que crecía hacia adentro de un galpón; vio un pizarrón con una cuenta borrada a medias; vio un perro que ladraba sin sonido en un andén nevado; vio todas las manos que lo habían tocado y ninguna era la suya; vio, en una cocina que podía estar en Breslau o en cualquier parte, a una mujer que cortaba pan contra el pecho, y el cuchillo venía hacia ella.

### 2.9 Las ventanas del narrador
El narrador es tercera persona limitada (3.1), pero no es una cámara. En momentos elegidos abre una **ventana**: una frase, a veces dos, donde la voz sabe un poco más que el personaje sobre el mundo (no sobre la trama) y lo dice con la manera de Borges. Las ventanas son lo que hace que el libro suene a alguien.

Una ventana puede ser:
- **un adjetivo raro** o una hipálage (2.1) en la primera mirada a un lugar o a una persona;
- **una ironía seca** (2.5) sobre un documento o una época; sobre una institución, solo en el punto de vista de Lucía y una vez por capítulo (2.5, el aparte con dueño);
- **una cautela erudita** (2.4): *acaso*, *no es imposible que*, la conjetura atribuida;
- **una generalización** que sale del caso hacia el mundo (2.7), en medio del párrafo;
- **un dato de archivo** que el personaje no tiene pero el mundo sí: el año en que se fundó la oficina, cuántos otros firmaron ese mismo formulario, qué fue del edificio. Nunca un dato de la trama por venir, nunca lo que siente otro personaje, nunca una pista que `biblia/revelaciones.md` no habilite.

> Pedro esperó en la antesala, debajo del retrato de un almirante que algún conscripto de los años sesenta había restaurado con más fervor que talento.

> Lucía firmó, cosa que en la CNEA, como en toda institución que sobrevivió a sus fundadores, servía sobre todo para saber después a quién culpar, y le devolvió la birome al técnico.

Reglas: **de tres a seis ventanas por capítulo**, al menos una en las primeras mil palabras (el lector aprende pronto que esa voz existe); nunca en medio de una acción (3.3); nunca dos en el mismo párrafo; nunca como última oración de una escena. Cada ventana se apoya en lo que el personaje está mirando en ese momento: la voz se asoma sobre su hombro, no se va a otra parte. La ventana sigue siendo del narrador aunque el personaje sea culto: Kreimer o Tomás pueden pensar con esa manera (2.11), y entonces no cuenta como ventana.

**Cada ventana toma su forma de un dato de la escena, y ningún molde se repite en el capítulo.** La ironía sobre una institución se arma con una cifra, una fecha, una lista o un formulario que solo existen ahí, no con una sentencia que serviría para cualquier oficina. Los moldes que la Parte Uno gastó van **una vez cada uno por capítulo**: la hipérbole de catálogo (*con un/una X que ninguna Y…*, *cosa que nadie… desde…*, la relativa en *que nadie…*); la generalización en *los que…*; el condicional de guiño (*le habría servido para…*); y el aforismo institucional, la relativa que juzga a una institución entera (*una Armada que en esos años numeraba hasta los baldes*, *los escribanos, que no son jueces y firman igual*), que en la Parte Uno fue catorce veces en ocho capítulos y les dio a Lucía, Pedro y Tomás el mismo narrador. **La fórmula de las casillas** (enumerar lo que un formulario, un acta o una planilla tienen para nombrar lo que les falta: *casillas para el peso, para el destino y para tres firmas, y ningún lugar para…*) estuvo en cinco de los ocho capítulos de la Parte Uno y a la tercera el lector la anticipa; queda en cap-01 y en el acta de cap-05, y desde la Parte Dos no vuelve: el papel entra en página cuando cambia algo (lo que el personaje escribe o deja en blanco, el acta que alguien va a romper), y se describe por eso, no por la lista de lo que tiene. Las demás ventanas toman otra forma de esta lista, y el aforismo que queda lo piensa el punto de vista con su oficio; el aforismo institucional cuenta como el aparte de 2.5, así que fuera del punto de vista de Lucía no va. Donde el molde cuenta un cuidado o una costumbre, el acto lo muestra: «Guardó la estación en el baúl y le acomodó el pulpo dos veces.», y no «con un cuidado que no le dedicaba a nada más en el mundo». La hipérbole de catálogo es además donde el narrador afirma sin mirar el dossier: lo que dice *nunca* o *ninguno* se comprueba (2.3).

### 2.10 Documentos y falsa erudición dentro del capítulo
Base: «Tlön, Uqbar, Orbis Tertius» (referencias humanas, lista de Borges, 3): el documento que contamina la realidad, la nota al pie que sabe más que el texto, la enciclopedia que se contradice. Los epígrafes ya lo hacen (sección 5); los capítulos también.

- **Al menos un documento por capítulo**, dentro de la escena: una ficha de catálogo, un parte, un informe, un remito, la entrada de un registro, una nota de un cuaderno, un rótulo con su historia, un correo institucional. Corto (de 30 a 250 palabras), con el formato de `biblia/hoja-de-estilo.md` (documentos insertos; rótulos y planillas) e intercalado con la reacción de quien lo lee (3.7).
- **Pedantería de su género**: abreviaturas, referencias cruzadas (*véase*, *cf.*), una conjetura atribuida, una errata, una contradicción con otro documento, una remisión a algo que falta. La ironía está en lo que el documento consigna con exactitud y en lo que omite.
- **Mueve la historia**: trae un dato que el lector usa, una pista o una fecha que contradice otra. Un documento que solo decora se corta.
- **El apócrifo hace trabajo.** Lo mismo vale para la falsa erudición en boca de un personaje (el físico muerto, el caso de 1702, «decía uno»): sirve a la trama, como el precedente de Hollerung que arma la traición de Kreimer, o abre una idea sobre el objeto. El que solo da color al personaje se corta. Y nadie le explica el recurso al lector: ni el narrador ni el punto de vista comentan que el dato no se puede verificar o que el otro lo sabe y lo cuenta igual.
- **Límite duro.** Los documentos del libro son ficticios (INVENCIÓN NUESTRA) salvo los que el dossier marca como HECHO y cita. Nunca se le atribuye a una persona real, a un archivo real o a una obra real un texto que no escribió; la falsa erudición vive dentro de la ficción, y la nota del autor la separa.

> **H-27.** Fragmento de roca volcánica con inclusión metálica, 41 g. Procedencia: isla Huemul, Laboratorio 2 (según rótulo; el rótulo es posterior a la caja). Figura en el inventario de 1953 como «piedra de sostén» y en el de 1978 como «muestra de referencia», sin que ningún documento intermedio explique el ascenso. Cf. H-26 (faltante).

### 2.11 Personajes que piensan así
La manera de Borges no es solo del narrador. Algunos personajes la tienen por su cuenta, y en su diálogo o en su punto de vista la voz sube sin que cuente como ventana:
- **Kreimer**: culto, viejo, anecdótico; enseña con historias de físicos muertos y cita sin decir de quién. Su erudición es también su máscara.
- **Olaciregui**: cita a los clásicos sin nombrarlos y habla de la Patria con la misma cortesía con que habla de un expediente. Su elegancia es la de la ironía de B1: lo condena lo que dice bien.
- **Tomás**: lo metafísico como trámite le sale solo, con el vocabulario de un lanchero chilote (*al principio pensé que eran los relojes*). Es el personaje que más cerca está de B2.
- **Dalldorf**, en sus asientos: hora, posición, viento y una frase personal cada vez más larga.

### 2.12 Dosis mínimas por capítulo
Cada capítulo cumple estos mínimos y no pasa estos máximos. Los cuenta el escritor antes de entregar y los revisan el editor editorial y el lector literario (6.4). La ficha puede bajar un mínimo con una razón escrita (un capítulo casi todo de acción cumple la mitad de los mínimos de Borges en las escenas que respiran); no puede saltearlo.

| rasgo | mínimo | máximo | sección |
|---|---|---|---|
| adjetivo inesperado (hipálage, adjetivo moral, epíteto que valora), de dos clases como mínimo | 3 | 6 | 2.1 |
| de esos, adjetivo moral o institucional pegado a un objeto | — | 3 | 2.1 |
| de esos, adjetivo de ánimo o carácter que personifica un objeto | — | 1 | 2.1 |
| enumeración heterogénea, fuera de las visiones y de la página de testigo | — | 1 | 2.2 |
| ironía seca | 2 | — | 2.5 |
| de esas, aparte irónico sobre una institución (solo Lucía o un documento) | — | 1 | 2.5 |
| lo metafísico como trámite (si aparece el objeto o el tiempo perdido) | 1 | — | 2.6 |
| frase larga bien construida (40 palabras o más) en un momento quieto | 3 | — | 2.7 |
| visión del objeto como enumeración (si hay visión) | todas | — | 2.8 |
| ventanas del narrador | 3 | 6 | 2.9 |
| documento dentro de la escena | 1 | — | 2.10 |
| cautela erudita (*acaso* y *no es imposible que*, una vez cada dos capítulos cada una) | 1 | 3 | 2.4 |
| palabras cultas o de oficio distintas, ninguna repetida | 8 | — | 1.1 |
| escena con un deseo contra un reloj (Sanderson) | 1 | — | 3.4 |
| escena a temperatura alta (conflicto abierto o alguien que habla de más) | 1 | — | 3.8 |
| respiro de humor, según la ficha y 3.5 | — | — | 3.5 |

Los máximos importan tanto como los mínimos: un capítulo con veinte adjetivos inesperados es una parodia de Borges, no Borges. Y una fórmula que cumple la dosis en cada capítulo con la misma sintaxis también: los topes por Parte de 6.4 cuentan las formas, no solo los rasgos.

---

## 3. Sanderson: rasgos concretos

### 3.1 Punto de vista y percepción
- Tercera persona limitada, en pasado.
- Un solo punto de vista por escena. El cambio de punto de vista exige corte de escena (línea en blanco con `* * *`).
- Todo lo que se describe pasa por la cabeza del personaje: lo que nota, lo que sabe, lo que su oficio le hace ver. El narrador no sabe más que el personaje dentro de la escena: lo que el personaje no puede saber (lo que el otro siente o comió, lo que tiene a la espalda, lo que no se lee a esa distancia) no se afirma; se pone lo que ve. Y lo que sabe, el lector lo lee entero: si el personaje oye una palabra, la página la escribe, en lugar de rodearla para traducirla después.
- La única excepción son las ventanas del narrador (2.9), que saben del mundo y nunca de la trama ni del otro.

> «—*Hilfe*.» y, en el párrafo siguiente, «Tomás retrocedió un paso.»: la palabra está y nadie la traduce.

**Cada punto de vista percibe distinto.** No basta con que cada uno note cosas de su oficio: cambia qué mira primero, con qué lo compara, cómo mide el tiempo, qué sintaxis tiene su cabeza y qué se le escapa. Si en una escena se tapa el nombre y no se sabe por los ojos de quién se mira, la escena se reescribe. Dos puntos de vista del mismo capítulo no comparten unidad de medida ni molde de percepción (*lo primero que vio fue*, *a un palmo* en los dos): la comparación sale de lo que ese personaje tiene enfrente todos los días, como los muros de Huemul que Tomás ve «tan gruesos como un remo es largo». Una espera avanza por el reloj del punto de vista y no por una serie de párrafos que abren con la hora (*A las cuatro…*, *A las cuatro y media…*), que es el reloj del narrador: a Tomás se le va la tarde en el cuerpo, «El té se le enfrió en la mano. Lo notó por la loza, que dejó de calentarle los dedos antes que nada». (Consolidada de L-24: cap-00, cap-03, cap-06.)

- **Lucía** (física): mira contra una línea de base. Lo primero que ve es lo que no cuadra con lo esperado, y lo nombra con unidades. Compara con instrumentos y con magnitudes, no con imágenes de poeta. Mide el tiempo con el cronómetro de su padre. Su cabeza es rápida, impaciente, irónica, con frases cortas que se alargan cuando algo la toca y se vuelven más técnicas cuanto más le duele. Lo que siente le llega como ruido en la medición: la mano que tiembla en el micrómetro, la cifra que relee tres veces. Tiene deseo (el concurso, saber si su padre tenía razón), miedo (ser él) y humor propio; los tres se ven en su indirecto libre.
- **Pedro** (marino, oficial de inteligencia retirado): mira el espacio como una carta náutica y un puesto de guardia: rumbos, distancias, salidas, quién está a espaldas de quién. Lee los documentos por lo que no consta. Compara con el mar, con la Armada, con el puerto de Mar del Plata de su infancia, el de la familia gallega. Mide el tiempo en guardias y por el cuerpo enfermo (las pastillas, el frío que le prohibieron). Su cabeza tiene la ironía de la cámara de oficiales y la culpa ordenada como un parte. Cuando miente, piensa en datos de más.
- **Tomás** (lanchero y carpintero de ribera, noventa años): mira el agua, la madera, el tiempo que va a hacer y la luz sobre la ladera. Compara con la lancha, con su padre, con el año de la ceniza. Mide el tiempo por la luz y por el cuerpo (el frío en las manos, el hambre, el sueño); los relojes que corrige son trama donde la ficha lo dice, no su manera de mirar. Su cabeza trata de usted hasta a la gata, mezcla 1952 con hoy sin avisar, y vuelve trámite lo sobrenatural (2.11). Es lento y cortés, y tiene miedo.
- **Javier** (1945, marinero voluntario de diecisiete años): mira como hijo de pescador: rompiente, nudos, velas, marea. No sabe los nombres de las estrellas ni de los alemanes. Obedece antes de pensar y piensa con la voz de su padre. Frases simples, concretas, un muchacho.
- **Abigail** (epílogo, geofísica nama): mira por capas de traducción: piensa en inglés, oye a su abuela en afrikáans, guarda los nombres en nama. Mide con instrumentos y desconfía de lo que dice antes de decirlo.

**Las cifras son de Lucía.** En la Parte Uno los tres puntos de vista contaban y medían: temperaturas exactas en seis capítulos, escalones, pastillas, segundos, relojes. Desde la Parte Dos, solo Lucía (y Abigail en el epílogo) percibe con números: grados, segundos, distancias medidas. **Pedro, sin cifras**: el frío es el que le prohibieron, la escalera es larga o corta, las salidas están a su espalda o no, las pastillas se toman o se olvidan; conserva los rumbos y las marcaciones (*nornoreste*, *dos cuartas a babor*), que son mando y no medida, y una cifra entra en su página solo cuando es trama y la ficha lo dice. **Tomás, sin relojes contados** ni minutos, salvo en las escenas donde corregir los relojes es trama (la ficha lo dice). Un número dicho por otro personaje en el diálogo sigue siendo de quien lo dice. **Y en Lucía las cifras no son el arranque**: en la Parte Uno la temperatura en grados abrió casi todas sus escenas (seis, catorce, diecinueve, diecinueve, dos) y el cronómetro del padre salió del bolsillo ocho veces en tres capítulos. Una escena de Lucía abre con una temperatura una vez por Parte como mucho; las demás abren con lo que ella hace, lo que no cuadra o lo que alguien le dice (3.5). El cronómetro sale en dos escenas por Parte como mucho, donde lo que mide cambia la escena; el resto del tiempo ella sabe la hora sin sacarlo.

**Cada uno esquiva distinto.** En la Parte Uno los tres esquivaban la emoción con el mismo gesto, el desvío hacia un dato técnico. Ese desvío es de Lucía (la combustión del gas cuando la madre la acorrala; tabla de abajo). Pedro esquiva con el mando: da una orden, se ocupa de lo que hay que hacer o de dónde va cada uno, contesta con un rumbo. Tomás esquiva con la cortesía y hacia afuera: le habla a la gata, al tiempo que va a hacer, contesta con otra pregunta. Una vez por Parte cada uno no logra esquivar (3.8).

**Tabla de tics exclusivos.** Un tic es de un solo personaje en todo el libro. En los demás está prohibido, en la narración y en el diálogo, salvo que la escena lo use como dato (un personaje que imita a otro a propósito). La frecuencia de cada tic en su dueño la fija 3.5 (una o dos veces por capítulo, donde haga algo).

| tic | dueño | prohibido en |
|---|---|---|
| anotar la hora en el margen, cronometrar | Lucía | todos los demás (Rosa fecha sus entradas como documento, 2.10; no es un gesto suyo en página) |
| medir el blanco, pedir una segunda medición | Lucía | todos los demás |
| percibir con cifras (grados, segundos, cantidades contadas); desviar la emoción hacia un dato técnico | Lucía (y Abigail, en el epílogo) | todos los demás puntos de vista, salvo una cifra que es trama y la ficha pide |
| mirar la puerta, sentarse de cara a la salida, contar salidas | Pedro | todos los demás, Javier incluido (pedido al arquitecto, `decisiones.md` 2026-11-04) |
| las pastillas (tomarlas, olvidarlas, revisar el blíster; sin número) | Pedro | todos los demás |
| la guardia de las cuatro, mirar el puerto | Pedro | todos los demás |
| datos de más al mentir | Pedro | todos los demás (los otros mienten de otra manera: Ismael se vuelve dulce, Tomás contesta con otra pregunta y tiene la gata en la falda) |
| contestar «Afirmativo» o «Negativo» | Pedro, una vez por Parte como mucho y nunca como gancho (en la Uno, cap-02; en la Cinco, cap-31, donde es la promesa a Malena) | todos los demás |
| el aparte irónico sobre una institución (2.5) | Lucía, uno por capítulo como mucho (y los documentos) | todos los demás puntos de vista, y el narrador por encima de ellos |
| retomar la frase cortada con *—…que…* (1.3) | Kreimer | todos los demás |
| tomarle el pulso a alguien o tomarse el pulso | Nadia | todos los demás, Pedro incluido (pedido al arquitecto) |
| corregir los relojes | Tomás | todos los demás |
| la loza buena, la gata en la falda | Tomás | todos los demás |
| contar con los dedos; la mano a una gorra que no tiene | Javier | todos los demás |
| birome verde y "dijo"; el cuaderno de tapa azul | Rosa | todos los demás |
| limpiarse los anteojos, cuando le preguntan algo difícil | Kreimer | todos los demás (en cualquier otro es el gesto de manual de 3.2 y se corta) |
| dar la mano con las dos, la izquierda encima | Olaciregui (sin guantes desde `decisiones.md` 2026-11-05) | todos los demás |
| acomodarse los dedos del guante uno por uno; los guantes de cuero puestos también adentro | Ibarra | todos los demás |
| los guantes de cuero fino, siempre, con el agua sin gas a temperatura ambiente | Caroline | todos los demás |
| un teléfono boca abajo | Valeria | todos los demás |
| contar gente con el dedo | Funes | todos los demás |
| fotografiar con una regla al costado; "te estoy grabando" | Malena | todos los demás |
| doblar un papel por sus dobleces, el bolsillo de adentro con cierre | nadie como tic: una vez por Parte, donde el papel importa; el «doblado en cuatro» queda en cap-00 y cap-02, y después el papel se dobla sin decir en cuántas partes | todos |
| darse vuelta contra la pared | nadie como tic: una vez en el libro, donde cargue | todos |
| mirarse las manos (quietas o temblando) | nadie como tic: una vez por Parte, donde la quietud sea dato del objeto; las demás veces la mano quieta se ve en lo que hace (la lapicera, el micrómetro, la taza), sin que nadie se la mire | todos |
| reírse por la nariz | nadie como tic: una vez por Parte | todos |
| los dos dedos (tocar, pedir, señalar, sostener con dos dedos) | el rito del Umbral (Ismael y los suyos tocan la piedra con dos dedos) y el fuego pedido de cap-00 | todos los demás: el acto se escribe sin contar dedos |

**El guante que se saca.** Ibarra y Caroline no se sacan los guantes para dar la mano ni por costumbre (Olaciregui no usa guantes): en ellos el guante puesto es el rasgo, y la piel es regla del objeto (R1). Por eso, cuando uno se saca un guante, no es un tic sino un acontecimiento, y se escribe como tal: en la acción (3.3), una acción por frase, con lo que la mano hace en seguida (agarrar, tocar) y sin ventana ni comentario del narrador; el lector ve esa mano desnuda por primera vez, y el costo queda a la vista después. Pasa estas veces y ninguna más: **Ibarra**, una sola en el libro (cap-10: se lo saca con los dientes para agarrarle la muñeca a Lucía, y el guante queda en el asfalto; P-027, P-079); desde entonces, en página, el guante se acomoda y no se saca (cap-33, 02:07). **Caroline**, la primera en cap-33, para tocar el núcleo (P-053, R3, R14), y una segunda en cap-37, ante el Senado, ya sin nada que tocar: el gesto que en cap-33 era para tomar, repetido cuando no le queda nada que tomar.

Lo que no es de nadie (contar objetos, anotar algo, mirar por la ventana) no se convierte en tic de todos: si en un capítulo tres personajes cuentan cosas, dos dejan de contar. Lo mismo con la escrupulosidad: leer dos veces o leer entero es de Lucía y de Pedro (él, por lo que falta); el suboficial, la administradora o el escribano leen de otra manera, o la página no dice cómo leen.

**El rasgo prestado.** Un rasgo que esta tabla o el contexto previo dan como de otro personaje no lo hace el punto de vista. Si la escena necesita esa percepción, le llega por su oficio y su historia, y mirando a otro, no a sí mismo: el olor o el dato van sin el gesto prestado. Tomás ve que el de la pick-up quiere poder irse rápido, y lo lee con la lancha de su padre y no contando salidas como Pedro: «Así atracaba su padre cuando sabía que iba a tener que salir rápido: con la popa al muelle y la proa al agua abierta.» Lo contrario: Tomás que se mira las manos (de nadie, una vez por Parte), Pedro que anota la hora junto a una patente (de Lucía).

**La manera se muestra, no se nombra.** La manera del punto de vista se ve en el acto y nadie le pone el rótulo: si Pedro lee un documento por lo que falta, la página dice lo que falta, sin *como leía un parte*; ni otro personaje la etiqueta (*me contestás con un rumbo*), ni el narrador avisa el tic (*con la soltura con que los daba cuando mentía*), lo nombra por su ausencia (*sin tocarse los anteojos*) o escribe los rótulos de la ficha (*Situación:*, *Misión:*). Cuando la manera vuelve, vuelve el acto, no la etiqueta; si alguien la nombra, una vez y en una boca que pague por decirlo. «Había que saber qué era eso, de la boca de alguien que pudiera medirlo. El auto, mañana, antes de que aclarara.»: la orden de operaciones de Pedro, sin los rótulos. (Consolidada de L-27: cap-02, cap-03, cap-04; con 1.2, la línea de voz de la ficha no se copia.)

### 3.2 Descripción visual concreta
Base: S1 (*Caía ceniza del cielo.*: el mundo raro dicho como un dato de clima, y en tres oraciones el lector sabe dónde está, quién manda y qué hora es).
- Cada escena establece dónde estamos, cuándo y quién está presente **antes de que el lector se pierda**: a veces en la primera línea, a veces después de un diálogo o de una acción que ya está en marcha. Si todas las escenas abren con lugar, hora y personaje, el molde se nota.
- Descripción por detalles específicos, no por categorías: no *muebles viejos* sino *una cómoda con un cajón que había que levantar para abrir*. El gesto, el detalle, la medida y la comparación salen de este personaje o de esta escena, no del repertorio de cualquier novela: la física mide en centímetros y micrones, no *del tamaño de una uña*; en el momento del prodigio o del cuerpo, nada de símil de diccionario (*lisa como un vidrio*, *el frío como un golpe*); el gesto de manual del que gana tiempo (revolver un café ya revuelto, mirar la lluvia antes de contestar) se corta con un acto de la escena; limpiarse los anteojos es de Kreimer (tabla de 3.1), que lo hace para ganar tiempo cuando le preguntan algo difícil, una vez por capítulo como mucho, y en cualquier otro se corta. En las transiciones (llegar, irse, manejar), un detalle que solo tiene ese lugar y no el clima de cualquier libro: ni la lluvia de fondo en cada escena, ni la ruta de noche como *túnel*, ni la fórmula del pueblo chico, ni el uniforme del agente del género. Así, de la Mitre queda «una casa de fotocopias al lado de una casa de cambio».
- **Jerarquía.** Una descripción elige: lo primero que vería este personaje, lo que importa para la escena y uno que no encaja. Un lugar descrito con diez objetos de igual peso es inventario, no mirada (el lobby de cap-07, la oficina de Rosa contada dos veces igual).
- Pocos sentidos por vez: uno o dos detalles sensoriales bien elegidos superan a cinco.
- Luz, temperatura y sonido según el dossier: el invierno de Bariloche, el viento de Mar del Plata, la sequedad de Capilla del Monte.

### 3.3 Acción legible
- El lector siempre sabe dónde está cada personaje y qué tiene en las manos.
- Una acción importante por frase. Causa antes que efecto.
- Las consecuencias físicas duran: el cansancio, el frío, una herida, el tiempo perdido.
- Durante la acción la manera de Borges se retira casi por completo: ni ventanas ni adjetivos raros. Vuelve cuando la escena respira.

> Lucía apoyó la palma sobre el fragmento. Estaba tibio, más tibio que su mano. Pensó en la cifra del espectrómetro, solo en eso, y la mesa dejó de vibrar. Afuera ya no había sol. El reloj de la pared marcaba las seis y diez; cuando entró eran las tres.

### 3.4 El sistema se aprende con urgencia
Base: S2 (la regla en el cuerpo: tragar, quemar, los sentidos que se abren, con un dato del mundo que cambia) y S3 (la regla probada a tientas, contra alguien, *agotando con desesperación sus últimas reservas*). En Sanderson nadie aprende una regla mirando: la aprende porque necesita algo ya y la regla es lo único que tiene.

- **Deseo y reloj.** Cada uso del objeto, y cada escena donde se aprende una regla, tiene un personaje que quiere algo concreto en ese momento (que algo no se caiga, que el otro no se vaya, que el número no se mueva antes de que llegue alguien) y algo que lo apura: una hora límite, alguien que se acerca, algo que cae, un plazo que el lector ya conoce.
- **La regla en el cuerpo.** Lo que el objeto hace se ve y se siente: la temperatura, lo que se quieta alrededor, lo que el personaje deja de oír. Clara como un procedimiento, aunque el personaje no la entienda.
- **Probar, fallar, volver a probar**, y que cada intento cueste más que el anterior.
- **El costo en la página**: la hora en el reloj, la luz distinta, una conversación que el personaje no recuerda, alguien que ya no está. Después del corte o de la ausencia, el personaje vuelve a lo que tiene delante, y el tiempo perdido se lee en un reloj que nadie falsifica y que es el del punto de vista (3.1: la hora en cifra, solo Lucía o donde la ficha la pide; Tomás lee la luz o la marea, Pedro el cuerpo o lo que tiene al fuego). El texto no recapitula lo que pasó antes de la ausencia, no dice que para él no pasó el tiempo, no repasa lo que el lector ya ató (el recorrido del intruso) y nombra la imagen cargada de la escena anterior una vez más como mucho. Pedro, después del minuto: «La linterna del teléfono seguía apuntando al techo, y en el techo había una mancha de humedad que conocía.» (Consolidada de L-11: cap-00, cap-02, cap-04.)
- **La consecuencia cambia el plan.** Después de usar el objeto, el personaje no puede hacer lo que iba a hacer.
- Nadie da clases sobre el objeto. Si hace falta explicación, sale de un personaje que tiene motivos para darla y un interlocutor que tiene motivos para no creerla.
- El objeto nunca resuelve un problema con una regla que el lector no haya visto antes (Primera Ley; ver `biblia/layout.md`).
- **Procedimiento con presión.** Un bloque de procedimiento técnico (cortar una muestra, redactar un informe, esperar en un hall) no pasa de unas 300 palabras sin una presión que lo empuje: alguien que va a llegar, un plazo, un error que se puede cometer. Si no la tiene, se lo reduce a lo que deja la pista.

> El portón del depósito había empezado a cerrarse y Kreimer llegaba en cuatro minutos. Lucía apretó la astilla dentro del bolsillo y quiso que el portón se quedara donde estaba. Se quedó, a un palmo del riel, con el motor zumbando en vano y la tela entibiándose contra la palma. Pasó de costado, raspándose el hombro con la chapa. Cuando soltó, el reloj del pasillo marcaba las once y cuarenta, y Kreimer ya estaba ahí, con las facturas.

### 3.5 Estructura de escena y capítulo
- Cada escena tiene un objetivo del personaje, un obstáculo y un resultado que cambia algo. El resultado más común es *sí, pero…* o *no, y además…*; un *sí* limpio, como mucho uno por capítulo.
- Cada capítulo hace al menos una promesa o paga una, y deja al lector sabiendo algo que no sabía: si el lector ya lo vio (en el prólogo, en otro punto de vista), el capítulo no lo redescubre; avanza más allá (O-13).
- **Cierres**: ver 3.9.
- Las aperturas de capítulo orientan pronto al lector, pero no siempre igual: en acción, en diálogo, en un documento, en una imagen quieta, en un salto de tiempo o continuando la escena anterior.
- Alternancia de puntos de vista entre capítulos para sostener la tensión entre hilos.
- Humor y calidez: la ficha dice dónde va el respiro. No todos los capítulos lo necesitan, pero ninguna Parte pasa dos capítulos seguidos sin uno. El humor nace del personaje (la manía, la réplica, la terquedad, la tontería dicha en serio) y de la ironía frente a las instituciones de quien la tiene (2.5: Lucía y los documentos); nunca le guiña el ojo al lector. Una réplica con gracia no es una "frase de efecto" y no se corta como tal.
- Las manías de los personajes (tabla de 3.1) aparecen cuando hacen algo en la escena, no como etiqueta en cada capítulo: una vez por capítulo, como mucho, salvo que la escena gire en torno a ella. Lo mismo con los demás rasgos de la ficha (la muletilla, el apodo, el objeto): uno o dos por capítulo, contados juntos antes de cerrar; si están todos, el lector ve la ficha. Ninguna escena se arma para que el rasgo salga, nadie entra a darle el pie, y el mejor uso es el que cambia de función: «—A ver —dijo, en voz alta, y se calló.», la muletilla con que Lucía frena a los otros, usada para frenarse ella. La hora anotada es de Lucía y pesa cuando una sola hora decide algo («15.20 Gastón», la única con un nombre al lado): una por capítulo que cambie algo.

### 3.6 Cómo se muestra la emoción
En la narración, la emoción no se nombra (6.2); en el diálogo, alguien puede decir *tengo miedo* o gritar, si la escena lo empuja. Lo que funciona en la narración:
- **La acción desplazada**: el personaje hace otra cosa con una atención excesiva.
- **La percepción alterada**: lo que nota cambia; un detalle trivial se vuelve enorme, o deja de oír lo que le dicen. Para Lucía, el ruido en la medición (3.1).
- **El estallido**: el personaje hace algo desproporcionado (cortar el teléfono, tirar la carpeta, reírse fuera de lugar) y la escena no lo explica.
- **La omisión**: lo que no se dice ni se mira; la narración esquiva justo lo que importa.
- **El ritmo**: las oraciones se acortan, se quiebran o dejan de terminar. La oración-torrente (una sola frase larga, *y… y…*, que desborda) es una sola en el libro, y ya está escrita (3.8).
- **El objeto cargado**: algo que una escena anterior cargó de sentido vuelve, y el lector siente lo que el personaje no dice.
- **El indirecto libre**: el deseo y el miedo del personaje dichos con sus palabras y su ironía, sin el nombre de la emoción (*Si la cifra era cierta, el concurso se lo iba a ganar otro, y su padre, desde donde estuviera, iba a tener razón*).

Cada escena de carga de la ficha (campo **Emoción**) usa alguno de estos medios, y el lector tiene que poder decir qué sintió el personaje sin que el texto lo nombre. La emoción también vive en los personajes de 2026: no se concentra en los viejos.

### 3.7 Exposición e investigación
- El dossier es para no equivocarse, no para usarlo entero. Una escena usa dos o tres detalles del dossier, los que el personaje de punto de vista notaría. Los datos NECESARIOS de la ficha entran; la TEXTURA, uno o dos por capítulo.
- Ningún párrafo de exposición de más de unas 120 palabras sin una acción, un conflicto o una reacción que lo corte.
- Los documentos dentro del capítulo (2.10) se dan en fragmentos, intercalados con la reacción de quien los lee.
- **Sin recapitulaciones.** Nadie repasa en un párrafo las pruebas que el lector ya tiene, ni el razonamiento que la escena ya hizo, ni el texto de un documento que el lector ya leyó entero. Si el personaje llega a una conclusión, se ve la conclusión y el acto que provoca; el lector hace la cuenta. Las formas que la Parte Uno usó y que no vuelven: la lista de a quién se le dijo algo y dónde; la lista de lugares por donde pasó un objeto; el personaje que reaparece presentado con lo que fue en escenas anteriores (*X, que en … había sido … y que en … había sido …*), sobre todo en la apertura de un capítulo; el recuerdo de un gesto de hace dos domingos para que el lector lo junte con el de ahora; la serie *Lo que quería decir lo sabía ella. Que… Que… Y que…*; el tratamiento que el personaje compara con los de escenas anteriores. La segunda evaluación de la Parte Uno encontró tres más, que tampoco vuelven: la cadena de quién sabía qué y desde cuándo (*La nena le había contado al padrino el sábado. El padrino sabía…*), que queda en una frase; el repaso de todas las maneras en que algo pudo pasar (el hotel, la ruta, el formulario, la sobrina), que queda en la que el personaje elige y en el acto; y el repaso de la situación en el orden de un procedimiento (*situación, misión*). Un documento que el lector ya leyó entero vuelve solo por el asunto y la primera línea. El narrador confía en la memoria del lector.
- **Sin andamio.** El narrador no señala la siembra: la frase que el personaje se queda repitiendo o que la narración subraya para que el lector la anote («La siguió oyendo hasta el primer piso») se corta, y la siembra queda dicha una vez, al pasar. No le resuelve al lector una traición o un misterio antes que al personaje, salvo que la ficha pida ironía dramática: lo que el personaje hace a escondidas se dice sin el detalle que lo delata («a una sola dirección»), y el lector lo descubre con la víctima. No explica el recurso que está usando (2.10). Y no marca al antagonista antes de que actúe: ni el gesto de villano, ni el auto anacrónico de manual, ni el diminutivo que sabe demasiado en la primera escena; el antagonista entra cordial de verdad y se lo descubre por lo que hace (1.3).
- **Lo que la escena pone junto, el narrador no lo ata.** Cuando la página ya mostró dos cosas seguidas (una visita y una noticia, el padre que callaba y el hijo que calla, dos apellidos en la misma bandeja), la reacción del punto de vista es un acto o una imagen de su oficio, sin la oración que las vuelve a enumerar para decir que se parecen o que no tienen nada que ver, sin el *justo* que subraya la coincidencia y sin la palabra motivo del capítulo como nudo de un remate. Para encontrarla se tapan las oraciones que siguen al acto más fuerte del párrafo: las que atan ese acto con otro se van. El narrador tampoco le avisa al lector lo que el personaje no vio (*Lucía lo tomó por un número de inventario*, delante de una pista que el lector ya tiene): el lector deduce con lo que el personaje hace, como deduce la filtración al ver a Lucía mandarle el dibujo a una sola persona. Al revés, lo que la página pone cerca el lector lo une aunque nadie lo ate: si dos facciones comparten el rasgo que las identifica (estacionar de culata), si una escena vecina parece causa de otra o si un mismo número vuelve en tres lugares del capítulo, y la ficha no lo quiere como pista, se separan. La posdata de Tomás, «Los relojes de esta casa se me atrasan desde hace unos años. Al principio pensé que eran los relojes.», no nombra la ladera, y el lector, que lo vio mirarla antes de perder los once minutos, hace la unión solo. Es también la **planificación visible**: cada siembra que vuelve simétrica y a horario, como tachando una lista. Una siembra puede volver torcida, tarde o en otra boca; con las mismas palabras, una vez como mucho, y solo si es un fragmento de Javier o un documento. (Consolidada de L-30: cap-01, cap-04, cap-05, cap-06, cap-07; con la lección de oficio 1 de `informes/estructura-parte-1.md`.)
- Un personaje que vuelve después de varios capítulos se reactiva con un rasgo o un acto en escena, nunca con un párrafo de resumen ni con un diálogo entre dos que ya lo conocen.

### 3.8 Temperatura variable
El libro no puede tener una sola temperatura. La calma controlada en todas las escenas (nadie levanta la voz, nadie dice una tontería, todos hacen las cosas *sin apuro* y *de a uno*) es la marca de máquina más fácil de oler en esta Parte Uno.

- **Al menos una escena por capítulo a temperatura alta**: conflicto abierto (alguien levanta la voz, insulta, se va, rompe algo, dice algo de lo que se arrepiente), o alguien que **habla de más** por algo distinto de mentir: nervios, soledad, entusiasmo, vino, miedo. Gastón conspirativo, Susana que termina las frases de los demás, Iriarte con su puntero láser, Malena que no deja contestar.
- **Gente que se equivoca en voz alta**: alguien dice una tontería, una frase torpe, una broma que no sale. No todos los parlamentos son precisos.
- **Diálogo que se pisa**: interrupciones (la raya que corta: *—Pero si yo…*), preguntas sin respuesta, respuestas a otra pregunta, dos personajes que hablan de cosas distintas a la vez.
- **Contraste de temperatura dentro del capítulo**: una escena alta al lado de una quieta; nunca tres escenas seguidas en el mismo registro emocional.
- **Las muletillas de la calma** (*sin apuro*, *de a uno*, *sin tironear*, *sin levantar la voz*, *despacio*, *lo dejó ahí*) son un recurso, no el clima: cada una, una vez por capítulo como mucho (6.4).
- **Una pérdida de control por Parte y por punto de vista** (la ficha la marca en **Emoción** y en **Pérdida de control**; `biblia/personajes.md`; `escaleta/plan-general.md` §11.1): el personaje no logra esquivar (3.1) y la prosa lo acompaña. Ahí se deja la prolijidad: sin ironía, sin ventanas, sin adjetivo raro, sin cifras y sin el desvío de siempre. **Cada pérdida de control tiene su forma, y la forma la dice la ficha.** La oración-torrente (una sola oración larga, *y… y…*, que desborda en el pico) es **una sola en el libro**: Pedro en el piso de la casa del Puerto (cap-02). En la Parte Uno la regla de «frases largas» se cumplió al pie de la letra en cuatro capítulos (la cena de Lucía, la gata de Tomás, el rezo de Pedro) y se volvió plantilla. Las otras formas: el cuerpo que va rápido y en frases de una acción; el silencio, donde la página no da lo que piensa; un acto fuera de carácter, sin explicación; la fijación en un detalle que vuelve; dicho en voz alta y roto, en dos o tres réplicas sueltas; la cuenta que sale mal; el corte en blanco; la fórmula de siempre que no sale; el cuerpo que se sienta; la escena sucia. Ninguna forma se repite en el mismo punto de vista. Lo mismo, en menor dosis, cuando el cuerpo falla en la acción (la caída, el golpe, el infarto): la prosa no se mantiene peinada mientras el personaje se cae.
- **La temperatura también es de la escritura.** En la Parte Uno el tiroteo de Huemul, la caída en la escalera y la ruptura de la faja estaban en el mismo registro sereno y minucioso que la compra de masas secas. La escena de violencia o de peligro físico se escribe más corta, más rápida y más sucia que las quietas: frases de una acción, sin la frase larga de 2.7, sin inventario, con lo que el personaje no alcanza a ver; la minucia vuelve cuando la escena respira. La ficha marca las que van escritas a otra temperatura (cap-10, la muñeca; cap-34, Malena bajo las piedras).

> —No me digas querida. —Lucía tiró la carpeta sobre el escritorio y se le abrió en el piso, las hojas para todos lados—. Veinticinco años diciéndome querida y ahora me decís que lo mande a otro laboratorio, como si yo no supiera…
>
> —Lucía.
>
> Se agachó a juntar las hojas y las fue metiendo en la carpeta al revés.

### 3.9 Tipos de cierre
El cierre de cada capítulo es de uno de estos tipos, y la ficha dice cuál:
1. **En mitad de una acción**: algo empezó y no terminó (la puerta que se abre, el auto que frena, la mano que ya tocó).
2. **Una línea de diálogo**: la última palabra la tiene un personaje, y cambia algo.
3. **Una decisión**: el personaje elige, y el lector sabe que va a costar.
4. **Un peligro**: alguien o algo llega, falla, se rompe.
5. **Un dato nuevo**: una revelación, una cifra, un nombre que el lector no tenía.
6. **Una pregunta abierta**: el capítulo deja una pregunta precisa (O-17).
7. **Un documento**: el capítulo termina en lo que dice un papel.
8. **Una imagen**: algo que se ve y queda; nunca la postal del paisaje (el lago, el cielo, el silencio).
9. **Una consecuencia sin gancho**: la escena baja, el lector respira.

Reglas:
- **Dos capítulos seguidos** en el orden de lectura (`escaleta/orden.md`) **no cierran con el mismo tipo**, ni con la misma cadencia (la frase corta seguida de silencio, la negación).
- **El cierre en guardar un objeto, dejarlo en algún lado o anotar una cifra o una hora va a lo sumo una vez por Parte**, contando todos los capítulos de la Parte. Lo mismo con el cierre en una mirada.
- **Ningún capítulo abre ni cierra con una luz que se mueve en la oscuridad o alguien que se acerca a oscuras** (la linterna en el dormitorio, el brillo en el lago, la luz por debajo de la puerta): la Parte Uno lo usó en tres de sus cuatro últimos capítulos. El peligro que cierra un capítulo llega por otra vía: un papel, una cifra, un hueco donde había alguien, un ruido sin luz, una línea de diálogo.
- Cuando el capítulo tiene gancho, el gancho es la última línea: lo que el personaje guarda, ata o cierra va antes o en la apertura del capítulo siguiente.
- **Finales de escena.** Antes de cerrar el capítulo se leen juntos los finales de las escenas y de los tramos dentro de cada escena. Si todos rematan igual (la réplica que se queda con la última palabra, el gesto mudo, la imagen quieta, la negación), al menos uno pasa a otro tipo de esta lista. No más de dos escenas de un capítulo cierran con el mismo tipo.
- La negación de un acto como remate (*Lucía no lo dijo.*) va una vez por capítulo como mucho, y es la que calla algo que el lector sabe y otro personaje no.

---

## 4. Extensión

- **Capítulo**: entre 3.000 y 7.000 palabras; promedio buscado, unas 5.000. Los capítulos de acción pueden ser más cortos; los de convergencia, más largos.
- **Prólogo**: 3.000 a 6.000 palabras, puede tener varias escenas y épocas.
- **Epílogo** (si lo hay): 2.000 a 4.000 palabras.
- **Epígrafe**: entre 40 y 200 palabras cada uno. Uno por capítulo.
- **Escena**: rara vez menos de 800 palabras. Si una escena es más corta, que sea porque el golpe lo pide.

---

## 5. Epígrafes y documentos

- Los documentos (memos, notas, bitácoras, registros, catálogos) usan la manera de Borges llevada al extremo propio de cada tipo de documento: burocracia exacta, jerga técnica de época, abreviaturas navales, referencias cruzadas, la falsa erudición de 2.10.
- Cada uno se lee solo y además suma a la segunda trama.
- Las tachaduras se indican como [TACHADO]; los fragmentos ilegibles, como [ILEGIBLE].
- Los registros del objeto (Parte Cinco) no imitan una voz humana: enumeran, fechan y describen sin adjetivos morales, a la manera de 2.8 sin el *vio*. Su neutralidad es lo que juzga.
- El límite duro de 2.10 vale para todos: lo inventado nunca se presenta como documento real.

---

## 6. Lo que se corrige

Esta sección es corta a propósito: una guía hecha de prohibiciones produce prosa chata, y eso fue lo que pasó en la Parte Uno. Lo de 6.1 a 6.3 se corrige siempre; lo de 6.0 está bien y no se toca; las cuentas están en 6.4; lo de 6.6 se usa con moderación. Se lee al final, justo antes de escribir o corregir, y después de las secciones 2 y 3. Las marcas que una lista no ve (la temperatura uniforme, la planificación visible, la recapitulación, la misma fórmula borgeana en cada capítulo, el detalle sin jerarquía, la sintaxis pareja, todos percibiendo igual) están en su sección: 3.8, 3.7, 2.1 a 2.5, 3.2, 2.7 y 3.1.

**Una corrección se cose con lo que la rodea.** Después de cortar o cambiar una oración, se relee el párrafo y las líneas que se apoyaban en ella: la réplica que reprocha un silencio necesita el silencio en página; lo que la oración cortada presentaba no se presenta dos veces; una referencia (*a esa hora*) no queda apuntando a un dato que se fue; lo agregado no repite una palabra del mismo párrafo ni deja dos réplicas seguidas del mismo personaje (1.3). La frase que propone un informe es una sugerencia y se prueba contra la guía como cualquier otra (un cierre figurado, un tiempo verbal); si recuerda una escena cerrada, se escribe con lo que pasó en esa escena. Si el corte deja otra oración al final del párrafo, esa es el cierre nuevo y se prueba con 6.2. Y lo que se corta no se lleva un dato que fijan `biblia/sistema.md` o la ficha: si la negación cortada era el signo de una regla (*no parpadeaba*), el signo vuelve dicho como hecho. Así, en la ventana de Tomás el párrafo termina en lo que está sobre la mesa, «seguía llena la taza del visitante, con su chorro de leche.», y no en la figura que proponía el informe. (Consolidada de L-35: cap-03, cap-06, cap-07.)

### 6.0 Lo que está bien
Esto se usa sin culpa, y ningún corrector lo "arregla":
- *dijo* y *preguntó* como verbos de habla por defecto; muchas veces, ninguno.
- Un gesto que hace algo en la escena: que revela, que interrumpe, que cambia lo que el otro va a decir.
- La oración simple y declarativa, y la frase larga con punto y coma.
- El adjetivo inesperado, la enumeración larga, la ventana del narrador, la ironía, la cautela erudita, dentro de sus dosis (2.12).
- El grito, el insulto, la interrupción y la tontería en el diálogo (3.8). El signo de exclamación en el diálogo.
- Los nexos comunes, una vez: *en ese momento*, *y entonces*, *después de todo*, *a pesar de todo*, *por primera vez en mucho tiempo*.
- La repetición deliberada de una palabra cuando el sinónimo sería más torpe.
- El lunfardo bien puesto y la mala palabra en boca de quien la diría.

### 6.1 Puntuación
- **Raya (—) solo para el diálogo**, según la norma tipográfica española; en la narración, los incisos van con comas, paréntesis (con moderación) o en una frase aparte.
  > —Esto lo soldó alguien con apuro —dijo Lucía—. Mirá las juntas.
- **Puntos suspensivos**: casi nunca en la narración, y siempre el carácter …, nunca tres puntos.
- **Comillas**: latinas « » en primer nivel, inglesas “ ” dentro de ellas. Nunca comillas rectas. Títulos de libros, diarios y barcos en cursiva; palabras extranjeras no adaptadas en cursiva.
- Nada de signos de exclamación en la narración.

### 6.2 Construcciones
En boca de un personaje, estas construcciones se toleran de vez en cuando, porque la gente habla así; en la narración, se corrigen.

- **Contraste negado y frases armadas para el oído** ("No es X, es Y"; "No se trataba de X, sino de Y"; "No X. Y."; la hendida que retiene el dato para soltarlo al final, *Lo que salió fue iridio*): se dice el hecho, la cifra o el acto, de una vez. La litote de 2.4 (*no ignoraba*) no es contraste negado.
  - Mal: *No era miedo lo que sentía. Era algo más antiguo.*
  - Bien: *Le temblaban las manos y no quiso mirarlas.*
- **Tríadas y series automáticas**: tres adjetivos, tres sustantivos o tres frases paralelas como reflejo; y la negación en serie, dos o más actos negados seguidos o casi (*No pidió pan ni un fuego.*, *No lo sacó.*, *No contestó.*). Una enumeración tiene el número de elementos que pide la cosa (2.2); lo que no pasa se dice una vez, si es el dato, y lo demás se escribe como lo que sí pasa.
- **Cierres de párrafo y de escena: terminar en el hecho.** Se borran la frase sentenciosa que resume la moraleja o el sentimiento, el aforismo cerrado sobre el personaje o su acto, vaya donde vaya en el párrafo (*Era la verdad, y por eso la dijo corta.*; *Las letras de plantilla tienen la autoridad de lo que nadie escribió a mano*), el paraprosdokian (la frase que termina con un giro inesperado para causar efecto) y la oración que interpreta lo que la escena ya mostró o nombra la emoción (*sintió miedo*, *una oleada de tristeza la invadió*: 3.6). Prueba: tapar la última oración; si se entiende igual y no aporta un hecho, se va. Una pista que vuelve se muestra y nada más, sin *como había quedado* ni el nombre que la ata a un sospechoso. La generalización de una ventana (2.9) va en medio del párrafo, nunca al final. Una réplica con gracia no es frase de efecto (3.5).
- **Gestos de manual del modelo** (*ladeó la cabeza*, *apretó la mandíbula*, *dejó escapar una risa*, *sus labios se curvaron*, *se le cortó la respiración*, *su mente corría*, *una pequeña sonrisa*, *arqueó una ceja*, *entrecerró los ojos*, *tragó saliva*, *soltó el aire*): uno en todo el capítulo como mucho. Entre dos parlamentos, si hace falta algo, que sea un acto con lo que el personaje tiene en las manos; si no hay acto, nada. «—El lunes es pronto. —Kreimer partió la medialuna en dos y le ofreció la mitad, que no agarró—.»
- **Preguntas retóricas del narrador**. Los personajes pueden preguntarse cosas en estilo indirecto libre.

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

### 6.4 Cuentas
Lo que se cuenta antes de cerrar un capítulo. Los mínimos de la voz y sus máximos (ventanas y cada molde una vez, 2.9; adjetivos inesperados, el moral pegado a un objeto 3 y el que lo personifica 1; el aparte irónico sobre una institución, 1, solo Lucía o un documento; la enumeración heterogénea fuera de las visiones, 1) están en 2.12; acá van los máximos de lo que se gasta.

| qué | máximo por capítulo |
|---|---|
| comparación de molde (*como quien…*, *como se* + verbo, *con la cara de quien…*, y *como* + verbo conjugado que remite el acto a una costumbre o a otra escena: *como le habían enseñado*, *como los vaciaba a bordo*) | 1, y ningún símil cierra un párrafo |
| símiles (*como si*, *como un*, *como una*) | `libro.py metricas`: muy por encima del promedio del libro, se revisa; los de diccionario se cambian siempre y los que quedan salen del oficio del punto de vista (3.1, 3.2) |
| marcas de cautela | 2.4 (erudita 1 a 3; de todos los días 4; total 8) |
| cada palabra de 1.2 | 1 (y 8 en el libro) |
| fragmentos sin verbo para efecto | 1 |
| párrafos de una sola línea para dramatismo | 1 por escena, el que marca el giro; los demás se pegan al vecino |
| gestos de manual (6.2) | 1 |
| cada nexo común de 6.0 | 1 (tres son un tic: aviso, no prohibición) |
| eco de diálogo (réplica que repite la del otro) | 1 (1.3) |
| cada muletilla de calma (*sin apuro*, *de a uno*, *sin tironear*, *sin levantar la voz*, *despacio*, *lo dejó ahí*) | 1 (3.8) |
| negación de un acto como remate | 1 (3.9) |
| colas en *sin* (*sin mirar*, *sin frenar*) al final de oración | 3, y solo donde lo que no pasa es el dato |
| cada manía o rasgo de la ficha | 1 o 2, contados juntos (3.5) |

| qué | máximo por Parte |
|---|---|
| cierre de capítulo en guardar un objeto o anotar una cifra o una hora; cierre en una mirada; apertura o cierre con una luz que se mueve en la oscuridad | 1 cada uno; la luz, 0 (3.9) |
| *con (la) voz de* + oficio o acto (*con voz de dar novedades*, *con la voz de leer un protocolo*, *la voz le salió de dictar valores*): la Parte Uno lo usó seis veces en seis capítulos | 1; las demás veces se escribe lo que dijo, o nada |
| apertura de escena de Lucía con la temperatura; escenas con el cronómetro del padre | 1; 2 (3.1) |
| un mismo gesto firma: el papel por sus dobleces, el bolsillo de adentro, el objeto en el bolsillo contra otro objeto (*el pendrive contra el cronómetro*, *el cronómetro contra el muslo*: seis capítulos de la Parte Uno), el pañuelo atado, mirarse las manos, reírse por la nariz, respirar por la boca (cap-00, cap-03 y cap-05) | 1 (O-10; tabla de 3.1) |

Los demás topes por Parte viven en su sección y no se repiten acá: *acaso* y *no es imposible que* (2.4), *el Estado* como sujeto de una ironía (2.5), un mismo adjetivo inesperado (2.1), «Afirmativo» y «Negativo» (tabla de 3.1), la réplica con gracia de molde (1.3, una en el libro) y la oración-torrente (3.8, la de cap-02).

**Verificación.** El `corrector` en modo mecánico recorre cada borrador: corrige la tipografía (rayas, diálogo, comillas, signos, espacios, separadores, nombres) y lista lo de 6.1 a 6.3 y los máximos de esta tabla, distinguiendo uso literal de muletilla y narración de diálogo. El editor editorial y el lector literario cuentan los mínimos de 2.12 y los tics de la tabla de 3.1, y un capítulo por debajo de un mínimo de la voz es una marca tan seria como uno con una frase vetada. `libro.py metricas` y `libro.py repeticiones` miden lo que se puede contar (largo de oraciones y párrafos, símiles, marcas de cautela, palabras de 1.2, ecos entre capítulos); sus alertas orientan y nunca bloquean. Ningún capítulo se cierra con ítems CORREGIR sin atender, salvo que quede `cerrado-con-pendientes` y anotado en `informes/pendientes.md`.

### 6.5 Prueba final de cada capítulo
Antes de dar por terminado un capítulo, el editor y el lector crítico se preguntan:
1. ¿Alguna frase suena a resumen, a moraleja o a contratapa, algún párrafo explica lo que la escena ya mostró, recapitula lo que el lector ya tiene o vuelca datos que la escena no necesita? Se corta. La imagen fuerte y el razonamiento van una sola vez, en el lugar y por el canal donde rinden: si lo va a decir un personaje, el narrador no lo adelanta ni lo explica después; si ya lo dijo el narrador (o un documento de la escena), el personaje no lo repite; si un acto ya es el razonamiento, nadie lo anuncia. Un motivo se muestra una vez, se recuerda una vez y se paga: la tercera es subrayado. El plan del personaje se cuenta una vez, y cuando se rompe alcanza con nombrarlo.
2. ¿Hay dos párrafos seguidos que empiezan igual o con el mismo ritmo? Se varía. Antes, se cuentan los motivos del capítulo: un gesto, un giro, un verbo o un nexo que vuelve se queda donde cambia algo en la escena; en los usos neutros se borra o se escribe el acto (el sinónimo no resuelve el tic, 1.2). El verbo de pausa (*se quedó*) y el de comienzo (*empezó a*) se cambian por lo que el personaje hace. Dos personajes no comparten el mismo gesto ni la misma marca de habla (tabla de 3.1). Las escenas del capítulo no abren todas con día y hora, y la misma idea dicha con otras palabras la segunda vez ya es tic.
3. ¿Algún personaje habla como el narrador, o percibe como otro personaje? Se corrige (3.1).
4. ¿Algún detalle podría estar en cualquier novela? Se reemplaza por uno que solo pueda estar en esta (3.2).
5. ¿Algún personaje dice en voz alta lo que debería quedar debajo, o cede, cree o colabora demasiado rápido? Se le devuelve la resistencia.
6. ¿Están los mínimos de 2.12? Leído al lado de un pasaje de `biblia/referencias-humanas.md`, ¿se oye la misma clase de voz, o solo una prosa limpia? Si solo es limpia, falta Borges.
7. ¿Hay una escena donde alguien quiere algo ya y le cuesta, y una a temperatura alta? ¿El cierre es de otro tipo que el del capítulo anterior? ¿Un lector de thriller pasaría a la página siguiente?

### 6.6 Con moderación
Estas cosas ya no son prohibiciones; se gastan rápido y se usan donde hacen trabajo:
- La simetría de dos miembros y la antítesis (*se oía y no se veía*): una por capítulo, en una ventana o en un momento quieto, nunca como cierre.
- Sonreír, reírse, asentir o encogerse de hombros entre parlamentos, cuando hacen algo en la escena.

El párrafo de una sola línea, el fragmento sin verbo y el símil tienen su cuenta en 6.4; la hora al arranque de una escena, en 6.5, punto 2; la pregunta en indirecto libre, en 6.2; la pista que vuelve, en 3.7, planificación visible.
