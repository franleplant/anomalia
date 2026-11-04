# cap-05 v7: verificación de hechos

Borrador: `borradores/parte-1/cap-05-v7.md`, leído entero. Lo verifiqué contra `dossiers/cap-05.md` [D05] y, donde el dossier las cita, contra `dossiers/cap-01.md` [D01], `investigacion/anomalia-atlantico-sur.md` [AAS], `investigacion/patagonia-hoy.md` [PAT], `investigacion/uritorco.md` [URI], `informes/auditoria-fuentes-cap-05.md` y `cap-04.md`. Partí de `cap-05-v1-hechos.md` y revisé de nuevo cada dato, incluidos los cambios de v2 a v7 (`cap-05-v7-cambios.md`: H-41 «dos semanas antes», la luna del sábado, el chat «más arriba»). Fecha: 2026-11-04.
Niveles de fuente: (1) primario u oficial, (2) académico, (3) prensa establecida, (4) lo demás.

Fechas de la acción (comprobadas con Python): martes 28/4/2026, miércoles 29, jueves 30, viernes 1/5 (feriado nacional), sábado 2/5. Hacia atrás: lunes 13/4, martes 14/4, miércoles 15/4, miércoles 22/4: correctas.

---

## Bloqueantes

Ninguno. El narrador no presenta ninguna LEYENDA ni especulación como hecho histórico. «La nave» y «la ciencia por fin nos da la razón» son palabra de Ismael (LEYENDA contactista atribuida a un personaje, [D05], [URI]); los metamateriales de ovni están solo en el asunto del correo de un remitente anónimo. El informe de Constituyentes, el comunicado de la CNEA, el acta y la faja, *La Sonda*, Zubiría y el correo de P. Freire son INVENCIÓN NUESTRA (biblia y PROPUESTAS de D05). Hay un error de hecho sobre una persona real (H-1, la hora del *Nimitz*), que se corrige pero no es especulación presentada como historia.

---

## Errores y dudas

### H-1. «el zócalo decía que el presidente iba en camino al *Nimitz*» / «Arriba, en la tele, el presidente todavía no había llegado al barco» (persona real, hora; CORREGIR, no bloqueante; viene de v1, C-2, sin atender)
**Problema:** las fuentes abiertas ahora ubican el aterrizaje cerca del mediodía, no a la tarde:
- A24, nota fechada «30 de abril de 2026 - 12:35»: «Milei partió en avión desde Aeroparque a las 10 de la mañana»; «La comitiva argentina aterrizó cerca del mediodía en el portaaviones»; bajada: «El Presidente llegó al mediodía a bordo de un avión» (https://www.a24.com/politica/milei-visita-el-portaaviones-uss-nimitz-y-participa-la-inauguracion-ejercicios-militares-conjuntos-n1551297, abierta hoy) (3).
- Agenda Malvinas (15:37): «aterrizó esta mañana en la cubierta de vuelo» (abierta en v1-hechos) (3-4).
- En contra, solo Perfil (16:44): «desembarcó esta tarde» (auditoría de D05) (3), que puede describir la nota de la tarde y no la hora del aterrizaje.

«En camino» en el primer vistazo del mediodía es apenas sostenible; pero la última línea cae después de la charla con el estudiante (pasado el mediodía, cuando A24 ya publicaba que había llegado) y afirma que el presidente «todavía no había llegado»: con dos fuentes en contra, es probablemente falso. Es un hecho fechado sobre una persona real.
**Corrección:** que la tele no fije si llegó o no. Zócalo: «EL PRESIDENTE EN EL NIMITZ» o «EJERCICIO NAVAL FRENTE A MAR DEL PLATA»; última línea: «Arriba, en la tele, volvía el portaaviones.» o quitarla. El portaaviones desde un helicóptero, los aviones en cubierta y el helicóptero que baja quedan bien (F/A-18 y MH-60, [D05]).

### H-2. «una camioneta con patente de Buenos Aires» (sugerencia)
**Problema:** desde 1995 las patentes argentinas no indican la provincia: «el empadronamiento fue a nivel nacional, con lo cual cada provincia dejó de estar identificada», y eso «tampoco fue recuperada con las patentes actuales, que debutaron en 2016» (Autoweb, «Historia: cuando cada provincia tenía su propia patente», https://www.autoweb.com.ar/?p=22753, abierta hoy) (3-4; coincide con Wikipedia, «Vehicle registration plates of Argentina», vista en búsqueda, 4). Lucía no puede saberlo por la chapa.
**Corrección:** «una camioneta con el marco de patente de una concesionaria de Buenos Aires», o «una camioneta con una calcomanía de un club de Buenos Aires», o simplemente «una camioneta de turistas».

### H-3. «difiere en −18,8 %» (redondeo; sugerencia, heredada de v1, D-1)
Con las cifras que muestra el propio informe, (1,370 − 1,686) / 1,686 = −18,74 % → −18,7 %. El −18,8 % de D05 sale de 1/0,73 sin redondear (−18,75 %, en el borde). Puede quedar; un lector que haga la cuenta con la tabla obtiene −18,7.

### H-4. «la luna ya había salido baja sobre el lago, del lado del pueblo» (nuevo en v7; correcto con un matiz)
CÁLCULO PROPIO (fórmulas de baja precisión, ±1-2°; Python, archivo de trabajo en el scratchpad): luna llena el 1/5/2026; el sábado 2 sale hacia las 19:00 por el ESE (acimut ~123°) y a las 21:00 está a unos 20° de altura, acimut ~106°. «Ya había salido» y «baja»: bien. «Del lado del pueblo»: bien, desde Melipal el centro queda al este. «Sobre el lago»: aproximado; a 106° la luna está algo al sur de la línea de la costa, encima del pueblo más que del agua. Sin cambio obligatorio (la nubosidad del día, NO VERIFICADO, no se afirma).

### H-5. «el López tenía nieve nueva hasta la mitad, la del fin de semana anterior» (clima; NO VERIFICADO, heredado, sin cambio obligatorio)
Solo hay un pronóstico de frente frío con probable nieve para el 25-26/4 [D05]; ningún registro. Verosímil dentro de la ficción.

### H-6. Comunicado de la CNEA: revisión interna por «manipulación de datos y uso de material sensible» (institución real; nota para riesgos)
Comunicado inventado atribuido a un organismo real, leído por la tele. Lo registra D05 como INVENCIÓN NUESTRA; el narrador no lo presenta como hecho histórico. Para `informes/riesgos-personas-reales.md` y la nota del autor: riesgo bajo.

---

## Revisados

| # | Cita breve | Resultado |
|---|---|---|
| 1 | Encabezado: CNEA, Centro Atómico Constituyentes, Laboratorio de Química Analítica; N.º QA-2026-0417 | Bien. El laboratorio existe y hace análisis isotópicos con TIMS e ICP-MS cuadrupolar [FIS, CNEA] (1). Número inventado, sin firma de persona real. |
| 2 | «Dra. L. Etchart, Centro Atómico Bariloche. Muestra: S-114-B […] sección inferior» | Bien. Coincide con cap-03 (lámina de abajo). |
| 3 | «digestión en tubo de Carius (agua regia, 240 °C, 16 h). Separación por intercambio aniónico. TIMS en modo negativo y ICP-MS cuadrupolar. Corrección de fraccionamiento de masa con patrón»; «Dieciséis horas de ácido en vidrio sellado, la columna» | Verosímil. PROPUESTA de D05: tubo de Carius (Shirey y Walker 1995, texto NO VERIFICADO); TIMS negativo para iridio, Shao et al. 2019 (2). |
| 4 | «1,370 ± 0,003»; «1,371 ± 0,007»; «Patrón: 1,686 ± 0,002» | Bien. 1/0,73 = 1,370; ¹⁹³Ir/¹⁹¹Ir natural 1,686 (CIAAW, [D01]) (1). ±0,003 con 100 ng: conservador (Shao 2019, mejor que 0,2 % con 10 ng) (2). |
| 5 | «Blanco: Ir < 0,01 ng. Ir total: ~100 ng»; «Cien nanogramos del grano contra unos picogramos de la matriz»; «inferior a 1:10.000» | Bien. CÁLCULO PROPIO de D05 (6 pg de iridio de corteza; blanco < 10 pg). |
| 6 | «uno sobre 1,370 daba 0,730. Su cifra había sido 0,731, 0,729 y 0,731 […] caía en el medio» | Bien. 1/1,370 = 0,7299; promedio 0,7303 (cap-01, [D01]). |
| 7 | «No se conoce material terrestre ni meteorítico con esta composición» | Bien. Meteoritos con iridio de composición natural ([D01], [FIS]). |
| 8 | «difiere en −18,8 %» | Ver H-3. |
| 9 | «una línea punteada en 0,593, el iridio de cualquier roca de la Tierra»; «el cociente 191 sobre 193» | Bien. 1/1,686 = 0,5931 (CIAAW) (1). |
| 10 | «El litio de la superficie, que era de un reactivo»; «Los hidruros de osmio y de platino, que podían caer en las mismas masas» | Bien. ¹⁹⁰Os/¹⁹⁰Pt + H = 191; ¹⁹²Os/¹⁹²Pt + H = 193: interferencias isobáricas reales. Litio: cap-01. |
| 11 | «La calibración de la escala de masas, rehecha»; «El corte con galio, la zanja, las capas […] treinta micrones» | Bien. Haz de galio del TOF-SIMS del CAB [D01] (3); treinta micrones, cap-03. |
| 12 | Computadora de análisis «la compartida», cuenta del grupo; la pantalla del instrumento pide usuario y contraseña | Verosímil (NO VERIFICADO, D05). Respeta la separación análisis / instrumento que pide D05. |
| 13 | La pantalla de cambio de contraseña de la red del Centro; usuario de red que «abría también el programa del instrumento» | Verosímil; autenticación única en el CAB NO VERIFICADO (decisión de la ficha, D05). |
| 14 | «El programa de la oficina no editaba el texto de un PDF; dejaba poner encima una caja de texto libre»; caja «con otra letra, un poco corrida» en la captura | Bien. Acrobat Reader: anotaciones y texto libre sí, edición de texto no (Adobe, https://www.adobe.com/acrobat/pdf-reader.html) (1). PROPUESTA de D05. |
| 15 | «tres corridas; 15/4, 22.41» | Bien. Tercera corrida, miércoles 15/4, 22.41 (cap-01). |
| 16 | Lista de sesiones: «miércoles 22, de 03.12 a 04.40» | Bien. Cap-03; 22/4/2026 fue miércoles. |
| 17 | PDF enviado el miércoles a las 10.04; figura en un portal el jueves 9.40 | Bien. Cumple el problema 4 de D05. |
| 18 | Portales: «dice haber hallado», foto de credencial, círculo rojo, «fuentes del Centro Atómico»; 4, 11, 20 portales; ningún medio con nombre | Bien. Textura y Riesgos de D05. |
| 19 | «LA FÍSICA DE LOS MARCIANOS» | Bien. Inventado, sin canal real. |
| 20 | Portaaviones «frente a Mar del Plata, con aviones alineados en la cubierta»; «un helicóptero que bajaba a la cubierta» | Bien. *Nimitz* en la ZEE frente a Mar del Plata, F/A-18 y MH-60, 30/4/2026 (Ámbito, Perfil, [D05]) (3). |
| 21 | «el presidente iba en camino»; «todavía no había llegado al barco» | Ver H-1: error probable. |
| 22 | Revisión interna de la CNEA; «Es la palabra del comunicado» | Bien. «Revisión» es la palabra pública; la figura formal sería la información sumaria (Decreto 467/99, art. 3, 34, 38) (1); la prosa no la nombra. Ver H-6. |
| 23 | Precinto de la muestra y el lote; «El equipo seguí usándolo […] Tu usuario no te lo toca nadie» | Bien. El reglamento no prevé suspender el acceso en una información sumaria (D05, Respuesta 3). Procedimiento de resguardo de la CNEA: NO VERIFICADO, verosímil. |
| 24 | Técnico de Protección Radiológica, «Vengo por el rótulo del lote. No es que haga falta»; dosímetro en la solapa | Bien. Problema 3 de D05. |
| 25 | «el mismo que dos semanas antes se había llevado H-41» (cambio de v7) | Bien. H-41 retirada el 14/4; el acta es el 30/4: dieciséis días. |
| 26 | Acta con membrete, observaciones, «una (1) caja conteniendo fragmento de roca incluido en resina, rotulado S-114», número de faja; faja de papel engomado con sello violeta | Verosímil. Textura de D05 (formulario de la CNEA NO VERIFICADO). |
| 27 | «Lámina superior de S-114, 1,5 mm, cara pulida, inclusión expuesta» | Sin dato externo; verosímil. Para continuidad. |
| 28 | «panadería de la Bustillo»; «bola de fraile», «medialuna», «cortados» | Bien. Av. Bustillo [PAT]; nombres rioplatenses. |
| 29 | Parada del colectivo sobre la Bustillo frente al Centro; portón de atrás | Bien. CAB sobre la Bustillo, km 9,5 [PAT]. Portón: invención verosímil. |
| 30 | Horas de luz: madrugada a oscuras; sol en el bar a media mañana; salida a las siete | Bien. Amanecer ~08:20, atardecer ~18:50 (CÁLCULO PROPIO de D05). |
| 31 | «La calefacción del pabellón se cortaba a la medianoche»; «La revista tarda un mes en asignar referí» | Invención verosímil. |
| 32 | «viernes mediodía»; «el viernes, por el feriado» | Bien. 1/5 feriado nacional (Día del Trabajador). |
| 33 | Ahumador que «marca 70 grados todo el día» | Bien. Ahumado en caliente, 60-80 °C (práctica general). |
| 34 | Desvío de ripio a Colonia Suiza; el López encima | Bien según [PAT] y `lugares.md` (fuente no abierta en la auditoría de [PAT]: NO VERIFICADO, sin cambio). |
| 35 | «camioneta con patente de Buenos Aires» | Ver H-2. |
| 36 | «el López tenía nieve nueva hasta la mitad» | Ver H-5. |
| 37 | Turistas «con camperas de esquí»; «trucha al peso y ciervo en fetas»; «leña de frutal» | Bien. Textura de D05. Feria del 1/5/2026: NO VERIFICADO; la prosa no la nombra. |
| 38 | «cocina económica» | Bien. Cocina a leña, uso rioplatense. |
| 39 | «El de Hermanus […] la Anomalía se corrió un kilómetro y medio este mes» | Bien. Observatorio magnético real de Hermanus (`personajes.md`, [AAS]); el mínimo se corre unos 18-20 km por año ([AAS], ESA 2020) (1), unos 1,5 km por mes. Corrige D-3 de v1. |
| 40 | «Un portaaviones. Ese ya está más adentro que nosotros» | Bien. Frente a Mar del Plata la AAS es más honda que en Bariloche (23.050 contra 25.280 nT en 2026, [AAS], cálculo IGRF-14 coherente con ESA). Corrige C-1 de v1. |
| 41 | Video de Ismael: vertical, filmado por otro, luz de tarde, cerro pelado, mantel, mayúsculas, subtítulos automáticos con errores («Juan Mul») | Bien. Formato de [URI] y D05; sin cuenta real ni nombre del cerro. |
| 42 | Ismael: «Hermanos», «la nave», «Treinta años nos dijeron que estábamos locos»; «Esta es mi piedra de Huemul» | LEYENDA atribuida a un personaje / INVENCIÓN NUESTRA. El narrador no la afirma. |
| 43 | «una física del Centro Atómico Bariloche» (Ismael) | Bien (institución real; la afirmación es del personaje y de la ficción). |
| 44 | «en 1987 había perdido cuarenta minutos en la ruta 23, entre Jacobacci y Maquinchao» | Bien. La RN 23 pasa por ambas localidades de Río Negro. Relato de un remitente. |
| 45 | «Tres ufólogos con la misma firma de un congreso de Victoria» | Bien. Victoria (Entre Ríos) hace un Congreso Internacional de Ovnilogía (C5N, vista en búsqueda en v1) (3). Sin nombres. |
| 46 | «una agencia de viajes que ofrecía un paquete a Capilla del Monte» | Bien. Turismo ovni de Capilla del Monte [URI]. |
| 47 | «los metamateriales de los ovnis eran capas como las suyas» | LEYENDA en boca de un remitente anónimo ([FIS], [D01]). Correcto. |
| 48 | «¿Etchart? ¿La hija del borracho del 97?» | Bien. Anónimo (Riesgos de D05). 1997: `personajes.md`. |
| 49 | *La Sonda*: «Zubiría, capitán de corbeta, revistaba en el Servicio de Informaciones Navales.» | INVENCIÓN NUESTRA. El SIN consta desde 1946; anticipación aceptada por la biblia (cap-04-v7-hechos, D-2). «Revistaba»: verbo correcto. |
| 50 | «P. Freire, capitán de navío (R)»; firma en dos renglones; teléfono de Mar del Plata con característica | Bien. Grado de Pedro (`personajes.md`); «(R)» = retirado. |
| 51 | «H-41: retirada por O. Kreimer, 14/4, 17.40»; firma de gerencia del 13 | Sin dato externo; fechas (lunes 13, martes 14) correctas. Para continuidad. |
| 52 | Chat del 15: «no te enamores de ninguna piedra. el viernes paso con facturas. O.» | Sin dato externo. Para continuidad. |
| 53 | Sábado: la casa cruje «cuando el frío bajó del cerro»; la luna | Madera que cruje al enfriarse: bien. Luna: ver H-4. |
| 54 | «mil ochocientos cuarenta correos […] de a cincuenta por página»; correo en la página veintidós; correo de Freire del viernes a las 22.47 | Coherente (22 × 50 = 1.100 < 1.840). |

---

## LEYENDA o INVENCIÓN NUESTRA presentadas como hecho por el narrador

Ninguna.

## Citas textuales de obras o documentos reales (para `informes/citas-y-permisos.md`)

Ninguna. Todo lo citado en la prosa (informe, mensajes, video, zócalo, *La Sonda*, correo de Freire, acta) es inventado.

## NO VERIFICADO en este capítulo

- Hora exacta del aterrizaje del presidente en el *Nimitz* (A24 y Agenda Malvinas: mediodía o mañana; Perfil: tarde). Ver H-1.
- Clima de Bariloche del 28/4 al 2/5/2026 (nieve en el López, cielo del sábado).
- Procedimiento interno de resguardo de la CNEA; cuenta genérica en la computadora de análisis; autenticación única del CAB.
- Texto de Shirey y Walker 1995; precisión del ICP-MS cuadrupolar para iridio.
- Desvío de ripio a Colonia Suiza (fuente de [PAT] no abierta); feria del 1/5/2026.

BLOQUEANTES: 0
