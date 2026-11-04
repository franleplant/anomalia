# cap-00-v14: verificación de hechos

Borrador: `borradores/prologo/cap-00-v14.md`. Contra: `dossiers/cap-00.md` (y [UB] `investigacion/u-boats.md`, [MdP] `investigacion/mar-del-plata-1945.md`, [huemul] `investigacion/huemul.md`, `investigacion/fisica.md`). Fecha: 2026-11-03.
Base: el informe de la v7 (`cap-00-v7-hechos.md`). Leí la v14 entera y la comparé palabra por palabra con la v7: los cambios son casi todos de estilo; los que tocan datos están marcados abajo como **Cambio desde la v7**. Los días de la semana se volvieron a comprobar con el calendario de Python (6/07/1945 viernes, 10/07/1945 martes, 18/07/1945 miércoles, 24/03/1951 sábado, 15/11/1952 sábado). Las horas de astros son las de PyEphem 4.2.1 que se recalcularon en la v7 (en esta llamada PyEphem no está instalado; el texto no cambió las horas).

## Revisados

### Escena 1 (Caleta de los Loros, 6–7/07/1945)
| # | Cita breve | Resultado |
|---|---|---|
| 1 | «la noche del viernes 6 de julio» | OK: fue viernes. |
| 2 | «Eran las ocho y media… no quedaba luz… desde las siete» | OK: fin del crepúsculo náutico 19:05 (dossier, Resp. 2). |
| 3 | «el médano alto que cerraba la caleta por el este»; centinelas mirando a tierra | OK: médano al este, acantilados al oeste (dossier, HECHO, geografía). |
| 4 | «El de la derecha de Javier era Montiel, un conscripto correntino de la clase 24, tres años mayor que él» | **Cambio desde la v7** (la presentación se adelantó). OK: la clase 1924 estaba bajo bandera en julio de 1945 (dossier, Resp. 8); 1924 frente a 1927 (biblia) son tres años. |
| 5 | «un año de marinero voluntario»; «la Base Naval Mar del Plata en junio»; «en el tren» | OK: no conscripto ([MdP], «Conscripción»). Edad de enganche NO VERIFICADO, sin efecto. Tren verosímil ([MdP]). |
| 6 | «A la izquierda, hacia el oeste, a varios kilómetros, sobre la barranca… una sola ventana» | OK: al oeste y sin nombre (dossier, LEYENDA Bochi de Paesani). |
| 7 | «alto en el noroeste… una estrella gorda que no titilaba… arriba del hombro izquierdo» | OK: Júpiter, mag. −1,7, ~31° de altura, acimut 311° a las 20:30; se pone 23:32–23:35 (dossier, Resp. 2; v7). |
| 8 | Manta terciada, elástico de invierno, blusa, borceguíes, «el Mauser con la bayoneta de la Marina» | OK: [MdP] Textura; dossier, Textura escena 1. |
| 9 | «El viento venía del oeste, de la meseta, seco» | Menor (viene de la v1): con Javier mirando al norte, la meseta está al frente y el oeste a la izquierda. Sin efecto en la escena. |
| 10 | El cabo va «a caballo» al rancho | Verosímil ([MdP], «Cómo se llegaba»). |
| 11 | «Hacia las nueve, con el agua alta» | OK: pleamar ~21:45 ±1 h (dossier, Resp. 1). |
| 12 | Diésel que «se calló de golpe» | OK: paso a eléctricos [UB, Textura]. |
| 13 | «a más de un kilómetro… una forma baja y larga… y en el medio una torre. No llevaba luces ni número.» | OK: IXC de 77 m, de noche solo la torre (dossier, Textura). |
| 14 | Bote de goma con cinco hombres | Verosímil; capacidad NO VERIFICADO (dossier, Resp. 5). |
| 15 | «una caja con una manivela arriba y un carrete de alambre» | OK: transmisor tipo NS2, 500 kHz, generador a manivela y alambre de antena (dossier, HECHO). Modelo del U-530 NO VERIFICADO; la prosa no lo nombra. |
| 16 | «Olían a gasoil, a sentina y a pan con moho» | OK: motores diésel; olores de tripulación de [UB] (divulgación, como textura). |
| 17 | «le dio un negro»; «el fósforo con la mano hecha cueva» | OK: dossier, Resp. 12. Sin marca: cumple. |
| 18 | Recibo: «San Antonio Este, 7 de julio de 1945… suboficial navegante… un (1) cuaderno de navegación… para su destrucción» | INVENCIÓN NUESTRA (P-d del dossier), copiado fiel. Fecha adelantada visible y deliberada. Lápiz en la playa: como pide la Resp. 10. |
| 19 | «Mro. Javier Freire» | Abreviatura NO VERIFICADO para 1945; no es error visible. |
| 20 | «Lesen. Jemand soll lesen.» / «Nicht ansehen» / «Mann», «Kiste» / «Es schreibt mit» | OK: alemán correcto (dossier, Resp. 13). Invenciones, no citas. |
| 21 | «Pasadas las once volvió la lancha, hundida de proa» | OK: no menos de hora y media entre la lámpara y la vuelta (dossier, Resp. 4). |
| 22 | «la marea había empezado a bajar… el canto rodado y después una franja de tosca lisa»; «Ya no se podía entrar a la caleta» | OK: a las 23:00–23:15 bajó ~10–15 % del rango; tosca y canto rodado son los materiales que propone el dossier (Textura, Marea). |
| 23 | «Hacia la una, una ola más larga…» | OK: caja detenida hacia la 01:00 (P-a, decisiones.md 2026-11-01). |
| 24 | Visión: «Ana Levín, Breslau»; «una isla de piedra, tobillos con cadenas»; palabra «que chasqueaba» | INVENCIÓN NUESTRA. Breslau es el nombre alemán de la época. La isla no se nombra (la ficha lo prohíbe). Coincidencia del nombre «Ana Levín» con una víctima real de Breslau: no buscada acá; queda para el modo riesgos. |
| 25 | Al despertar: «una luz blanca que no titilaba, más fuerte de lo que había sido la estrella gorda», encima del médano | **Sigue abierto y empeoró**: ver Dudosos 1. |
| 26 | «Cuatro horas así» | OK: 01:00 + 4 h ≈ 05:00–05:15. |
| 27 | «cientos de metros de limo, de canto rodado y de tosca con charcos… el agua… recién empezaba a volver» | OK: bajamar ~03:55; a las 05:00–05:15 volvió ~7–10 % del rango. Extensión exacta para esta playa NO VERIFICADO (dossier, Resp. 1), sin cifra en la prosa. |
| 28 | «una uña de luna finísima… sobre el golfo, al este», al trepar a la meseta | OK: sale 06:37, acimut 62°, 6 % (dossier, Resp. 2). |
| 29 | «El martes 10… un submarino alemán se había rendido esa madrugada en Mar del Plata» | OK: martes; rendición del U-530 el 10/07/1945 [UB]. Hora de la emisión NO VERIFICADO, la prosa no la fija. |
| 30 | «Días después, la radio dijo que no había desembarcado a nadie» | OK: contenido del comunicado del Ministerio de Marina [UB]; *Time*, 23/07/1945. Sin comillas: cumple la Resp. 7. |
| 31 | «el miércoles 18, a la mañana… el *Mendoza* informaba un periscopio frente a San Antonio Este» | Día OK. Hora: ver Dudosos 2. Que el aviso venga del *Mendoza*: traducción inglesa de patagonia-argentina.com (4) y [UB]. |
| 32 | «El *Mendoza* buscaba del otro lado del golfo el periscopio… y le tiraba cargas de profundidad» | **Cambio desde la v7** («el buque de la mañana» → «el *Mendoza*»). Que el *Mendoza* tirara cargas junto a Las Grutas: *La Nación* 2020 (3) vía [UB], Oro narrativo; la bitácora del *Mendoza* (alarma antisubmarina, proa al lugar) en *La Nación* 2025 (3) vía [UB]. Lo que era el Dudoso 3 (b) de la v7 queda resuelto. «Del otro lado del golfo»: sigue abierto, ver Dudosos 3. |
| 33 | «Desde el puesto no se veía ni se oía nada» | OK: 42 km a El Fuerte (dossier, problema 2; P-c). |
| 34 | «cargas hasta el anochecer, sin novedad» | Ver Dudosos 4. |
| 35 | «Eran diecisiete» | INVENCIÓN NUESTRA (cuenta de Javier). Las fuentes no dan número de cargas: no contradice nada. |
| 36 | Zubiría «capitán de corbeta», sin servicio nombrado; «el Comando» | OK: sin «S.I.N.» en 1945 (dossier, Resp. 9). |
| 37 | Puesto de San Antonio Este, lancha del destacamento, parte de vigía, quema | INVENCIÓN NUESTRA (decisiones.md). El topónimo aparece en el mensaje de 1945 ([MdP]): no es anacrónico. |

### Escena 2 (Huemul, marzo de 1951)
| # | Cita breve | Resultado |
|---|---|---|
| 38 | «Tomás Yáñez tenía catorce años, cumplía quince en mayo» | OK con la biblia (n. 9/05/1936). |
| 39 | «desde hacía dos [años] venía a la isla todas las semanas» | Menor (viene de la v7): la construcción empezó hacia julio de 1949 (nivel 4, NO VERIFICADO). Número redondo; no es error visible. |
| 40 | «la estancia Dörr» | INVENCIÓN NUESTRA (biblia). Homonimia con estancias reales: para el modo riesgos. |
| 41 | «La puerta de atrás del Laboratorio 2» | OK: el dossier y [huemul] recomiendan el Laboratorio 2 (el 1 ya estaba rellenado en marzo de 1951). |
| 42 | Muelle, guardias, remito; «el zumbido de la usina» | OK: usina ([huemul], «Edificios hoy»: cinco generadores; Canal 26, 3); «fuerte custodia militar» (Diario Uno, 3). Fuerza de la guardia NO VERIFICADO, no se nombra. |
| 43 | «ladrillo nuevo… bolsas de cemento… una zanja abierta» | Verosímil: obras en curso en 1951. Textura. |
| 44 | «Los pabellones tenían números pintados a la cal. El 2 era bajo y largo, con techo de chapa y una chimenea de lata.» | **Sigue abierto, ahora con fuente en contra**: ver Dudosos 5. |
| 45 | Hombre de impermeable sobre guardapolvo, «el pelo pegado a la frente», sin hablar, sin nombre | **Cambio desde la v7** («revuelto» → «pegado a la frente», por el sudor). OK como mirada: impermeable (Dujovne Ortiz vía Wikipedia, una fuente); no hablaba castellano (VERIFICADO, dossier). |
| 46 | Cajas «con un vidrio redondo y una aguja, y un cable… a un tubo»; «chasquear todas juntas» | Verosímil: contadores Geiger en la isla ([huemul]); modelo NO VERIFICADO. La bola en el aire y las agujas en cero: INVENCIÓN NUESTRA. |
| 47 | «las cuatro horas de lago hasta el Brazo» | OK: 50–55 km, 3,5 a 5 h (dossier, Resp. 18). |
| 48 | «El sábado 24 de marzo, a la tardecita… un anuncio del Gobierno… «reacciones termonucleares bajo condiciones de control en escala técnica»» | Fecha OK (sábado; [huemul], *Time*). Frase OK (Canal 26, 29/07/2026, 3; Wikipedia la da en inglés citando a Cabral 1987). Difusión radial, hora y locutor: NO VERIFICADO; es la PROPUESTA de la Resp. 16 y la prosa no afirma nada falso. Ver Citas. |

### Escena 3 (noviembre de 1952)
| # | Cita breve | Resultado |
|---|---|---|
| 49 | «Muestras de mineral. Yacimiento Huemul (Mendoza)» | OK: la CNEA anunció en mayo de 1952 el yacimiento uranífero «Huemul», en Mendoza (`investigacion/fisica.md`, CNEA, 1). Rótulo: INVENCIÓN NUESTRA sobre un dato real. |
| 50 | «la tardecita del sábado 15 de noviembre de 1952, con el sol bajando detrás de la cordillera» | OK: sábado; puesta 20:44–20:45. Clausura en noviembre de 1952: VERIFICADO ([huemul]); la ocupación del 22 (nivel 4) no se menciona. |
| 51 | «la usina… callada»; soga cortada en el pilote | INVENCIÓN NUESTRA / textura. Estado de la isla en noviembre NO VERIFICADO, sin afirmación histórica. |
| 52 | «tres cajones chicos con la palabra «Explosivo» pintada en rojo» | Rótulo NO VERIFICADO (Resp. 19); genérico: OK. |
| 53 | «Ocho a bordo» | OK: Anselmo, Tomás, dos alemanes, el de civil y tres hombres. |
| 54 | «Zarparon a las nueve menos cuarto, con la puesta, sin encender las luces» | OK: puesta 20:44–20:45. |
| 55 | «el viento del oeste les dio de frente… ola corta» | OK: rumbo NO, viento dominante O-NO (SMN vía Wikipedia, dossier). |
| 56 | «Pasada la medianoche reconoció la costa… Hacia la una y media» | OK: 20:45 + 4 h 45 min (Resp. 18). |
| 57 | «la ladera de enfrente… a dos kilómetros de agua»; «el compresor, la tierra removida»; «Un cateo» | INVENCIÓN NUESTRA (biblia). Ancho real del Brazo en ese punto NO VERIFICADO. |
| 58 | «una playa de piedras, al pie de una ladera de coihues y cipreses»; «Acá es hondo enseguida»; «el lago crecido» | Verosímil; orilla del Brazo y nivel del lago en noviembre de 1952 NO VERIFICADO (Resp. 18). Coihue y ciprés: vegetación de la zona ([huemul], WP-ES 4, y dossier). |
| 59 | Malacate, rodillos, túnel apuntalado, cámara de piedra | INVENCIÓN NUESTRA. |
| 60 | «En la piedra el ruido fue tan grande que Tomás dejó de oír del lado izquierdo» | **Cambio desde la v7.** Verosímil: sordera transitoria por disparos en recinto cerrado. Sin afirmación histórica. |
| 61 | Reloj de bolsillo «de tapa de níquel con un tiento por cadena», sin marca | OK: Resp. 20. |
| 62 | «Marcaba las seis y cuarto»; «El cielo estaba claro arriba, de un celeste lavado, y la playa todavía estaba en la sombra de la ladera» | OK: sol a −0,7° a las 06:15, sale 06:16–06:18 (dossier y v7). |
| 63 | «con la primera luz en las copas» | OK: sol rasante pasadas las 06:16. |
| 64 | «—El General quiere que esto no haya existido nunca.» | INVENCIÓN NUESTRA dicha por un personaje, sin confirmar (biblia; dossier, Riesgos). El narrador no la respalda. Para el modo riesgos. |

## Dudosos o erróneos

Ninguno presenta LEYENDA o invención como hecho histórico; ninguno es bloqueante. Los cinco venían de versiones anteriores; uno empeoró con la v14 y otro tiene ahora fuente en contra.

1. **Venus al despertar (escena 1).** «Encima del médano, donde antes no había nada, había una luz blanca que no titilaba, más fuerte de lo que había sido la estrella gorda.»
   Problema: el despertar cae hacia las 05:00–05:15 (caja detenida hacia la 01:00 + «Cuatro horas así»). Venus sale a las 05:08 (acimut 69°); a las 05:15 está a 1,0° de altura; a las 05:30, a 3,4°; a las 06:00, a 8,3° (PyEphem 4.2.1, cálculo de la v7). A 1–3° un astro **titila fuerte**, se ve amarillento y la extinción le quita unas tres magnitudes; desde el pie de un médano alto, la cresta lo tapa. La v7 decía «quieta»; la v14 dice explícitamente «que no titilaba» y «más fuerte» que Júpiter visto a 31°, que es justo lo que a esa altura no pasa.
   Corrección: (a) que al despertar Javier solo note que la estrella gorda ya no está, y vea la luz blanca encima del médano más tarde (al levantarse o cuando llega la camioneta: Zubiría llega antes de las 06:37 y a las 06:00 Venus ya está a 8°, blanca y casi sin titilar); o (b) dejarla baja, «sobre el lomo del médano, temblando». Fuente: dossier, Resp. 2; cap-00-v7-hechos, Dudosos 1.

2. **«El cabo radiotelegrafista copió el miércoles 18, a la mañana, una señal de la Escuadra… el *Mendoza* informaba un periscopio frente a San Antonio Este.»**
   Problema: el único mensaje publicado con ese contenido es de las **19:15** del 18/07 («De la Escuadra de Mar. 18 de julio de 1945. 19.15. Retransmito señal Mendoza diciendo EGA periscopio San Antonio Este», [MdP], transcripción de patagonia-argentina.com, nivel 4). La versión de nivel 3 (Más Río Negro) es un mensaje del 19 sin nombre de buque. No es especulación como hecho, pero un lector que busque el mensaje lo encuentra a la tarde.
   Corrección: no dar la hora («copió el miércoles 18 una señal…»). Si la mañana se mantiene, la nota del autor y cap-26 deben tratarla como señal no documentada. Fuente: [MdP], «Mensajes navales»; [UB], 18/07/1945.

3. **«El *Mendoza* buscaba del otro lado del golfo…»**
   Problema: El Fuerte (Fuerte Argentino, junto a Las Grutas), donde fue el ataque, está a 42 km al sudoeste de San Antonio Este, sobre la misma costa oeste del golfo San Matías, del otro lado de la **bahía** de San Antonio. «Del otro lado del golfo» (unos 150 km, hacia la península Valdés) es geográficamente falso.
   Corrección: «del otro lado de la bahía» o «más al sur, por la costa». La ficha usa la misma frase: el arquitecto debería corregirla allí también. Fuente: dossier, problema 2 y Distancias (CÁLCULO PROPIO sobre OSM); [UB], 18/07/1945.
   Nota menor: la escena dice que de noche el *Mendoza* «buscaba… y le tiraba cargas»; el mensaje de las 23:00 dice «atacado con bombas hasta oscurecer». Se sostiene si se lee como tráfico atrasado que Zubiría lee de noche; si se quiere exacto, «había buscado… y le había tirado cargas».

4. **«cargas hasta el anochecer, sin novedad»**
   Problema: el texto transcripto del mensaje de las 23:00 es «Hidrófonos vigías denuncian submarino atacado con bombas hasta oscurecer. Posición: proximidades el Fuerte» ([MdP], tras la auditoría: el mensaje no dice «sin novedad»). [UB] y el dossier (Resp. 6) todavía arrastran «sin novedad». No es cita entre comillas, así que no falsea un documento, pero agrega un resultado que el mensaje no da.
   Corrección opcional: «cargas hasta que oscureció» y nada más. Fuente: [MdP], «Mensajes navales de julio de 1945». (Además conviene corregir la línea de [UB], 18/07/1945, y la Resp. 6 del dossier en la próxima pasada de investigación.)

5. **«El 2 era bajo y largo, con techo de chapa y una chimenea de lata.»** (escena 2)
   Problema: ahora hay fuente en contra. [huemul], «Edificios hoy»: «Laboratorio de Richter / Laboratorio II: el más destruido, muros de alrededor de 1,5 m, techo caído» (Río Negro 2019 y *La Nación* 2021, nivel 3, dos fuentes). Un pabellón de muros de un metro y medio no es una construcción liviana de chapa con chimenea de lata, y las ruinas son conocidas por los lectores de Bariloche. No es especulación histórica presentada como hecho, pero sí un edificio real descripto en contra de lo documentado.
   Corrección: quitar «con techo de chapa y una chimenea de lata» o cambiarlo por algo compatible («bajo y largo, de muros gruesos»); la estufa del cuarto no necesita chimenea nombrada. «Números pintados a la cal»: NO VERIFICADO, inocuo. Fuente: [huemul], «Edificios hoy»; dossier, HECHO, Huemul, «Edificios».

## LEYENDA o INVENCIÓN NUESTRA presentada como hecho por el narrador
Ninguna. El objeto, la caleta como lugar de desembarco, Zubiría, el recibo, el parte, la astilla, la bola de acero, el rótulo, la galería y la orden de «el General» se muestran como experiencia de personajes, sin respaldo del narrador en clave histórica. Para el modo riesgos y la nota del autor (no bloqueantes acá): (a) el hombre de impermeable de la escena 2 es reconocible como Richter, persona real, con un objeto que nunca tuvo; (b) «El General quiere que esto no haya existido nunca» le atribuye a Perón, por boca de un personaje, la orden de un crimen; la biblia lo deja sin confirmar y la prosa lo respeta; (c) el *Mendoza* aparece ahora con nombre buscando el periscopio de un parte fabricado: la acción del buque está documentada (nivel 3), el parte es invención; el comandante no aparece; (d) «Ana Levín, Breslau» y «la estancia Dörr»: buscar homonimias en el modo riesgos.

## Citas textuales de obras o documentos reales (para `informes/citas-y-permisos.md`)
- «reacciones termonucleares bajo condiciones de control en escala técnica»: anuncio del Gobierno argentino, 24/03/1951 (Perón). Escena 2. Fuente: Canal 26, 29/07/2026 (3); la misma frase en inglés en Wikipedia, «Huemul Project», citando a Cabral 1987. Extensión: 9 palabras. Documento oficial: dominio público. Acción: OK. Redacción castellana sostenida por una sola fuente abierta.
- No hay otras citas reales: el recibo, el parte, «Recibido. Sin novedad en el puesto.», el rótulo de los cajones y las frases en alemán son invención. La señal del *Mendoza* y el resumen de las cargas van en estilo indirecto, sin comillas.

## NO VERIFICADO en la prosa (sin efecto visible; no hay que cambiar nada)
Edad de enganche de un voluntario; «Mro.» como abreviatura; capacidad del bote de goma; modelo del transmisor; extensión de la bajamar en esa playa; hora de las emisiones de radio del 10/07/1945 y del 24/03/1951; difusión radial del anuncio; fuerza de la guardia de Huemul; números pintados en los pabellones; estado de la isla en noviembre de 1952; rótulo de los explosivos; ancho del Brazo y orilla de la galería; nivel del lago en noviembre de 1952. Total: 13.

BLOQUEANTES: 0
