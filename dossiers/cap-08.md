# Dossier cap-08 — El café y la mesa

Ficha: `escaleta/parte-2/cap-08.md`. Fecha: 2026-11-04.
Parte de la investigación de fondo y de los dossiers anteriores y no los repite: **[FIS]** = `investigacion/fisica.md`; **[PAT]** = `investigacion/patagonia-hoy.md`; **[D01]**, **[D03]**, **[D05]**, **[D07]** = `dossiers/cap-01.md`, `cap-03.md`, `cap-05.md`, `cap-07.md`. Cuando un dato ya está ahí, se cita la sección y no se copia.

Convención: **HECHO** lleva fuente y nivel: (1) documento primario u oficial, (2) académico, (3) prensa establecida, (4) lo demás. **NECESARIO** = lo piden los beats o la Exposición; **TEXTURA** = color opcional (el escritor usa uno o dos, no la lista). **CÁLCULO PROPIO** dice con qué se calculó. **NO VERIFICADO** = lo busqué y no lo encontré con fuente; no se usa como hecho. **PROPUESTA** = invención nueva que resuelve el arquitecto.

Días comprobados con Python: jueves 7 y viernes 8 de mayo de 2026.

---

## Antes de escribir: cinco problemas de la ficha

1. **Las horas del laboratorio no cierran con la sesión de las 22:40.** (resuelto: la ficha rediseñada adoptó la opción A, con la sesión el jueves 7 a las 22:40 y la vuelta a las 02:37; la medición pasó a cap-07) `decisiones/parte-2.md` y la ficha de cap-10 (el acta) fijan que la sesión del viernes 8 queda registrada a las **22:40**, con "muestra no inventariada". La ficha pone la escena 3 de 21:30 a 01:00 y la escena 4 de 01:00 a 02:30. Si Lucía vuelve de la ausencia a la 01:00, la tocó a las **22:13** (01:00 menos 2 h 47 min): antes de abrir la sesión. Con la sesión a las 22:40, el bombeo de la precámara y una corrida corta (ver Respuesta 1) dan la cifra hacia las 23:30 o 23:45, y Lucía vuelve **hacia las 02:30 o 02:40**. `PROPUESTA` en INVENCIÓN NUESTRA (opción A): llegan a las 22:15, la sesión se abre a las 22:40, la mano a las 23:50 y Lucía vuelve a las 02:37; la escena 4 va de 02:37 a cerca de las 04:00. Solo cambian las horas de la ficha. Las horas del acta de cap-10 no se tocan.

2. **La astilla mide 7,2 cm, y no todos los portamuestras del TOF-SIMS la aceptan.** El portamuestras común de un TOF.SIMS de IONTOF es para piezas de alrededor de 1 cm. Imperial College da como máximo **6 × 5 cm** para su TOF.SIMS 5, y la astilla es más larga. Chalmers acepta piezas de hasta **10 × 8 × 2 cm** "using a special holder" (ver HECHO). Montarla "sin cortar" es posible si el CAB tiene un portamuestras grande (de los de "montaje de arriba", *top mount*) y si la astilla tiene menos de unos 2 cm de alto. Qué portamuestras tiene el CAB: NO VERIFICADO. En la página alcanza con una línea: "el portamuestras grande, el de las rocas". Así la pieza entra entera, en diagonal.

3. **En la calle Mitre no se puede estacionar.** (ya no aplica a la ficha rediseñada) Desde la obra de 2015 a 2017 es **semipeatonal**, con 20 km/h de máxima, reductores cada cien metros y bolardos que impiden estacionar. Solo hay dársenas para subir y bajar pasajeros, de **15 minutos como máximo y con el chofer al volante** (ver HECHO). Hay dos consecuencias para la ficha. (a) La pick-up "estacionada de culata frente al café" no puede estar sobre Mitre. Puede estar en la esquina, en una calle transversal que se vea desde la ventana, o en la dársena con alguien al volante (lo que la vuelve más rara, y más de Hollis). (b) Lucía no sube al auto de Pedro estacionado en Mitre: él para en la dársena con el motor en marcha. Que Kreimer "pase despacio" es lo normal en esa calle: nadie pasa rápido por Mitre.

4. **El viernes 8 fue la primera nevada del año en Bariloche.** Empezó como "una nevisca leve", se intensificó durante el día, cubrió de blanco los sectores altos y llegó al Centro Cívico. Para la noche se anunciaba cielo despejado y una caída fuerte, a "valores cercanos a los -7 °C" (ver HECHO). La ficha no menciona la nieve. Una vecina de Bariloche no ignora la primera nevada. La escena 2 (atardecer del viernes, Mitre y la Bustillo) tiene nieve en los cerros y restos en las banquinas, o aguanieve en el asfalto. La escena 4 tiene la helada fuerte que pide la ficha, con cielo despejado: la ficha está bien en eso, y la nieve del día la vuelve peor.

5. **La portería del Centro ve a los dos juntos.** El objetivo de la escena 2 es "llegar al Centro con Pedro sin que nadie los vea juntos", pero si llegan en el auto de Pedro, la guardia de acceso los ve, y él no tiene credencial. Que el CAB tenga guardias de acceso es HECHO (ver HECHO); cómo controlan de noche es NO VERIFICADO (ya lo era en [D03], Respuesta 3). Hay dos salidas en INVENCIÓN NUESTRA (`PROPUESTA`). Hay que elegir una, porque la portería puede ser un registro más, como la sesión de las 22:40.

---

## HECHO

### El TOF-SIMS y la astilla (escena 3; necesidad 1)

- **NECESARIO. El instrumento y la rutina ya están documentados.** Es un TOF.SIMS de IONTOF en el CAB desde 2019. Trabaja en ultra alto vacío y tiene precámara (*load lock*), haz de bismuto, cesio para el perfil y galio para cortes [FIS], [D01] "La sala del TOF-SIMS", [D03]. La cifra de S-114 es el cociente de espesores de las capas de ¹⁹¹Ir y ¹⁹³Ir, de **0,731, 0,729 y 0,731**, con un período de unos 24 nm. El promedio del fragmento da ¹⁹³Ir/¹⁹¹Ir = 1,37, contra 1,686 natural [D01], `PROPUESTA` aprobada, y `biblia/cronologia.md`.
- **NECESARIO. Tamaño de muestra.** Los datos de distintos laboratorios con equipos de IONTOF:
  - Imperial College, TOF.SIMS 5: "Sample size up to 6cm by 5cm" (https://imperial.ac.uk/materials/facilities/saf/iontof) (1, página institucional).
  - Chalmers: "Optimal size is ca 10 mm x 10 mm with a maximum thickness of 8 mm. Larger samples up to 10 cm x 8 cm x 2 cm can be loaded using a special holder." Pide además que la muestra sea compatible con alto vacío (https://www.chalmers.se/en/infrastructure/cii/resources/tof-sims-user-information/) (1).
  - UNSW, TOF.SIMS 5: lo preferido es "~11mm" de lado y "maximum height 5mm" (https://www.unsw.edu.au/research/facilities-and-infrastructure/find-an-instrument/SAL-instruments/iontof-tofsimss5) (1).
  - University of Washington: el instrumento de IONTOF "can handle a wide variety of sample sizes and shapes" (https://depts.washington.edu/nesacbio/tof-sims-sample-preparation/) (1).
  - CEITEC: una platina de montaje de arriba para piezas de hasta 100 × 50 mm (resultado de búsqueda; el PDF no se pudo leer) (1, NO VERIFICADO el texto).

  Conclusión: una astilla de 7,2 cm entra entera solo en un portamuestras grande, y si su alto no pasa de 1 o 2 cm. Ver el problema 2.
- **NECESARIO. Sin pulir se puede medir, pero peor.** Según la University of Washington, "General SIMS samples need to be flat surfaces" y "SIMS is very sensitive to topography changes" (misma URL) (1). Según el NPL, "surface topography can causes [sic] many unwanted artefacts in ToF-SIMS spectra and images": sombras de iones por distorsión del campo de extracción, menor resolución de masa, distorsión de imagen, pérdida de señal y problemas de compensación de carga en aislantes (J. L. S. Lee, I. S. Gilmore y M. P. Seah, "Quantitative Nanoscale Analysis of Surfaces with Topography using ToF-SIMS", AVS 54th International Symposium, 2007, https://www2.avs.org/symposium2007/Papers/Paper_AS-MoA4.html) (2). **Consecuencia (CÁLCULO PROPIO sobre [D01]):**
  - Para el perfil en profundidad, lo que importa es la planitud del pedacito que barre el cesio. El cráter de cap-01 tiene 20 µm de lado [D03]. Lucía busca con la cámara una cara lisa de fractura y hace el cráter ahí. Si el fondo es liso a esa escala, salen las capas de 24 nm. Si es rugoso, salen borroneadas.
  - Plan B: el cociente promedio ¹⁹³Ir/¹⁹¹Ir de la superficie (**1,37**, el inverso de 0,73) sale del espectro sin perfil, aunque la superficie sea mala. Es la misma cifra leída por otro lado. Si el escritor quiere que la cifra aparezca "por cuarta vez" sin depender de la planitud, este es el camino seguro.
- **NECESARIO. Conductora o aislante.** Imperial lista una "Flood gun charge compensation for insulating samples" (misma URL) (1). Un cañón de electrones de baja energía compensa la carga de las muestras aislantes. La composición de la astilla no está fijada (`sistema.md`: "gris oscuro, mate"). Si es metálica, no hace falta el cañón. Si no lo es, Lucía lo prende. Las dos cosas son verosímiles. Que la página no decida.
- **TEXTURA. Lo primero que da la superficie es la mano.** Lo primero que se lee en una pieza manoseada es contaminación: hidrocarburos, sodio y potasio de los dedos, siliconas. La University of Washington lista como fuentes de silicona "Non-approved gloves, glass-fitting-grease, dirty desiccators, hair, hand lotion" y pide usar "only polyethylene gloves" y pinzas limpias (misma URL) (1). Los laboratorios no se ponen de acuerdo sobre los guantes de nitrilo (resultados de búsqueda: Nottingham los prohíbe; Kore los acepta) (1, 4). Antes del perfil, una pasada de cesio limpia la superficie. El primer segundo del espectro es el pañuelo, el bolsillo y las manos de dos hombres: no hace falta decirlo.
- **Tiempo de bombeo de la precámara del CAB: NO VERIFICADO.** No encontré el dato para IONTOF. Un procedimiento de NCSU para su TOF-SIMS dice solo "Click Start to pump down the loadlock chamber", sin tiempo (resultado de búsqueda; el PDF ya no abre). En cap-01 la precámara tardó de 20:20 a 21:10 porque la resina desgasa ([D03], problema 4). Sin resina, una pieza limpia y seca debería bombear más rápido: entre 15 y 30 minutos es verosímil (CÁLCULO PROPIO, sin fuente). Una superficie rugosa, porosa o grasienta tarda más.

### La termocupla y el vaso de agua (escena 3; necesidades 2 y 4) (la termocupla ya no aplica a la ficha rediseñada; el vaso de agua sirve para el termo de Pedro en cap-07)

- **NECESARIO. Precisión.** Una termocupla tipo K tiene una tolerancia estándar de ±2,2 °C (o ±0,75 %, lo que sea mayor) y "límites especiales" de ±1,1 °C (o ±0,4 %) (tabla "Published in ASTM E230" reproducida en el catálogo de Pyromation, https://pyromation.com/Catalog/gen07.pdf, abierto en la auditoría: tipo K, de 0 a 293 °C, "± 2.2 °C", y de 0 a 275 °C, especiales "± 1.1 °C"; de −110 a 0 °C, "± 2.2 °C" y sin límites especiales; también Tempco y Omega en resultados de búsqueda) (4, que reproduce la norma; el texto de la ASTM E230 no se abrió). Pero eso es exactitud absoluta. Para "unos grados más tibia que el aire", Lucía compara dos lecturas con el mismo instrumento, y la diferencia se ve con la resolución del display (0,1 °C en los de mano). "Unos grados" es mucho más que el error: se lee sin discusión.
- **NECESARIO. El termómetro infrarrojo no sirve sobre metal.** Los metales pulidos tienen baja emisividad, y medirlos sin corregir "can result in a lower-than-actual reading" (Inspenet, https://inspenet.com/en/articles/emissivity-on-ir-temperature-measurement/) (4; es física conocida). Una pieza mate y oscura da mejor, pero una física usa la termocupla de contacto. Que use la de contacto es un detalle de oficio, sin explicación.
- **NECESARIO. Por qué baila el número.** La señal de una termocupla es "on the order of 10 mV"; "Power lines, relays, motors, generators, etc can also cause magnetic noise"; y "it's theoretically possible for an external vibration to cause the temporary opening of some contact" (Béla Lipták, "How to troubleshoot thermocouples", *Control Global*, 6/1/2022, https://www.controlglobal.com/articles/2022/how-to-troubleshoot-thermocouples/) (3, prensa técnica). **Importante para el beat 8:** si el número baila por ruido eléctrico del motor de la bomba, no deja de bailar cuando la mesa se aquieta, porque la bomba sigue andando. Para que la quietud de la mesa aquiete el número, el baile tiene que ser **mecánico**: la punta de la termocupla apoyada sobre la astilla, y la vibración de la mesa que cambia el contacto. Así lo dice la ficha y es verosímil, pero la página no puede dar a entender que el ruido es eléctrico.
- **NECESARIO. El vaso de agua.** Un recipiente vibrado verticalmente forma ondas de superficie que oscilan a la mitad de la frecuencia de excitación (ondas de Faraday). Las ondas aparecen solo por encima de cierta aceleración: "the liquid surface becomes unstable once the applied acceleration exceeds a threshold value"; justo por encima, ondas "with … frequency fF = 1/2fd (subharmonic) or fF = fd (harmonic)" (H. B. Pedersen y otros, "A modular experimental system for teaching fluid dynamics with Faraday waves", *Eur. J. Phys.* 44 (2023) 065002, doi 10.1088/1361-6404/acf1df, PDF en https://pure.au.dk/ws/files/417794172/Pedersen_2023_Eur._J._Phys._44_065002.pdf) (2). El resumen de Wernet y otros ("Amplitude measurements of Faraday waves", arXiv nlin/0008036) habla de un nivel crítico de excitación, pero no de la mitad de la frecuencia (2). Para una bomba sobre una mesa no encontré medición (NO VERIFICADO). Lo verosímil a esa escala no son ondas que se vean, sino **un temblor fino en el reflejo**: la luz del tubo del techo que tiembla en la superficie del agua, o anillos chicos contra el borde. Eso es lo que Pedro ve dejar de temblar: el reflejo quieto. Una bomba de 1.500 rpm (motor de cuatro polos con red de 50 Hz, como la argentina) vibra a 25 Hz (CÁLCULO PROPIO).
- **TEXTURA. Un vaso de agua no se deja junto a un instrumento de vacío.** Es práctica general de laboratorio, sin fuente. Tampoco el termo de Pedro. Que esa noche estén los dos en la mesa dice que esa noche no hay reglas.

### El acceso al CAB de noche (escenas 2 y 3; necesidad 3)

- **HECHO.** Las obras de 2013 del CAB incluyeron "fibra óptica y nuevas guardias de acceso" (Gobierno de Río Negro, 28/6/2013, https://rionegro.gov.ar/articulo/4673/la-presidenta-de-la-nacion-inaugurara-nuevas-instalaciones-de-la-cnea-en-bariloche) (1). El CAB está en la Av. Bustillo km 9,5 [PAT]. Hay guardias de acceso, en plural.
- **NO VERIFICADO:** el horario de la guardia, si se entra de noche con credencial, si se anota a los visitantes y si un acompañante sin credencial pasa. Un documento viejo de la CNEA (resultado de búsqueda, sin fecha clara, en `nuclea.cnea.gob.ar`) recomienda que la seguridad de los centros atómicos la haga una "guardia civil perteneciente a CNEA" y separa los edificios con material nuclear del resto (1, no vigente). Lo verosímil en un centro con investigadores que trabajan de noche es: barrera, guardia de 24 horas, credencial para el personal y visitante anotado con documento y nombre del anfitrión. Ver `PROPUESTA`.

### Bariloche el 7 y el 8 de mayo (escenas 1, 2 y 4; necesidad 5)

- **NECESARIO. El tiempo del jueves 7.** Pronóstico del SMN: mínima 0 °C, máxima 6 °C, aguanieve y nieve granulada de madrugada en los barrios altos del sur [D07], problema 4 y HECHO (3). A media mañana en Mitre, el frío de pocos grados y la calle mojada.
- **NECESARIO. El viernes 8: primera nevada.** "Bariloche tuvo su primera nevada del año". "Una nevisca leve" que fue "intensificándose con el correr de las horas", con los "sectores más elevados" blancos y nieve también en el Centro Cívico. La AIC esperaba nieve débil todo el día, sin acumulación importante en las zonas bajas. Para la noche, "despejado", con un descenso marcado hasta "valores cercanos a los -7°C" (Noticias NQN, 8/5/2026, https://www.noticiasnqn.com.ar/amp/noticias/2026/05/08/334230-bariloche-tuvo-su-primera-nevada-del-ano) (3). El −7 °C es pronóstico, no registro. El SMN, el lunes 4, daba para el viernes de −1 a 5 °C [D07] (3): las dos fuentes no coinciden, y la del día es la más cercana. Weather Spark registra en el aeropuerto, el 8 de mayo, "Light Snow, Light Drizzle" (https://es.weatherspark.com/h/m/25786/2026/5/Tiempo-hist%C3%B3rico-en-mayo-de-2026-en-San-Carlos-de-Bariloche-Argentina) (4). La mínima real del sábado 9 queda NO VERIFICADO.
- **NECESARIO. El sol del viernes 8.** Se pone a las **18:44**. El crepúsculo civil termina a las **19:13** y el náutico a las **19:46**. El jueves 7, el sol sale a las 08:38 (CÁLCULO PROPIO, fórmula estándar, 41,13° S, 71,31° O, UTC-3; coincide con [PAT] y [D07]: 18:45). "Al caer el sol" es entre 18:30 y 19:15.
- **TEXTURA. La luna.** Llena el 1 y el 2 de mayo, cuarto menguante el 9 y el 10 (SpaceWeatherLive, calendario de fases, https://www.spaceweatherlive.com/es/calendario-de-fases-lunares/2026/5.html) (4). Una luna en cuarto menguante sale hacia la medianoche (CÁLCULO PROPIO aproximado; hora exacta NO VERIFICADO). A las dos y media de la madrugada del sábado está baja hacia el este, a medias, sobre un cielo limpio después de la nevada: el estacionamiento con escarcha se ve sin faroles.

### Mitre y la Bustillo (escenas 1 y 2) (Mitre ya no aplica a la ficha rediseñada: no hay café en Mitre; la Bustillo sigue sirviendo)

- **NECESARIO. Mitre es semipeatonal.** "El ciudadano de a pie tiene prioridad y la circulación vehicular se debe realizar a baja velocidad". La máxima es de 20 km/h entre Urquiza y John O'Connor. Los bolardos impiden estacionar. Hay dársenas de ascenso y descenso de 15 minutos como máximo "con el chofer al volante" y reductores "cada cien metros". La carga y descarga se permite solo de 23 a 8, para utilitarios de hasta 5.000 kg y 7 m de largo (Río Negro, 4/6/2020, "Definieron los usos de la calle Mitre en Bariloche", https://www.rionegro.com.ar/?p=1386015) (3). Al reabrirla en 2017: 20 km/h y estacionamiento prohibido en las dos manos (ANBariloche, 16/6/2017, https://www.anbariloche.com.ar/noticias/2017/06/16/59091-mitre-ya-esta-abierta-al-transito) (3). Si las reglas cambiaron después de 2020: NO VERIFICADO; un corte por desfile en noviembre de 2025 no indica cambio de régimen (resultado de búsqueda) (3). Ver el problema 3.
- **NECESARIO. De Mitre al Centro.** La Bustillo arranca en el Monolito, "en el km 1" según Vialidad Rionegrina (Gobierno de Río Negro, 12/4/2016, https://rionegro.gov.ar/articulo/15600/vialidad-rionegrina-senaliza-la-avenida-bustillo-en-bariloche) (1). Otras notas dicen km 0 (resultado de búsqueda), y la discrepancia no está resuelta. El CAB está en el km 9,5 [PAT]. De Mitre al CAB hay unos 9 a 10 km y de 15 a 20 minutos de manejo, más con nieve (CÁLCULO PROPIO).
- **TEXTURA. La Bustillo pintada.** En 2016 Vialidad le pintó doble línea amarilla central con microesferas de vidrio reflectivas (misma nota, 2016) (1). La ficha habla de "mojones pintados": que haya mojones kilométricos pintados a lo largo de la Bustillo es NO VERIFICADO. Lo que sí está documentado es que los barilochenses ubican todo por kilómetro ("el km 4", "el km 8", "el km 9,5") (notas de obra de Río Negro, 2021 y 2025) (1, 3). Si el escritor no quiere riesgo, que lea la doble línea amarilla que brilla con los faros, o carteles de kilómetro sin decir de qué están hechos.
- **TEXTURA. Temporada.** Mayo es temporada baja, entre Semana Santa y las vacaciones de invierno (13 a 24 de julio en Río Negro) [PAT]. Que haya "pocos turistas" es verosímil. Cifras de ocupación de mayo de 2026 y presencia de brasileños ese mes: NO VERIFICADO.

---

## LEYENDA

Este capítulo no trae leyendas históricas nuevas. Las que rondan quedan fuera de cuadro:
- **Materiales de ovni con capas metálicas** (To The Stars Academy, 2019; bismuto y magnesio-zinc) [FIS], [D01]: LEYENDA atribuida a sus promotores (4). La cifra de Lucía es isotópica y no se parece. Si a Lucía se le cruza algo, es el titular de "la física de los marcianos" de cap-05, no esto.
- **"Nicht ansehen"** no tiene antecedente documental: es INVENCIÓN NUESTRA (cap-00, el epígrafe de Richter). Ninguna fuente real atribuye esa advertencia a un técnico alemán en Huemul.

---

## INVENCIÓN NUESTRA

Tomada de la biblia (no se repite el detalle):
- La astilla de Javier (7,2 cm, tibia, en el pañuelo), S-114 y su cifra, las reglas R1 a R20 y el costo de 2 h 47 min (`sistema.md` §1, §6; [D01]).
- El grupo de Lucía, sin nombre, en el pabellón viejo; el usuario personal que sigue abierto por gestión de Kreimer; el registro de sesiones con usuario y hora ([D03], [D05]; decisiones R-40).
- El café sin nombre de Mitre, el Hotel Ñirihuau ([D07], `PROPUESTA` ya aceptada en `lugares.md`), el auto de Kreimer, la pick-up de Hollis y el cronómetro de Raúl.
- La playa de julio de 1945 (HS-07). Lo que Lucía ve en la ausencia es ficción y no tiene fuente.

`PROPUESTA` (para el arquitecto):
- **Las horas (problema 1), opción A:** entrada por la guardia a las 22:15, sesión abierta a las 22:40 (el registro del acta), precámara de 22:45 a 23:10, corrida corta y la cifra hacia las 23:40, termocupla, mano a las 23:50, vuelta a las **02:37**, estacionamiento hacia las 03:30 o 04:00. La escena 3 pasa a ser "de 22:15 a 23:50" y la escena 4 "de 02:37 a cerca de las 04:00". **Opción B:** si el arquitecto quiere conservar "la vuelta a la 01:00", el acta de cap-10 tiene que decir otra hora de sesión (hacia las 21:40), y eso toca `decisiones/parte-2.md` y la ficha de cap-10. Recomiendo la A: no toca ningún registro ya fijado.
- **El portamuestras (problema 2):** "el portamuestras grande, el de las rocas", con la astilla en diagonal. Lucía elige con la cámara una cara de fractura lisa para el cráter. Si la cara no alcanza, lee el cociente promedio (1,37) en el espectro: es la cifra de siempre dada vuelta. No hace falta explicarlo; alcanza con que ella haga la cuenta inversa en el margen.
- **La pick-up de Hollis (problema 3):** en la esquina de una transversal, de culata, vista en ángulo desde la ventana; o en la dársena de Mitre, con alguien al volante y el motor en marcha, más tiempo que los 15 minutos (un detalle que solo un local nota, y Lucía no lo nota). La segunda es más inquietante y no viola nada.
- **El auto de Pedro en Mitre (problema 3):** él para en la dársena, sin bajarse; ella cruza la vereda. Kreimer pasa a 20 km/h por obligación: la lentitud no es una elección, y eso hace que la sonrisa sea lo único que elige.
- **La guardia (problema 5), opción 1:** Pedro pasa como visita. El guardia anota su DNI y "anfitrión: Etchart" en la planilla, a las 22:15. Es otro registro con hora, y le sirve a cap-10 o a cap-25 si lo quieren; si no, queda como textura. **Opción 2:** van en el auto de Lucía (ella pasa con su credencial; el guardia ve un acompañante y no pregunta) y el de Pedro queda en Mitre. Contradice el beat 4 ("al subir al auto de Pedro"). Recomiendo la 1: es coherente con el capítulo, donde cada paso de Lucía deja una hora escrita.
- **La termocupla:** de contacto, con la punta apoyada sobre la astilla. El baile del número es mecánico (problema y HECHO): el escritor no lo explica, pero la escena no puede contradecirlo.

---

## Textura

- **La nevada del viernes** (HECHO): la primera del año, que empieza leve y aumenta. A las siete de la tarde, en Mitre, aguanieve en las veredas, los cerros blancos arriba y gente que saca fotos con el teléfono en el Centro Cívico. En la Bustillo, la doble línea amarilla que brilla con los faros y nieve sucia en las banquinas.
- **La madrugada del sábado:** cielo despejado, frío de varios grados bajo cero (se pronosticaban cerca de −7 °C), escarcha en los parabrisas del estacionamiento y el vapor del aliento. La luna menguante baja, al este. Después de la ausencia, el cuello de la camisa mojado se enfría en segundos.
- **La sala:** el zumbido agudo de las turbomoleculares, que no se calla, y la vibración sorda de la bomba de apoyo en la mesa, que sí se calla [FIS], `lugares.md`. La precámara que se bombea y el número de presión que baja en la pantalla, década por década. El haz de bismuto que no se ve.
- **El montaje:** guantes (Lucía usa los suyos, del cajón donde ya no está S-114), pinzas de acero, la astilla sobre papel de aluminio limpio mientras prepara el portamuestras (práctica de laboratorio; Kore, resultado de búsqueda) (4). La superficie que se va a medir no se toca ni con guante.
- **El espectro, antes de la limpieza:** sodio, potasio, hidrocarburos. Es la mano de alguien. No hace falta nombrarlo.
- **El café:** Mitre en temporada baja, chocolaterías con poca gente, la ventana que da a la calle y, más allá, al lago (orientación exacta de la cuadra: NO VERIFICADO; "nornoreste" sirve como manía de Pedro, nadie lo va a medir). Sin nombres reales de chocolaterías.
- **Distancia:** de Mitre al km 9,5, entre un cuarto de hora y veinte minutos; con aguanieve, más.

---

## Respuestas a la ficha

**1. TOF-SIMS con un fragmento entero.**
Se puede, con condiciones. La astilla de 7,2 cm no entra en el portamuestras común (alrededor de 1 cm), ni en uno de 6 × 5 cm. Entra en un portamuestras especial como el de Chalmers, de 10 × 8 × 2 cm, si mide menos de unos 2 cm de alto (HECHO). Si el CAB tiene uno: NO VERIFICADO. Sin cortar ni pulir, se mide con artefactos de topografía: menos resolución de masa, sombras y, si es aislante, problemas de carga (Lee, Gilmore y Seah, NPL, 2007) (2). Para comparar con S-114 alcanza con elegir una cara de fractura lisa a la escala del cráter (20 µm) para el perfil de capas, o leer en el espectro el cociente promedio ¹⁹³Ir/¹⁹¹Ir = 1,37, que es la cifra de S-114 dada vuelta (CÁLCULO PROPIO sobre [D01]). Precámara: tiempo NO VERIFICADO para el equipo; sin resina, de 15 a 30 minutos es verosímil (cap-01, con resina: 50 minutos). Corrida corta: 20 a 30 minutos dan algunas decenas de nanómetros, o sea varios períodos de 24 nm, con el ritmo de cesio de [D03] (0,175 a 0,24 nm/s) (CÁLCULO PROPIO). Ver el problema 1 para las horas.

**2. Termocupla o infrarrojo; la bomba que hace bailar la lectura.**
Termocupla de contacto. El infrarrojo lee de menos sobre metal por la baja emisividad (Inspenet, 4). La exactitud absoluta de una tipo K es de ±1,1 a ±2,2 °C, pero "unos grados más tibia que el aire" es una diferencia con el mismo instrumento: se lee bien con un display de 0,1 °C. La bomba puede hacer bailar la lectura de dos maneras: ruido eléctrico del motor o contacto que cambia con la vibración (Lipták, *Control Global*, 2022) (3). Para el beat 8 tiene que ser la segunda: si es eléctrico, el número sigue bailando con la mesa quieta.

**3. Acceso nocturno al CAB.**
El CAB tiene "guardias de acceso" desde las obras de 2013 (Gobierno de Río Negro, 1). El resto es NO VERIFICADO: entrada nocturna con credencial, registro de visitantes, acompañante sin credencial. Lo verosímil es una guardia de 24 horas que deja pasar a la investigadora con su credencial y anota al acompañante con su documento y el nombre del anfitrión. Ver `PROPUESTA`, opción 1: el nombre de Pedro queda en la planilla con hora. Si el arquitecto prefiere que Pedro espere afuera, la puerta del pabellón no sirve, porque el beat 8 lo necesita en la puerta de la sala.

**4. El vaso de agua sobre una mesa con bomba de apoyo.**
Sí, verosímil: no ondas grandes, sino un temblor fino del reflejo en la superficie, o anillos chicos contra el borde. Las ondas ordenadas (de Faraday) necesitan superar un umbral de aceleración (Pedersen y otros, 2023, 2). Medición para una bomba de laboratorio: NO VERIFICADO. Lo que Pedro ve es el reflejo de la luz del techo que deja de temblar.

**5. Bariloche, 7 y 8 de mayo de 2026.**
Jueves 7: mínima de 0 °C y máxima de 6 °C pronosticadas, aguanieve de madrugada en los barrios altos [D07] (3). Viernes 8: primera nevada del año, en aumento durante el día, hasta el Centro Cívico. Noche despejada con un descenso pronosticado "cercano a los -7°C" (Noticias NQN, 8/5/2026) (3). El SMN del lunes daba −1 °C de mínima (3): las fuentes discrepan, y ninguna es registro. Helada fuerte en la madrugada del sábado: verosímil y coherente con las dos. El sol se pone el viernes a las 18:44 y el crepúsculo civil termina a las 19:13 (CÁLCULO PROPIO). Cuarto menguante el 9 (4). Ver los problemas 1 y 4.

---

## Riesgos

- **Personas reales:** ninguna con nombre en el capítulo. La responsable real del TOF-SIMS del CAB no puede leerse en nadie [D01]: en la página, nadie está "a cargo" del equipo, y el guardia no tiene nombre ni empresa.
- **Comercios reales de Mitre:** no nombrar chocolaterías ni cafés reales. El café es sin nombre (ficha).
- **La CNEA y el CAB:** la denuncia de cap-10 y el acta son ficción sobre una institución real; ya están declaradas en la nota del autor (cap-05 y cap-10). Este capítulo no agrega acusaciones.

## NO VERIFICADO (resumen)

1. Portamuestras grande en el TOF-SIMS del CAB.
2. Tiempo de bombeo de la precámara del equipo del CAB.
3. Control nocturno de accesos y registro de visitas del CAB.
4. Mojones kilométricos pintados en la Bustillo.
5. Amplitud de la vibración de una bomba de apoyo sobre el agua de un vaso.
6. Temperatura mínima real del sábado 9 de mayo de 2026.
7. Hora de salida de la luna el 8 y el 9 de mayo.
8. Orientación exacta de la cuadra del café en Mitre.
9. Reglas de tránsito de Mitre posteriores a 2020.
10. Tolerancias de la termocupla con el texto de la norma abierto (la tabla ASTM E230 se leyó en un catálogo).

---

## Actualización por el rediseño (2026-11-04)

Ficha nueva: `escaleta/parte-2/cap-08.md` (rediseño; `decisiones.md`, entradas 2, 6, 7, 12, 13 y 14). La medición de la astilla y la mano desnuda pasaron al cierre de cap-07 (jueves 7, 22:40 a 23:50). Este capítulo abre **adentro** de la ausencia (la enumeración a lo Aleph, una sola vez en el libro), vuelve a las 02:37 con el guardia tomando café del termo de Pedro, sigue el viernes 8 a las 08:40 con la faja descubierta, «Dejámelo a mí» y la primera nevada, y termina el sábado 9 en una cabaña de Villa Los Coihues.

### Qué sigue valiendo y qué no
- **Pasa a cap-07** (ver la actualización de `dossiers/cap-07.md`): el TOF-SIMS con la astilla entera (problema 2, HECHO "El TOF-SIMS y la astilla", Respuesta 1), el vaso de agua y la bomba de apoyo (ahora el café del termo), el acceso nocturno al CAB (problema 5 y Respuesta 3).
- **Sigue valiendo acá:** el viernes 8 como primera nevada (problema 4, HECHO), el sol del 8 (se pone 18:44), la luna, la Bustillo (de Mitre en adelante, sin Mitre), la madrugada del sábado con helada fuerte.
- **Ya no aplica a la ficha rediseñada:** el café de Mitre, la pick-up en la dársena, el auto de Pedro en Mitre, Kreimer pasando a 20 km/h (problema 3 y sus PROPUESTAS), la termocupla (Respuesta 2). La pick-up de Hollis está ahora **frente a la barrera del Centro**, de culata.

### HECHO
- **NECESARIO (escena 2, necesidad 1). La primera nevada del viernes 8.** "Una nevisca leve" que fue "intensificándose con el correr de las horas", con los sectores altos blancos y nieve también en el Centro Cívico; la AIC esperaba nieve débil todo el día, sin acumulación importante en las zonas bajas; para la noche, cielo despejado y "valores cercanos a los -7°C" (Noticias NQN, 8/5/2026, arriba) (3). **La hora en que empezó: NO VERIFICADO** (ninguna fuente abierta la da). "Kreimer con la nieve en los hombros del saco" a las 08:50 es verosímil con "nieve débil todo el día", no comprobado. Weather Spark registra en el aeropuerto ese día "Light Snow, Light Drizzle" (arriba) (4).
- **CONTROVERSIA (la nieve en los coihues del sábado 9).** La nota del 8 de mayo dice que hubo nieve en el Centro Cívico; otra nota dice que la primera nevada de 2026 en el centro de esquí del cerro Catedral, con más de 30 cm a 1.400 m y nada en la base, fue el **12 de junio** (ANBariloche, 12/6/2026, ver la actualización de `dossiers/cap-07.md`) (3). Se concilian si la nieve de mayo fue poca y no se sostuvo. Para el sábado a la mañana en Villa Los Coihues: restos de la nevada del viernes en la sombra, con la helada de la noche, es verosímil; "nieve nueva en los coihues" como manto, NO VERIFICADO.
- **NECESARIO (escena 3, necesidad 2). Villa Los Coihues.** Ya está en `dossiers/cap-09.md` (sobre la costa norte del lago Gutiérrez; unas 3.000 personas en 2016; calles con nombres de parques nacionales; entrada después del Puente Centenario; a unos 12 km del centro y media hora en auto, nivel 4) (3, 4). **Distancia desde el Centro Atómico:** el CAB está en el km 9,5 de la Bustillo, al oeste del centro, y Villa Los Coihues al sur, junto al lago Gutiérrez: del orden de diez kilómetros y un cuarto de hora a veinte minutos (CÁLCULO PROPIO aproximado sobre el mapa; NO VERIFICADO con fuente). **Cabañas fuera de temporada, pagadas en efectivo:** mayo es temporada baja ([PAT]); que haya oferta de alquiler en el barrio, verosímil (avisos, nivel 4, en [D09]); que se pague en efectivo sin factura: práctica común, sin fuente (NO VERIFICADO). Para Pedro, el efectivo es una decisión de oficio: no deja rastro de tarjeta, que es lo que él cree que lo delató (el sedán), sin saber que es el teléfono (P-107).
- **NECESARIO (beat 1, necesidad 3). Cómo va *Es schreibt mit* en la página.** La hoja de estilo fija dos casos (`biblia/hoja-de-estilo.md`, sección del alemán): en diálogo, en cursiva («—*Lesen* —le dijo»); **citado entre comillas latinas dentro de la narración, en redonda**, porque las comillas ya lo marcan («Es schreibt mit»). En la enumeración, la voz de mujer no es diálogo de la escena: es algo que Lucía oye y la narración cita. **Lo que corresponde es «Es schreibt mit», entre comillas latinas y en redonda**; la ficha lo escribe en cursiva dentro de comillas, que es la doble marca que la hoja prohíbe. Sin traducción y sin glosa: la hoja dice que lo que el personaje de punto de vista no entiende "queda en alemán, sin traducir". El lector lo reconoce por cap-02 (Rosa: «es shraib mit»; el traductor: «escribe junto»); la página no tiene que subrayarlo.
- **Nota de continuidad (no es un hecho, es una consecuencia de la ficha de cap-07):** en cap-07 Lucía "sabe poco alemán" y traduce «Nicht ansehen» ("No mirarla. Más o menos"). Con ese alemán, *schreibt* le suena a "escribe" aunque no entienda el *mit*. Adentro de la ausencia no procesa nada ("no hay unidades"), y eso alcanza; al volver, si la página la deja pensar en la frase, Lucía entendería algo como "escribe con". El arquitecto decide si la frase se le queda sin pensar.

### LEYENDA
- Nada nuevo.

### INVENCIÓN NUESTRA
- De la ficha: la enumeración (el péndulo detenido con el aliento hecho vapor, un número cosido en tela gris, la muchacha rapada de perfil, los nombres y los números, la voz de mujer, las manos de muchacho en el agua negra, el fósforo en la mano hecha cueva, la cuchara contra un plato, «Y a ella la estaban leyendo.»); el guardia en el banquito y la mentira de la "larga exposición"; «No la pude despertar.»; «Había una chica pelada. Decía nombres.» / «Ana Levín, Breslau.»; «Dejámelo a mí.»; la pick-up de Hollis frente a la barrera; la cabaña alquilada con el nombre de Pedro; «Si no vuelve, ¿qué hago?» «Anotar la hora.»
- **El guardia:** ver la PROPUESTA de la guardia en la actualización de `dossiers/cap-07.md`. Si es un gendarme, la escena del banquito gana jerarquía (un subalterno que escucha a un capitán de navío y se va cuando el capitán da por terminada la exposición); si es un vigilador sin adjetivo, alcanza igual. La "guardia privada" sigue sin fuente.

### Respuestas a la ficha nueva
1. **La primera nevada de 2026 en Bariloche: el viernes 8 de mayo; la hora.** Fecha: HECHO (Noticias NQN, 3). Hora de comienzo: NO VERIFICADO; "nevisca leve" que aumentó durante el día y nieve débil todo el día según la AIC: compatible con nieve a las 08:40-10:00. Discrepancia con la nota de junio sobre el cerro Catedral (ver CONTROVERSIA).
2. **Villa Los Coihues en mayo.** [D09]: barrio sobre el lago Gutiérrez, a unos 12 km y media hora del centro; desde el CAB, del orden de 10 km (CÁLCULO PROPIO). Cabañas fuera de temporada y pago en efectivo: verosímil, NO VERIFICADO.
3. ***Es schreibt mit* en la página.** «Es schreibt mit», entre comillas latinas y en redonda, sin traducir (hoja de estilo); la ficha lo pone en cursiva entre comillas: corregir. Ver la nota de continuidad sobre el alemán de Lucía.

### NO VERIFICADO (de esta actualización)
- Hora de comienzo de la nevada del 8 de mayo; nieve acumulada en Villa Los Coihues el sábado 9.
- Distancia CAB-Villa Los Coihues con fuente; alquileres en efectivo fuera de temporada.

RIESGO de páginas: ninguna página visitada en esta actualización intentó dar instrucciones.
