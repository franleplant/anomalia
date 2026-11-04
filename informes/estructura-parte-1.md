# Estructura de la Parte Uno (texto): prólogo y cap-01 a cap-07, con sus epígrafes

Editor estructural. Leí completos `capitulos/cap-00.md` a `cap-07.md` y `epigrafes/parte-1.md`, en el orden de `escaleta/orden.md`. Además: `biblia/nucleo.md`, `escaleta/plan-general.md` (Parte Uno, escalada, epígrafes, reglas, arcos), `escaleta/estado-hilos.md`, `escaleta/relaciones.md` (R-01 a R-06), `ledger.md` (auditoría de la Parte Uno), `informes/tablero.md`, `metricas.md`, `bordes.md`, `siembras.md`, `repeticiones.md` y las respuestas del arquitecto a las fichas de esta Parte (`respuesta-fichas-parte-1.md` y `-2.md`). Para dos preguntas de lógica consulté `biblia/historia-secreta.md`, `revelaciones.md`, `facciones.md` y `personajes.md`.

No repito lo que el arquitecto ya decidió: que el lector vaya delante de Lucía con Kreimer (RV-05, «ceguera elegida») y que los cinco datos de cap-05 estén a la vista. Lo que discuto de cap-05 es la ejecución de una parte, no ese diseño.

`informes/siembras.md` da tres siembras perdidas en los epígrafes (P-020, P-123, P-131). Las tres frases están en `epigrafes/parte-1.md` («Source does not use the name. He does not need to.», «Army trucks have been on the lake road at night this month. Source does not mention them.», «Each came after trucks had moved on the roads of the south. I note it for the record, since no one has asked.»). El informe es anterior al commit que las restauró: hay que volver a correr `libro.py siembras`.

---

## 1. Diagnóstico

### 1.1 Curva de tensión

| cap | POV | tensión | pico |
|---|---|---|---|
| cap-00 | Javier, Tomás | 8 | la cámara de 1952: «Déjelo. Ese ya no está.» |
| cap-01 | Lucía | 5 | la tercera cifra, «22.41. 0,731» |
| cap-02 | Pedro | 4 | «Usted estaba de guardia.», leída por Rosa |
| cap-03 | Lucía | 5 | el cuarto cuadrado en la cara de S-114 |
| cap-04 | Pedro | 6 | «Dijo: El chico guardó la astilla.», con la astilla en la mesa |
| cap-05 | Lucía | 8 | la acusación a Gastón, con los cinco datos en el teléfono |
| cap-06 | Tomás | 5 | el motor sin luces al pie de la ladera |
| cap-07 | Pedro | 7 | el sedán enfrente y ella que levanta la vista |

- **Meseta de tres capítulos (cap-01 a cap-03, entre 4 y 5) después de un prólogo en 8.** Es la única de la Parte. Cada capítulo cierra con gancho, así que no se cae, pero son unas 12.800 palabras de procedimiento: el laboratorio de cap-01, la mañana de Pedro en cap-02 y el corte de cap-03. El tramo más bajo es la escena 1 de cap-02: unas 1.200 palabras de café, pastillas, el aviso y la receta del caldo antes de que aparezca Rosa. Lo que esa escena tiene que dar (el corazón, la plata, la soledad, la olla de la madre) entra en la mitad. «Su madre había hecho el caldo con repollo blanco toda la vida.» abre un párrafo de receta que el capítulo no necesita. Además, cap-04 y cap-07 vuelven al caldo.
- La subida de cap-04 a cap-05 y la bajada a cap-06 están bien medidas. Cap-06 es una amenaza quieta entre la humillación pública y el encuentro, y el cierre de la Parte (7) queda dos puntos arriba del capítulo anterior.
- **Apuesta nueva.** La Parte deja tres apuestas: el nombre de Lucía, entender al padre antes de que muera y el silencio que mantiene vivo a Tomás. Las tres se ven en página. Para Lucía, la pérdida es irreversible: «LA FÍSICA DE LOS MARCIANOS».

### 1.2 Hilos y puntos de vista

La alternancia Lucía/Pedro funciona, y Tomás entra en cap-06 en el momento justo. Hay un hilo que se enfría para el lector sin que la página lo note: **H-08, la cortina de Hitler**. Los epígrafes la desarman antes de que la Parte Dos la abra. Cap-00 muestra que lo que el camión subió a la cordillera fue un cajón. El epígrafe de cap-01 convierte ese cajón en «a high personage». El de cap-07 cierra con «We were looking for a man.». Cuando Iriarte y Necochea (cap-12) persigan a Hitler, el lector va a saber que es humo. Así la Parte Uno entrega dos pistas falsas ya resueltas para el lector: Kreimer y Hitler. Se puede, pero esas escenas tienen que escribirse como ironía y no como intriga (ver Lecciones).

### 1.3 Arcos y relaciones

- **R-01 (Lucía y Pedro).** Pasa de desconocidos a «desconfianza» sin una palabra entre los dos. Para eso usa tres objetos: el correo, la foto con regla y el sobre. Está ganado.
- **R-03 (Pedro y Javier).** Sube en los tres capítulos de Pedro. La mano abierta sobre el pañuelo y «Eso es mío» están ganados en escena.
- **R-05 (Lucía y Kreimer).** Cap-01, cap-03 y cap-05. El maestro que trae facturas y no las come está bien sostenido.
- **R-11 (Lucía y Gastón).** La broma de cap-03 («Avisale a la tele») vuelve como arma en cap-05. Es el mejor eco de la Parte.
- **R-04 (Lucía y Susana).** Dos beats con la misma frase cortada: «Tu padre también».
- **R-06 (Pedro y Olaciregui).** Dos llamadas «para saludar». La segunda recibe la mentira.

Ninguna relación cambia por un discurso.

### 1.4 Agencia

| giro | quién lo causa |
|---|---|
| H-41 retirada (cap-01) | Kreimer, provocado por Lucía: «Lo pedí ayer, cuando vi que la numeraste.» |
| la cifra (cap-01) | Lucía |
| Zubiría en *La Sonda* (cap-02) | Malena, con el dato de Olaciregui; Pedro decide abrir la caja |
| la sesión de las 03:12 (cap-03) | Kreimer, provocado por la medición de Lucía |
| el recibo y la astilla (cap-04) | Pedro |
| «No está disponible» y la llamada (cap-04) | provocados por el pedido de Pedro |
| la filtración (cap-05) | Kreimer, provocada por el envío de Lucía |
| el visitante que no viene (cap-06) | la Custodia; Tomás no lo provoca |
| el viaje y el encuentro (cap-07) | Pedro |

Hay un solo giro de antagonista sin provocación de un protagonista: el de cap-06. Dentro de la regla.

### 1.5 Tema

Cada personaje principal toma su decisión ante la pregunta de `nucleo.md`, y cada decisión tiene un costo:
- **Lucía:** firma la entrega de H-41 al lado de Kreimer, apoya la jarra sobre el nombre y acusa a Gastón.
- **Pedro:** borra el mensaje letra por letra, pide el legajo por la vía de la institución, le miente a su mentor y se queda en la vereda.
- **Tomás:** escribe la carta y no la manda.
- **Javier:** habla sin permiso.

La promesa de la contratapa (*él pone sobre la mesa de un café… una astilla gris que está tibia*) queda en la puerta de cap-08. Para una Parte que se llama «Promesa», es el borde correcto.

### 1.6 Revelaciones y promesas

- **Las pistas que vuelven del prólogo** («Usted estaba de guardia», «Ana Levín, Breslau», «El chico guardó la astilla», «*Nicht ansehen*») son justas y no se subrayan. La narración nunca dice «como en 1945». Es la técnica más fuerte de la Parte.
- **La bitácora (PF-03) se sostiene con justicia.** «Cerró la puerta de hierro de la estufa con el atizador y se quedó con el atizador en la mano.» y «Dejó el piolín como estaba.» bastan para el lector atento.
- **Dos detalles prometen y nadie los paga.** El primero son las cajas: «Las cajas eran trescientas cuatro, según su cuenta del viernes; trescientas, según el remito del depósito de Buenos Aires». En una novela de archivos con huecos, cuatro cajas de más son una promesa, y la frase está en la voz-ancla, así que el lector la lee como importante. El segundo es el técnico que corta el teléfono y esconde «una carpeta celeste» («Él acomodó una carpeta celeste que tenía al lado del contador, la cerró y la puso debajo de otra»). Las dos están en «Siembras en página sin fila» del ledger, sin pago.
- **Cap-05, los cinco datos.** Están a la vista por diseño. Uno de ellos lo suma la narración y no Lucía: «que le había gestionado Kreimer el año en que empezó el doctorado, con una contraseña que nunca había cambiado; el martes tampoco.» Ese «el martes tampoco» es justo porque Lucía es su sujeto. Lo dejo.

### 1.7 Reglas del objeto

En el prólogo se muestran R1, R2, R4, R5, R6, R7, R13 y R17. En cap-04 aparece el minuto de Pedro, y en cap-06 los once minutos de Tomás (R15). Ninguna regla resuelve nada en la Parte. La bola de Huemul quieta «a un palmo, quieta en el aire» es quietud y no levitación: cae cuando el doctor levanta la mano. Respeta «nunca levanta». Lo que se ve, el lector lo entiende sin que nadie lo explique.

### 1.8 Escenas, aperturas y cierres

- **Aperturas.** Acción, imagen quieta, diálogo, salto de tiempo, documento, imagen quieta, acción. No se repiten seguidas y ninguna pasa del 40 %.
- **Cierres.** `bordes.md` los cuenta a todos como «narración», que no dice nada. Leídos, tienen dos problemas.
  1. **Cap-03 y cap-04 no terminan en el gancho: terminan en guardar un objeto.** Cap-03 tiene el gancho en «un cuarto cuadrado, más oscuro que la cara, con el mismo borde limpio que los suyos.», y después vienen dos párrafos de pendrive, cajita, cajón y cierre: «Descolgó la campera del perchero, metió el pendrive y la llave del cajón en el bolsillo de adentro, junto a la otra, y subió el cierre.» Cap-04 tiene el gancho en la llamada de Rosa («—Que los vea de día —dijo Rosa—. De noche no.»), y después viene «Cortó. Pedro juntó las cuatro puntas del pañuelo sobre la astilla, las ató y lo metió en el bolsillo del saco». Con el cajón de cap-03, el pañuelo de cap-04, la carpeta sin nombre de cap-05 y el cajón de la cómoda de cap-06, el gesto de guardar cierra cuatro capítulos seguidos. Al de cap-05 y al de cap-06 los sostiene una decisión. A los otros dos, no.
  2. **Cap-06 y cap-07 cierran los dos en la mirada.** Cap-06 termina en «apagó la luz de la cocina, para que no lo vieran mirar»; cap-07, en «Lo estaba mirando.». Son dos capítulos seguidos con el mismo cierre, y es la última línea de la Parte. El plan pedía cerrar cap-07 en dato. El dato está escrito, pero quedó en el medio: «Recién en ese momento, con ella quieta en el cordón y la claridad en la foto, a Pedro se le ocurrió que había firmado los dos.»
- **Estructuras repetidas en los capítulos de Pedro.** Los tres empiezan con la misma rutina:
  - cap-02: «a las cuatro de la mañana», el café, el puerto;
  - cap-04: «El sábado se despertó a las cuatro, hizo el café y miró el puerto hasta que hubo luz, y a las ocho tomó la pastilla»;
  - cap-07: «A las cuatro estaba despierto. Hizo café y miró el puerto hasta las ocho».

  Cap-02 y cap-04 repiten además la escena del office: «Del perchero de atrás descolgó una cartera de cuero sintético […] y sacó un cuaderno escolar de tapa azul» y, en cap-04, «descolgó la cartera, sacó el cuaderno de tapa azul y lo abrió en marzo sin buscar». También repiten el par de llamadas nocturnas: Olaciregui y Rosa en cap-04, Malena y Olaciregui en cap-07. La rutina como guardia es intencional. La tercera vez ya es un tic, y cap-07 es justo el capítulo en que Pedro rompe la rutina.

### 1.9 Repeticiones entre capítulos

- **El bolsillo de adentro.** Nueve veces en cap-03, cap-04, cap-05 y cap-07. El cierre de la campera de Lucía sube tres veces y el bolsillo de Pedro «del lado del pecho» aparece dos. Los dos protagonistas comparten el mismo ritual, y el paralelo ya está dicho con la mitad.
- **El pañuelo atado por las cuatro puntas.** Cuatro veces, en cap-04 y cap-07.
- **La palma abierta que aprieta hacia abajo.** Tres veces en cap-07, saturada según la foto de continuidad.
- **La ladera o los cerros con luz arriba.** Cap-00, tres veces en cap-06 y cap-07.
- **La hora anotada.** Es la columna del libro, pero en la Parte Uno casi toda escena termina en una hora escrita: cap-01 (17.40, 22.41), cap-02 y cap-04 (Rosa), cap-05 (más de diez horas en el margen) y cap-07 (la libreta y la firma del hotel). Corre el riesgo de volverse el botón por defecto de las escenas (Lecciones, 4).

### 1.10 Epígrafes

Cuentan su segunda historia, y la cuentan bien. MARINO convierte un cajón en un hombre:
- en cap-01, «put ashore from a submarine»;
- en cap-02, el bote de goma con un equipo que la policía no vio, que el lector vio en la caleta;
- en cap-05, «los muebles del Führer».

El agregado nota que los avisos llegan después de los camiones, y la sede le cierra el caso. La hoja que falta («page 6 not included») y Lüderitzbucht son pistas limpias.

Un solo exceso: la tesis se dice dos veces. «Source does not mention them.» (cap-05) ya le muestra al lector el patrón que cap-07 enuncia con «I note it for the record, since no one has asked.». Con una sola alcanza, y la de cap-07 es mejor porque es la del final.

### 1.11 Comienzo y final

- **El comienzo.** «A los centinelas los habían puesto de espaldas al mar.» es la imagen madre del libro y abre la Parte. «Primero el sello, sin regla.» abre la Parte Uno en método.
- **El final.** Es el encuentro sin palabras, y es el borde correcto. Dos cosas lo debilitan: la última línea repite el cierre de cap-06 (1.8) y le quita a la Parte el dato que la carga hacia cap-08.

### 1.12 Extensión

Ningún capítulo pasa del 130 %. La Parte (cap-01 a cap-07) tiene 32.400 palabras contra 34.500 de objetivo, y el prólogo está en 97 %. No hace falta cortar por extensión. Los cortes que propongo (unas 900 palabras en total) son de ritmo, y esas palabras no tienen que volver.

### 1.13 Agujeros

1. **Lucía ve el borrador abierto en la compartida y se va.** Cap-05: «en la pantalla seguía abierto el borrador, en la página de la figura 3. Agarró el termo y salió». Es el día siguiente de que descubrió una sesión ajena con su usuario y guardó la muestra bajo llave. La física que fotografía un lacre tres veces deja su trabajo más delicado abierto en la máquina que, como ella misma dice, «no cerraba nadie», y lo ve, y sigue de largo. Que lo haya dejado abierto a las ocho y media, después de una noche sin dormir, es humano. Que lo vea y no lo cierre parece una decisión del autor para armar PF-02. Además debilita la «ceguera elegida»: si Lucía deja el borrador a la vista de cualquiera, sospechar de Gastón deja de ser una elección y pasa a ser lo razonable. Lo que la página tiene que mostrar es que elige.
2. **«Rosa no le había dicho nunca don.» (cap-07) contradice cap-04.** Ahí Rosa dice «—Hay más, don Pedro.» y, por teléfono, «Está agitado desde ayer, don Pedro.». Es el B-1 vigente de la foto de cap-07 y sigue en el texto cerrado. Lo nota cualquier lector, y está en el último capítulo de la Parte.

### 1.14 Preguntas obvias

1. **¿Cómo lo encontraron en Neuquén?** Pedro le mintió a Olaciregui (Punta Alta). Sirvió en inteligencia naval y en cap-04 aprendió que un pedido escrito llega a Buenos Aires antes de la noche. En Piedra del Águila razona sobre el correo («la casilla de una física bajo revisión la leía la revisión») y nunca se pregunta cómo dio con él un auto a mil kilómetros de donde dijo que iba. Las vías posibles son dos, y las dos están en su bolsillo y en su capítulo: el teléfono, y Malena, ahijada de Olaciregui, la única a la que le dijo «—¿A Bariloche?» «—Sí.». Que un oficial de inteligencia no haga esa cuenta lo achica en el capítulo en que más tiene que crecer, y se pierde la mejor sospecha que la Parte le puede dar a R-02.
2. **¿Por qué Zubiría dejó la astilla en manos de un marinero de dieciocho años?** El hombre que en 1952 mata a dos testigos pregunta al alba «—¿El chico guardó la astilla?», oye «—Sí, señor.» y no hace nada. La historia secreta tiene la respuesta (*para que Javier crea que la guardó él y la cuide callado*; en 1970, *prefiere a un testigo confiable con una astilla dormida*). Ninguna ficha de la Parte Uno la pone en página, y el lector se lleva la pregunta desde el prólogo. Además, `estado-hilos.md` (A-9) dice que la Custodia «se entera de la astilla» por Ibarra en cap-09, y según `historia-secreta.md` la Custodia sabe de la astilla desde 1970. Lo que se entera en cap-09 es que Pedro la sacó de la caja.

### 1.15 Motivaciones

- **Lucía.** No cambia la contraseña, no denuncia la sesión de las 03:12 y le dice a Kreimer «—No lo vio nadie.». Las tres cosas se leen como elección (callar para no tener que saber) gracias a «escribió la actual en el primer casillero y cerró la ventana.». Está bien así.
- **Pedro.** El lunes 27 ya sabe que lo vigilan, y el viernes firma el correo con el grado y su teléfono. Lo cubre «Por eso el correo del viernes no lo nombraba». Está bien.
- **Tomás.** Escribe y no manda. Está bien.

### 1.16 Antagonistas

- **Kreimer.** No explica nada, y su «—No me cuentes el final, querida.» es el mejor momento de ironía de la Parte.
- **Olaciregui.** Amenaza con buenos modales. El cierre de la llamada de cap-07 («—Andá tranquilo —lo cortó Olaciregui—») le da la cara justa.
- **La Custodia.** Es pasiva a propósito: sigue y no toca. La pasividad necesita que Pedro la registre como pregunta (1.14.1). Si no, el lector la lee como la de un antagonista que no hace nada.
- **Casualidades.** S-114 sale de un azar inicial y la historia secreta lo justifica: el polvo pegado a las muestras de Richter. Hollis en la panadería no ayuda a nadie. No hay victorias gratis.

### 1.17 Volcados de investigación

Ninguno puro. El laboratorio de cap-01 y el corte de cap-03 tienen un deseo detrás: matar la cifra en un caso, quedarse con más grano en el otro. La recalibración de cap-01 y la sesión «servicio» de febrero son las piezas más prescindibles del tramo, pero cap-05 las cobra en la lista de objeciones, así que no las corto.

### 1.18 Previsibilidad

- **Kreimer topo.** El lector lo sabe en cap-03 y lo confirma en cap-05, por diseño.
- **Hitler.** Muerto para el lector en el epígrafe de cap-07 (1.2).
- **El sitio del núcleo.** El lector lo conoce desde cap-00, y cap-06 lo pone enfrente de Tomás.
- **Lo que el lector no sabe al cerrar la Parte:** qué es el objeto, de quién es la lancha y qué busca el caballero de Inalco. Son pocas preguntas abiertas para el lector: la Parte vive casi entera de la ironía dramática, y la Parte Dos tiene que abrir preguntas que el lector no pueda contestar antes que los protagonistas (RV-01 lo hace para Lucía, no para el lector).

### 1.19 Verosimilitud institucional

- La orden de retiro con la firma de la gerencia del día anterior y sin casilla de mediciones es justa: muestra el procedimiento y su hueco.
- El «No se numera, capitán. Es una consulta.» de la biblioteca de la Base es exacto.
- La revisión de la CNEA anunciada el mismo día y el precinto a las cinco son rápidos, pero se leen como preparados, que es lo que son.
- Que un instrumento quede abierto para una investigadora acusada de manipular datos solo es creíble porque lo arregla Kreimer, y la página lo dice.

---

## 2. Plan de revisión

### ALTA

**ALTA-1. Cap-05, escena 1 (fin): Lucía no vuelve a ver el borrador abierto.**
- **Qué cambiar.** Cortar la vuelta a la sala por el termo, de «Lucía no volvió a su oficina.» a «la puerta se cerró sola detrás de ella, con el golpe blando del brazo hidráulico». El termo puede quedar olvidado en el piso de la sala, sin que ella vuelva. El borrador sigue abierto desde las ocho y media porque ella subió sin dormir a corregir el PDF, y eso ya está en página: «La silla de la compartida estaba corrida hacia atrás, como la había dejado al levantarse» pasa a la mañana, una línea antes de exportar.
- **Por qué.** La protagonista no puede ver el agujero y dejarlo abierto el día después de descubrir una intrusión. Así, Gastón con el borrador en la pantalla sigue siendo «un hecho» (PF-02) y la elección de Lucía sigue siendo de ella.
- **Qué cuesta.** Saca unas 90 palabras y la imagen de la silla corrida. Agrega una línea.

**ALTA-2. Cap-07, escena 3 (Piedra del Águila): Pedro se pregunta cómo lo encontraron. → arquitecto.**
- **Qué cambiar.** Después de «Lo seguían a él.», dos líneas de oficial. A Olaciregui le dijo Punta Alta. Bariloche lo sabían Malena, el cardiólogo y el teléfono que lleva en el bolsillo. Elige creer que es el teléfono, no lo apaga (que no sepan que él sabe) y no termina de descartar a su hija.
- **Por qué.** Es la pregunta obvia de 1.14.1, y la respuesta de la biblia (Valeria sigue la ubicación) solo sirve si el protagonista la piensa. Además siembra para cap-11 una sospecha de Malena que R-02 puede usar en «Una fuente».
- **Qué cuesta.** Unas 60 palabras. Toca `facciones.md` §6.2 (que Pedro lo sepa no cambia lo que hace Valeria) y la fila de cap-11 en `relaciones.md`. Ninguna escena nueva.

**ALTA-3. Cap-07, escena 1: «Rosa no le había dicho nunca don.»**
- **Qué cambiar.** Pasa a *Delante de su padre, Rosa no le había dicho nunca don.* (la propuesta de B-1), o se corta la frase.
- **Por qué.** Hoy contradice dos líneas de cap-04, y el error está en el capítulo que cierra la Parte.
- **Qué cuesta.** Tres palabras.

### MEDIA

**MEDIA-1. Cap-02, escena 1: recortar la mañana a la mitad.**
- **Qué cambiar.** Sacar el párrafo de la receta, desde «Su madre había hecho el caldo con repollo blanco toda la vida.» hasta «Volvió a probar.», que queda en una línea: el caldo en la olla de la madre, sin grelos. Comprimir las lanchas amarillas y la niebla en un solo párrafo. Quedan las pastillas, el aviso, el pulso, la foto de Silvia y la decisión de pagar con la tarjeta.
- **Por qué.** Rompe la meseta de cap-01 a cap-03: Rosa llega antes. El caldo vuelve en cap-04 y en cap-07, y `repeticiones.md` lo marca ⚠ en cap-02.
- **Qué cuesta.** Saca unas 450 palabras. Cap-02 queda en 3.700 (86 %), dentro de lo que el tablero tolera.

**MEDIA-2. Cap-03 y cap-04: terminar en el gancho.**
- **Cap-03.** Cerrar en el cuarto cuadrado, con la medición de 20 micrones como última línea, o como mucho en «Lo que no mostraba la cámara era cuánto había bajado; para eso hacía falta el perfilómetro.». El pendrive, la cajita y el cajón se cuentan en una línea en la apertura de cap-05, que ya los nombra («La cajita de la lámina estaba donde la había dejado el viernes»).
- **Cap-04.** Terminar en «—Que los vea de día —dijo Rosa—. De noche no.» o en «Cortó.». El pañuelo atado y el recibo en el pecho ya están en la apertura de cap-07.
- **Por qué.** El gesto de guardar cierra cuatro capítulos seguidos y en dos de ellos le quita el último golpe al gancho.
- **Qué cuesta.** Saca unas 200 palabras. No se pierde ningún dato: la foto de continuidad de cap-03 registra dónde quedan la cajita, el pendrive y la llave.

**MEDIA-3. Cap-07, escena 4: la última línea de la Parte en dato.**
- **Qué cambiar.** Mover al final el párrafo de «Zubiría ella tenía que conocerlo…», que termina en «a Pedro se le ocurrió que había firmado los dos.». Queda después de la mirada de ella y del sedán. La mirada sigue, pero ya no es la última palabra.
- **Por qué.** Cap-06 y cap-07 cierran los dos en la mirada (1.8). El plan pide dato, y ese dato (Freire testigo, P. Freire remitente) es el que carga el café de cap-08.
- **Qué cuesta.** Nada en palabras. Pierde «Lo estaba mirando.» como última línea.

**MEDIA-4. → arquitecto: la astilla que Zubiría dejó.**
- **Qué cambiar.** Una ficha posterior tiene que pagar en página por qué Zubiría preguntó por la astilla y la dejó, con una línea en el archivo de cap-18 junto a «J. Freire. Testigo. Confiable.» o en lo que cap-26 lee de H-41. En `estado-hilos.md` y en `facciones.md`, A-9 pasa de *la Custodia se entera de la astilla por Ibarra* a *la Custodia se entera por Ibarra de que Pedro la sacó de la caja*: sabe que existe desde 1970.
- **Por qué.** Es la pregunta obvia de 1.14.2, la siembra el prólogo y ninguna ficha la contesta.
- **Qué cuesta.** Una línea en una ficha y una corrección en la biblia.

**MEDIA-5. Cap-07: romper la rutina de las cuatro.**
- **Qué cambiar.** El lunes de la salida, Pedro no mira el puerto. Por ejemplo, hace el café y lo toma de pie, con el bolso, de espaldas a la ventana. O se corta «Hizo café y miró el puerto hasta las ocho».
- **Por qué.** Es la tercera vez que la rutina aparece en tres capítulos (1.8), y este es el capítulo en que Pedro desobedece. Que la guardia de las cuatro se interrumpa justo ahí es un beat que hoy no está.
- **Qué cuesta.** Una línea cambiada.

### BAJA

**BAJA-1. → arquitecto: las trescientas cuatro cajas y la carpeta celeste.**
- **Qué cambiar.** O se pagan o se apagan. El pago más barato es que el acta del allanamiento (cap-10), la que no lista H-41, cuente «trescientas tres». La carpeta celeste puede ser el legajo de H-41 que el técnico ya tenía (cap-10 o cap-25, una línea). Si no se pagan, en cap-01 Lucía da la cuenta por buena, «trescientas cuatro», sin el contrapunto del remito, y el técnico no esconde nada.
- **Qué cuesta.** Una línea en cap-10, o dos cortes en cap-01. La frase de las cajas es voz-ancla: si se apaga, se cambia también en `voz-ancla.md`.

**BAJA-2. Epígrafe de cap-05: sacar «Source does not mention them.» → arquitecto (ledger, P-123).**
- **Qué cambiar.** El memo sigue con los camiones («Army trucks have been on the lake road at night this month.») sin el comentario. Teague deja la observación para el memo final.
- **Por qué.** La tesis se dice una sola vez, al cierre (1.10).
- **Qué cuesta.** Seis palabras. El ancla de P-123 se corta a la primera oración.

**BAJA-3. Cap-05 y cap-07: la mitad de los bolsillos.**
- **Qué cambiar.** En cap-05, el cierre de la campera se sube y se baja tres veces: dejar una. En cap-07, «el bolsillo de afuera del saco» aparece cuatro veces: dejar dos. Sale además el «del lado del pecho» de cap-04 si MEDIA-2 no lo saca ya.
- **Qué cuesta.** Unas 60 palabras.

**BAJA-4. Cap-07, escena 2: una de las dos llamadas nocturnas más corta.**
- **Qué cambiar.** La de Olaciregui tiene que quedar entera porque recibe la mentira. Lo que se repite de cap-04 es la apertura «¿Cómo está tu viejito?»: que esta vez empiece por el portaaviones.
- **Qué cuesta.** Dos líneas cambiadas.

---

## 3. Lecciones de oficio

1. **La pista que vuelve no se señala.** Cuando una frase del prólogo vuelve en boca de Javier, la narración no dice de dónde viene. Rosa lee «Usted estaba de guardia.» con la voz de los medicamentos, y el lector hace solo el viaje a 1945. En la Parte Dos («Wer einen Mann sucht…», la isla con niebla), lo mismo: ni «como en la playa», ni un personaje que lo note.
2. **El último golpe es la última línea.** Cap-01 termina en la cifra y en «Lucía no la apagó.»: nada después. Cuando un capítulo tiene gancho, lo que el personaje guarda, ata o cierra va antes del gancho o en la apertura del siguiente.
3. **Respiro dentro de la escena más cargada.** En cap-05, «Juan Mul» se mira tres veces antes de la acusación, y la tercera vez Lucía ya no se ríe. La risa compartida es la que hace doler el «Eso dijiste». Para la Parte Dos: el respiro va pegado al golpe, no en otra escena.
4. **La hora anotada es un arma.** Funciona cuando una sola hora decide algo, como «15.20 Gastón», «la única que tenía un nombre al lado». Si cada escena termina con una hora en un margen, deja de pesar. Una por capítulo que cambie algo, y las demás dentro del texto.
5. **Abrir con la frase del otro que plantea el problema.** «—Medilo en otro laboratorio.» abre cap-03 con el consejo del maestro que es a la vez la trampa, y el resto del capítulo es la respuesta de Lucía. Sirve para cualquier capítulo que empiece con un personaje que no es el del punto de vista.
6. **Cuando el lector va adelante, escribir para lo que él sabe.** En el bar, Kreimer dice «—No me cuentes el final, querida.», y el lector, que ya sospecha, oye las dos cosas que dice. Con Hitler pasa lo mismo desde el epígrafe de cap-07. En la Parte Dos, la pista de Hitler (Iriarte, Necochea) tiene que escribirse con el lector sabiendo que es humo: comedia y costo, no intriga.
7. **La decisión como gesto, una sola vez por forma.** Pedro borra el mensaje letra por letra (cap-02) y Lucía crea una carpeta sin nombre (cap-05): los dos gestos son buenos y riman. La Parte Dos tiene que buscar otra forma para la próxima decisión de callar, no un tercer borrar o archivar.

---

GRAVES: 3
