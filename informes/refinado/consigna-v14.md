# Consigna: vuelta 14, la investigación se cuenta como relato (escritor, 2026-12-13)

Sos el escritor de *Anomalía* (rol en `.claude/agents/escritor.md`). Fran leyó el libro y dice que las escenas de investigación son insoportables. Esta vuelta arregla eso en todo el libro.

## Qué dijo Fran
Leé la sección del 2026-12-13 en `informes/notas-de-fran.md`, entera. En resumen: «es increíblemente aburrido escuchar a gente sentada en una mesa haciendo burocracia y papelerío». Pedro abre un papelito, lo lleva para acá, la otra le muestra otro papelito; columnas, planillas, márgenes, dobleces. El proceso es largo y muchas veces no queda claro qué se logró. Lo que Fran quiere: «están investigando varios papeles, uno de Pedro, otro de acá, otro de allá, y se llega a una conclusión o a un misterio más grande». Y sobre todo: **«no es un acto de cortar, es un acto de reescribir»**, sin que quede robótico.

El problema no es de frases. Las reglas contra el micro-detalle ya estaban en `biblia/estilo.md` (2.4 y 3.4) y las vueltas anteriores las aplicaron frase por frase: sacaron un gesto acá y otro allá, y la escena siguió armada sobre las manos y los papeles. Ahora hay que **volver a armar cada escena de investigación alrededor de lo que descubre**.

## Qué leer, y nada más
1. `biblia/voz-ancla.md` y `biblia/referencias-humanas.md`. Borges cuenta una investigación como un relato de descubrimiento («La muerte y la brújula», «Tema del traidor y del héroe»): una pista, lo que significa, la pista siguiente, y la trampa al final. Nadie ordena fotocopias. Sanderson: cada revelación cambia lo que el lector cree, y se siente como un golpe.
2. `biblia/estilo.md` 3.4, la viñeta «La investigación se cuenta como relato», y 2.4.
3. «Lo que piden» de cada fecha en `informes/notas-de-fran.md` (pedidos 1 a 13).
4. **El libro entero en resumen:** todos los `resumenes/cap-*.md`, en el orden de `escaleta/orden.md`. Así sabés qué de cada papel se paga después y qué no.
5. **Los vecinos enteros:** el capítulo anterior y el siguiente en `capitulos/`.
6. El capítulo, en la versión indicada, dos veces: una como lector y otra para trabajar.

## Lo que salió mal en el piloto (léelo: no lo repitas)
El primer intento sobre cap-26 y cap-28 fue un recorte prolijo: mismos párrafos, mismo orden, 5–10% menos palabras. Dos críticos independientes le dieron 6 sobre 10; el segundo intento, con esta consigna, subió a 7, y los ajustes de sus críticas ya están acá: «es un recorte bien hecho, no la escena rearmada». Las revelaciones siguieron llegando en el orden del legajo, todas del mismo tamaño; tres nexos de trama quedaron sin decir («MARINO es Zubiría», «el muchacho del farol es Javier», de quién es la fecha 9.2.45); la bomba de cap-28 (van a volar la galería con dos muertos adentro, antes de fin de mes) siguió enterrada en una subordinada; Lucía y Pedro no chocaron en toda la noche. **Si tu diff muestra los mismos párrafos en el mismo orden con menos palabras, fallaste.**

## Paso 1: el inventario (en el `-cambios.md`, antes de escribir)
Listá cada pasaje del capítulo en que alguien busca, lee, compara, copia, traduce, presenta, declara o guarda un papel o un registro (cuaderno, planilla, ficha, acta, foto, fotocopia, carpeta, caja, recibo, parte, *pendrive*, audio). Para cada uno, en una línea:
- **qué se descubre**, dicho como hecho de la historia («el navegante anotó que los marineros que miraban el cajón volvían con recuerdos ajenos»), no como manejo («Dekker lee la entrada del 27»);
- **qué cambia**: una pregunta nueva, una sospecha, un peligro, una decisión;
- **a quién le duele y qué hace**: qué personaje presente recibe el golpe y con qué acto o réplica responde. Si no le duele a nadie, no va en escena;
- **si se paga después** (resúmenes y grep en `ledger.md`).

## Paso 2: la jerarquía
- **Una revelación es el golpe del capítulo** (o de la escena larga): la que más le duele a alguien que está ahí. Escribí cuál es y por qué.
- **Dos o tres revelaciones más en escena, como mucho.** Las demás van en resumen narrado, con el verbo del resultado, ordenadas para que suban hacia el golpe. Seis golpes del mismo tamaño en una noche se anulan entre sí.
- **Un golpe por personaje.** Si el mismo personaje recibe varias revelaciones sobre lo mismo (Pedro y su padre: la bahía, la firma, el farol), una va en escena y las otras se acumulan en ella o van en resumen. El tope de dos o tres revelaciones en escena se cumple de verdad: en el piloto quedaron ocho.
- **El orden lo pone el descubrimiento, no el papel.** Borges no cuenta siete pistas en el orden del legajo: elige tres, y la última es la trampa. Podés reordenar dentro del capítulo para que la investigación suba.
- **Resumir es elegir, no apretar.** Un resumen lleva una fecha y un lugar por oración, dos como mucho. Comprimir el legajo entero en un párrafo («el 15, el 18, el 19, Huemul, el Brazo, Inalco») es papelerío ilegible. Y un resumen procesal no es una lista de documentos («tuvo en el acta A, B, C, D y E»): verbo del resultado y, como mucho, un objeto.
- **Al pasar a resumen, se conserva el beat en que alguien inteligente descubre algo** (la jueza que pesca que las fotos son del original y acorrala a Pedro). Lo procesal es el dictado, no la pregunta que acorrala.
- **Lo procesal (dictar medidas, entregar pruebas, firmar actas, quién presenta qué papel) va siempre en resumen narrado**: «En veinte minutos la jueza paró la obra, puso gendarmes en el portón y pidió buzos». En escena queda solo el giro (los buzos son de la Armada).

## Paso 3: los beats, antes y después
Para cada escena de investigación, escribí en el `-cambios.md` la lista de beats de la versión vieja y la de la nueva. **Tienen que ser distintas**: en orden, en modo (escena que pasa a resumen, resumen que pasa a escena) o en qué es el golpe. Escribí también la línea de investigación del capítulo: con qué pregunta arranca, cómo cambia con cada revelación y en qué conclusión o misterio mayor termina.

## Paso 4: escribir de cero
Las escenas de investigación y trámite se escriben **de cero, de una**, desde tu lista de beats nueva, con la voz ancla. No partas de las oraciones viejas para recortarlas: la versión vieja es la fuente de hechos y de anclas, no un texto a podar. El método: armá el capítulo nuevo completo y escribilo con Write sobre el archivo de la versión. Las escenas que no son de investigación ni de trámite y funcionan (en cap-26, Kreimer; en cap-28, Javier y Rosa) se copian tal cual, y solo se tocan sus costuras con lo nuevo.

Cómo se escribe cada escena de investigación:
- **Arranca con la pregunta y lo que está en juego**: qué buscan, por qué ahora, qué pasa si no lo encuentran o si alguien llega antes. El peligro de afuera (un teléfono que delata, una *pick-up*, un plazo) aprieta durante la escena, no solo cuando interrumpe.
- **Avanza de hallazgo en hallazgo**; cada uno cambia la pregunta o sube el peligro.
- **Cada revelación en escena termina en un acto o una réplica de alguien presente**: no en una mano quieta, no en una nota al margen, no en una frase del narrador.
- **El golpe tiene su propio beat**: nunca subordinado ni como respuesta a una pregunta de procedimiento. Una réplica sola, y alguien reacciona. Si hay un plazo, lo dice una persona en voz alta.
- **La conclusión se dice una vez, en voz alta.** Prohibido el «sin decirlo» para identidades y nexos de trama (quién es MARINO, quién es J. F., de quién es una fecha): una réplica corta de un personaje, con su voz. La economía es de palabras, no de información. Un lector a las 300 páginas no deduce una identidad de un cotejo de letra en media frase.
- **Los conflictos de la mesa entran en la investigación**: quién mintió, quién tradujo mal a sabiendas, quién guarda un papel que lo acusa. Una revelación tiene que chocar al menos una vez con el conflicto entre los personajes centrales del capítulo, y **el choque dura más de una réplica**: alguien se niega, y el acuerdo cuesta algo visible o queda a medias. El choque central no se traga («pensó, no lo dijo») salvo que ese silencio sea el golpe y el capítulo lo pague.
- **El peligro de afuera interrumpe un hallazgo y cuesta algo** (una hoja que queda sin leer, un orden que cambia), no llega cuando ya se dijo todo.
- **Después del golpe, nada de trámite**: lo que sigue a la revelación mayor de una escena es una decisión o un corte. La procedencia de los papeles, los sellos y quién presenta qué van antes del golpe o no van.
- **Sin apuntador.** Ninguna réplica cuya única función sea preguntar lo que el lector necesita («¿Y quién es X?») o glosar lo recién dicho («O sea que…»). El nexo lo dice quien lo descubre o a quien le duele, con su voz.
- **Los nexos, en boca de un personaje y con un solo atributo**: una identidad por réplica, el atributo que duele en esa escena, y el motivo del acto (por qué lo cubre) antes que el nombre. No como apostillas del narrador intercaladas en el diálogo.
- **El papel es el vehículo.** Del papel se ve en detalle **una sola cosa por escena**, la que es la prueba (la firma del padre, la birome roja). El resto, verbo de resultado.
- **Documentos transcriptos:** solo los que son la revelación misma, de dos o tres renglones como mucho. Nada que antes estaba narrado se mete adentro del bloque. Cuando la lectura de un texto produce el clímax emocional, el lector oye al menos una frase de lo que se lee (tomada de donde ya está establecida, sin inventar).
- **Fuera, como relleno:** pasar hojas de mano en mano, ponerlas en fila o por fecha, desdoblar y guardar, el bolsillo de adentro, columnas, planillas, renglones, márgenes, iniciales al margen, cuentas en servilleta, tiras de papel para marcar, guantes, «lo anotó», «lo copió como estaba».
- **Lo que el lector ya sabe** se nombra en media frase y no se vuelve a contar. Pero lo que depende de recordar un capítulo lejano (una sigla, un rótulo, un apodo) lleva su ancla en media frase.
- **Una noche entera de lectura se cuenta como una noche**: resumen que deja sentir las horas, y en escena los golpes.

Si el capítulo casi no tiene investigación ni trámite, tocá poco y decilo en el `-cambios.md`. Si tiene, un −5% con los mismos beats es un fallo.

## Paso 5: barrido final
Releé el capítulo entero, en voz alta, y buscá:
- **huérfanos**: objetos o personas que perdieron su presentación y siguen nombrados (una planilla que nadie sacó, un personaje que aparece de la nada en la mesa);
- **ecos rotos**: réplicas cortadas a las que otra le hace eco más adelante (en cap-26, «No personal» → «No son personal»);
- **costuras**: «dijo» sin sujeto, pronombres sin antecedente, una palabra con dos sentidos en el mismo párrafo («carga»), el mismo nombre en oraciones seguidas;
- **la geografía**: si una escena discute un lugar (boca, playa, portón), el lector lo vio antes en una frase.
- **restos sin función** de la versión vieja (una inicial al margen, un gesto que ya no lleva a nada);
- **la lista de rescate**: anotá en el `-cambios.md` las cinco mejores oraciones de las escenas viejas que reescribiste y qué pasó con cada una. Escribir de cero arregla la estructura y suele llevarse las frases que valían: si una sigue sirviendo, vuelve (en el piloto se perdieron «Tomás los midió con su reloj. Yo no me acuerdo de ninguno» y «Sumaba hombres, y faltaba el barco»).

## Dos ejemplos de este libro (pensamiento, no texto para copiar)
**cap-26, «La mesa larga».** La noche tiene más revelaciones de las que caben en escena: los operadores eran prisioneros (*Häftlinge*), mirar el casco cobra tiempo adentro de la Anomalía, los marineros volvían con recuerdos ajenos (el hilo blanco; la bahía de Lüderitz, que era del pasajero), el barco anduvo horas sin nadie al timón, MARINO escribía con la letra de Zubiría (la Marina le dio de comer a la embajada la historia de Hitler durante siete años: cada vez que el cajón se movía, alguien mandaba a buscar a un hombre a otra parte), la firma del vigía es la de Javier, el muchacho del farol que sostenía el cabo era Javier, la operadora 17 fue fusilada el día que dijo el Doktor y la lista de doce nombres. Hay que elegir: cuál es el golpe (el que le duele a Pedro, sentado ahí, con la constancia de 1997 entre él y Lucía; o la lista, que le duele a Dekker), cuáles dos o tres van en escena, y el resto en un resumen que haga sentir la noche. Lo que significa cada nexo lo dice alguien. Que Lucía y Pedro choquen. La *pick-up* y el teléfono en el horno aprietan.

**cap-28, «Boca arriba».** La banquina es una negociación: Pedro necesita que Medina tire doce años de carrera delante de un juez. La bomba es una sola y tiene su beat: hay una orden de volar la galería con lo que haya adentro (los dos alemanes de Tomás) o sacar el casco y hundirlo en el lago, antes de fin de mes. El plazo lo dice alguien. El inventario de quién trae qué papel es trámite. El cebo (le dejaron la astilla a Javier para ver a quién se la mostraba, y el que se la llevó fue Pedro) merece una oración clara y una reacción. En el juzgado, todo lo procesal en resumen; en escena, el giro de los buzos de la Armada (con la reacción de Pedro y Medina, que saben lo que significa) y Pedro declarando contra sí mismo, protegiendo a quien le prestó la llave y a su jefe del 97, con media frase que distinga a ese jefe de Kreimer, el que recibió. Que el lector oiga una frase de la hoja que Pedro le lee a su padre.

## Límites
- **Trama fija:** mismos hechos, mismo orden de revelaciones, mismo punto de vista, mismas fechas y nombres. Lo que saben los personajes y el lector al final del capítulo es lo mismo que antes. Podés reordenar dentro del capítulo si mejora la línea de investigación o el golpe, y podés convertir una escena en resumen o un resumen en escena.
- **Nada nuevo:** no inventes hechos, papeles, pistas ni conflictos que no estén en el capítulo o en la biblia. Lo que hacés es elegir, ordenar y contar mejor. Decir en voz alta un nexo que el capítulo ya implica (quién es MARINO) no es un hecho nuevo: es claridad.
- **Sin engorde:** el capítulo no puede terminar más largo que la versión de entrada más un 2%. En general, sacar el papelerío lo acorta; usá parte de ese espacio para que las revelaciones peguen.
- **Anclas:** cada oración de la columna `ancla` de `ledger.md` para este capítulo queda palabra por palabra. Antes de reescribir un pasaje, buscá sus oraciones con grep en `ledger.md`. Si un ancla es un gesto con papeles, se queda, y reescribís alrededor.
- **Remate:** la última oración del capítulo sigue siendo el golpe.
- Al terminar: `python3 herramientas/consulta.py siembras-version ID N`, sin pérdidas.

## Salida
En `borradores/<carpeta>/ID-vN-cambios.md`, una sección `## Vuelta 14 (la investigación como relato)` con:
- el inventario, la jerarquía (el golpe y las revelaciones en escena) y la línea de investigación;
- los beats antes y después de cada escena de investigación;
- un antes → después de uno o dos pasajes clave;
- el barrido final: qué huérfanos, ecos y costuras arreglaste;
- palabras antes → después.

Sin git.
