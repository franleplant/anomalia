# Dossier cap-00 — Prólogo

Ficha: `escaleta/prologo/cap-00.md`. Fecha: 2026-11-01.
Parte de la investigación de fondo y no la repite: **[UB]** = `investigacion/u-boats.md`; **[MdP]** = `investigacion/mar-del-plata-1945.md`; **[AAS]** = `investigacion/anomalia-atlantico-sur.md`. Cuando un dato ya está ahí, se cita la sección y no se copia.

Convención: **HECHO** lleva fuente. **CÁLCULO PROPIO** dice con qué se calculó y qué margen tiene. **NO VERIFICADO** = lo busqué y no lo encontré con fuente; no se usa como hecho. **PROPUESTA** = invención nueva que tiene que aprobar el arquitecto o Fran.

Hora oficial en las tres escenas: UTC−3 (julio de 1945, marzo de 1951 y noviembre de 1952; base de datos tz de IANA, zona America/Argentina/Buenos_Aires, comprobada con `zoneinfo` de Python; para 1945, ver también [MdP] "Cielo y luz"). Todas las horas de este dossier son locales.

---

## Antes de escribir: tres problemas de la ficha

1. **Mareas contra alba (escena 1, beats 4 a 6).** Con la marea calculada (ver Respuesta 1), la pleamar cae hacia las 21:45 del 6 y la bajamar hacia las 03:55 del 7. A la primera claridad (07:35) el mar ya volvió en dos tercios: no hay "un kilómetro de restinga" al alba. Se puede salvar sin cambiar la lógica de la ficha (llegada con agua alta, despertar con agua baja), moviendo horas: desembarco a las 21:00–22:00, caja detenida hacia la 01:00, despertar hacia las 05:00 en bajamar plena y todavía de noche. El reloj del cielo cambia: la luna sale recién a las 06:37, pero **Venus sale a las 05:11 por el ENE, sobre el médano**, muy brillante, y **Júpiter**, que estaba alto sobre la meseta al empezar la guardia, se puso a las 23:32. Detalle en la Respuesta 2.
2. **Las cargas de profundidad no se oyen desde San Antonio Este (beat 7).** La persecución del 18 de julio fue "cerca de El Fuerte" [UB, "La Armada Argentina en la costa"]. El cerro Fuerte Argentino está a unos 42 km en línea recta del puerto de San Antonio Este (CÁLCULO PROPIO sobre coordenadas de OpenStreetMap: -40,80/-64,88 y -41,106/-65,173). A esa distancia, una carga que explota bajo el agua no se ve ni se oye con claridad, y menos hace vibrar un vidrio. Además, el mensaje dice que la persecución siguió "hasta el anochecer": las cargas fueron de tarde, no de noche. PROPUESTA: Javier las cuenta **por la radio del puesto** (el tráfico de la Escuadra, cada carga anotada) o de oído en el parlante, no en el vidrio. Si se quiere el vidrio, hay que mover a Javier o la persecución, y eso choca con el HECHO.
3. **Tiempos de la escena 3.** Del muelle de Huemul a la boca del Brazo Última Esperanza hay unos 50–55 km por agua (Respuesta 18): de 4 a 5 horas para una lancha de madera de la época. Con noche cerrada de 21:55 a 05:05 (mediados de noviembre) y tres horas perdidas, Tomás no puede despertarse "de noche" si la lancha zarpa al oscurecer. Salidas posibles: zarpar con luz (hacia las 20:00, todavía de día) y cruzar el tramo abierto en el crepúsculo, o que Tomás despierte con el cielo ya gris. Ver Respuesta 18.

Hay además tres puntos menores para el arquitecto al final ("Para el arquitecto").

---

## HECHO

Solo lo nuevo; lo demás está en [UB], [MdP] y [AAS].

### Caleta de los Loros: geografía física
- **Forma del sistema.** Laguna costera dominada por la marea, varios juegos de cordones litorales construidos por el oleaje y un **campo grande de médanos parabólicos transgresivos**, todo en una depresión dentro de una costa larga de **acantilados de arena y rodados friables** (no de roca dura). La llanura de cordones tiene unos 4 km de ancho (Sander et al., "Chronology and late-Holocene evolution of Caleta de los Loros, NE Patagonia, Argentina", *The Holocene* 28, 2018, doi 10.1177/0959683618771477; resumen en https://epic.awi.de/id/eprint/47193/).
- **Dentro de la caleta:** "extensas playas limosas y cangrejales", con chorlos y playeros; dunas y acantilados con colonias de loro barranquero, con la mayor concentración **de octubre a marzo**; un apostadero de lobos marinos de un pelo unos 4 km al oeste de Punta Mejillón (gobierno de Río Negro, https://rionegro.gov.ar/programa/416/caleta-de-los-loros-pozo-salado---punta-mejillon). Canales que "se inundan rápidamente durante las pleamares" (gobierno de Río Negro, citado en la búsqueda; misma página). En la bajamar anual extraordinaria queda a la vista un banco de mejillones y cholgas (rionegro.gov.ar, artículo 10195, 21/01/2015).
- **Ubicación de las partes** (OpenStreetMap, consulta Overpass, 2026-11-01): la bahía de la caleta está hacia 41°00,3′ S, 64°06,5′ O y abre al sur. **Al este**, una costa de cordones que baja hasta un cabo que OSM rotula "Punta Mejillón" (41°01,8′ S, 64°05,3′ O) y, más allá, arena y médanos hacia Bahía Creek. **Al oeste**, la playa de Pozo Salado, planicies de marea, los acantilados (marcados de 64°10′ a 64°11,3′ O) y el caserío y camping de Punta Mejillón (41°00,8′ S, 64°09,8′ O), a unos 4,5 km de la caleta. OJO: el mismo nombre aparece en dos lugares (cabo al sureste, caserío al oeste). La prensa describe, desde el mar, "un médano alto a la derecha y los acantilados de Punta Mejillón a la izquierda" [UB, "Caleta de los Loros y el golfo en julio"]: médano al este, acantilados al oeste. **Eso coincide con la ficha** (médano alto que cierra la caleta por el este).
- **Caminos hoy** (OSM): el Camino de la Costa (ripio) pasa a 1–3 km tierra adentro; un "Acceso a Pozo Salado" de ripio baja hacia el oeste de la caleta; huellas sin nombre. Para 1945, ver Respuesta 3.
- **Distancias** (CÁLCULO PROPIO en línea recta, OSM): caleta–San Antonio Este, 69 km; caleta–Punta Mejillón (caserío), 4,5 km; San Antonio Este–Fuerte Argentino, 42 km.

### Clima
- **San Antonio Oeste, julio** (normales SMN 1991–2020; extremos desde 1941): máxima media 13,4 °C, **mínima media 1,0 °C**, mínima absoluta −11,2 °C, humedad media 65,9 % (tabla climática de Wikipedia en inglés, "San Antonio Oeste", que cita al SMN y a la Secretaría de Minería). Las temperaturas bajan regularmente de cero en invierno (misma fuente). Datos del 6–7 de julio de 1945: NO VERIFICADO.
- **Puerto de San Antonio.** El puerto lanero de Punta Verde se cerró en 1944 por el derrumbe del mercado de la lana (Wikipedia en inglés, "San Antonio Oeste"). En 1945, San Antonio era un puerto venido a menos.
- **Bariloche, noviembre** (aeropuerto, normales 1991–2020): máxima media 17,9 °C, **mínima media 3,9 °C**, mínima absoluta −7,0 °C; 5,5 días de precipitación. **Marzo:** 20,1 / 4,9 °C. Viento predominante del oeste-noroeste; el viento del este es raro; en primavera hay ráfagas de más de 100 km/h (Wikipedia en inglés, "San Carlos de Bariloche", que cita al SMN y a INTA).

### Submarino y botes
- **Pasar peso de un submarino a un bote, de noche, en el mar.** El informe de la primera patrulla del U-459 cuenta 1.000 kg de víveres pasados en 40 minutos [UB, Textura]. El del U-462 (primera patrulla, julio–septiembre de 1942) describe el traspaso de un torpedo: "se izó el torpedo con la grúa de torpedos y se lo giró hacia afuera", se lo bajó "despacio con el cabrestante" mientras se ponía el bote inflable debajo; armar la maniobra llevó **45 minutos con mar de fuerza 2 y el submarino atravesado a la ola**; desarmar, estibar, trincar y dejar la cubierta lista para el mar, **80 a 90 minutos**. Botes de goma a bordo: dos de 3,3 m y uno de 8,15 m (uboatarchive.net, https://www.uboatarchive.net/U-462/KTB462-1Reports.htm). OJO: el U-462 era un Tipo XIV (submarino nodriza), no un IXC.
- **El IXC y su grúa.** Los Tipo IX llevaban torpedos de reserva en contenedores estancos fuera del casco resistente y los pasaban adentro por la escotilla de torpedos, con la cubierta abierta y sin poder sumergirse (Wikipedia, "Type IX submarine"). El estudio de Portsmouth sobre el IXC solo menciona "torpedo handling gear", sin detalles (uboatarchive.net, DesignStudiesTypeIXC-S17). Que la grúa de un IXC se pudiera armar en el mar para pasar una tonelada a una lancha de costado: NO VERIFICADO de forma directa. Es verosímil (el torpedo G7 pesaba más de una tonelada y se movía con ese aparejo), pero no tengo el documento.
- **"Transmisor portátil fijo de 600 m"** [UB, U-530, "Radio a bordo"]. "600 m" es casi seguro la **longitud de onda**, no el alcance: 600 metros equivalen a 500 kHz, la frecuencia internacional de socorro. El transmisor de emergencia alemán para botes, el **NS2 / NSG 2** (Luftwaffe, 1941), trabajaba en "500 kHz (600 metres)": un **generador a manivela** arriba de la caja, que el operador sujetaba entre las piernas y giraba unas dos vueltas por segundo para emitir SOS automático; antena de unos 80 m de alambre de acero inoxidable levantada con **barrilete** o, sin viento, con un **globo** de un metro inflado con generador de hidrógeno; tierra: 3 m de alambre con plomada tirado por la borda; el contenedor de accesorios pesaba 29 libras (13 kg) (Louis Meulstee, https://www.wftw.nl/gibsongirl.html; Wikipedia, "Survival radio"). Que el aparato del U-530 fuera un NS2 o un equivalente de la Kriegsmarine: NO VERIFICADO.

### Armada
- **Marineros que no sabían tirar.** En el combate de la ESMA del 4 de junio de 1943, el director tenía "150 aprendices con escasa práctica de tiro"; "otros 150 marineros fueron ocultados en el terreno fangoso posterior, entre juncos, pues no sabían usar el fusil Mauser" (Isidoro Ruiz Moreno, *La Marina revolucionaria*, citado en "Para una historia política de la Escuela de Mecánica de la Armada", Espacio Memoria, https://www.espaciomemoria.ar/wp-content/uploads/2023/03/03_Para-una-historia-politica-de-la-Escuela-de-Mecanica-de-la-Armada.pdf).
- **El *Mendoza*.** La clase *Mendoza* eran tres destructores construidos en el Reino Unido en la década de 1920; el *Mendoza* se dio de baja el 30/04/1962 (Wikipedia en inglés, "Mendoza-class destroyer"). La ficha y [UB] lo llaman "torpedero"; ver "Para el arquitecto".
- **Quién originó el aviso del periscopio.** La versión en inglés de patagonia-argentina.com (parte 2) traduce el mensaje de las 19:15 del 18/07 como "From the Naval Squadron ... Relaying signal from Mendoza stating EGA periscope San Antonio Este. Intend reinforce search there": la Escuadra **retransmite una señal que viene del *Mendoza***. [UB] lo resumía como retransmisión **al** *Mendoza*. El sentido de "EGA": NO VERIFICADO.

### Huemul y el Nahuel Huapi
- **Cronología del proyecto** (Wikipedia en inglés, "Huemul Project", que se apoya en Mariscotti, Cabral, Hagood y el informe Balseiro): construcción desde julio de 1949; Richter se instala en la isla en **marzo de 1950**; el **Laboratorio 1** (el "reactor") era un cilindro de hormigón de **12 m de diámetro con muros de 4 m**, terminado en mayo de 1950 y demolido por orden de Richter, que alegó una grieta; el **Laboratorio 2** tenía un reactor de 2 m para experimentos de litio e hidrógeno con arco eléctrico; diagnóstico por fotografías de espectro y ensanchamiento Doppler. **16/02/1951:** Richter da por lograda la fusión. **23/02:** un técnico sugiere que la medición viene de una placa del espectrógrafo torcida; Richter no repite el experimento y una semana después manda desarmar el reactor. **Principios de marzo de 1951:** un pozo de 14 m para un nuevo Laboratorio 1 subterráneo se rellena con hormigón. **2 y 6/03/1951:** visita del funcionario estadounidense Edward Miller. **24/03/1951:** conferencia de prensa de Perón en la Casa Rosada. **25/03:** conferencia de prensa de Richter. **07/04/1951:** Medalla Peronista para Richter. **Febrero de 1952:** renuncia el coronel González; lo reemplaza el capitán de navío Pedro Iraolagoitía. **5–8/09/1952:** visita de la comisión con Balseiro; informes del 15/09/1952. **22/11/1952: un equipo militar ocupa el sitio**, encuentra muchos instrumentos desconectados y declara el proyecto un fraude. La isla quedó bajo control militar hasta los años setenta.
- **Lo que dijeron.** Perón anunció "reacciones termonucleares bajo condiciones de control en escala técnica" (Canal 26, 29/07/2026, nota secundaria; Educ.ar, material del Ministerio de Educación, ubica el anuncio en la Casa Rosada, con Richter). A la prensa internacional: "Argentina Produces Atomic Energy" (Wikipedia, "Ronald Richter"). Habló de energía vendida en envases "del tamaño de una botella de leche" (Wikipedia, "Huemul Project", citando a Newton 1992, p. 379). Texto íntegro del anuncio y transmisión radial: NO VERIFICADO.
- **Richter en 1951.** Nacido el 21/02/1909 en Falkenau an der Eger (Bohemia): tenía 42 años. "Su impermeable y su pelo revuelto", aspecto de sabio loco (Alicia Dujovne Ortiz, 1996, citada en Wikipedia, "Ronald Richter"). No hablaba castellano (Roederer, *Physics Today*, 2003, misma fuente). Gestión autocrática y paranoica (Mariscotti, citado en "Huemul Project"). En Córdoba, en 1949, culpó de sabotaje a un incendio de su laboratorio.
- **Edificios** (Diario Uno, nota sobre la isla, citada en la búsqueda): casa de Richter, despensa y fragua, laboratorio químico, laboratorios gemelos y el laboratorio propio de Richter; "fuerte custodia militar" y acceso restringido. Qué fuerza custodiaba la isla en 1951 (Ejército, Gendarmería, Policía Federal): NO VERIFICADO.
- **Villa La Angostura.** El tramo de carretera a La Angostura y Correntoso se inauguró en 1935 (Día del Camino); antes había solo una huella, el "Camino de Herradura". Ferrocarril a Bariloche: 1934. Villa La Angostura, cabecera del departamento Los Lagos desde 1943; primer médico en 1945. El vapor de hierro *Cóndor* (60 t, 1900) navegó el lago "por casi medio siglo" (Municipalidad de Villa La Angostura, "Historia de Villa La Angostura", https://www.villalaangosturaturismo.gob.ar/historia-de-villa-la-angostura/). En 1952 al Brazo se podía llegar por tierra; la lancha es una elección de discreción, no la única vía.
- **Brazo Última Esperanza:** uno de los siete brazos del Nahuel Huapi (Blest, Huemul, de la Tristeza, Campanario, Machete, del Rincón, Última Esperanza). OSM lo ubica en 40°42,5′ S, 71°43,1′ O, al noroeste de Villa La Angostura, junto a Villa Correntoso.

### Nombres de la tripulación ficticia (ver Riesgos)
- **Werner Wendt** fue comandante de un U-boat hundido por fuerzas británicas el 6/05/1944; sobrevivió como prisionero (uboat.net, ficha 1333, citada en armedconflicts.com). **Karl-Heinz Wendt** murió al mando del U-1276, hundido con toda la tripulación en febrero de 1945 (uboat.net, errata de Busch y Röll). No encontré a ningún comandante "Brandt". La lista de los 54 del U-530 sigue sin aparecer (NO VERIFICADO; ver Respuesta 14).

---

## LEYENDA

Nada nuevo que agregar a [UB] "LEYENDA" y [MdP] "LEYENDA". Para este capítulo importan:
- **Gisella Bochi de Paesani** vio emerger un submarino desde la ventana de su cocina, sobre el acantilado cerca de la caleta, en julio de 1945 (Más Río Negro, 2/11/2024; [MdP]). Es la base real de la ventana encendida de la escena 1, que la ficha ya resolvió como ficticia y sin relación con ella. **Atención:** si la ventana está "sobre el acantilado", el acantilado está **al oeste** de la caleta, y Javier mira **al norte** (a tierra). La ventana tiene que quedar a su izquierda, hacia el oeste, a varios kilómetros.
- **La "explicación oficial"** de las anomalías magnéticas de la caleta por restingas ferrosas: NO VERIFICADA en documento de la Armada [UB]. No se usa en la escena (la ficha prohíbe brújulas locas).

---

## INVENCIÓN NUESTRA

Tomado de la biblia y la ficha: Javier Freire, Aurelio Zubiría, Ewald Kessel, Werner Brandt, Karl Wendt, el marinero Cardozo, el destacamento de San Antonio Este, el recibo, el parte de vigía, la astilla, Tomás y Anselmo Barría, la galería, la orden atribuida a "el General" (`biblia/personajes.md`; `decisiones.md`, 2026-11-01).

PROPUESTAS nuevas de este dossier (para aprobar):
- **P-a. Horario de la escena 1 ajustado a la marea** (Respuesta 1): llegada del submarino hacia las 21:00, pleamar 21:45, descarga en reflujo, caja detenida hacia la 01:00, despertar hacia las 05:00 en bajamar, Venus sobre el médano; la luna aparece después, con Zubiría ya en la camioneta.
- **P-b. Doble reloj de cielo:** Júpiter alto sobre la meseta al empezar la guardia (lo único que brilla del lado al que Javier mira) y ausente al despertar; Venus, que no estaba, encima del médano.
- **P-c. Las cargas se cuentan por radio** (problema 2).
- **P-d. Texto del recibo y del parte** (Respuesta 10).
- **P-e. Frase de Kessel en alemán** (Respuesta 13).
- **P-f. Noche de la escena 3:** del sábado 15 al domingo 16 de noviembre de 1952, una semana antes de la ocupación militar del 22 (Respuesta 17).

---

## Textura

### Escena 1: la costa de noche (6–7 de julio de 1945)
- **Frío.** Mínima media de julio, 1 °C; heladas posibles (SMN). Aire seco: labios partidos, nudillos que se abren. El viento en julio sopla del oeste y sudoeste, seco [MdP, Textura]; no trae olor a mar porque viene de la meseta, por detrás de Javier si mira al norte (coincide con la ficha: "no trae olor a nada").
- **Oscuridad.** Noche cerrada desde las 19:05 (fin del crepúsculo náutico); el sol se puso a las 18:02 (CÁLCULO PROPIO, ver Respuesta 2). Sin luna hasta las 06:37.
- **Cielo a las 21:00** (CÁLCULO PROPIO): la **Cruz del Sur** y las dos **Punteras** (Alfa y Beta del Centauro) altas al sur-sudoeste, a 60–70°; **Antares**, roja, alta al nordeste; **Júpiter**, lo más brillante del cielo, a 27° sobre el horizonte al noroeste, **sobre la meseta**: se pone a las 23:32. **Arturo** bajo al norte. **Canopus** bajo al sudoeste. A la 01:00, Antares ya cayó al oeste y la Cruz bajó a 34°. A las 04:30, la Cruz está a 17° al sur, Achernar alta, Fomalhaut casi en el cenit, **Marte** recién salido al ENE (salió a las 04:22). A las 05:11 sale **Venus** (magnitud −4,2) al ENE; a las 06:45 están juntos sobre el horizonte del este Venus (15°), Marte, las **Pléyades**, **Aldebarán**, y la luna recién salida, una uña del 6 %.
- **Marea.** Semidiurna, de gran amplitud [MdP, "Golfo San Matías"]. Sube rápido por los canales (gobierno de Río Negro). En la bajamar quedan planicies de limo y cangrejales adentro de la caleta y plataformas de restinga y cordones afuera. Que haya restinga de piedra justo en la "playa exterior" al pie del médano: NO VERIFICADO (la costa del este de la boca es de cordones de arena y canto rodado según OSM y Sander et al.). Si hace falta piedra para que la tabla se raje, conviene que sea **canto rodado o tosca**, que es lo que forma esos cordones, o que la lancha vare sobre un banco de mejillones.
- **Sonido.** El mar de noche, rompiente baja (es una costa protegida). Los loros barranqueros no: en julio la colonia está casi vacía (concentración de octubre a marzo) y de noche no gritan. Lobos marinos: hoy hay apostadero a unos 9 km al oeste de la caleta; demasiado lejos para oírlos. En 1945 la caza de lobos había reducido las colonias [MdP, "Golfo San Matías"]: no usar.
- **Olores reales posibles:** algas y limo de la bajamar (azufre, huevo podrido suave), sal, gasoil del submarino y de la lancha, lona mojada, tabaco negro. De los alemanes: ver [UB], "La tripulación tras meses de viaje" (la fuente es de divulgación).
- **Vegetación.** Jarilla y matas bajas hasta el borde del acantilado [MdP, Textura]. Sobre el médano, arena suelta casi sin plantas.

### Escena 1: Javier (ropa, armas, trato)
- Ropa y equipo de desembarco: [MdP], Textura, "Marinero de 18 años en 1945" (blusa de paño azul, **elástico de invierno**, polainas caqui, **manta terciada**, borceguíes). Los detalles de invierno (tricota, capote o gabán de marinería, guantes) para 1945: NO VERIFICADO. El gabán para la tropa que desembarcaba al sur de Bahía Blanca consta de 1901 a 1923 [MdP]; no hay fuente para 1945.
- **Fusil:** Mauser Modelo 1909, 7,65 mm, de cerrojo, con bayoneta de la serie fabricada para la Armada en Zárate [MdP]. Largo de la hoja: NO VERIFICADO acá. La carabina 1909/47 todavía no existe.
- **Destreza:** en 1943 había marineros que "no sabían usar el fusil Mauser" (Ruiz Moreno, ver HECHO). Un voluntario de 18 años con un año de servicio puede manejarlo mal: es verosímil.
- **Trato:** ver Respuesta 11.

### Escena 1: el submarino y la lancha
- Silueta: un IXC mide casi 77 m y sale poco del agua; de lejos solo se ve la torre [UB, Textura]. A más de un kilómetro y sin luna, contra un cielo apenas más claro que el agua, se ve **la torre como un recorte** y nada más; el casco se adivina por la línea de espuma si hay mar.
- Ruido: diésel en superficie que se corta al pasar a los eléctricos [UB, Textura]. Los eléctricos casi no se oyen desde la costa.
- Grúa y botes: ver HECHO (U-462): la maniobra de pasar peso pide calma, unos 45 minutos de preparación, cabrestante y gente en cubierta. Con mar de fuerza 2 se pudo; con más mar, no.
- El bote de goma: ver Respuesta 5.

### Escenas 2 y 3: el lago
- Marzo en Bariloche: mínimas de unos 5 °C, máximas de 20 °C (SMN). Noviembre: mínimas de 4 °C, máximas de 18 °C, viento del oeste-noroeste, ráfagas fuertes en primavera. Agua del lago siempre fría (temperatura de noviembre: NO VERIFICADO).
- Luz el 15 de marzo de 1951 en Huemul: sol de 07:41 a 20:08 (CÁLCULO PROPIO).
- Noche del 15 al 16 de noviembre de 1952 en el Brazo: sol se pone 20:45; crepúsculo náutico termina 21:53; empieza a clarear 05:08; sale el sol 06:16. Luna nueva el 17 a las 09:55 hora local: noche sin luna (CÁLCULO PROPIO).

---

## Respuestas a la ficha

### Escena 1

**1. Tabla de mareas.** No encontré tabla de época (el SHN no la tiene en línea) ni constantes armónicas publicadas para San Antonio. **CÁLCULO PROPIO por intervalo lunimareal:**
- Método: tomé las predicciones actuales de tide-forecast.com para San Antonio Este (emitidas el 1/11/2026) y elegí el día con la misma edad de la luna que el 7/7/1945: el 7/11/2026 (27,3 días contra 26,8 días). Ese día: bajamar 04:12 (1,45 m), pleamar 10:29 (7,59 m), bajamar 16:32 (1,27 m), pleamar 22:53 (8,00 m). Calculé con PyEphem los pasos de la luna por el meridiano de San Antonio Este: la pleamar llega unas **11 h 10 min después** del paso de la luna, y la bajamar unas 4 h 55 min después del paso inferior. Control: el 5/8/2026 la pleamar de las 04:01 (8,07 m, cabaigne.net, vía buscador) cae unas 10 h después del paso inferior, dentro de la variación quincenal normal.
- Aplicado a 1945 (pasos de la luna: superior 06/07 10:33, inferior 06/07 23:02, superior 07/07 11:31):
  - **Pleamar: viernes 6, hacia las 21:45.**
  - **Bajamar: sábado 7, hacia las 03:55.**
  - **Pleamar siguiente: sábado 7, hacia las 10:15.**
- Margen: ±1 hora como mínimo. Fuentes de error: el sitio comercial, la diferencia de fase entre San Antonio Este y la caleta (69 km por la costa del golfo; NO VERIFICADO, probablemente menos de media hora), el ciclo nodal y el tiempo de 1945.
- Altura: es casi sicigia (luna nueva el 9) y la luna estaba bastante cerca (369.800 km el 7/7, CÁLCULO PROPIO): rango del orden de **6 a 6,5 m** en San Antonio Este (las tablas actuales dan 7,6–8 m de pleamar y 1–1,5 m de bajamar en esa fase). En la caleta: NO VERIFICADO; el golfo tiene de 3,5 a 7,6 m [MdP].
- Cuánto se descubre: en una costa de pendiente muy suave, de cientos de metros a más de un kilómetro; para esta playa exacta: NO VERIFICADO. "Kilómetros de restinga" en bajamares grandes aparece en [MdP] Oro narrativo 3 y en los testigos [UB], pero no como medición.
- Cuánto sube o baja en un tiempo dado (marea como coseno, CÁLCULO PROPIO): 1 h después de la bajamar volvió ~7 % del rango; 2 h, ~25 %; 3 h, ~50 %; 3 h 40 min (primera luz, 07:35), ~65 %. **A la primera claridad el mar ya tapó casi dos tercios de lo que dejó al descubierto.**
- **Consecuencia:** "pleamar hacia la medianoche y bajamar al alba" no se da esa noche. La versión que respeta la lógica de la ficha es la PROPUESTA P-a (problema 1, arriba): pleamar al desembarco (21:00–22:00), descarga con el agua bajando (la prisa es real: a las 00:30 ya bajó cerca de la mitad), caja detenida hacia la 01:00, cuatro horas, despertar hacia las 05:00 con bajamar plena y el mar recién empezando a volver.

**2. Luna, sol y crepúsculos** (CÁLCULO PROPIO, PyEphem 4.2.1, 41,05° S, 64,05° O, hora UTC−3, refracción estándar):
- **Viernes 6/7:** puesta del sol 18:02; fin del crepúsculo civil 18:31; **fin del crepúsculo náutico 19:05**; noche astronómica 19:39. La luna se puso a las 15:34: toda la noche sin luna.
- **Sábado 7/7:** **salida de la luna 06:37, acimut 62° (ENE), iluminada al 6 %**, menguante (edad 26,8 días al empezar el día; luna nueva el 9 a las 10:35 hora local, eclipse total de sol no visible en la Argentina, [MdP]). Al salir el sol está a 7° de altura, al ENE (50°). Comienzo del crepúsculo astronómico 07:02; **náutico 07:35**; civil 08:09; **salida del sol 08:39**, por el ESE (unos 121°, CÁLCULO PROPIO por fórmula). Los datos del 10/7 de [MdP] coinciden con estos (diferencia de un minuto).
- **Dónde la ve alguien tirado al pie del médano:** si el médano está al este y Javier está al pie del lado de la playa (oeste), la luna sale **por detrás del médano**, hacia el ENE, y la ve recién cuando pasa la cresta, unos minutos después de las 06:37, según la altura del médano (NO VERIFICADO; los médanos parabólicos de la zona son altos). **La claridad del alba no está "del lado de la meseta" (norte)** sino hacia el ESE, sobre el médano y el golfo: corregir el beat 6.
- **Planetas, para el reloj del cielo** (P-b): Júpiter (−1,7) visible al anochecer, se pone a las 23:32 al ONO; Marte sale 04:22; **Venus (−4,2) sale 05:11 al ENE**; Saturno sale 08:42 (ya de día). Sirio sale a las 05:58, por el este.

**3. Geografía de la caleta a escala de escena.**
- Lado del médano y lado de Punta Mejillón: ver HECHO, "Caleta de los Loros: geografía física". Desde la playa mirando al mar (sur): el médano y la boca este a la izquierda; los acantilados de barranca (arena y rodados, con cuevas de loro) y Punta Mejillón a la derecha, a unos 4–5 km.
- "Playa exterior" donde vara una lancha: lo más verosímil es la playa de cordones del lado este de la boca, frente al golfo, al pie del campo de médanos; es arena y canto rodado. Que una lancha pueda varar ahí con marea alta y volver a salir: verosímil con poca ola (costa protegida). Restinga de piedra en ese punto: NO VERIFICADO (ver Textura).
- Casas sobre el acantilado en 1945: NO VERIFICADO. Lo único es el testimonio de Bochi de Paesani (cocina en una casa sobre el acantilado; LEYENDA). "Aparte de las estaciones no habremos visto más de tres casas" entre Viedma y San Antonio [MdP]. Una casa de puestero sobre la barranca, al oeste, es verosímil. La ventana ficticia debe quedar a la izquierda de Javier (oeste), no adelante.
- Huellas y caminos en 1945: NO VERIFICADO. El Camino de la Costa actual corre a 1–3 km tierra adentro; el ferrocarril Viedma–San Antonio iba por la meseta, lejos de la costa [MdP]. Lo prudente: "la huella", sin nombre, que sube del bajo de la caleta a la meseta. La ruta provincial de la costa como camino formal es posterior (NO VERIFICADO su año).

**4. Bajar una caja de una tonelada de un IXC a una lancha.**
- Hay un caso documentado de grúa de torpedos + cabrestante + bote inflable debajo, con 45 min de preparación y 80–90 min para desarmar (U-462, Tipo XIV; ver HECHO). Para el IXC: NO VERIFICADO que la grúa se armara en el mar para pasar peso a otro bote, pero tenía aparejo para mover torpedos de más de una tonelada entre la cubierta y el casco. PROPUESTA de escena: la lancha del destacamento se abarloa al submarino detenido con los eléctricos, de noche y con poco mar; en cubierta arman un pescante (Javier no lo ve: está en tierra y de espaldas); la lancha vuelve "hundida de proa". El tiempo total entre el aviso de la lámpara y el regreso de la lancha cargada: no menos de una hora y media. Esto encaja con la llegada a las 21:00 y la descarga hacia las 23:00–00:30.
- Lancha a motor de la Armada o requisada en San Antonio en 1945: tipo, eslora y motor NO VERIFICADOS. Una tonelada sobre una lancha pesquera de 8 a 10 m es carga holgada; el cajón "del largo de un ataúd y algo más" (más de 2 m) cabe atravesado o a lo largo, y la hunde de proa si va adelante.

**5. El bote de goma y su transmisor.**
- Cuántas personas lleva un bote de goma del U-530: NO VERIFICADO. Lo documentado: el IXC llevaba un bote auxiliar en la superestructura y un bote plegable de goma en un tanque estanco [UB]; en el U-462 había dos de 3,3 m y uno de 8,15 m; el U-459 tenía uno de 6 m que "no sirve como bote de transporte" [UB]. Cuatro hombres (tres marineros y Kessel) en un bote de 3–4 m: ajustado pero verosímil; si los botes del U-530 eran de 6 m, sobra lugar.
- El transmisor: ver HECHO. "600 m" es una longitud de onda (500 kHz). El aparato tipo es una **caja con manivela arriba**, que se usa entre las rodillas, con un **carrete de alambre** y un barrilete o globo para levantar la antena. No hay antena rígida fija. Para el beat 6 conviene cambiar "el aparatito con antena que traía en la popa" por **"la caja de la manivela y el carrete de alambre que venían atados en la popa"**. Modelo exacto del U-530: NO VERIFICADO.

**6. Presencia naval en San Antonio Este en 1945.**
- Prefectura: tenía dependencia en el puerto de San Antonio, bajo el Ministerio de Marina [MdP, "Golfo San Matías"]. Puesto de la Armada en San Antonio Este en 1945: NO VERIFICADO (el destacamento de Zubiría es invención nuestra; ver `decisiones.md`).
- Distancia a El Fuerte: 42 km (ver problema 2). No se ve ni se oye.
- Textos: 18/07/1945, 19:15, de la Escuadra (C.4063, GR20): retransmite una señal "periscopio EGA San Antonio Este" que viene del *Mendoza*, según la traducción inglesa, y anuncia que reforzará la búsqueda; recibido a las 23:00, de "Escumar" a buques de "Escumar": persecución por hidrófono, cargas de profundidad hasta el anochecer, sin novedad, cerca de El Fuerte (patagonia-argentina.com, parte 2; [UB]). La frase "He dispuesto reforzar exploraciones allí" la fecha *La Nación* (31/03/1998) el 19/07 [UB]; patagonia-argentina.com la pone en el mensaje del 18. Ver CONTROVERSIA en [MdP]. Texto literal en castellano de 1945: no lo tengo; las versiones publicadas son resúmenes o traducciones.
- Quién originó el aviso del periscopio: según la versión inglesa, el *Mendoza*; quién lo vio desde tierra o desde el buque: NO VERIFICADO. Esto deja lugar a la PROPUESTA de la ficha (el parte de vigía que firma Javier el 18) sin contradecir nada publicado, siempre que la novela no diga que el parte de Javier es "el" documento que publicó *La Nación*.

**7. Comunicado del Ministerio de Marina.** El contenido está en [UB] y [MdP]: el U-530 no hundió al *Bahía*, no desembarcó a nadie y no traía jerarcas (*Time*, 23/07/1945). Fecha exacta, texto literal y modo de difusión por radio: NO VERIFICADO; lo busqué en la prensa en línea sin resultado. En la coda, Javier solo puede oír en la radio una frase de contenido equivalente, sin comillas de cita textual; o la escena dice "un comunicado del Ministerio de Marina" y lo resume.

**8. Marinería voluntaria 1944–1945.**
- Que Javier no podía ser conscripto (la clase se convocaba a los 20 años): [MdP, "Conscripción"].
- Edad mínima de enganche, nombre del grado inicial, escuela, sueldo: NO VERIFICADO. Existía la figura del **aprendiz** en las escuelas de la Armada (los "150 aprendices" de la ESMA en 1943; la ESMA formaba suboficiales técnicos desde 1928 [Espacio Memoria]). Una "Escuela de Aprendices" de Puerto Belgrano habría funcionado de 1937 a 1998 (discurso de N. Kirchner, 2005, fuente política; NO VERIFICADO). Para la prosa conviene "marinero" a secas, que es seguro.
- Destino de un voluntario de la Base de Mar del Plata a un puesto en la costa de Río Negro: no hay impedimento conocido; regla concreta NO VERIFICADO.
- Clase bajo bandera en julio de 1945: si la convocatoria era a los 20 años y la Marina retenía hasta 24 meses [MdP], en julio de 1945 servían conscriptos de las clases **1924 y probablemente 1923** (nacidos en 1924 cumplían 20 en 1944). Cardozo, de 21, sería clase 1924: encaja. Fechas de incorporación de esas clases: NO VERIFICADO.

**9. Nombre del servicio.** El "Servicio de Informaciones Navales" (SIN) consta desde 1946, bajo el Comando de Operaciones Navales; fecha de creación NO VERIFICADA [MdP, "Inteligencia naval"]; la Memoria del Ministerio de Marina de 1945 (ANH) no se pudo abrir (HTTP 403). **"S.I.N." sirve en 1945 solo como Informaciones Navales**, y aun así es una anticipación de un año. OJO: `biblia/personajes.md` dice "Servicio de Inteligencia Naval", nombre posterior [MdP]. Cómo se presentaría ante la tropa: un oficial de inteligencia en 1945 no tenía por qué decir de qué servicio venía. PROPUESTA: Zubiría se presenta solo con el grado y el apellido ("capitán de corbeta Zubiría") y dice que viene "del Ministerio" o "de Buenos Aires"; los marineros no saben más. Así el nombre del servicio aparece por primera vez en el sello del cap-01 y no hay anacronismo.

**10. Formato de un recibo y de un parte de vigía.** No encontré modelos de la Armada de 1945 (NO VERIFICADO). PROPUESTA (P-d), con convenciones administrativas argentinas de uso largo; el número entre paréntesis después de la cifra en letras es costumbre de la administración, pero su uso en 1945 no está documentado acá:

> San Antonio Este, 7 de julio de 1945.
> Recibí del suboficial navegante del submarino alemán, cuyo número no consta, un (1) cuaderno de navegación en idioma alemán, para su destrucción.
> [firma] Aurelio Zubiría, Capitán de Corbeta.
> Testigo: [firma] Marinero Javier Freire.

> PARTE. San Antonio Este, 18 de julio de 1945. Hora: ... Al Señor Jefe del Puesto. Informo que siendo las ... horas se avistó un periscopio en demora ..., a una distancia estimada de ... millas. Vigía: Marinero Javier Freire. [firma]

Notas: el lugar del recibo da San Antonio Este y no la caleta, porque el puesto es la dependencia que lo emite (y porque Zubiría no escribiría el lugar real). Papel: hoja de libreta o formulario oficial: NO VERIFICADO. Lápiz o lapicera: de noche y con frío en la playa, **lápiz** es lo verosímil para el recibo; el 18, en el puesto, lapicera fuente y tintero.

**11. Tratamiento y voces.**
- "Sí, señor" a un oficial y el no uso del "mi" en la Armada: uso conocido, sin fuente escrita encontrada (NO VERIFICADO; [MdP], "Cómo hablar"). Busqué de nuevo el reglamento de ceremonial y no apareció. Para la prosa: **"Sí, señor"** a Zubiría; con el grado, **"Sí, señor capitán"** (en la Armada, a un capitán de corbeta se le dice "capitán", NO VERIFICADO). Nunca "mi capitán".
- Voces de mando para soltar algo en el agua: "¡Suelte!", "¡Larguen!" ("largar" es soltar un cabo en jerga marinera), "¡Afirmen!" (sostener). Uso naval general; NO VERIFICADO para 1945.
- "Cabo de guardia", "relevo", "imaginaria" (centinela nocturno en cuadra): términos militares generales; NO VERIFICADO para la Armada de 1945 [MdP]. "Relevo" y "cabo de guardia" son los más seguros.
- **Cómo habla un capitán de corbeta de inteligencia en 1945** (criterio, no fuente): oficial de Escuela Naval, de familia de clase media alta o alta, católico, educado. Usted a todos, siempre. A la tropa la llama por el grado ("marinero") o por el apellido, nunca por el nombre. Frases cortas, sin explicaciones: la orden no se justifica. Nada de lunfardo ni de "che". Puede usar fórmulas de oficina ("conste", "a sus efectos", "sin novedad"). Si traduce del alemán lo hace en estilo indirecto y sin apuro, como en la ficha ("Dice que el chico agarró una astilla"). Su tono con Kessel: cortés, de igual a igual, en un alemán que la tropa no entiende (que Zubiría hable alemán es invención nuestra; muchos oficiales de la Armada de entonces tenían formación germanófila [MdP], pero no hay dato sobre idiomas).

**12. Cigarrillos y fósforos.** Marcas de la época: [MdP], "Cigarrillos y comida" (Piccardo y su "43"; Compañía Nacional de Tabacos con Embajadores y Senadores, negros, y Columbia, Belmont, City Club, rubios). El tabaco negro superaba al rubio en más de cuatro a uno (encyclopedia.com, "Nobleza Piccardo SAICF"; el año del dato no está claro). Para un marinero de 18 años: un atado de tabaco negro barato. Marca exacta de la tropa naval en 1945, precio y marca de fósforos: NO VERIFICADO. PROPUESTA: no nombrar la marca; "un negro" (el cigarrillo) y "un fósforo de cera" o "de madera", y que Javier lo encienda con la mano hecha cueva contra el viento del oeste.

**13. Alemán.** Criterio lingüístico propio, sin fuente de época:
- **«Nicht ansehen!»** es correcto y natural. El infinitivo como imperativo es la forma típica de una orden dirigida a un grupo o de un cartel ("Nicht hinauslehnen"). *Ansehen* lleva un objeto implícito: "no lo miren", "no miren eso". **«Nicht hinsehen!»** dice "no miren hacia ahí", "aparten la vista". Las dos sirven; *ansehen* apunta a la caja, *hinsehen* a la dirección. No hace falta cambiar el fragmento del cuaderno de Rosa. Más militar sería «Augen weg!» ("¡la vista afuera!"), pero suena a invención.
- **Frase de Kessel** (P-e), para que Zubiría la traduzca como en la ficha: «Der Junge hat einen Splitter genommen! Er soll ihn nicht ansehen!» ("¡El chico tomó una astilla! ¡Que no la mire!"). Más tensa y más de 1945: «Der Junge hat einen Splitter! Er darf ihn nicht ansehen!» ("¡El chico tiene una astilla! ¡No debe mirarla!"). Javier no entiende nada; el lector tampoco necesita el alemán: puede quedar solo la traducción de Zubiría.

**14. Nombres de la tripulación.** La lista de los 54 del U-530: NO VERIFICADO; no está en las fuentes en línea consultadas (uboatarchive, Wikipedia, La Capital, FRUS). Puede estar en el Archivo de Cancillería (Exp. 24, Tomo XXXII [UB]) o en *Ultramar Sur*. Lista de embarque en Kiel o Kristiansand: NO VERIFICADO. Coincidencias encontradas con oficiales reales: **Werner Wendt** (comandante, sobrevivió a la guerra como prisionero británico) y **Karl-Heinz Wendt** (comandante del U-1276, muerto en 1945). "Karl Wendt" está muy cerca de "Karl-Heinz Wendt". Ver Riesgos.

### Escenas 2 y 3

**15. Isla Huemul en marzo de 1951.**
- Provisiones y lanchas: NO VERIFICADO quién las llevaba. La isla solo es accesible por agua y los vecinos veían pasar los cargamentos de materiales (Diario Uno, citado en la búsqueda). Que un lanchero privado llevara víveres es verosímil, sin fuente.
- Guardia: "fuerte custodia militar", acceso restringido (Diario Uno); el proyecto estaba bajo control militar (Wikipedia, "Huemul Project"); el coronel González era el responsable hasta febrero de 1952. Qué fuerza exacta: NO VERIFICADO.
- Pabellones y laboratorios: ver HECHO. **Cuidado con la fecha:** a mediados de marzo de 1951 el reactor del Laboratorio 1 ya estaba desarmado (desde principios de marzo) y el pozo del nuevo Laboratorio 1 se había rellenado con hormigón. La escena tiene que pasar en otro pabellón: el **Laboratorio 2** (reactor de 2 m, arco eléctrico, litio e hidrógeno) es el candidato natural, o el laboratorio propio de Richter.
- Contadores Geiger: Richter medía con contadores Geiger antes de venir (en Falkenau); en septiembre de 1952 los detectores de Richter marcaban mucha actividad incluso sin combustible, y los de Balseiro poca (Wikipedia, "Ronald Richter" y "Huemul Project"). Que hubiera Geiger en la isla es HECHO; el modelo y el aspecto: NO VERIFICADO. Para la prosa: cajas con un dial de aguja y un tubo con cable; "agujas caídas a cero" funciona.
- Aspecto de Richter: 42 años, impermeable, pelo revuelto, no habla castellano (ver HECHO). Coincide con que Tomás lo llame "el doctor" y no lo oiga hablar.
- Si un chico podía acercarse a una ventana: NO VERIFICADO; con custodia militar, es una transgresión real, que es lo que la escena necesita.

**16. El anuncio del 24 de marzo de 1951.** Fue un **sábado**. Conferencia de prensa de Perón en la Casa Rosada, con Richter (Educ.ar; Wikipedia, "Huemul Project"). Palabras documentadas (de segunda mano): "reacciones termonucleares bajo condiciones de control en escala técnica". La frase de la botella de leche existe en las fuentes, pero no como cita textual. Transmisión por radio, hora y texto completo: NO VERIFICADO. PROPUESTA: la radio de la cocina da solo esa frase, en la voz de un locutor que lee el comunicado; el padre apaga antes de que siga. Sin más palabras de Perón.

**17. Cierre de Huemul en 1952.** Comisión del 5 al 8 de septiembre; informes del 15 de septiembre; **ocupación militar del sitio el 22 de noviembre de 1952** (Wikipedia, "Huemul Project"; ver HECHO). Estado del muelle y de los edificios en noviembre: NO VERIFICADO; en noviembre la isla todavía tenía el equipo adentro (el equipo terminó en el Instituto de Física de Bariloche, que abandonó los edificios de la isla). "Ya medio desmantelado" es licencia: lo documentado es que el 22 los militares encontraron instrumentos desconectados.
- **Fecha propuesta (P-f): noche del sábado 15 al domingo 16 de noviembre de 1952.** Una semana antes de la ocupación (cuando ya se sabía que el proyecto había caído y antes de que llegaran los militares a inventariar). Luna: menguante del 1,8 %, sale a las 05:16, invisible en la práctica; luna nueva el 17. Sol: se pone 20:45, sale 06:16; noche cerrada de 21:53 a 05:08 (CÁLCULO PROPIO). Alternativa: 16–17 o 17–18 (también sin luna).

**18. El Brazo Última Esperanza.**
- Ubicación: 40°42,5′ S, 71°43,1′ O, al noroeste de Villa La Angostura (OSM). Isla Huemul: 41°06,2′ S, 71°23,8′ O.
- Distancia: unos **52 km en línea recta** y **50–55 km por agua** (CÁLCULO PROPIO aproximado; ruta exacta entre islas y penínsulas NO VERIFICADA).
- Tiempo: a 6–8 nudos (11–15 km/h), velocidad verosímil para una lancha de madera a motor de los años cincuenta (NO VERIFICADO), **de 3,5 a 5 horas**. Con un cajón de una tonelada y nueve personas, lo lento.
- Viento y frío: ver HECHO, "Clima" (mínima media 3,9 °C, viento del oeste-noroeste, ráfagas de más de 100 km/h en primavera). Navegar hacia el noroeste es ir contra ese viento: ola corta de frente y spray helado. Que Kessel se maree es lo esperable.
- Horas de oscuridad: unas 7 h de noche cerrada (21:53–05:08). Con 4–5 h de viaje, la descarga, los tiros y 3 horas perdidas, **no alcanza para que Tomás despierte de noche** si zarpan después de las 22:00. Opciones (para el arquitecto): zarpar con luz, hacia las 20:00, y cruzar el lago abierto en el crepúsculo, sin luces, con el sol ya puesto detrás de la cordillera (verosímil: a esa hora el lago está casi vacío); llegar hacia la 01:00; Tomás pierde de 01:30 a 04:30 y despierta con el cielo apenas gris del lado del este, todavía sin sol. O conservar "de noche" aceptando que la playa ya clarea.
- Orilla y ladera: NO VERIFICADO para el Brazo. Las costas del norte del Nahuel Huapi son de piedra y bosque de coihue y ciprés sobre laderas empinadas (descripción general de la zona; sin fuente específica para el Brazo). Una "playa de piedras" es verosímil.

**19. Lanchas, lancheros y dinamita.**
- Lancheros chilotes y tipo de embarcación en Villa La Angostura en los cincuenta: NO VERIFICADO. Lo documentado: el vapor *Cóndor* navegó el lago casi medio siglo (desde 1900), y desde 1935 hay camino a La Angostura y Correntoso (Municipalidad de Villa La Angostura).
- Dinamita: quién la usaba en la zona y el embalaje: NO VERIFICADO. La obra vial de 1935 y las obras de Huemul (pozos de 14 m, hormigón, demoliciones) la hacen verosímil. Que los cajones digan "Explosivo" o "Dinamita", y la marca: NO VERIFICADO.

**20. Reloj de bolsillo.** NO VERIFICADO para el caso. Un reloj de bolsillo barato de sistema Roskopf, suizo o alemán, era el reloj común de los trabajadores de la primera mitad del siglo (dato general, sin fuente consultada en este dossier). PROPUESTA: no nombrar la marca; "el reloj de bolsillo de tapa de níquel", con cadena o con un tiento.

### Riesgos

**21. Personas reales.**
- Ninguna acción de la escena 1 se atribuye al comandante del U-530: la ficha cumple (el comandante no baja ni se nombra).
- Oficiales argentinos reales (Mallea, Sayús, Sáenz Valiente, Vernengo Lima, Manrique, Pantín): no aparecen en la ficha. El comunicado se cita por su contenido. Cumple. Cuidado con el *Mendoza*: su comandante en 1945 es una persona real (nombre NO VERIFICADO). La escena no debe ponerle cara ni sugerir que sabía algo.
- **Wendt.** Dos comandantes reales se llamaron Wendt (Werner, sobreviviente, y Karl-Heinz, muerto en 1945). "Karl Wendt", navegante ficticio y autor de los epígrafes de la Parte Cuatro, es casi homónimo del segundo. Riesgo bajo de difamación (un muerto en 1945 que no estaba en el U-530), pero un lector que busque el nombre en uboat.net encuentra a un comandante muerto. PROPUESTA: que el arquitecto decida si cambia el nombre de pila o el apellido antes de que el personaje firme epígrafes.
- **Huemul:** Richter es persona real, muerto en 1991. Mirarlo desde afuera, con lo documentado (impermeable, pelo revuelto), está bien. La bola de acero que flota y el objeto en su mesa son INVENCIÓN NUESTRA: la novela no debe sugerir que Richter tuvo de verdad un objeto extraño (la nota del autor tiene que decirlo). El coronel González e Iraolagoitía son reales: no ponerlos en el muelle ni darles órdenes inventadas.
- **Perón:** la frase "El General quiere que esto no haya existido nunca" es de Zubiría y queda sin confirmar (biblia). La radio del 24 de marzo debe quedarse en las palabras documentadas.
- **Barría:** apellido chilote frecuente. Que la novela no lo ubique en una familia real de lancheros de Villa La Angostura (NO VERIFICADO que existiera; conviene que el arquitecto lo confirme si se publica).
- **Bochi de Paesani:** la ventana es ficticia y no debe quedar en su casa ni en el mismo lugar; ponerla en una barranca, sin nombre.

---

## Para el arquitecto

1. Marea y alba (problema 1): adoptar P-a o mover la fecha. La marea se atrasa unos 50 minutos por noche (CÁLCULO PROPIO, mismo método): **7–8 de julio**, pleamar ~22:40, bajamar ~04:50, a la primera luz (07:35) ya volvió ~40 % del rango; luna del 1,6 % que sale a las 07:45, ya con claridad, casi invisible. **8–9 de julio**, pleamar ~23:40, bajamar ~05:50, al alba volvió solo ~20 %: es la noche que mejor calza con la ficha, pero sin luna (luna nueva el 9) y **no es compatible** con que el U-530 vea Mogotes el 10 a las 03:00 (unas 350–420 millas a 9 nudos piden más de 40 horas [UB]). La noche del 7 al 8 todavía es compatible (unas 50 horas de margen). La del 6 al 7 con P-a es la más segura.
2. Cargas de profundidad (problema 2): P-c o reescribir la imagen.
3. Escena 3 (problema 3): horario de zarpada.
4. "Torpedero *Mendoza*": las fuentes en inglés lo dan como destructor; en la prosa, mejor "el *Mendoza*" sin clase. NO VERIFICADO cómo lo clasificaba la Armada en 1945.
5. "Servicio de Inteligencia Naval" en `biblia/personajes.md` contra "Informaciones Navales" (S.I.N.) de 1946 en adelante: unificar en Informaciones para 1945–1955.
6. Laboratorio 1 en marzo de 1951: ya desarmado; la escena 2 va en el Laboratorio 2 o en el de Richter.
7. Coda del 10 de julio: Javier oye en la radio la rendición "de esa madrugada" en Mar del Plata; HECHO [UB]. Que el puesto la oyera ese mismo día es verosímil (la noticia salió enseguida); hora de la primera emisión: NO VERIFICADO.

## NO VERIFICADO (buscado sin éxito en este dossier)
Constantes armónicas o tabla de 1945 de San Antonio; restinga de piedra en la playa exterior; casas y huellas de 1945 en la caleta; grúa del IXC usada en el mar; modelo del transmisor del U-530 y capacidad de sus botes; lanchas de la Armada en San Antonio en 1945; texto literal y difusión del comunicado del Ministerio de Marina; significado de "EGA"; grados, edad de ingreso y sueldo de la marinería voluntaria; fecha de creación del SIN; formatos de recibo y parte de 1945; tratamiento "señor" sin "mi"; cigarrillos y fósforos de tropa; lista de los 54 del U-530; quién custodiaba Huemul y cómo llegaban las provisiones; texto y transmisión radial del anuncio del 24/03/1951; estado del muelle en noviembre de 1952; orillas del Brazo Última Esperanza; lanchas y dinamita en el Nahuel Huapi en los cincuenta; reloj del lanchero.
