# cap-00-v7: verificación de hechos

Borrador: `borradores/prologo/cap-00-v7.md`. Contra: `dossiers/cap-00.md` (y [UB], [MdP], `investigacion/fisica.md`; ficha `escaleta/prologo/cap-00.md`; `decisiones.md`). Fecha: 2026-11-02.
Base: el informe de la v1 (`cap-00-v1-hechos.md`). Acá se revisa el texto completo de la v7, se marca qué se corrigió desde entonces y qué sigue abierto.
Cálculos repetidos en esta llamada con PyEphem 4.2.1 (caleta 41,005° S, 64,108° O; Brazo 40,708° S, 71,718° O; isla Huemul 41,103° S, 71,397° O; UTC−3). Días de la semana comprobados con el calendario de Python.

## Revisados

### Escena 1 (Caleta de los Loros, 6–7/07/1945)
| # | Cita breve | Resultado |
|---|---|---|
| 1 | «la noche del viernes 6 de julio» | OK: 6/07/1945 fue viernes. |
| 2 | «Eran las ocho y media… no quedaba luz… desde las siete» | OK: fin del crepúsculo náutico 19:05 (dossier, Resp. 2). |
| 3 | «el médano alto que cerraba la caleta por el este»; centinelas mirando a tierra | OK: médano al este, acantilados al oeste (dossier, HECHO, geografía). |
| 4 | «A la izquierda, hacia el oeste, a varios kilómetros, sobre la barranca… una sola ventana» | OK: la ventana ficticia queda al oeste y sin nombre, como pide el dossier (LEYENDA Bochi de Paesani). |
| 5 | «alto en el noroeste, … una estrella gorda que no titilaba… arriba del hombro izquierdo» | OK: Júpiter, mag. −1,7, a 31,5° de altura y acimut 311° a las 20:30 (recalculado). Mirando al norte, el NO queda a la izquierda. |
| 6 | El cabo va «a caballo» hasta el rancho | Verosímil: huellas de campo, «a caballo, en sulky o en camioneta» ([MdP], «Cómo se llegaba»). |
| 7 | Manta terciada, elástico de invierno, blusa, borceguíes, Mauser con bayoneta de la Marina | OK: [MdP] Textura; dossier, Textura escena 1. |
| 8 | «un año de marinero voluntario»; sacado «de la Base Naval Mar del Plata en junio»; «en el tren» | Que no sea conscripto: OK ([MdP], «Conscripción»). Edad de enganche: NO VERIFICADO (dossier, Resp. 8), sin efecto en la página. Tren: verosímil (puente Viedma–Patagones desde 1931 y línea San Antonio–Viedma, [MdP]). |
| 9 | «El viento venía del oeste, de la meseta, seco» | Menor, sigue de la v1 (Dudosos 6 de la v1): sin efecto en la escena. No se repite abajo. |
| 10 | «Hacia las nueve, con el agua alta (la había oído subir toda la tarde…)» | OK: pleamar ~21:45; bajamar anterior ~15:35 (CÁLCULO PROPIO del dossier, ±1 h). |
| 11 | Diésel que «se calló de golpe» | OK: paso a eléctricos [UB, Textura]. |
| 12 | «a más de un kilómetro, … una forma baja y larga… y en el medio una torre» | OK: IXC de 77 m, de noche solo la torre (dossier, Textura). |
| 13 | Bote de goma con cinco hombres | Verosímil; capacidad NO VERIFICADO (dossier, Resp. 5). |
| 14 | «una caja con una manivela arriba y un carrete de alambre» | OK: transmisor tipo NS2, 500 kHz, generador a manivela y alambre de antena (dossier, HECHO). Modelo del U-530: NO VERIFICADO, y la prosa no lo nombra. |
| 15 | «le dio un negro» | OK: el tabaco negro dominaba el mercado (dossier, Resp. 12). Sin marca: cumple. |
| 16 | Recibo: «San Antonio Este, 7 de julio de 1945… suboficial navegante… un (1) cuaderno de navegación» | INVENCIÓN NUESTRA (P-d del dossier), copiado fiel. «Suboficial navegante»: OK (uboat.net, crew; ver v1). **Corregido desde la v1:** la fecha adelantada ahora es visible y deliberada («leyó la fecha, que era la de mañana»). |
| 17 | «Mro. Javier Freire» | Abreviatura NO VERIFICADO para 1945; no es error visible. |
| 18 | «Lesen. Jemand soll lesen.» / «Nicht ansehen» / «Mann», «Kiste» / «Es schreibt mit» | OK: alemán correcto y natural (dossier, Resp. 13). Invenciones, no citas. |
| 19 | «En la hora y media que había tardado, la marea había empezado a bajar… el canto rodado y después una franja de tosca lisa» (pasadas las 23:00) | **Corregido desde la v1** («se había ido» → «había empezado a bajar»). A las 23:15 bajó ~15 % del rango (≈1 m); en una costa de pendiente muy suave eso descubre una franja: verosímil. «Ya no se podía entrar a la caleta»: verosímil por el calado de la lancha cargada. |
| 20 | «Hacia la una, una ola más larga…» | OK: caja detenida hacia la 01:00 (decisiones.md, 2026-11-01, P-a). |
| 21 | Visión: «Ana Levín, Breslau»; «una isla de piedra… gente con cadenas en los tobillos»; palabra que «chasqueaba en la lengua» | INVENCIÓN NUESTRA. Breslau es el nombre alemán correcto de la época. La isla alude sin nombrarla a Shark Island; la ficha prohíbe el nombre y la prosa cumple. Las consonantes de chasquido son propias de las lenguas khoisan (nama), coherente con la alusión; no se afirma nada. |
| 22 | «Encima del médano, donde antes no había nada, había una luz blanca y quieta» (al despertar) | **Sigue abierto**: ver Dudosos 1. |
| 23 | «Cuatro horas así»; «Montiel era correntino, conscripto de la clase 24, tres años mayor que él» | OK: 01:00 + 4 h ≈ 05:00–05:15; la clase 1924 estaba bajo bandera (dossier, Resp. 8); 1924 frente a 1927 son tres años. |
| 24 | «cientos de metros de limo, de canto rodado y de tosca con charcos, … el agua… recién empezaba a volver» | OK: bajamar ~03:55; hacia las 05:00–05:15 volvió ~7–10 % del rango. Materiales: los del dossier (Textura, Marea). |
| 25 | «una uña de luna finísima… sobre el golfo, al este», al trepar a la meseta | OK: sale 06:37:30, acimut 62°, 6 % (recalculado). |
| 26 | «El martes 10… un submarino alemán se había rendido esa madrugada en Mar del Plata» | OK: 10/07/1945 fue martes; rendición del U-530 ese día [UB]. Hora de la emisión: NO VERIFICADO, la prosa no la fija. |
| 27 | «Días después, la radio dijo que no había desembarcado a nadie» | OK: contenido del comunicado del Ministerio de Marina [UB]; *Time*, 23/07/1945. Sin comillas: cumple la Resp. 7. |
| 28 | «el miércoles 18, a la mañana… el *Mendoza* informaba un periscopio frente a San Antonio Este» | Día OK (miércoles). Contenido OK con reservas; hora: ver Dudosos 2. |
| 29 | «El buque de la mañana buscaba su submarino del otro lado del golfo y le tiraba cargas de profundidad» | Ver Dudosos 3. |
| 30 | «cargas hasta el anochecer, sin novedad» | Ver Dudosos 3 (b). |
| 31 | «Desde el puesto no se veía nada y no se oía nada» | OK: resuelve el problema 2 del dossier (42 km; P-c). |
| 32 | «Eran diecisiete» | INVENCIÓN NUESTRA (cuenta de Javier, no dato del narrador). OK. |
| 33 | Zubiría «capitán de corbeta», sin servicio nombrado | OK: sin «S.I.N.» en 1945 (dossier, Resp. 9). |
| 34 | El puesto de San Antonio Este, la lancha del destacamento, el parte, la quema | INVENCIÓN NUESTRA (decisiones.md). El topónimo «San Antonio Este» aparece en el mensaje naval de 1945 ([MdP]): no es anacrónico. |

### Escena 2 (Huemul, marzo de 1951)
| # | Cita breve | Resultado |
|---|---|---|
| 35 | «Tomás Yáñez tenía catorce años, cumplía quince en mayo» | OK con la biblia (n. 9/05/1936). |
| 36 | «desde hacía dos [años] venía a la isla todas las semanas» | Menor: dos años antes de marzo de 1951 es comienzo de 1949; la construcción empezó en julio de 1949 (nivel 4, NO VERIFICADO) y la biblia dice «desde 1949». Se lee como número redondo; no es error visible. |
| 37 | «la estancia Dörr» | INVENCIÓN NUESTRA (biblia, personajes: «ficticio, sin vínculo con dueños reales»). La coincidencia con estancias reales queda para el modo riesgos. |
| 38 | «la puerta de atrás del Laboratorio 2» | OK: el dossier recomienda el Laboratorio 2. |
| 39 | Muelle, guardias, remito, «el zumbido de la usina» | OK: usina en la lista de edificios (Canal 26, 27/01/2026, 3); «fuerte custodia militar» (Diario Uno, 3). Fuerza de la guardia: NO VERIFICADO, la prosa no la nombra. |
| 40 | «ladrillo nuevo… bolsas de cemento… una zanja abierta» | Verosímil: obras en curso en marzo de 1951 (pozo de 14 m, nivel 4). Textura. |
| 41 | «Los pabellones tenían números pintados a la cal. El 2 era bajo y largo, con techo de chapa y una chimenea de lata.» | **Sigue abierto**: ver Dudosos 4. |
| 42 | Hombre de impermeable sobre guardapolvo, pelo revuelto, no se lo oye hablar, sin nombre | OK como mirada: impermeable y pelo revuelto (Dujovne Ortiz vía Wikipedia, una fuente); no hablaba castellano (VERIFICADO, dossier). |
| 43 | Cajas «con un vidrio redondo y una aguja, y un cable… a un tubo»; «chasquear todas juntas» | Verosímil: contadores Geiger en la isla ([huemul]); modelo NO VERIFICADO. Agujas en cero y la bola en el aire: INVENCIÓN NUESTRA. |
| 44 | «las cuatro horas de lago hasta el Brazo» | OK: 50–55 km, 3,5 a 5 h (dossier, Resp. 18). |
| 45 | «El sábado 24 de marzo… un anuncio del Gobierno… «reacciones termonucleares bajo condiciones de control en escala técnica»» | Fecha OK (sábado; [huemul], *Time*). Frase OK (Canal 26, 29/07/2026, 3; v1 la reabrió y es textual). Difusión radial, hora y locutor: NO VERIFICADO; es la PROPUESTA de la Resp. 16 y la prosa no afirma nada falso. Ver Citas. |

### Escena 3 (noviembre de 1952)
| # | Cita breve | Resultado |
|---|---|---|
| 46 | «Muestras de mineral. Yacimiento Huemul (Mendoza)» | OK: la CNEA anunció en mayo de 1952 el yacimiento uranífero «Huemul», en Mendoza (`investigacion/fisica.md`, CNEA, 1). El rótulo es INVENCIÓN NUESTRA sobre un dato real. |
| 47 | «la tardecita del sábado 15 de noviembre de 1952, con el sol bajando detrás de la cordillera» | OK: sábado; puesta 20:44 en Huemul (recalculado). Clausura en noviembre de 1952: VERIFICADO ([huemul]); la ocupación del 22 (nivel 4) no se menciona. |
| 48 | «la usina, por primera vez… callada»; soga cortada en el pilote | INVENCIÓN NUESTRA / textura. Estado de la isla en noviembre: NO VERIFICADO, sin afirmación histórica. |
| 49 | «tres cajones chicos con la palabra «Explosivo» pintada en rojo» | Rótulo y marca NO VERIFICADO (Resp. 19); genérico: OK. |
| 50 | «Ocho a bordo» | OK: Anselmo, Tomás, dos alemanes, el de civil y tres hombres. |
| 51 | «Zarparon a las nueve menos cuarto, con la puesta» | OK: puesta 20:44. |
| 52 | «el viento del oeste les dio de frente… ola corta» | OK: rumbo NO, viento dominante O-NO (SMN vía Wikipedia, dossier). |
| 53 | «Pasada la medianoche reconoció la costa… Hacia la una y media» | OK: 20:45 + 4 h 45 min (dossier, Resp. 18). |
| 54 | «la ladera de enfrente… a dos kilómetros de agua»; «el compresor, la tierra removida»; «Un cateo» | Distancia: INVENCIÓN NUESTRA (biblia, R15); ancho real del Brazo en ese punto NO VERIFICADO. Compresor en una obra de 1952: verosímil. |
| 55 | «una playa de piedras, al pie de una ladera de coihues y cipreses»; «Acá es hondo enseguida» | Verosímil; orilla del Brazo NO VERIFICADO (dossier, Resp. 18). |
| 56 | «el lago crecido» | Verosímil en primavera; nivel de noviembre de 1952 NO VERIFICADO. |
| 57 | Malacate, rodillos, túnel «apuntalado de troncos», cámara de piedra | INVENCIÓN NUESTRA. |
| 58 | Reloj de bolsillo «de tapa de níquel con un tiento por cadena», sin marca | OK: Resp. 20. |
| 59 | «Marcaba las seis y cuarto»; «El cielo estaba claro arriba, de un celeste lavado, y la playa todavía estaba en la sombra de la ladera» | **Corregido desde la v1** (era las cinco y media). Sol a −0,7° a las 06:15, sale 06:18 en el Brazo (recalculado): cielo celeste y playa en sombra, correcto. Coincide con la biblia (Tomás despierta a las 06:15). |
| 60 | «con la primera luz en las copas» (cuando se va el de civil) | OK: pasadas las 06:18, sol rasante en las copas altas de la ladera. |
| 61 | «—El General quiere que esto no haya existido nunca.» | INVENCIÓN NUESTRA, dicha por un personaje y sin confirmar (biblia; dossier, Riesgos). El narrador no la respalda. Anotada para el modo riesgos. |

## Dudosos o erróneos

Ninguno presenta LEYENDA o invención como hecho histórico; ninguno es bloqueante. Los cuatro venían de la v1 y siguen en la v7.

1. **Venus al despertar (escena 1).** «Lo primero que vio fue el cielo… Encima del médano, donde antes no había nada, había una luz blanca y quieta, más brillante que cualquier estrella que hubiera visto en su vida.»
   Problema: la caja se detiene «hacia la una» y Montiel dice «Cuatro horas así»: el despertar cae hacia las 05:00–05:15 (la ficha dice 05:15). Venus sale a las 05:08 (acimut 69°); a las 05:00 está a −1,1°, bajo el horizonte; a las 05:15, a 1,0°; a las 05:30, a 3,4°; a las 06:00, a 8,3° (PyEphem, esta llamada). A 1° titila fuerte, se ve amarillenta y la extinción le quita unas tres magnitudes; desde el pie de un médano «alto» la cresta la tapa. «Blanca y quieta, encima del médano» pide 8–10° de altura, es decir, hacia las 06:00.
   Corrección (sin tocar la estructura): (a) que al despertar Javier solo note que la estrella gorda ya no está, y vea la luz blanca encima del médano más tarde, al levantarse o cuando llega la camioneta (Zubiría llega antes de las 06:37, y a las 06:00 Venus ya está a 8°); o (b) dejarla «baja, sobre el lomo del médano, temblando», sin «quieta». La ficha (beat 6) fija esta imagen con la hora 05:11 del dossier, que es la de la salida astronómica sobre horizonte plano, no la de su aparición sobre el médano (Necesidad 3 de la ficha, abierta; continuidad v5, N-6). Fuente: PyEphem 4.2.1; dossier, Resp. 2.

2. **«El cabo radiotelegrafista copió el miércoles 18, a la mañana, una señal de la Escuadra… el *Mendoza* informaba un periscopio frente a San Antonio Este.»**
   Problema: el único mensaje publicado con ese contenido es de las **19:15** del 18/07 («De la Escuadra de Mar… 19.15. Retransmito señal Mendoza diciendo EGA periscopio San Antonio Este», [MdP], transcripción de patagonia-argentina.com, nivel 4). La ficha (beat 7) eligió la mañana y continuidad (v3 y v5, A-3) dejó el problema para cap-26. No es especulación como hecho, pero el lector que busque el mensaje lo va a encontrar a la tarde. Además, que el aviso venga del *Mendoza* se apoya solo en esa transcripción de nivel 4 (la nota de Más Río Negro, nivel 3, cita un mensaje del 19 que dice «Periscopio-San Antonio Este» sin nombrar buque).
   Corrección: la más barata es no dar la hora («El cabo radiotelegrafista copió el miércoles 18 una señal…»), que deja abierto si es la de las 19:15 u otra anterior. Si la mañana se mantiene, la nota del autor y cap-26 deben tratarla como señal no documentada. Fuente: dossier, HECHO, Armada, y Resp. 6; [MdP], «Mensajes navales».

3. **Coda de la noche del 18.**
   (a) «El buque de la mañana buscaba su submarino **del otro lado del golfo**»: El Fuerte (Fuerte Argentino) está a 42 km al sudoeste de San Antonio Este, sobre la misma costa oeste del golfo, del otro lado de la boca de la bahía de San Antonio; «del otro lado del golfo» (unos 150 km, hacia Valdés) es geográficamente falso. Corrección: «más al sur, por la costa» o «del otro lado de la bahía». La ficha (l. 76 y l. 193) usa la misma frase: el arquitecto debería corregirla allí también.
   (b) «El buque de la mañana… le tiraba cargas»: le atribuye las cargas al *Mendoza*, buque real con comandante real (dossier, Riesgos: no sugerir nada sobre él). El mensaje de las 23:00 no nombra buque. Riesgo bajo, porque solo dice que buscaba y atacaba, lo que hacía la Escuadra; anotar para el modo riesgos. Corrección opcional: «la Escuadra buscaba…».
   (c) «cargas hasta el anochecer, **sin novedad**»: el texto transcripto del mensaje de las 23:00 es «Hidrófonos vigías denuncian submarino atacado con bombas hasta oscurecer. Posición: proximidades el Fuerte» ([MdP], tras la auditoría: «NO DICE» «sin novedad»). «Sin novedad» es paráfrasis de Zubiría y no figura en la fuente; el dossier (Resp. 6) todavía lo arrastra. No es cita, así que no falsea un documento, pero agrega un resultado que el mensaje no da. Corrección opcional: «cargas hasta que oscureció» y nada más. Fuente: [MdP], «Mensajes navales de julio de 1945».

4. **«El 2 era bajo y largo, con techo de chapa y una chimenea de lata.»** (escena 2)
   Problema: descripción de un edificio real no verificada. Las fuentes del dossier hablan de laboratorios de hormigón (el Laboratorio 1, cilindro de hormigón, nivel 4) y las ruinas que quedan son de hormigón y ladrillo; un lector de Bariloche las conoce. Que el Laboratorio 2 fuera de chapa: NO VERIFICADO.
   Corrección: quitar «con techo de chapa y una chimenea de lata» o cambiarlo por algo neutro («bajo y largo, de paredes gruesas»); la estufa del cuarto no necesita chimenea nombrada. Fuente: dossier, HECHO, Huemul, «Edificios».

## LEYENDA o INVENCIÓN NUESTRA presentada como hecho por el narrador
Ninguna. El objeto, la caleta como lugar de desembarco, Zubiría, el recibo, el parte, la bola de acero, el rótulo, la galería y la orden de «el General» se muestran como experiencia de personajes, sin respaldo del narrador en clave histórica. Para el modo riesgos y la nota del autor, no bloqueantes acá: (a) el hombre de impermeable de la escena 2 es reconocible como Richter (persona real) con un objeto que nunca tuvo; (b) «El General quiere que esto no haya existido nunca» le atribuye a Perón, por boca de un personaje, la orden de un crimen; la biblia lo deja sin confirmar y la prosa lo respeta; (c) el *Mendoza* tirando cargas (Dudosos 3 b).

## Citas textuales de obras o documentos reales (para `informes/citas-y-permisos.md`)
- «reacciones termonucleares bajo condiciones de control en escala técnica»: anuncio del Gobierno argentino, 24/03/1951 (Perón). Escena 2. Fuente: Canal 26, 29/07/2026 (3); la misma frase en inglés en Wikipedia, «Huemul Project», citando a Cabral 1987. Extensión: 9 palabras. Documento oficial: dominio público. Acción: OK. Redacción castellana sostenida por una sola fuente abierta.
- No hay otras citas reales: el recibo, el parte, «Recibido. Sin novedad en el puesto.», el rótulo de los cajones y las frases en alemán son invención. La señal del *Mendoza* y el resumen de las cargas se dan en estilo indirecto, sin comillas.

## NO VERIFICADO en la prosa (sin efecto visible; no hay que cambiar nada)
Edad de enganche de un voluntario; «Mro.» como abreviatura; capacidad del bote de goma; modelo del transmisor; quién tiró las cargas del 18; difusión radial y hora del anuncio del 24/03/1951; fuerza de la guardia de Huemul; aspecto del Laboratorio 2; estado de la isla en noviembre de 1952; ancho del Brazo y orilla de la galería; nivel del lago en noviembre de 1952; rótulo de los explosivos.

BLOQUEANTES: 0
