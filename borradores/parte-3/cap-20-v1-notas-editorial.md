# cap-20 v1: notas del editor editorial

Lectura a ciegas. Leí `biblia/rubrica.md`, `biblia/referencias-humanas.md`, las secciones 2, 4 y 6 de `biblia/estilo.md`, `.trabajo/contexto-previo-cap-20.md` y el borrador. No había informe `-mecanico.md` de la v1.

**Palabras:** 3.647 (`libro.py metricas`). **Marcas claras:** 24 (las DUDA aparte, no cuentan). **Densidad:** 6,6 cada 1.000 palabras. Eso pone el techo de `prosa` en 5.

Antes de la lista, para ser justo: el capítulo tiene un oído que muchos borradores no tienen. «—La casa era de mi abuelo.», «—¿Y gallego?», «—Costaba lo que cobro por una nota.», «—Dígale que el cabo vuelve de guardia el lunes.» y «Hay enfermeras que hablan español. *We checked.*» son de este libro. Lo que lo baja no es la frase de diálogo. Es la narración, que después de cada réplica buena entra a explicar lo que la réplica ya dijo, a atar lo que el lector ya ató y a repasar lo que pasó en otros capítulos.

## Las alertas de métricas, en el texto

- **oracion_media↓, parrafo_media↓, dialogo↑**: están en la media del libro (13,2 contra 12,75; 22,4 contra 23,2). Contra la referencia humana es corto, pero el capítulo es de diálogo (tres escenas de conversación y un andén). No es un problema en sí. El problema es otro: los pocos párrafos largos de narración son justo los de razonamiento y recapitulación (líneas 153, 247, 257, 297, 325), así que la prosa se alarga solo para explicar.
- **parrafo_cv↑**: la variación es real, y en general está bien usada (el párrafo del almuerzo en el hotel, largo y de acción, contra réplicas de una línea).
- **similes_1k↓, lexico_1k↓, mente_1k↓**: no son marcas. El único símil, «como aprobaba en la Base una orden de operaciones que no iba a leer entera», sale del oficio de Pedro y es de lo mejor del capítulo. Que no haya adorno culto está bien. Que no haya *mente* está bien.

## 1. Marcas de IA

Primer tercio (Almagro):

1. «Pedro leyó lo que el papel no tenía.» Frase armada para el oído: anuncia el método de Pedro antes de mostrarlo. **Corrección:** se corta y el párrafo arranca en «Faltaban el nombre y el grado.»
2. «Pedro levantó la taza y la encontró fría.» Detalle genérico: el café frío es el gesto de evasión de cualquier novela. **Corrección:** un acto propio de Pedro que esquive la pregunta, o nada: «Malena guardó el comunicado y siguió.» ya hace la pausa.
3. «Nadie lo visita en los papeles.» Réplica con remate. Malena, según su voz, nunca remata con una réplica seca; su marca es el dato. **Corrección:** cortar. La lista de datos («Ninguna causa. Ningún familiar vivo.») ya dice lo mismo.
4. «La otra vez le había contestado con el auto de la flota, la hora de salida y los grados que hacía. Ella le había dicho que cuando le mentía sabía hasta los grados, y él le había cortado.» Recapitulación de una escena anterior para explicar el tic de Pedro. **Corrección:** una oración, *La otra vez le había mentido con los grados que hacía.*, o nada. La pregunta de Malena y el silencio de él alcanzan.
5. «El teléfono de ella seguía grabando, boca arriba, entre los dos.» Repite la imagen de la línea 5 («dejó el teléfono boca arriba entre la taza de él y una fotocopia») y vuelve en la 71 («que seguía grabando entre los dos»). **Corrección:** dejarlo solo en la 71, que es donde el teléfono hace algo (se apaga).
6. «Leyó «J. Freire. Testigo. Confiable» y no preguntó qué era. Pasó sin leer las tapas de las cajas y una lista de otras cajas. Leyó «Clausura» y siguió de largo por el croquis.» Ritmo uniforme: tres oraciones con el molde *leyó/pasó/leyó… y siguió*, y además un inventario de los documentos de cap-18, que el lector ya leyó. **Corrección:** *Se detuvo en la firma torcida y no preguntó qué era. Pasó de largo el resto hasta la hoja de los bautismos.*
7. «—Era más paciente. Yo cubrí tres juicios por la Base.» Contestación en eco («más generosa» por «más paciente»): la voz de Malena «nunca contesta en eco». **Corrección:** «—Yo cubrí tres juicios por la Base.» sola.
8. «Era lo único que tenía, un pedido, y los dos lo sabían.» Frase de contratapa: le dice al lector qué pesa la réplica que acaba de leer. **Corrección:** cortar. «—Ya sé.» ya lo dijo.
9. «Malena guardó la regla en el estuche, y con el estuche abierto le mostró la pantalla del suyo.» El *suyo* tiene dos referentes posibles (el estuche, el teléfono de él) y no se lee de corrido. **Corrección:** *Malena guardó la regla y le mostró su teléfono.*

Segundo tercio (el hotel, Constitución, el té con Caroline):

10. «Pedro la conoció por el espejo antes de verle bien la cara» (línea 129) y «Pedro la conoció por el teléfono antes que por la cara.» (línea 269). La misma fórmula se usa para dos mujeres en dos escenas. **Corrección:** dejarla en el andén, donde el teléfono boca abajo es el dato, y en el hotel poner *En el espejo, era la de la foto…*
11. «Presidenta de una empresa de Alabama y de una fundación con el apellido del abuelo.» Repite casi palabra por palabra la narración de la línea 129 («la rubia de la fundación con el apellido del abuelo»). Es diálogo-exposición, porque Pedro ya la reconoció. **Corrección:** Malena dice el nombre y nada más (*—Caroline Pfister Wade.*), y en la 129 se deja solo «la de la foto que había visto por encima del hombro de Lucía».
12. «Lo de la venta de la casa, el padrino lo había sabido por ella. Ella no sabía nada de la escalera, y Pedro la dejó sin saberlo.» El narrador ata lo que el lector acaba de atar con «De prensa del Centro», y cierra con cadencia de sentencia. **Corrección:** cortar las dos y terminar en «Unas horas después había un hombre en la escalera de su padre.» El lector hace la cuenta; que Pedro calle se ve en la escena siguiente.
13. «—Se subió el cierre de la campera—.» Gesto ya usado: cap-17 cerró en «subió el cierre», y el contexto pide no repetirlo. **Corrección:** cortar el inciso. La réplica funciona sola.
14. «La de la mano es para vos, pa. La de la cara es para la nota.» Simetría de molde como cierre de escena. **Corrección:** *—La de la mano es para vos, pa.*, que se queda con lo que siente y termina la escena.
15. «La esperamos en el bar del hotel.» Error de concordancia en un mensaje que el narrador presenta como escrito «en un castellano sin una falta». **Corrección:** *Lo esperamos en el bar del hotel.*
16. «Sé que usted no tiene mucho tiempo. Nosotros tampoco.» Réplica de villano de molde. **Corrección:** cortar «Nosotros tampoco.» y pasar a la oferta, que es como habla Caroline (todo es cifra).
17. «La obra social militar se disolvió en febrero, y desde entonces paga usted, con atraso.» Diálogo-exposición: le cuenta a Pedro lo que Pedro sabe para recordárselo al lector. **Corrección:** quedarse con «Junio no está pago.», que es la amenaza y es el único dato nuevo.
18. «Hacía ochenta años que a su padre nadie le preguntaba qué había visto.» y la réplica de abajo, «—A mi padre nadie le preguntó nada —dijo.»: lo que Pedro piensa en indirecto vuelve en su réplica (§2.6). **Corrección:** cortar la oración de narración y dejar «Pedro apoyó las dos manos en la mesa.» seguido de la réplica.
19. «El viernes ese hombre le había dado a esta mujer la mano con las dos.» El narrador ata lo que el lector vio en la escena anterior. **Corrección:** cortar. «Lo sabía también el hombre que en abril le había ofrecido pagarla, entre marinos.» ya alcanza.

Tercer tercio (la astilla, el andén, el tren):

20. «Pedro oyó su cocina de Mar del Plata: la silla que Lucía le había arrimado sin tocarlo, el péndulo colgado y quieto cuando él volvió. En la barranca, el americano se había guardado en la campera el teléfono que filmaba sobre el tablero.» Recapitulación de dos escenas viejas. La segunda oración le resuelve al lector la pista (P-507) en vez de dejar que vuelva torcida. *Oyó su cocina* es un adorno que no se sostiene. **Corrección:** una sola imagen, *Pedro vio el teléfono que filmaba sobre el tablero, en la barranca, y la mano que se lo guardaba.*, o nada: la réplica de Caroline basta y el lector se acuerda.
21. «Sabían dónde estaba la astilla y no iban a sacársela a Lucía del bolsillo mientras alguien pudiera vendérsela con papeles. Ese alguien era él. Si decía que no, la cuenta de ellos cambiaba.» Explicación redundante de la réplica de Caroline (*A stone with an invoice…*), con una anadiplosis de oído («alguien… Ese alguien»). **Corrección:** dejar solo «Si decía que no, la cuenta de ellos cambiaba.», que es la decisión y el riesgo, y pasar a «—Negativo».
22. «Afuera ya era de noche.» Cierre de escena genérico, en clima. **Corrección:** terminar en «salió por la puerta giratoria».
23. «Tampoco había sido Malena: la cuenta que había dejado abierta con su hija se le cerró en el andén, sin ningún alivio. Era el procedimiento que él había cumplido toda la carrera.» Cierre sentencioso de un razonamiento narrado. Además la última oración no se entiende a la primera: ¿qué procedimiento, el de interceptar sin juez o el de no hacerlo? **Corrección:** *Tampoco había sido Malena.*, y fuera lo demás. Si hace falta la ironía, en una línea y con un acto.
24. «Lo que mandara lo iba a leer ella y lo iban a leer ellos. Que no fuera sola ya decía que él sabía adónde iba.» Simetría de oído y razonamiento que se narra solo. La segunda oración, además, va contra lo que Pedro hace a continuación: corta la primera oración del mensaje y manda justo «No vaya sola». **Corrección:** cortar las dos. Dejar «Tenía en la mano un micrófono abierto.», que es buena, y el acto de borrar.

**DUDA** (no cuentan para la densidad):
- «El hotel tenía mármol gris hasta la mitad de las paredes y un ruido de cubiertos que tapaba las conversaciones de las otras mesas.» Es de catálogo de hotel. El ruido sirve, porque Pedro no oye; el mármol, no.
- «Llamó primero a Los Tilos.» y, en el párrafo siguiente, «Llamó a Lucía cuando el tren salió de la estación.» y «Llamó otra vez»: dos párrafos que empiezan igual (§4.2). Basta con *Después probó con Lucía.*
- «Llegaba a Mar del Plata de noche y veía a su padre el lunes temprano. El martes había un vuelo, el último del día, el único con lugar, y el miércoles a la mañana podía estar en La Angostura.» Logística de traslado (§2.4). Sirve para que se lea el «llego el miércoles», pero cabe en media frase.
- «Pedro tuvo el teléfono en la mano mientras la pampa se oscurecía en la ventanilla, hasta que en el vidrio quedó el vagón iluminado y él adentro.» El reflejo en la ventanilla del tren es una imagen de cualquier novela, aunque esté bien escrita.
- «El tren siguió hacia Mar del Plata.» Tapada, la escena se entiende igual: el cierre real es «Debajo de su mensaje no apareció nada.» Lo marco DUDA porque es un cierre llano y no sentencioso, pero yo lo cortaría.
- «Valeria apretó el teléfono contra la rodilla, con la pantalla para abajo.» Más «Miraba la puerta del vagón más cercano, la que tenía delante, por donde subía una mujer con una valija de rueditas.»: el párrafo tiene cuatro oraciones de ambiente y solo la de los parlantes empuja. La del vagón sobra.
- «Leyó—: «Tengo una reunión en el» —y el nombre de un hotel del centro— «Otro día, querida».» Se traba al leerla: falta el punto después del nombre del hotel. Es mecánico.

## 2. Tres peores pasajes

1. **La explicación después de la amenaza** (líneas 253 a 257): de «Pedro oyó su cocina de Mar del Plata» a «Si decía que no, la cuenta de ellos cambiaba.» Caroline dice la mejor réplica de villana que tuvo el libro hasta acá, en inglés y sin explicarse, y la narración la traduce, la razona y la ata con dos escenas viejas. Es lo que hace un modelo cuando no confía en el lector. Rechazaría el manuscrito por esta página.
2. **El razonamiento del andén** (línea 297), de «Las fotos de la carta y del sobre» a «Era el procedimiento que él había cumplido toda la carrera.» Seis oraciones de cuenta narrada que repasan cap-15 y mayo y terminan en una sentencia confusa. La escena con Valeria acaba de dar el golpe («—Saben que el viejo le escribió.»), y este párrafo lo apaga.
3. **El micrófono abierto** (línea 325), de «Lo que pasaba por ese teléfono lo leía la Custodia» a «Que no fuera sola ya decía que él sabía adónde iba.» Arranca con la mejor frase del tramo y la explica hasta contradecir lo que Pedro hace después. Es el clímax del capítulo, y es pensamiento en lugar de acto.

Además, por monotonía: el capítulo anterior (cap-19) cerró en un mensaje escrito para alguien que no lo va a recibir enseguida («Voy. Sola. L. E.»). Este cierra igual, en un mensaje («No vaya sola. Espéreme: llego el miércoles. P.») con la espera de la respuesta. Es simetría buscada entre los dos puntos de vista y puede servir, pero dos capítulos seguidos terminan en un texto de pantalla firmado con iniciales. Lo anoto.

## 3. Muletillas

| palabra o giro | veces | nota |
|---|---|---|
| *teléfono* | 26 | Es el tema del capítulo, pero dos de cada tres podrían ser «el suyo», «la pantalla» o nada. |
| *regla* | 9 | La regla de Malena es su marca. Tres veces como posición de un objeto («al lado de la regla», líneas 61, 113 y 197) ya es muletilla de escenografía. |
| *levantó* (los ojos, la taza, el vaso, el bolso, la mano) | 8 | Es la pausa por defecto entre réplicas. |
| *boca arriba / boca abajo* | 4 | Boca abajo es manía de Valeria. Boca arriba, aplicado al teléfono de Malena, la copia. |
| *lo único que tenía* | 2 | «Era lo único que tenía, un pedido» y «Pedro le dio lo único que tenía.» |
| *en voz alta* | 3 | Las tres en dos párrafos seguidos (líneas 63 y 65). |
| *la conoció por… antes de… la cara* | 2 | Mismo molde (marca 10). |
| *puerta giratoria* | 3 | Se gana una. |
| *con las dos* (la mano) | 3 | Es la manía de Olaciregui y está bien. La tercera («como al llegar») sobra. |

## 4. ¿Lo publicarías?

Todavía no, pero es de los capítulos más cerca de publicable que leí de este libro. El diálogo es bueno: cada personaje habla distinto, hay humor que no se subraya (la ensalada, «¿Y gallego?», el agua a temperatura ambiente explicada al mozo) y el «Negativo» llega en serio y una sola vez, como pide la voz de Pedro. El defecto es uno solo y se repite: después de cada golpe, el narrador se queda a explicar, a hacer la cuenta y a recordar escenas viejas. Esos párrafos son exactamente los que un editor ve como texto de máquina. Si se cortan las marcas 12, 18, 19, 20, 21, 23 y 24, el capítulo pierde unas 300 palabras y gana un punto entero; queda un 6 alto. No hace falta reescribir nada: hay que cortar.

## 5. Para las lecciones

- **Después de la réplica fuerte, el acto o el corte, no la glosa.** Cuando un personaje dice algo que cambia la escena (*A stone taken is a lawsuit*, «Saben que el viejo le escribió»), la oración siguiente es lo que el punto de vista hace, no lo que entendió.
- **El razonamiento del punto de vista, en una oración que termina en el acto.** «Tenía en la mano un micrófono abierto.» y el borrado alcanzan. El lector arma el resto, y si el texto lo arma por él, se contradice.
- **Un molde de entrada por capítulo.** *la conoció por X antes que por la cara*, «Llamó…», «al lado de la regla»: la segunda vez se nota como fórmula. Cada personaje que entra llega con un detalle distinto.

ANCLAS: 5=5 ref=8
PUNTAJES: prosa=5
VEREDICTO: VUELVE
