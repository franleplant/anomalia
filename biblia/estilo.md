# Guía de estilo — Anomalía

Esta guía gobierna toda la prosa del libro: capítulos, epígrafes y documentos. Manda sobre `biblia/lecciones.md`. Las normas de forma (números, siglas, cursivas, lenguas extranjeras, documentos insertos) están en `biblia/hoja-de-estilo.md`. Solo cambia con una entrada en `decisiones.md`.

La vara es `biblia/referencias-humanas.md` (Borges y Sanderson, prosa publicada) y, para el ritmo, `biblia/voz-ancla.md`. La guía anterior pedía dosis mínimas de rasgos borgeanos, y los capítulos las cumplieron con adorno. Esta tiene cinco principios, en este orden; cuando dos chocan, gana el de arriba:

1. **La historia avanza** (sección 2).
2. **Borges de verdad**: economía, no catálogo (sección 3).
3. **Fluidez**: se lee de corrido en voz alta (sección 4).
4. **Sanderson**: claridad, promesa, progreso y pago (sección 5).
5. **Lo que el libro ya ganó**: la lengua rioplatense, el diálogo con subtexto, la percepción de cada personaje, el objeto con costo (secciones 1 y 5).

Ningún rasgo de estilo tiene mínimo. Lo que tiene tope es un máximo, no una meta, y ninguna regla se cumple agregando. Ante una duda que la guía no resuelve, gana la opción más corta y más clara que conserve la información.

---

## 1. Lengua

### 1.1 Variedad
- Español rioplatense culto. La argentinidad está en el diálogo, la ironía, los lugares, los objetos y la desconfianza de las instituciones, no en el vocabulario raro.
- La palabra exacta antes que la rara: el nombre preciso de la cosa y el término del oficio de quien mira (el instrumento, la maniobra, la pieza). Una palabra culta o antigua entra cuando es la más exacta, y no más de una por página.
- Nunca peninsularismos: *vale*, *tío*, *coche*, *ordenador*, *móvil*, *gafas*, *conducir*, *aparcar*. Se dice *anteojos*, *auto*, *teléfono*, *manejar*, *estacionar*, *computadora*.
- Nunca el arcaísmo de cartón piedra (*empero*, *mas* por "pero", *otrosí*, *asaz*), salvo en un documento de época.

### 1.2 Palabras vigiladas (no es una lista para usar)
Palabras que se vuelven tic en cuanto se repiten. Cada una, con sus conjugaciones y derivados, va una vez por capítulo como mucho y ocho veces en el libro. Cambiarla por su vecina del mismo registro (*acaso* por *tal vez*) no resuelve el tic. Dentro de un nombre propio (la Comunidad del Umbral) no cuenta; suelta, o citada como término de alguien (*Buscó «Umbral»*), sí. `libro.py metricas` las cuenta.

- Adverbios y nexos: *acaso*, *quizá*, *asimismo*, *harto*, *otrora*, *de antiguo*, *a la sazón*, *sendos*, *no sin*, *antes bien*.
- Verbos: *aguardar*, *columbrar*, *entrever*, *urdir*, *conjeturar*, *acometer*, *consignar*, *rehusar*, *menguar*, *acaecer*, *arredrar*, *porfiar*, *zozobrar*.
- Sustantivos: *zaguán*, *umbral*, *alféizar*, *aljibe*, *herrumbre*, *crepúsculo*, *menester*, *pesquisa*, *ardid*, *desvelo*, *pormenor*, *escarmiento*, *ultraje*.
- Adjetivos: *vasto*, *ínfimo*, *pródigo*, *exiguo*, *aciago*, *baldío*, *indescifrable*, *minucioso*, *infame*, *pertinaz*, *lóbrego*, *insomne*, *venerable*.

Ninguna frase de ejemplo de esta guía, de `lecciones.md`, de `voz-ancla.md`, de `referencias-humanas.md` ni de las líneas de voz de `personajes.md` se copia, ni en su molde. Cuando el libro llega a la escena de un ejemplo (la escalera de la voz ancla, una casa a oscuras), cambian el sujeto, el orden y los actos: queda lo que fija el sistema, y en lugar de los gestos del ancla o del género entra el oficio del punto de vista (para Pedro, las salidas y quién tiene a la espalda).

### 1.3 Diálogo
- Los argentinos vosean siempre y bien (*vos sabés*, *mirá*, *¿viste?*); *ustedes* y nunca *vosotros*; sin leísmo. Quien tutea, tutea siempre. El padre de Pedro y Tomás tratan de usted. Los alemanes hablan un español traducido y formal, sin acento escrito.
- Cada personaje se reconoce sin acotación: por el léxico de su oficio, por la velocidad, por cuánto habla y por lo que no oye (`biblia/personajes.md`). La réplica-firma de un personaje (en `personajes.md` o en un capítulo cerrado) no la dice otro: si la frase ya es de alguien, la réplica termina antes.
- **Subtexto.** En las escenas cargadas los personajes hablan de otra cosa. La herida, la mentira y la necesidad de la ficha se ven en lo que evitan y en lo que hacen con las manos, nunca en la narración.
- **Subtexto no es opacidad.** Lo que se calla es la intención, no el referente: el lector sabe siempre de qué cosa hablan. En el intercambio de preguntas cerradas (*¿Lo tenés? —Sí. —¿Acá?*), la primera nombra la cosa con un sustantivo; después, los pronombres. La réplica que el lector no puede anclar a nada que vio lleva media línea de ancla (lo que el que habla mira o toca al decirla) o se corta. Cuando un personaje llega a una conclusión que la página no dejó armarse, el paso del medio va antes, en una oración del punto de vista. El dato que viene de otra Parte (un lugar, una pieza, un nombre que los capítulos recientes no dijeron) se ancla en la misma réplica, con dónde y quién en media línea, y la réplica que alude a una escena que el lector no vio no entra: nadie depende de que el lector recuerde y desambigüe solo, menos en el último renglón.
- **Resistencia.** En cada conversación importante alguien no quiere decir, no quiere creer o quiere otra cosa. Nadie acepta lo extraordinario a la primera; *tenés razón*, *de acuerdo* y *entiendo* son raros. El diálogo sube y baja: alguien interrumpe, se equivoca, habla de más. Cuando varios hablan a la vez (una discusión de grupo, una orden en la acción), las voces se pisan en página: una empieza antes de que termine la otra, alguna queda cortada, y el punto de vista contesta a una sola; no se escriben como discursos completos uno detrás del otro.
- **Atribución.** La réplica sin acotación es del último que habló o del último nombrado; si hay duda, va el nombre. *Dijo* y *preguntó* por defecto, y muchas veces nada. La acotación es corta y de acto. Un párrafo nuevo de diálogo es otra voz: dos réplicas seguidas del mismo personaje van en un solo párrafo, con un acto en el medio si hace falta, y más que nunca en la acción. Cuando cambia el dueño entre acto y réplica, el cambio lleva el nombre: el párrafo que abre con el acto de otro después de una réplica lo nombra, la réplica que sigue al acto de otro lleva *dijo X* o algo que solo él diría, y la réplica que cierra el capítulo lleva antes el acto de quien la dice. Al cortar una oración, se revisa de quién quedó la réplica de al lado. La narración nunca queda adentro de un parlamento: si en medio de una réplica entra un acto, va entre rayas (*—dijo, y cerró la carpeta—*) o la réplica termina y el acto abre párrafo; antes de entregar, cada par de párrafos de diálogo seguidos se lee preguntando quién habla.
- **La réplica larga se corta.** Ninguna réplica pasa de unas 100 palabras sin que el otro la interrumpa con una réplica o un acto. La confesión o el descargo se queda con lo que solo ese personaje sabía (dos o tres datos) y con lo que calla; lo que el lector ya tiene no se dice de nuevo en voz alta, y menos en un lugar donde nadie hablaría tanto (el frío, el agua, el apuro).
- **El diálogo dirigido a un objeto** (*dijo, a la ventana*; *a la mesa*; *hacia el protocolo*; *a nadie*), una vez por capítulo: las otras réplicas se dicen a alguien o sin acotación.
- Nadie explica lo que el otro ya sabe. Los antagonistas no cuentan su plan ni su filosofía: actúan, amenazan con poco y mienten.
- **Más de una temperatura.** La réplica con remate (la de una o dos palabras que cierra el intercambio con ingenio: *—Usted anota todo. —Lo que se puede.*) es un recurso, no el modo del libro: una por escena como mucho, entre todos los que hablan. Es sobre todo de Lucía y de Pedro; un secundario la usa una vez por capítulo como mucho, porque si todos contestan con la misma economía ingeniosa el libro tiene una sola voz. En cada conversación larga alguien habla de más, deja una frase sin remate, contesta otra cosa o pregunta dos veces. Los registros que no son el de los protagonistas no se recortan a la réplica seca: el secundario de pocas réplicas (el policía, el guardaparque, el comisario) está por algo suyo y habla como solo él hablaría, con un gesto de su trabajo y una frase de su gremio, nunca con el laconismo de Pedro ni para darle el pie al protagonista, y ninguna réplica guiña al libro (*novela*, *capítulo*, *trama*). Los registros no comparten marca (`personajes.md`): la oración larga que se corta en «…» o que le corta otro es solo de Gastón; Kreimer habla en frases largas de profesor que siempre terminan y, si lo interrumpen, retoma; Malena se marca por el dato exacto y el papel leído entre comillas, y pregunta de a una y espera (con su padre, las preguntas cerradas seguidas). El recurso verbal propio se gasta de a uno: la frase de método de Lucía, una por capítulo; la sentencia de Kreimer o el símil de Gastón, uno por escena. La conclusión larga de Kreimer termina en un dato o un pedido, no en un aforismo.
- **Pedro y Lucía se ablandan en momentos elegidos** (Fran, 2026-12-06). Son parcos por oficio, no por máquina: si nunca ceden, el diálogo suena robótico. Cada uno tiene sus quiebres en cuadro, donde los pone el plan del arquitecto (no es una cuota por capítulo): contesta de más, dice lo que le pasa sin el dato técnico ni la orden que lo tapa, deja una frase sin remate, pide algo. El quiebre no lleva réplica con remate ni se desmiente en la línea siguiente (5.5). Fuera de esos momentos siguen parcos, y la parquedad pesa porque no es lo único que tienen. Los demás no se recortan a su medida: cada uno habla según quién es y de dónde viene (oficio, edad, provincia, cuánto le importa la escena), y la página tiene que poder leerse tapando los nombres.
  - Antes (cap-09): «—Yo tengo tiempo de sobra. / Lucía se rio y bajó la bombilla. / —Eso no es un argumento. / —Es lo único que me sobra.»
  - Después: «—Yo tengo tiempo de sobra. / Lucía se rio y bajó la bombilla. / —Eso no es un argumento. / —Ya sé. —Pedro tardó en seguir—. Los domingos le llevo el caldo y no sé si sabe quién se lo lleva. Quiero verlo una vez como era.»
  - Así ya está en el libro (cap-10): «—¿Le duele? / —Eso no está en la planilla. / —Le pregunté si le duele. / —Un poco. —Le corrió el papel de su padre—. Esto es de mi papá.»
- **El eco** (la réplica que retoma la palabra del otro para darla vuelta), uno por capítulo como mucho, y nunca en boca de Kreimer, Gastón ni Malena. La réplica que repite tal cual la del otro para acatarla o confirmarla, y la del mismo personaje que se repite a sí mismo en la réplica siguiente, no se escriben: el acuerdo se ve en el acto o en una réplica con otras palabras. *Por eso* como réplica entera o como remate, una vez por Parte. La réplica con gracia de molde reconocible (*Eso no es una respuesta. Es un…*), una vez en el libro. Retomar la frase cortada con *—…que…* es de Kreimer.
- Fuera el español de doblaje: *¿Qué sucede?*, *Maldición*, *Bien hecho*, y *¿Estás bien?* o *Lo siento* de reflejo.
- Lunfardo y malas palabras con mesura, en boca de quien las diría.

### 1.4 Gramática y calcos (siempre se corrigen)
- Posesivo con el cuerpo (*levantó su mano*); pronombre sujeto innecesario; pasiva con *ser* cuando hay agente; gerundio de posterioridad (*cayó, rompiéndose la pierna*).
- Calcos: *tomar lugar*, *hacer sentido*, *a nivel de*, *es por eso que*, *en base a*, *jugar un rol*, *aplicar para*, *asumir* por "suponer", *eventualmente* por "finalmente", *realizar* por "darse cuenta", *lucir* por "verse", *en términos de*, *dar sentido*, *literalmente*, *simplemente*, *estar siendo* + participio, *comenzó a* de muletilla, *su* repetido, cadenas de *el cual* y el adjetivo antepuesto a la inglesa por reflejo (*el oscuro pasillo*).

---

## 2. La historia avanza

### 2.1 Cada escena: forma, meta, obstáculo, giro
**La escena tiene forma** (Fran, 2026-12-06): establecimiento, desarrollo, nudo y cierre. El establecimiento dice en las primeras oraciones dónde estamos, cuándo, quién está y por qué estamos acá (qué fue a buscar el punto de vista, qué lo trajo), en media frase cada cosa y dentro del acto; el lector no tiene que llenar el blanco entre una escena y otra. El cierre deja algo que empuja a la siguiente: una escena lleva a la otra, no van una detrás de otra. La transición se dice siempre (2.4), aunque sea en media frase. La misma forma, en grande, la tiene el capítulo (arranque orientado, una pregunta que avanza, nudo, cierre) y la tiene el libro. Un capítulo hecho de sucesos sueltos (la detienen, ve a uno, la atacan) se cose por la causa: cada escena sale de lo que dejó abierta la anterior.
- Antes (cap-10, apertura de escena): «El viernes a las cinco Gastón la esperaba en un banco de la costanera, con dos cafés en vasos de papel y un puñado de servilletas. Le dio uno.»
- Después: «Para saber si en Constituyentes la Anomalía era más honda que en Bariloche, Lucía le pidió el mapa a Gastón. El viernes a las cinco él la esperaba en un banco de la costanera, con dos cafés. Le dio uno.»

El punto de vista quiere algo concreto en la escena, algo se le opone y la escena termina distinta de como empezó: *sí, pero…*, *no, y además…*, o un giro que cambia el plan. Un *sí* limpio, uno por capítulo como mucho. Una escena que no cambia nada se corta o se funde con otra. Después de un golpe puede venir una escena de reacción, corta: dice la idea del capítulo una vez, en su forma nueva, no repasa los papeles que el lector acaba de leer (el cuerpo lleva el resto) y termina en un acto o una decisión.

### 2.2 Cada párrafo mueve algo
Por defecto, cada párrafo hace avanzar al menos una de cuatro cosas: la acción, una decisión, la información o una relación. Prueba: tapar el párrafo; si la escena se entiende igual y el lector no pierde nada que vaya a usar, se va.

Los protagonistas hacen más de lo que reciben: buscan, preguntan, mienten, siguen a alguien, se meten donde no deben. Si un capítulo es solo cartas, llamadas, visitas y formularios que les llegan, le falta un acto propio. Dos escenas de trámite que no avanza no van seguidas.

### 2.3 La descripción se gana su lugar
- **Un detalle por momento**, elegido entre cien porque sirve a lo que pasa: la tabla floja que suena. Fuera los inventarios: bolsillos, objetos de una sala, cifras de ambiente (la temperatura, cuántos escalones) que la trama no usa.
- **El personaje que entra** llega con nombre, lazo y oficio en una línea, antes de que la escena dependa de él y nunca en plena acción, y con un solo rasgo: el que el punto de vista usa. Nada de inventario de aspecto ni de ficha (edad, cargo, ropa) que la escena no usa.
- **El lugar entra en la acción**, de a pedazos, por lo que el personaje necesita ver para hacer lo que hace. Nunca dos párrafos seguidos de lugar.
- El detalle es de este libro y de este personaje, no de cualquier novela (la lluvia de fondo, la ruta como túnel).
- Uno o dos sentidos por vez; luz, clima y sonido según el dossier, en media línea.

### 2.4 El tiempo se resume
Las transiciones se cuentan en una frase: «Dos días después…», «El jueves volvió a Bariloche». Viajes, esperas, trámites y días sin novedad no se dramatizan. Pagar, firmar, comprar, vender, alquilar o cambiar una cerradura van en una frase con su resultado, salvo que sean el conflicto de la escena; el procedimiento de manos que no deja pista (cómo sale un cilindro) no entra. Borges resume años en una frase («Emma, desde 1916, guardaba el secreto»); el libro también: un pasado entero cabe en una oración con una fecha y un acto. Se dramatiza solo lo que cambia algo. La distancia cambia: un capítulo que cuenta todo en tiempo de escena, a la misma distancia, se alarga aunque cada escena avance; lo que va de una llegada a la primera escena con conflicto va en resumen, como un parte, y el primer hecho con consecuencia llega antes de la mitad del capítulo.
- **Autos, llaves y rutas.** Quién maneja qué auto, dónde queda estacionado, de quién son las llaves, por qué ruta se va, qué agencia no alquila: una frase, salvo que sea el conflicto de la escena. El lector no acompaña el traslado: llega con el personaje.
- **El cuándo y el dónde, en media frase y dentro del acto.** Cada apertura de escena deja claro dónde y cuándo (2.1): el día va donde cambió, la hora donde importa, y las horas no se encadenan en serie ni se abre siempre con el parte del tiempo. Lo que se evita es la fórmula repetida, no la orientación: si el lector no sabe dónde ni cuándo está, falta media frase. El salto de lugar dentro de una escena y la vuelta de quien salió llevan media frase: el lector no deduce el traslado por un mueble ni ve volver con algo en la mano a quien nunca se levantó. El viento o la lluvia entran cuando alguien los usa, no como transición.
- **La prueba que se repite.** De una serie (tres experimentos, tres agencias, tres llamadas), la primera va en escena; las demás, en una frase de resumen y el único renglón que cambia algo.
- **Lo que mueve piezas.** Después del clímax de una Parte o de una convergencia, lo que solo traslada gente o información (un portón, una comisaría, una búsqueda en el teléfono) va en un párrafo con fechas y actos, y queda en escena una sola cosa con conflicto propio. Mirar a dos personas hablar sin oírlas es un párrafo, salvo que el punto de vista actúe o pague ahí.
- **Gestos de oficio en cadena** (se saca los guantes, anota, dobla, guarda en el bolsillo de adentro): uno por momento, el que hace algo; la cadena de gestos traba la escena aunque cada frase fluya.
- **Detalle a escala** (Fran, 2026-12-06). El detalle va a la escala de lo que pasa: sin micro-acciones mecánicas (agarrar el lápiz, sacarle punta, ir al último renglón, columna por columna, dar vuelta la hoja), salvo cuando el gesto es el dato de la escena (el cuerpo que no responde, la letra que otro corrige). Lo que se hizo con las manos y no cambia nada se dice con el verbo del resultado.
  - Antes (cap-10): «Él le alcanzó el acta. Lucía dio vuelta la hoja de la lista y siguió leyendo. Firmó debajo de su respuesta.»
  - Después: «Lucía terminó de leer el acta y la firmó.»
  - El gesto que se queda (cap-09), porque es el dato: «Tomó el lápiz con dos dedos que ya le obedecían y le cerró el cuatro con una raya.»

### 2.5 Mirar y pensar: poco, corto y pedido
Los tramos donde el personaje mira, recuerda o piensa sin actuar son la excepción. Los pide la ficha, van donde la escena respira (nunca en la acción) y duran un párrafo, unas 150 palabras como mucho. El razonamiento se da una vez, cuando el personaje lo necesita, y termina en lo que decide. No se narra como una cuenta que sigue sola, se para o da el mismo resultado: la conclusión se ve en lo que el personaje hace, y elegir no saber también es un acto. Un bloque de procedimiento técnico (cortar una muestra, esperar en un hall) no pasa de unas 200 palabras sin una presión que lo empuje; sin presión, queda en lo que deja la pista. **El andamio no se escribe.** Cómo llegó el punto de vista a un dato (de dónde sacó un nombre, qué grado o qué registro lo llevó), qué regla del objeto aplica a un caso y qué cuenta haría si pudiera (no vale para los ensayos con el objeto: ahí qué se pregunta y qué se entendió se dicen, 5.4): si una réplica, un papel o un acto ya abrieron la idea, el razonamiento sale y el lector la arma. Más que nunca en el desenlace y en el epílogo, donde la imagen trabaja sola.

### 2.6 Sin recapitulaciones ni andamio
- Nadie repasa lo que el lector ya tiene: las pruebas, quién sabía qué, cómo pudo pasar algo, un documento ya leído. Un personaje que reaparece vuelve con un acto, no con un resumen. El capítulo no abre repitiendo la medición, el dato o la réplica con que cerró el anterior: arranca después.
- Lo que el capítulo ya fijó se dice una vez: las escenas siguientes lo usan con un acto, y la idea que vuelve, vuelve cambiada. Lo que el punto de vista pensó en indirecto no vuelve en su réplica, y el que habla de más, en su segunda vuelta, salta a otra cosa. Cuando un personaje le cuenta a otro lo que el lector ya vio, la narración lo resume en una frase, sin lista, y el diálogo se queda con la línea nueva y con lo que el que cuenta calla. Antes de entregar, rastrear la idea central del capítulo y dejar una sola formulación. El plan que se repasa con varios personajes se cuenta en escena una vez; las siguientes entran por lo que cambia (la objeción, el turno de cada uno) y ninguna vuelve después en una oración de resumen. La rumiación deliberada tampoco se escribe por extensión: el punto de vista que vuelve a la misma idea en párrafos seguidos (lo firmó, había firmado, firmó abajo) la dice una vez y pasa a su acto siguiente; la insistencia se ve en lo que hace, no en otra vuelta de la frase.
- **Lo que dice una réplica o un papel, la narración no lo adelanta ni lo glosa.** La línea del otro o el renglón se quedan con el dato: fuera la oración del narrador que lo prepara y la que lo explica después. Después de un papel citado, lo que sigue es lo que el punto de vista hace con él; la deducción, si hace falta, la dice otro en una réplica, una vez. El desliz del antagonista (sabe lo que no debería) entra igual: su réplica lo revela, el narrador calla antes y después, y el punto de vista lo registra con un acto, en una oración como mucho.
- **La llamada o el informe que trae una investigación** dice el dato nuevo y quién lo dijo, en dos o tres réplicas; lo que el que escucha ya sabe no se lee por teléfono (*Lo de X ya lo sabés…*). El punto de vista tampoco se explica a sí mismo, en una oración, lo que el lector acaba de ver (por qué cargan de noche, dónde no debían): actúa con eso.
- El narrador no señala la siembra, no subraya la coincidencia, no ata lo que la escena ya puso junto y no le resuelve al lector un misterio antes que al personaje. Una siembra vuelve torcida, tarde o en otra boca.
- La escena no se anuncia: nada de la oración que dice lo que el personaje busca antes de buscarlo (*Quería una prueba que cualquiera pudiera ver.*) ni de la que explica después un dato que el lector ya tiene. Ningún personaje le recuerda al lector sus hilos enumerando apariciones (*El de la nevada. El de Necochea.*), y la comparación punto por punto con algo ya leído (síntoma por síntoma, hasta *cuatro de cuatro*) no se escribe: el personaje ve la coincidencia, actúa, y el lector la arma.
- El antagonista entra cordial y se lo descubre por lo que hace.

### 2.7 Exposición
El dossier es para no equivocarse, no para usarlo. Entran los datos NECESARIOS de la ficha y uno de TEXTURA por capítulo. Ningún párrafo de exposición pasa de unas 100 palabras sin una acción o una reacción que lo corte. La información llega con una persona y un acto, no con un aparato prendido, y cada noticia por un solo canal. Dos tramos del mismo capítulo no entran por el mismo aparato que suena ni con la misma fórmula de traslado: la primera llamada puede abrir con el timbre; las siguientes van en resumen (quién llamó y qué trajo, en una frase) o arrancan en la réplica que cambia algo. Si tres noticias del capítulo llegan por teléfono, al menos una llega con una persona en el lugar.

### 2.8 Extensión
- **Capítulo**: de 2.500 a 5.000 palabras; promedio buscado, unas 3.800. La extensión de la ficha es un techo, no una meta: mejor corto y que avance.
- **Prólogo**: de 3.000 a 5.000. **Epílogo**: de 2.000 a 3.500.
- **Escena**: el largo de lo que cambia. Una escena de 400 palabras que gira vale más que una de 1.200 que mira.
- **Epígrafe**: de 40 a 200 palabras, uno por capítulo.

---

## 3. Borges de verdad

Borges es un narrador económico, no un descriptor: cuenta una conspiración entera en diez páginas, con fechas, horas y actos. Se toma su velocidad y su precisión, nunca su lista: el Aleph y Funes son excepciones en su obra.

### 3.1 Economía
- **Un dato exacto en vez de una descripción.** Una fecha, una hora, un número de expediente, el nombre de una oficina: la exactitud hace el trabajo de tres adjetivos (B2: la página 242, trece divisiones, el 24 de julio). El dato exacto entra cuando la trama lo usa o cuando juzga, no como ambiente.
- **Una cifra que importa por capítulo.** En Borges el dato aparece una vez; si hay uno por párrafo, ninguno pesa. En el presente, el capítulo gira sobre una cifra (la de **Exposición** en la ficha) y el lector se la lleva. Las demás medidas y horas exactas van una por escena como mucho, en un documento o en boca de Lucía; el resto se dice redondo o se va. La misma cifra, dos veces por capítulo como mucho.
- **Una vida o una década en una frase**, y el párrafo siguiente ya en la escena (B3, B5).
- **La conspiración contada con actos**: quién se reunió, qué decidió, qué firmó, qué hizo después, sin psicología de más (B3, B4).
- **Economía no es laconismo.** Borges resume y acelera; el libro no se vuelve económico por cortar las frases sino por saltear lo que no cambia nada. Tampoco es parquedad pareja en el diálogo: Pedro y Lucía se ablandan en sus momentos (1.3), y lo que se ahorra es el gesto mecánico (2.4), no la orientación de la escena (2.1). El gesto doméstico chico (quién ceba, quién deja la taza boca abajo, quién dobla el repasador) entra solo si hace algo en la escena; en las transiciones, la frase de resumen reemplaza a la cadena de gestos cortos.

### 3.2 La trama de policial y de espionaje
El libro es una conspiración. Cada Parte se lee como un policial: una pregunta, pistas que son hechos (no sospechas) y un final que reordena lo que el lector creía. Un documento puede enmarcar la trama en un párrafo y la persecución arrancar en la frase siguiente (B2). La pista falsa necesita un hecho; el giro, una siembra.

### 3.3 La idea pensada hasta el fondo
Cuando el libro toca su idea (el objeto que graba y no olvida, el tiempo que cobra, el testigo que juzga), la piensa hasta su última consecuencia en pocas líneas, con el vocabulario del punto de vista, y sigue. Lo metafísico se trata como un trámite: el tono de quien cataloga o cobra, no de quien se maravilla. La página entera sobre esa idea (la página de testigo) va una vez por Parte como mucho, si la ficha la pide, en unas 300 palabras y sin moraleja.

### 3.4 Falsa erudición y documentos
- Un documento dentro del capítulo (un parte, un registro, un correo) entra cuando mueve la historia: trae una fecha, una pista o una contradicción. Es corto (de 30 a 200 palabras), con el formato de `hoja-de-estilo.md`, la pedantería de su género y la reacción de quien lo lee. No hay cuota: el que solo decora se corta. Se transcribe una vez (si vuelve, vuelve por lo que cambió: la tinta, un renglón), y la narración no lo adelanta: antes de transcribirlo va solo lo que el papel no dice, y la cifra o la hora se leen por primera vez en el papel.
- El apócrifo en boca de un personaje (el físico muerto, el caso de 1702) sirve a la trama o abre una idea del objeto, y termina antes de su moraleja. Nadie le explica el recurso al lector.
- **Límite duro.** El narrador afirma solo lo que el dossier marca HECHO o lo que es INVENCIÓN NUESTRA dentro de la ficción. La LEYENDA se atribuye (*según el FBI*, *dicen en Bariloche*). Lo NO VERIFICADO no lo fija nadie: el personaje ve lo que tiene delante. Nunca se le atribuye a una persona, un archivo o una obra real un texto que no escribió.

### 3.5 Ironía de una línea
- Se dice lo terrible con calma y el hecho juzga, en una línea, sin explicación ni guiño: el cabo dice que les pidió a los del rancho que apagaran la luz por unas maniobras, y nadie le pregunta qué maniobras.
- No se repite. Dos ironías del mismo capítulo no comparten sintaxis, y los moldes gastados en la Parte Uno no vuelven: la generalización sobre una institución, *el Estado* como sujeto irónico, lo que un formulario tiene para nombrar lo que le falta, *con un X que ninguna Y…*.
- Tiene dueño. El aparte irónico sobre una institución es de Lucía y de los documentos, uno por capítulo como mucho. Pedro tiene el humor de cámara de oficiales, dicho en diálogo; Tomás, la cortesía; Javier, ninguno. El narrador no ironiza por encima del punto de vista.
- Los nazis, Richter y los que encubren nunca son glamorosos ni geniales, ni se condenan con adjetivos: se los describe con exactitud, se los deja hablar con su vocabulario de oficina (el que pide un comprobante) y el lector juzga. El objeto es el testigo.

### 3.6 Narrador cauto
La duda del narrador es de Borges: *acaso*, *es verosímil que*, *según X*, *no sin*, la conjetura atribuida. Va donde el narrador sabe que no sabe, en un momento quieto, nunca dos en un párrafo, y nunca dice *creo*.

En momentos elegidos el narrador sabe un poco más que el personaje sobre el mundo (no sobre la trama ni sobre lo que siente otro): qué fue del edificio, cuántos firmaron el mismo formulario. Es una ventana de una línea, dos por capítulo como mucho y ninguna obligatoria, nunca en la acción y nunca al final de una escena.

### 3.7 La violencia, sobria
El tiro, el golpe y la muerte se cuentan con el acto y el lugar del cuerpo, en las frases más llanas del capítulo, sin comparación ni ingenio. La escena de peligro físico va más corta y más rápida que las quietas: una acción por frase, sin descripción, con lo que el personaje no alcanza a ver. La ironía que juzga al verdugo va antes, en su papeleo o en lo que pide.

### 3.8 El adjetivo y la lista
- **Adjetivos: pocos.** El que mide (un color, un estado: *cuarteado*) es el de siempre. El adjetivo raro o inesperado (la hipálage, el epíteto que valora) va uno por página como mucho, en un momento quieto, y tiene que iluminar: dice algo que el punto de vista sabe de la cosa. El que personifica un objeto para volverlo gracioso (*facturas resignadas*, *el sedán paciente*) va una vez por capítulo como mucho; las palabras gastadas así (*resignado*, *venerable*, *paciente*, *meticuloso*, *jubilado*, *insomne*) no vuelven pegadas a un objeto.
- **Listas.** Una descripción elige, no enumera. Una lista heterogénea de tres cosas o más va una vez por capítulo como mucho, y solo si la cosa la pide. Cuando la narración resume de qué habló alguien, qué preguntó o una serie de años del punto de vista, queda el tema, la pregunta o el año que la escena usa, con un acto, y el resto cabe en una cifra: nada de *habló de A, de B y de C*, ni tres oraciones que abren con *Le preguntó*. **La enumeración larga, a la manera del Aleph, va una sola vez en todo el libro: la visión de cap-08.**

### 3.9 Las visiones del objeto
Cuando el objeto le muestra a alguien lo que grabó (`biblia/sistema.md`), la visión es corta y concreta: de 40 a 120 palabras, de dos a cinco imágenes que se pueden tocar, cada una de alguien, la que hiere al final. Se corta en seco con el costo. La visión no se glosa: ni en medio ni después, nadie (y menos el narrador) dice qué guarda el testigo, cómo lo guarda o qué significa; de una imagen se pasa a la siguiente o al costo. La única visión larga (hasta unas 300 palabras) es la de cap-08. Ninguna resuelve nada sola, y sus pistas respetan `biblia/revelaciones.md`.

La visión se escribe en escena, desde adentro de quien la ve: fragmentos sensoriales en el orden en que llegan, como si pasaran ahora, sin *después cambió* ni *y me fui de ahí*. Si quien la vio la cuenta después a otro (porque el punto de vista es del que escucha), va en su voz y en réplicas cortas que se cortan, con el que escucha actuando o interrumpiendo al menos una vez; nunca párrafos seguidos de relato en estilo indirecto. Lo que el lector ya vio se resume en una frase. Los fragmentos de la visión, en escena o en réplicas, no cuentan para el fragmento sin verbo de 6.4; fuera de la visión, lo que fija dónde está cada cosa en la acción va en una oración con verbo, también al corregir una serie de fragmentos.

---

## 4. Fluidez

La frase se lee de corrido en voz alta, sin volver atrás y sin tomar aire en el medio. Si hay que releerla, se parte.

### 4.1 La oración
- Por defecto, una o dos cláusulas. Una subordinada por oración está bien; dos, solo si se leen de un tirón; tres, nunca.
- Sujeto y verbo cerca. El verbo principal llega pronto, no después de dos incisos.
- Un inciso por oración como mucho, y nunca un inciso adentro de otro.
- Sin relativas encadenadas (*el hombre que tenía la llave que abría la puerta que…*).
- Sin comas apiladas: una oración que no es una enumeración y tiene más de cuatro comas se parte.
- Sin gerundios en serie.
- La oración de más de 40 palabras va fuera de la acción, tres por capítulo como mucho, y ordena lo que dice de lo general a lo que importa. La que se traba se parte.
- Cada pronombre tiene un solo referente a la vista, y cada *la*, una sola función.

### 4.2 El párrafo
- Largo variado. En la narración rara vez pasa de unas 120 palabras.
- **Sin párrafo-torrente** (una sola oración larga, *y… y…*, que desborda en el pico emocional): no va en el libro. Las pérdidas de control se escriben de otra manera: frases cortas, el cuerpo que va rápido, el silencio, un acto fuera de carácter, dos réplicas rotas.
- Dos párrafos seguidos no empiezan igual (tampoco con el mismo nexo), y tres oraciones seguidas no tienen el mismo molde.
- El orden de los actos lo dan las oraciones: *Después* no abre la oración que sigue al acto anterior; el nexo que compara con un antes (*Esta vez*) va una vez por capítulo, donde la comparación es el dato, y *X y después Y* (una mirada y después otra), una vez por escena. Al corregir una tríada de miradas no queda el par con *después*: queda la mirada que es el dato.
- El párrafo de una sola línea marca el giro de la escena: uno por escena. El párrafo de narración de una sola oración cuenta como de una línea; los demás se pegan al acto de al lado, y la oración corta suelta no es la manera por defecto de marcar una pausa.

### 4.3 Puntuación
Punto, coma y dos puntos; el punto y coma, con moderación. La raya, solo en el diálogo; en la narración, los incisos van con comas o en otra frase. Puntos suspensivos casi nunca en la narración, y siempre el carácter …. En el diálogo, la réplica cortada en … va una por capítulo como mucho entre todos los que hablan (la de Gastón cuenta), y el mismo personaje no la repite en dos capítulos seguidos: las otras réplicas terminan, o las corta otro con su réplica o su acto. Sin exclamaciones en la narración. Comillas « », y “ ” adentro.

> —Esto lo soldó alguien con apuro —dijo Lucía—. Mirá las juntas.

---

## 5. Sanderson: claridad, promesa y pago

### 5.1 Promesa, progreso y pago
Cada capítulo hace al menos una promesa o paga una, y deja al lector sabiendo algo que no sabía; si el lector ya lo vio desde otro punto de vista, el capítulo va más allá. Cada escena muestra progreso hacia algo o contra algo. El pago repite o transforma la imagen de su siembra. El humor lo marca la ficha: nace del personaje, va pegado a la tensión y nunca le guiña el ojo al lector.

### 5.2 Punto de vista y percepción
- Tercera persona limitada, en pasado. Un punto de vista por escena; al cambiar, `* * *`. El narrador no sabe más que el personaje dentro de la escena (salvo la ventana de 3.6): lo que el otro siente o lo que no se ve desde ahí no se afirma.
- La narración nombra las cosas y la gente con las palabras del punto de vista. Lo que no sabe nombrar lo describe por lo que ve, sin cambiar el hecho; el término de otro oficio no entra en su cabeza aunque el glosario lo fije (queda para quien lo diría), y a quien no oyó nombrar lo llama por lo que ve. Si nombra una institución, lo hace con la forma del glosario. Un rótulo, una persona: al personaje sin nombre se le da un rótulo solo suyo en el capítulo, y una palabra clave del glosario no toma otro sentido. El rótulo (*el visitante*, *la física*, también el lazo: *su padre*) es la manera de verlo, no el sujeto de cada oración: va donde cambia quién actúa, y en las oraciones seguidas del mismo sujeto queda el verbo solo o el pronombre. **Dos cosas con el mismo nombre** en un capítulo (dos padres, dos relojes, dos noches en el mismo lugar): el rótulo corto es de una sola, la del punto de vista o la que la escena tiene en la mano; la otra va con su nombre, su dueño o su fecha, y un *ese* no la señala si la última nombrada fue la primera. En boca de los personajes, cada uno la llama a su manera. Al revés, igual: la cosa que la narración ya nombró sigue con ese nombre y ese dueño hasta el final del capítulo (no pasa de *lancha* a *bote*), y la que entra a la escena tiene salida en página. El molde que presenta a alguien (el reconocimiento de quien entra, la acotación que dice hacia dónde mira el que habla) va una vez por capítulo: la segunda entrada llega por otro camino. La palabra que el capítulo carga (la que nombra el efecto del objeto, la de la réplica del título) se guarda para eso: ni las réplicas vecinas ni la narración la usan para otra cosa.
- Cada punto de vista percibe distinto: qué mira primero, con qué compara, cómo mide el tiempo. La manera se muestra en el acto y nadie la nombra.
  - **Lucía** (física): ve primero lo que no cuadra y lo nombra con unidades. Es la única que percibe con cifras, dentro del tope de 3.1. La cifra que leyó (de un papel o de su instrumento) la dice como está o no la dice: si el tope ya se gastó en la escena, se va y queda el hecho, y si la dice redonda, la página muestra que no la leyó. En voz alta da lo que ya anotó; la fila que le falta se completa cuando llega, en una frase. Sus escenas no abren con la temperatura, y el cronómetro de su padre sale en dos escenas por Parte como mucho. Esquiva la emoción con un dato técnico, salvo en sus quiebres (1.3). Tiene humor e ironía propios.
  - **Registro en resumen** (Fran, 2026-12-06). Que Lucía anote todo es del personaje; escribirlo cada vez es cargoso. Su manera de registrar se muestra en detalle (las manos, el renglón, lo que escribe) dos veces en todo el libro, donde lo fija el plan del arquitecto; las demás veces va en una frase («Lo anotó.», «Lucía registró la ausencia.») o no va. La planilla transcripta en la página (5.4, 3.4) entra cuando el renglón es la pista, no para mostrar que anota.
    - Antes (cap-09): «Lucía dejó el pañuelo al lado de la planilla, alisó la hoja y buscó el primer renglón libre, debajo del domingo. Miró la hora en el teléfono y escribió.»
    - Después: «Lucía dejó el pañuelo al lado de la planilla y anotó la hora.»
  - **Pedro** (marino, ex oficial de inteligencia, sesenta y pico, sano y activo): lee el espacio como una carta náutica y un puesto de guardia (rumbos, salidas, quién está a espaldas de quién), lee los documentos por lo que no consta y mide el tiempo en guardias. Actúa con el cuerpo: sube, persigue, pelea. Puede tener achaques (una rodilla, la espalda), y el dolor llega después; no lo paraliza. Sin cifras, salvo los rumbos. Esquiva con el mando: da una orden, se ocupa de lo que hay que hacer, salvo en sus quiebres (1.3). Cuando miente, da datos de más.
  - **Tomás** (lanchero chilote, noventa años): el agua, la madera, la luz en la ladera; mide el tiempo por la luz y por el cuerpo; trata de usted hasta a la gata y vuelve trámite lo sobrenatural. Esquiva con cortesía.
  - **Javier** (1945, diecisiete años): hijo de pescador, frases simples; obedece antes de pensar.
  - **Abigail** (epílogo): piensa por capas de traducción y mide con instrumentos.
- **Tics con dueño** (prohibidos en los demás): anotar la hora y pedir otra medición, Lucía (anotar en detalle, dos veces en el libro: ver *Registro en resumen*); mirar la puerta, sentarse de cara a la salida, la guardia de las cuatro y «Afirmativo» (una vez por Parte), Pedro; retomar la frase cortada y limpiarse los anteojos para ganar tiempo, Kreimer; la oración larga que se corta en «…», Gastón; corregir los relojes, la loza buena y la gata en la falda, Tomás; contar con los dedos, Javier; la birome verde y el cuaderno azul, Rosa; tomar el pulso, Nadia; dar la mano con las dos, Olaciregui; acomodarse el guante dedo por dedo, Ibarra; los guantes y el agua sin gas, Caroline; el teléfono boca abajo, Valeria; contar gente con el dedo, Funes; fotografiar con una regla al costado, Malena; tocar la piedra con dos dedos, el Umbral. Llevarse la mano a una gorra que no tiene es de Javier, una vez en el libro (cap-02). Sin dueño, una vez por Parte: doblar un papel por sus dobleces, el papel *doblado en cuatro*, *a un palmo*, la mano en el hombro de otro, mirarse las manos, reírse por la nariz, el objeto en el bolsillo contra otro objeto. Cada manía, una o dos veces por capítulo, y solo donde hace algo. La de un secundario, dos veces por Parte como mucho: a la tercera es etiqueta, y la vuelta siguiente llega cambiada (negada, invertida, en otro) o no llega.
- El guante que se saca es un acontecimiento, escrito en la acción y sin comentario: Ibarra, una vez en el libro (cap-10); Caroline, en cap-33 y en cap-37.

### 5.3 Acción legible
El lector sabe siempre dónde está cada uno y qué tiene en las manos. Una referencia de tiempo se cuenta desde el día de la escena: dicho un jueves, *el martes* es el de esa semana y, si es de antes, *de la semana anterior*; los lapsos se cuentan bien y la cuenta se rehace el día en que se dice. Una acción importante por frase; la causa antes que el efecto. Dos oraciones seguidas no repiten ni deshacen el mismo acto (guardar algo y sacarlo; ir a la ventana y, en la siguiente, estar en la ventana): si el salto es el tiempo que cobró el objeto, la segunda entra por lo que cambió (el té frío, la luz), no por la primera dicha otra vez. Un lugar ya visto se nombra igual en las escenas siguientes, y lo que pasó en uno no se muda a otro. Las consecuencias físicas duran: el cansancio, el golpe, el tiempo perdido. En la acción no hay adjetivo raro, ironía ni ventana. El acto inesperado de un personaje en la acción (entra al agua, agarra a otro, suelta) lleva su porqué a la vista en media línea: lo que mira, a quién busca con los ojos, lo que el punto de vista sabe de él; nadie lo explica, pero el lector no tiene que elegir entre tres lecturas. El grito o la orden que sigue al párrafo de otro lleva el nombre de quien grita en la misma oración (1.3). El razonamiento largo va antes o después, donde hay tiempo; en la acción, una línea.

### 5.4 El objeto se aprende con urgencia
- Cada uso tiene un personaje que quiere algo concreto ya y algo que lo apura. Nadie aprende una regla mirando ni da clases: el que explica tiene motivos y el que escucha no le cree.
- La regla se ve en el cuerpo y alrededor (la tibieza, lo que se aquieta), sin dictarla como una clase. Nadie la dicta para un testigo o un aparato (*para el teléfono*, *para el acta*) como manera de dársela al lector, y el título del capítulo no la repite.
- El costo queda en la página: el reloj del punto de vista, la luz cambiada, alguien que ya no está. Después, el personaje vuelve a lo que tiene delante, sin recapitular, y no puede hacer lo que iba a hacer.
- **Experimentos legibles** (Fran, 2026-12-06). Cada ensayo con el objeto se entiende sin volver atrás. Antes de la prueba, una o dos oraciones del punto de vista (o una réplica) dicen qué se pregunta, qué se mide y qué se esperaría; después, qué pasó y qué entienden, también en una o dos oraciones. Del procedimiento queda lo que hace falta para seguir eso; el resto (la columna, el instrumento, el orden de los pasos) se va. La planilla con barras y abreviaturas no explica el ensayo: si entra, la oración de antes ya dijo qué se buscaba.
  - Antes (cap-09): «Descartó el plomo: tachó su renglón sin borrarlo y colgó de la viga el paquete de yerba de la alacena, todavía cerrado.» y, después de la prueba, el renglón «9/5 | 11.20 | cabaña, viga central | yerba 1 kg, cerrada | que se pare | 1 min 38 s | 41 min | tic del cronómetro | Sin tope. Cronometró P. F.»
  - Después: «El plomo no cambiaba nada. Lucía quería saber si la astilla cobraba parejo, y para eso necesitaba un peso que cualquiera pudiera repetir: colgó de la viga un kilo de yerba cerrado y le pidió que se quedara quieto. Si cobraba parejo, el tiempo ido iba a crecer con el tiempo pedido. El paquete se paró un minuto y medio; ella estuvo ida cuarenta. A la tarde, con un minuto justo, la cuenta tenía que dar veinticinco.»
- **La cuenta se lee en una oración.** Toda cuenta del objeto que entra en la página (una línea de planilla, una cifra dicha) va con una oración del punto de vista que dice qué multiplicó o dividió, por qué y qué esperaba; si sale mal, el lector ve por cuánto. La planilla con signos y abreviaturas (×, ÷, ~) no se deja sola: la oración la traduce, aunque la cuenta esté equivocada.
- El objeto nunca resuelve con una regla que el lector no vio (Primera Ley, `biblia/layout.md`) ni rompe `biblia/sistema.md`.

### 5.5 Temperatura
El libro no tiene una sola temperatura. Cada capítulo tiene al menos una escena con conflicto abierto (alguien levanta la voz, se va, rompe algo, habla de más), y nunca van tres escenas seguidas en el mismo registro. La subida no se baja en la línea siguiente: el que dijo lo que siente no lo corrige con un chiste, un dato o un gesto que lo desmiente. Los golpes de una Parte (un ataque, una pérdida, una mala noticia) no suenan igual: después de un golpe, el que lo recibe no contesta con una réplica con remate, y en cada Parte, después de al menos uno, pierde la frase en la página (5.6). Las muletillas de la calma (*sin apuro*, *de a uno*, *despacio*, *lo dejó ahí*) van una vez cada una por capítulo. La pérdida de control va en cuadro: ninguna emoción fuerte del punto de vista (el grito, el llanto, la pelea) se cuenta después en diálogo (*Y le grité. Toda la hora.*). Si el punto de vista no pudo verla, la página deja la huella (la voz ronca, las marcas en la piel, lo que quedó roto) y nadie la nombra. La contención vale cuando no es la única opción: si nadie pierde el control en escena en toda una Parte, el silencio de los demás deja de significar. **El acto decisivo de un protagonista** (el que resuelve el clímax o le cobra lo más caro) va en cuadro, desde su punto de vista o desde uno que lo vea; no llega contado por un testigo después, y el testigo que vuelve sobre él confirma en una o dos réplicas, no informa. La culpa central de un protagonista, cuando la confiesa, no pasa como un dato más: la escena le cobra algo en cuadro (la regla propia que rompe, el acto que no puede hacer, la frase que no termina).

**El registro sigue a lo que está en juego.** La amenaza, la columna armada y la orden de una jueza no se cuentan con la misma frase corta y doméstica que la comida: cuando sube el riesgo, cambian el largo de las oraciones, la distancia y lo que el punto de vista deja de notar. El peligro no llega siempre informado (una llamada, un comunicado, una pickup a lo lejos): en cada Parte, antes de su clímax, al menos una escena pone a un protagonista en el lugar, con el cuerpo en riesgo, la geografía clara y el costo pagado ahí. La resolución, la orden o el comunicado van en una frase con su resultado; la cláusula textual entre comillas, solo si la trama usa esas palabras.

### 5.6 La emoción no se nombra
En la narración la emoción se muestra: un acto desplazado, la percepción que cambia, un estallido sin explicación, lo que no se dice, el ritmo que se quiebra, un objeto que una escena anterior cargó, el indirecto libre con las palabras del personaje. En el diálogo, alguien puede decir *tengo miedo*. El sentimiento dicho por un objeto interpuesto (el táper, el cierre de la campera, la llave con cinta) va una vez por capítulo como mucho: las otras veces se ve en un acto o se le escapa en una frase.

**En el pico de la escena, el cuerpo es el del punto de vista**: una sola percepción que solo ese personaje tendría, entre actos, y no una serie de reacciones de cualquiera en oraciones del mismo molde. Si su cuerpo mueve el objeto, el acto va sobre el objeto, nunca un *algo* que se afloja en el pecho. La mano que queda encima de algo se dice una vez (6.2); fuera el par simétrico de manos, los ojos aguados y la oración que dice para qué estaba ahí.

### 5.7 Aperturas y cierres
- La primera línea del capítulo ya tiene el conflicto (una acción, una réplica, un documento); el lugar, la hora y el porqué llegan adentro, en el primer párrafo (2.1). Las aperturas no son siempre del mismo tipo.
- El cierre es de uno de estos tipos: en mitad de una acción, una línea de diálogo, una decisión, un peligro, un dato nuevo, una pregunta precisa, un documento, una imagen (nunca la postal del paisaje) o una consecuencia que deja respirar. Dos capítulos seguidos no cierran con el mismo tipo. Ninguno abre ni cierra con una luz que se mueve en la oscuridad. El cierre callado sobre un objeto (guardarlo, tenerlo en la mano, dejarlo en la mesa, mirarlo) o en anotar una cifra va una vez por Parte. De dos capítulos seguidos, uno como mucho termina callado o en un no decir. El golpe en el último renglón (la imagen o la línea de giro) no es el cierre por defecto: al menos dos capítulos por Parte terminan en una nota baja o en la mitad de un acto, sin imagen ni línea de giro al final. La forma cuenta aparte del tipo: la mitad de los capítulos de una Parte como mucho termina en una réplica en el último renglón, nunca tres seguidos, y la frase aforística de cierre (*Ahora sabían dónde no estaba.*) es la misma forma con otra ropa. Cuando hay gancho, es la última línea. **El desenlace no cierra cada capítulo.** Después del clímax del libro, los capítulos de consecuencias no terminan en un gesto de clausura (guardar algo, apagar la luz, llenar la pava, lavar la taza, dormir, agarrar con las dos manos lo que le dan): el último renglón deja algo abierto (un pedido, una decisión, una pregunta, una imagen que sigue), y el que clausura es uno, el del libro. **El cierre en frase hallada** (la palabra leída de un papel o dicha que reordena lo anterior: una inscripción, un nombre, un aviso), una vez por Parte: funciona solo, y repetido es un molde.
- Los finales de escena de un capítulo no rematan todos igual. El cierre en un gesto físico chico y mudo (desatarse los zapatos, tirar el bolso al asiento, quedarse debajo del farol; también el gesto doméstico sobre un objeto: apagar la lámpara, guardar el cronómetro, enjuagar la taza, guardar algo en un cajón) va en la mitad de las escenas de un capítulo como mucho, y nunca en dos escenas seguidas; el acto rutinario de seguir (seguir con lo que hacía, arrancar el auto, levantar el bolso, salir) cuenta como gesto mudo. Las otras cortan en diálogo, en un dato o en la mitad de una acción. La negación como remate (*Lucía no lo dijo.*) y el no decir como cierre de escena (la pregunta que alguien tiene y no hace, la que el otro no contesta), uno entre los dos por capítulo.
- Cuando el punto de vista se queda solo al final de una escena, sigue con su próximo acto; si hace falta, antes va una oración con lo único nuevo que notó. Nada del repaso de lo que el lector acaba de ver o leyó en capítulos anteriores, ni la oración redonda que lo interpreta, ni el objeto cargado que no saca. Si no hay acto suyo, el del otro.

### 5.8 Los recursos se gastan entre capítulos
Un motivo cuenta en la Parte, no en el capítulo: lo que funciona una vez es tic a la tercera. Antes de repetir un recurso de otro capítulo, se cuenta en la Parte; si ya está, la vuelta llega cambiada o no llega.
- **La comida como cuidado** (la pregunta, *¿Estás comiendo?*; el táper o la olla; la orden de comer, *Comé*, o el pan que alguien pone en la mano), una vez por Parte entre todos: es el gesto de la familia y del que hace de familia, y a la segunda vez ya es la marca del autor; las otras comidas se comen sin comentario o no entran.
- **El costo del objeto en el cuerpo** se repite en cada uso, porque es la regla, pero no con las mismas palabras: cada fórmula del regreso (la boca seca, la sed, los vasos de agua, las manos que contestan tarde) va una vez por Parte. Pesa más lo que el personaje ya no puede hacer que el síntoma. **El regreso de la ausencia** tampoco entra siempre igual: la fórmula *Volvió con…* (o *Volvió de noche, con…*) seguida de qué cambió en el cuarto y de una hora, una vez por Parte; los otros regresos empiezan en el cuerpo, en un sonido o sin transición, en la mitad de la acción o de una réplica del otro. La tibieza del objeto (la astilla, el casco, la piedra) dicha con *tibio* o *tibia*, una vez por Parte, y nunca como cierre de escena ni en eco de diálogo; las otras, por lo que hace (lo que se aquieta, lo que el cuerpo nota). En el libro: la del epílogo es su última línea, y ningún capítulo de la Parte Cinco fuera de cap-32 la dice.
- **La coreografía de la medición** (el cronómetro, la aguja, anotar, la planilla leída desde el otro lado de la mesa): cada gesto con su frase, una vez por Parte, y el registro de Lucía en detalle, dos veces en el libro (5.2); la segunda medición entra por el número y por lo que sobra contra la cuenta. La frase con que un capítulo ya dijo un gesto del objeto o de la medición no vuelve en otro: la pesa que se detiene a mitad de camino, el péndulo que retoma desde donde quedó y la astilla apretada contra el costado ya se gastaron en la Parte Dos.
- **Pedro.** Mirar la puerta, sentarse de cara a la salida o contar salidas, una vez por capítulo como mucho y nunca para cerrar un párrafo. El símil naval, uno por capítulo: su oficio se ve más en qué mira que en con qué compara.
- **El amago** (ir a decir algo y no decirlo, la frase armada que no sale) es el mismo pulso cada vez: una vez por hilo, y la vez siguiente el hilo se mueve.
- **El cuidado con una prenda** (abrigar al otro con la campera, la campera sobre los hombros), una vez por Parte. La prenda, el bolsillo, la mochila o el útil de oficio se nombran donde hacen algo (donde entran, se abren, trabajan o pagan una siembra); en las otras entradas y salidas el personaje llega o se va sin ellos, y no sirven de mojón para ubicar otra cosa (*al lado de X*). *Campera* no es el decorado por defecto de un personaje, y *el bolsillo de adentro*, una vez por capítulo.
- **Las palabras de la espera.** *Esperó*, una vez por capítulo; *un rato largo*, una vez por Parte; *un momento*, *un rato* y *un buen rato*, uno por capítulo entre los tres. La pausa que importa se mide con lo que pasa mientras tanto, en otra mano, y esperar se muestra por lo que pasa mientras tanto: después de *esperó* sigue la réplica o el acto del otro, nunca la oración que dice que no llegó (*No vino.*). El no contestar y el no preguntar de Lucía, una vez por capítulo y con un acto en las manos; las otras veces contesta, pregunta exacto (la cifra o la fecha que le falta) o la escena sigue con la réplica del otro. «A ver», de Lucía, dos veces por Parte.
- **La oración que abre en *No* + verbo** (*No saludó.* *No bajó.* *No la firmó.*) es la marca más visible de la voz y por eso se gasta: dos por capítulo como mucho en la narración, y nunca dos en el mismo párrafo. La negación que cierra un párrafo (*Nadie…*, *…y no lo abrió nadie*) es remate aunque no cierre la escena: cuenta con ellas y no remata dos párrafos de la misma escena. Lo que no pasa entra como dato una vez, o se dice lo que el personaje hace en su lugar.
- **El trámite con formulario** (otro escribe con letra de imprenta, da vuelta la hoja o la carpeta, el punto de vista firma): en escena, una vez por Parte; las otras veces, una frase con el resultado. Quedó gastado en la Parte Tres; vuelve una sola vez, invertido, en cap-28.
- **El mensaje escrito y borrado** (escribirlo, borrarlo letra por letra o desde el final): una vez en el libro, en cap-16. El que no manda un mensaje, lo deja en la pantalla y la apaga, o hace otra cosa.
- **La descripción que vuelve.** La manera de un vehículo, de un lugar o de un personaje secundario (cómo estaciona, cómo saluda) se describe una vez; las siguientes se nombra la cosa, sin otra variante de la misma descripción.
- **La imagen del título** se dice con sus palabras donde trabaja, no cada vez que el objeto está: sobre el mismo objeto, dos veces, la que la pone y la que la cobra (alguien la usa o la señala); una tercera, solo en otra mano y sobre otra cosa. En las transiciones y en los cierres de escena el objeto está o hace algo, sin la frase. La misma imagen no se reparte por los capítulos vecinos (la familia *boca abajo* y *boca arriba* de la Parte Cuatro: tazas, fotocopias, teléfonos, prismáticos): fuera del capítulo que la lleva en el título, va donde es el dato.
- **La confesión anunciada** (*Le tengo que decir una cosa*, *Antes de esto…*), una vez por Parte; las otras confesiones entran sin anuncio, con el dato. En el libro quedan cap-25 y cap-29 (que devuelve la de cap-25); en la Parte Cinco, ninguna.
- **La oferta y el no.** La escena en que el antagonista ofrece algo a cambio y el protagonista la rechaza, una vez por Parte en escena; los otros encuentros con el antagonista ordenan, informan, amenazan o mienten. Si dos ofertas son inevitables, van encimadas en la misma escena.
- **El objeto doméstico como puntuación.** Cebar o pasar el mate, la taza, el repasador o el termo entre dos réplicas, como pausa o silencio, una vez por capítulo; el mismo objeto doméstico, en dos capítulos de la Parte como mucho, y solo donde hace algo (envuelve, se cae, se mancha, se lo lleva alguien). Desde la Parte Cinco el mate es acto, nunca acotación de silencio, y el repasador vuelve una sola vez en el libro (cap-36).
- **La muletilla verbal de un secundario** (el *Perdón* de Dekker, el *caballero* de un visitante) cuenta como su gesto-firma (5.2): dos veces por Parte; en la Cinco, el *Perdón* de Dekker, una vez como mucho. **El vocativo** que marca la voz (*don Pedro*, *hermana*, *caballero*) va en la primera réplica y donde pesa (la que acerca, la que echa): dos o tres veces por capítulo para el mismo hablante, y no se presta de un personaje a otro.
- **La frase de Gastón que se embala y alguien corta**, una vez por Parte: es su marca (1.3) y a la quinta vuelta ya es del autor, no del personaje. Va donde el corte es el dato (en la Cinco, el relato de la noche en cap-34); las otras veces la termina, o se va sola a otra cosa.
- **La acción repetida.** *Dos veces* (*lo leyó dos veces*, *lo dijo dos veces*), una por capítulo como mucho; releer se muestra por lo que el personaje encuentra la segunda vez.

---

## 6. Lo que se corrige

Lo de 6.1 a 6.3 se corrige siempre; lo de 6.0 está bien y no se toca; las cuentas están en 6.4. Una corrección se cose con lo que la rodea y se mide como prosa nueva: antes de aplicarla se cuentan sus máximos (6.4, 5.8) y se relee el párrafo; lo que la oración cortada sostenía (el sujeto o el dueño de la réplica de al lado, el objeto o la pista que usa un capítulo de adelante) no queda colgando, o `-cambios.md` avisa a la ficha que lo pierde, y, si cambia la última oración, el cierre nuevo se prueba con 6.2. Después de cortar un gesto o de aplicar una corrección literal se relee lo que queda: lo que el gesto hacía (una vuelta, una entrada, lo que se veía) lo sigue haciendo la oración que queda o un acto mínimo, nadie queda en dos lugares a la vez, y la palabra nueva no repite la de al lado. Un máximo se cumple cortando el caso sin función: antes de cortar, se mira si el editorial o `-cambios.md` ya dijeron por qué un caso se queda, y si la biblia, la ficha o el ledger fijan esa línea (la imagen final, un ancla, un pago); si la fijan, se corta lo que la rodea, y si el corte se lleva un progreso del ledger, `-cambios.md` lo avisa en el mismo paso. Si dos informes piden cosas que chocan (la objeción que tiene que costar y los ecos que sobran), queda la versión que cumple los dos: la objeción se contesta con un dato, una mentira o un acto, no con la palabra del otro dada vuelta.

### 6.0 Lo que está bien
- *Dijo* y *preguntó*, o nada.
- La oración simple y declarativa, y el párrafo corto que avanza.
- Un gesto que hace algo en la escena.
- El grito, el insulto, la interrupción, la tontería y la exclamación en el diálogo.
- El viaje o la semana resumidos en una frase.
- Un nexo común (*en ese momento*, *y entonces*, *después de todo*), una vez.
- La repetición deliberada de una palabra cuando el sinónimo sería más torpe.

### 6.1 Puntuación
La de 4.3. Se corrige siempre.

### 6.2 Construcciones
En la narración se corrigen; en el diálogo se toleran de vez en cuando, porque la gente habla así.
- **Contraste negado, tríada refleja y frase armada para el oído** (*No era X, era Y*; *No X. Y.*; la hendida que retiene el dato, *Lo que salió fue iridio*; la anadiplosis, *un plan, y un plan se corrige*; el aforismo simétrico): se dice el hecho de una vez. El método de un personaje va en un acto o en una cifra. La litote (*no ignoraba*) no es contraste negado. La relativa que define por lo que no es (*una hora que no era la de nadie*), una por capítulo, donde la diferencia es el dato. La tríada refleja y la negación en serie (*No pidió pan. No lo sacó. No contestó.*) son la misma frase armada: lo que no pasa se dice una vez, si es el dato.
- **Cierres sentenciosos.** Terminar en el hecho: fuera la moraleja, el aforismo sobre el personaje, el paraprosdokian y la oración que interpreta lo que la escena ya mostró o nombra la emoción. La frase que remata termina el párrafo: si una réplica seca o un refrán ya dijo la cosa, la oración que la explica, la razona o la vuelve moraleja se corta. Prueba: tapar la última oración; si se entiende igual, se va.
- **El acto con su explicación** (*para tener algo que hacer con las manos*) o con la fórmula que lo vuelve involuntario (*se oyó contestar*, *habló sin pensarlo*, *se dio cuenta*): el acto entra solo. Al lado puede ir la costumbre que rompe.
- **Gestos de manual** (*ladeó la cabeza*, *apretó la mandíbula*, *tragó saliva*, *arqueó una ceja*, *entrecerró los ojos*, *soltó el aire*, *una pequeña sonrisa*): uno por capítulo. Entre dos réplicas, un acto con lo que el personaje tiene en las manos, o nada, y ese objeto (la taza, la planilla, el termo, la birome, el teléfono que filma) se nombra al entrar y donde decide algo, cambiando algo (se derrama, se enfría, se cierra para no anotar); el acto que lo termina o lo sigue (*dejó de escribir*, *siguió*) parte de uno que la página mostró. Antes de una revelación, ni el ruido de la casa ni el paisaje de la ventana hacen de pausa. La postura no es la pausa por defecto (*miró*, *con los ojos en*, *se dio vuelta*, *levantó la cabeza*, *se paró*, las manos en los bolsillos), y *miró* queda donde lo mirado es el dato. *Se quedó* y *seguía* (*siguió*) tampoco son la manera por defecto de dejar quieto a alguien o de volver a un objeto: *se quedó*, una vez por capítulo, donde quedarse es lo que la escena cobra; *seguía*, donde que nada haya cambiado es el dato; las otras veces, *estaba*, el acto nuevo o nada. Al corregir una de estas pausas no entra su vecina (*miró* por *con los ojos en*, *aflojó los hombros* por otra cosa que se afloja): entra el acto o nada. *La mano*, *las manos* o *los dedos* se nombran donde la mano es el dato (la que se retira, la que queda encima de algo); si no, el acto va con el verbo y la cosa, y el dedo que señala un renglón no es la manera por defecto de leer un papel. Reírse, sonreír, levantar la vista o decir que sí con la cabeza, una o dos veces por capítulo y con dueño; la risa negada (*Nadie se rio.*) no remata una réplica.
- **Comparación de molde** (*como quien…*, *con la cara de quien…*, *como le habían enseñado*): una por capítulo. El símil de diccionario (*liso como un vidrio*), nunca; el que queda sale del oficio de quien mira, y ningún símil cierra un párrafo.
- **Preguntas retóricas del narrador.** El personaje puede preguntarse cosas en indirecto libre.

### 6.3 Frases y palabras vetadas
Cada una con sus vecinas (*una combinación de*, *dejó escapar el aire*): cambiar la palabra no cambia el tic.

- *un tapiz de*, *una danza de*, *una sinfonía de*, *un testimonio de*, *un recordatorio de*
- *el aire estaba cargado de*, *el silencio era ensordecedor*, *como si el tiempo se hubiera detenido*
- *soltó un aire que no sabía que estaba conteniendo*, *no pudo evitar*, *sin poder evitarlo*
- *algo cambió en su mirada*, *sus ojos se oscurecieron*, *una sonrisa que no llegó a sus ojos*
- *una mezcla de X y Y*, *en un mundo donde*, *de alguna manera*
- *crucial*, *intrincado*, *fascinante*, *vibrante*, *resonar* y *eco* figurados, *susurrar* para cosas que no susurran
- *navegar* figurado, *desentrañar*, *profundizar en*, *sumergirse en*
- La luz contra la sombra como metáfora del bien y el mal.

### 6.4 Cuentas
Solo máximos. Ninguna fila es una meta.

| qué | máximo por capítulo |
|---|---|
| adjetivo raro o inesperado | 1 por página (unas 300 palabras) |
| ventana del narrador | 2 |
| cautela erudita (*acaso*, *quizá*, *es verosímil*, *no sin*, la conjetura atribuida) | 3; *acaso* y *no es imposible que*, una vez cada dos capítulos |
| cautela de todos los días (*tal vez*, *parecía*, *casi*, *de algún modo*) | 4 |
| oración de más de 40 palabras | 3, fuera de la acción |
| tramo de mirar o pensar sin actuar | los que pida la ficha, de unas 150 palabras cada uno |
| cada palabra de 1.2 | 1 (y 8 en el libro) |
| *esperó*; *un momento*, *un rato* o *un buen rato* (entre los tres); no contestar o no preguntar de Lucía; *Esta vez*; *el bolsillo de adentro*; adjetivo que personifica un objeto; lista heterogénea de tres cosas o más; aparte irónico sobre una institución (solo Lucía o un documento); comparación de molde; gesto de manual; eco; relativa en *que no era*; fragmento sin verbo para efecto (fuera de la visión, 3.9); cada muletilla de calma; sentimiento por objeto interpuesto (5.6); réplica con remate de un secundario; *dos veces*; gesto de guardia de Pedro; símil naval (5.8); diálogo dirigido a un objeto (1.3); objeto doméstico como pausa entre réplicas; réplica cortada en … (4.3) | 1 cada uno |
| réplica sin interrupción (1.3) | unas 100 palabras |
| negación de remate o no decir como cierre de escena; cierre de escena en gesto chico y mudo (5.7) | 1 entre los dos; la mitad de las escenas, nunca dos seguidas |
| cifra exacta en el presente fuera de la cifra del capítulo; la misma cifra | 1 por escena; 2 |
| párrafo de una sola línea u oración suelta de narración (4.2); réplica con remate (1.3); *X y después Y*; párrafo que cierra en negación (5.8) | 1 por escena cada uno |
| colas en *sin* al final de la oración (*sin mirar*); oración de la narración que abre en *No* + verbo (5.8), contadas con los párrafos que cierran en negación | 3; 2 |

| qué | máximo por Parte |
|---|---|
| párrafo-torrente; apertura o cierre con una luz que se mueve en la oscuridad | 0 cada uno |
| página de testigo | 1, si la ficha la pide |
| cierre callado sobre un objeto o en anotar una cifra; cierre en una mirada (5.7) | 1 cada uno |
| *con (la) voz de* + oficio (*con voz de dar novedades*); un mismo gesto firma o frase-marca (5.2, sin dueño); *Por eso* como réplica o remate; «Afirmativo» o «Negativo»; *el Estado* como sujeto de una ironía; la comida como cuidado (5.8); la frase de Gastón cortada (5.8); *tibio* o *tibia* dicho del objeto (5.8); cada fórmula del costo del objeto; cada gesto de la medición; la fórmula *Volvió con…* del regreso; el cuidado con una prenda; *un rato largo*; el trámite con formulario en escena; la confesión anunciada; la oferta rechazada en escena (5.8); el cierre en frase hallada (5.7) | 1 cada uno |
| capítulos con el mismo objeto doméstico (5.8) | 2 |
| capítulos que terminan en una réplica en el último renglón (5.7) | la mitad, nunca 3 seguidos |
| apertura de escena de Lucía con la temperatura; escenas con el cronómetro; «A ver» de Lucía; cada gesto-firma de un secundario (5.2) | 1; 2; 2; 2 |

| qué | máximo en el libro |
|---|---|
| enumeración larga a la manera del Aleph | 1 (cap-08) |
| réplica con gracia de molde | 1 |
| mensaje escrito y borrado (5.8) | 1 (cap-16) |
| registro de Lucía en detalle: manos, renglón, lo que escribe (5.2) | 2, donde lo fija el plan |
| réplica que repite tal cual la del otro (1.3) | 0 |

**Verificación.** El corrector lista lo de 6.1 a 6.3 y los máximos de 6.4; el editor editorial y el lector literario miran si avanza, si fluye y si hay adorno. Un máximo pasado o un tramo que no mueve nada es una marca; la falta de un rasgo de Borges no lo es. `libro.py metricas` orienta y nunca bloquea.

### 6.5 Prueba final de cada capítulo
1. ¿Cada escena cambia algo, y cada párrafo mueve acción, decisión, información o relación? Lo que no, se corta. ¿Cada escena abre orientada (dónde, cuándo, quién, por qué) y su cierre lleva a la siguiente (2.1)? ¿Cada ensayo con el objeto dice qué pregunta y qué entendieron (5.4)?
2. ¿Hay un tramo de descripción, recuerdo o reflexión de más de un párrafo que la ficha no pide? Se reduce a un detalle.
3. Leído en voz alta, ¿alguna oración se traba? Se parte.
4. ¿Algún adorno (adjetivo raro, lista, ventana, ironía, palabra culta) está para sonar a Borges y no porque la frase lo necesite? Se va.
5. ¿Alguna frase suena a moraleja o contratapa, o explica lo que ya se mostró? ¿Algún personaje habla como el narrador o cede demasiado rápido? Tapando los nombres, ¿se sabe quién habla? Si Pedro o Lucía tienen su quiebre en el capítulo, ¿se ablandan de verdad (1.3)?
6. ¿Un lector de thriller pasaría a la página siguiente? Al lado de la voz ancla y de un pasaje de Borges, ¿va a la misma velocidad?

---

## 7. Epígrafes y documentos

- Los epígrafes y los documentos son el lugar de la falsa erudición: burocracia exacta, jerga de época, abreviaturas navales, referencias cruzadas. La ironía está en lo que el papel consigna y en lo que omite.
- Cada uno se lee solo y suma a la segunda trama, sin decir con otras palabras lo que la Parte va a revelar.
- Tachaduras: [TACHADO]; fragmentos ilegibles: [ILEGIBLE].
- Los registros del objeto (Parte Cinco) fechan y consignan, entrada por entrada, sin adjetivos morales: su neutralidad juzga.
- Vale el límite duro de 3.4.
