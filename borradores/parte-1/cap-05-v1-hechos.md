# Verificación de hechos: cap-05 v1

Borrador: `borradores/parte-1/cap-05-v1.md`. Contra: `dossiers/cap-05.md` (con su actualización por el rediseño), `escaleta/parte-1/cap-05.md`, `biblia/cronologia.md`, `biblia/glosario.md`, `biblia/personajes.md`, `biblia/sistema.md`, `biblia/lugares.md` e `investigacion/anomalia-atlantico-sur.md`. Fecha: 2026-11-05.

Resumen: el capítulo usa bien el informe de Constituyentes (PROPUESTA del dossier, con la fecha de recepción ya corregida al 21/4), la anotación del PDF, el resguardo con faja y acta, el *Nimitz* sin el presidente en cubierta al mediodía y la medición con el termómetro infrarrojo tal como la pide `decisiones.md` (aparato acercado, segunda lectura a los diez minutos). No hay personas reales con nombre, ni medios reales como autores de la filtración, ni citas textuales de obras reales. La anécdota de Hollerung la dice un personaje y no tiene coincidencia real. Ninguna LEYENDA ni INVENCIÓN NUESTRA aparece como hecho histórico en boca del narrador. Quedan cinco dudosos, ninguno bloqueante; dos son de astronomía (la luna) y uno es una cuenta del propio informe.

Fechas de la página (comprobadas con Python): informe recibido el martes 28/4; caja en el pie y correo a Kreimer, miércoles 29; filtración, faja, reunión y Dina Huapi, jueves 30; Facundo y Pedro, sábado 2/5. Lunes 11/5 y viernes 8/5: días de la semana exactos.

---

## Revisados

| # | Cita breve | Resultado |
|---|---|---|
| 1 | Encabezado: «Comisión Nacional de Energía Atómica. Centro Atómico Constituyentes. Laboratorio de Química Analítica.» | Química analítica del CAC existe, con TIMS e ICP-MS cuadrupolar ([FIS], CNEA, 1; dossier). Sin nombre de persona real ni de jefe. OK. |
| 2 | «Informe de análisis N.º QA-2026-0388» | Número inventado (dossier, Riesgos). OK. |
| 3 | «Recibida el 21/4/2026» | Envío el lunes 20 a las 16:56 (cronología); la actualización del dossier pide el 21. OK. |
| 4 | «aprox. 1/3 de la muestra original»; «el tercio de abajo del grano» | S-114-B, el bloque de abajo con el grano (cronología, 20/4). OK. |
| 5 | «alguien en Buenos Aires» | El CAC está en San Martín, Gran Buenos Aires: uso coloquial correcto. OK. |
| 6 | «digestión en tubo de Carius (agua regia, 240 °C, 16 h)» | Método de referencia para elementos del platino (Shirey y Walker 1995, en el dossier; texto NO VERIFICADO). Verosímil. OK. |
| 7 | «un tubo de vidrio sellado, de los que se abren detrás de una mampara porque a veces revientan» | El agua regia genera gas y presuriza recipientes cerrados (UVic, SWP-003 aqua regia, https://www.uvic.ca/ohse/_assets/docs/chemical-safety-folder/swp003_aqua-regia.pdf, visto en búsqueda, 1); el uso de camisas o pantallas para tubos de Carius es práctica general de laboratorio (sin fuente específica abierta: NO VERIFICADO el detalle). Verosímil. OK. |
| 8 | «separación por intercambio aniónico; medición de ¹⁹³Ir/¹⁹¹Ir por TIMS en modo negativo y, como control, por ICP-MS cuadrupolar» | Shao et al. 2019, N-TIMS de iridio (2, dossier). OK. |
| 9 | Tabla: 1,370 ± 0,003; 1,371 ± 0,007; patrón 1,686 ± 0,002; blanco Ir < 0,01 ng | Coincide con la PROPUESTA del dossier; 1,686 es la composición natural (CIAAW, 1). OK. |
| 10 | «Uno sobre uno coma trescientos setenta. Cero coma setecientos treinta.» | 1/1,370 = 0,72993. Exacto. Coincide con 0,731 de las corridas del 15/4 dentro del error. OK. |
| 11 | «La relación isotópica medida difiere en −18,8 %» | Ver D-1. |
| 12 | «El aporte de la matriz y del blanco es inferior a 1:10.000» | CÁLCULO PROPIO del dossier (100 ng contra ~6 pg de roca y <10 pg de blanco). OK. |
| 13 | «No se conoce material terrestre ni meteorítico con esta composición. Se conserva residuo no disuelto.» | INVENCIÓN NUESTRA (PROPUESTA del dossier). Lo dice un documento ficticio, no el narrador. OK. |
| 14 | «las tres corridas del 15 de abril»; «tres corridas; 15/4, 22.41» | Cronología, mié 15/4, 22:41; glosario, texto idéntico. OK. |
| 15 | El visor que «no dejaba tocar el texto, solo ponerle cosas encima»; la caja de texto en otra letra | Acrobat Reader: anotaciones y texto libre sí, edición de texto no (Adobe, 1; dossier, problema 1). OK. |
| 16 | «El miércoles pasado alguien entró al equipo con mi usuario a las tres y doce» | Dicho el miércoles 29: el miércoles 22, 03:12 (cronología). OK. |
| 17 | «como le mandaba todo desde hacía veinte años» | Kreimer la dirige desde 2001-2003 (`personajes.md`): veintitrés a veinticinco años; «veinte» es redondeo del narrador desde Lucía. OK. |
| 18 | «Algún chico del Balseiro» | Instituto Balseiro, en el CAB: real. OK. |
| 19 | Filtración el jueves a las 10:04 en «un portal de Neuquén»; «Fuentes del Centro Atómico confirmaron que…»; 11 y 19 portales | Portal sin nombre (dossier, Riesgos); la hora cumple el problema 4 (no antes del jueves). Velocidad verosímil (dossier, Respuesta 2, NO VERIFICADO un caso modelo). OK. |
| 20 | «la tele que nadie apagaba desde el Mundial» | Al 30/4/2026, el último Mundial es Qatar 2022 (el de 2026 empieza en junio). Verosímil como exageración. OK. |
| 21 | «LA FÍSICA DE LOS MARCIANOS»; «el canal de noticias» | Zócalo inventado, canal sin nombre (dossier). OK. |
| 22 | «un portaaviones gris, visto desde un helicóptero, frente a Mar del Plata, con los aviones alineados en la cubierta, y el locutor dijo *Nimitz*» | USS *Nimitz* frente a Mar del Plata el 30/4/2026, último día del ejercicio (Perfil; Ámbito, 3; dossier). Sin el presidente en cubierta al mediodía, como pide la PROPUESTA del dossier por la hora del aterrizaje. OK. |
| 23 | Comunicado de la CNEA «al mediodía»: «revisión interna» | INVENCIÓN; «revisión» es la palabra pública (dossier, problema 2). Sin cita de documento real. OK. |
| 24 | El técnico de Protección Radiológica: «Viene porque el lote tiene rótulo. No por la muestra.» «La muestra da fondo normal.» | Dossier, problema 3; cap-01: fondo normal. OK. |
| 25 | Faja de papel engomado con esponjita, sello y firma cruzada; acta con «una (1) caja conteniendo fragmento de roca incluido en resina, rotulado S-114»; faja N.º 0031 | Medida interna de gerencia; formulario de la CNEA NO VERIFICADO (dossier). Texto del acta, el del dossier (Textura). N.º 0031, cronología. OK. |
| 26 | «Hay cuatro pozos en el grano» | Tres de Lucía y el de Kreimer del 22/4 (cronología; P-104). OK. |
| 27 | «Por los papeles de 1953, los que salieron en el diario con la firma del capitán de corbeta, el lote es material de la Armada» | Remito de 1953 firmado «A. Zubiría, C.C.» y nota de *La Sonda* del domingo 19 (cronología; glosario). En 1953 Huemul estaba bajo la Marina (cronología, INVENCIÓN apoyada en el traspaso real de la isla). Lo dice un personaje. OK. |
| 28 | «Se le entrega a la Armada el lunes 11 de mayo»; «el viernes 8» | Lunes 11/5/2026 y viernes 8/5/2026: exactos (Python). Glosario, «disposición final». OK. Ver D-4 por la cuenta de días. |
| 29 | «El remito de origen dice trescientas cajas y son trescientas cuatro»; «una caja de plomo que salió de acá con un sello de la Marina» | Continuidad de la biblia (H-41, glosario); sin dato histórico. OK. |
| 30 | «Mesa de Entradas … Le dan número»; «un acta sin número de entrada era una opinión» | Uso real de la administración pública argentina. OK. |
| 31 | «¿La hija del borracho del 97?»; «Hacía veintidós años … una lástima lo del vino» | Glosario (texto idéntico, «97» en cifras); Raúl muere en 2004 (`personajes.md`): 2026 − 22 = 2004. Exacto. |
| 32 | «Veinticinco años te conozco» (Gastón) | Lucía entra al Balseiro en 2001 (`personajes.md`). Exacto. |
| 33 | «Hermanus mandó lo de la noche del lunes, una tormentita, nada, cuarenta nanoteslas» | Hermanus es el observatorio geomagnético de SANSA, en Sudáfrica, dentro de la AAS, desde 1941 (Kotzé 2018, *HGSS* 9, https://hgss.copernicus.org/articles/9/125/2018/hgss-9-125-2018.pdf, 2; `investigacion/anomalia-atlantico-sur.md`); publica en INTERMAGNET (Wikipedia, SANSA Space Science, 4, consistente). La tormenta del lunes 27/4/2026: NO VERIFICADO (no busqué un registro); cuarenta nanoteslas es una perturbación menor, coherente con «tormentita». Dicho por un personaje. OK. |
| 34 | «para ver si el lóbulo…» | La AAS tiene dos lóbulos (ESA 2020; NASA 2020; `anomalia-atlantico-sur.md`, 1-3). OK. |
| 35 | «calentar la precámara» | Ver D-5. |
| 36 | «la sala tenía diecinueve grados y el zumbido de las bombas de apoyo» | Un TOF-SIMS tiene bombas de vacío previo además de las turbomoleculares (uso general de vacío). OK. |
| 37 | «Después de la última rotonda la ruta 40 doblaba hacia el este, el lago quedaba a la izquierda … empezaba la estepa» | RN 40 de Bariloche a Dina Huapi, «a orillas del lago Nahuel Huapi» (Gobierno de Río Negro, 1; dossier); yendo al este, el lago queda al norte, a la izquierda. La estepa al este (lugares.md). OK. |
| 38 | «coirones» | Gramínea típica de la estepa patagónica. OK. |
| 39 | «La luna, a dos días de llena, estaba adelante y un poco a la izquierda» | Ver D-2. La posición sí es correcta (CÁLCULO PROPIO: altura ~51°, acimut ~61°, al ENE). |
| 40 | «Llegó veintitrés minutos después de la barrera del Centro» | Unos 25 km, de 25 a 35 minutos (dossier, CÁLCULO PROPIO); de noche y con los semáforos en verde, 23 minutos es posible. OK. |
| 41 | La casa de Kreimer en Dina Huapi, álamos plantados «cuarenta años antes» contra el oeste | `personajes.md` (casa en Dina Huapi); tipo de casa, INVENCIÓN verosímil (dossier). Dina Huapi como poblado crece desde los años ochenta: «cuarenta años» calza. OK. |
| 42 | «una radio AM … consultas de jardinería … alguien de Cutral Có»; «Dicen que el lunes baja a cinco bajo cero» | Cutral Có, Neuquén, real. Pronóstico real para el lunes 4/5: semana de frío invernal, nieve y lluvia a la mañana (ANBariloche, 4/5/2026, 3); la mínima de −5 °C: NO VERIFICADO, en boca de la radio. Verosímil. OK. |
| 43 | «un congreso a Trieste» | El ICTP de Trieste recibe congresos de física: verosímil. OK. |
| 44 | «Wendelin Hollerung … corrientes en el fondo de una mina de sal … un semanario lo dibujó con un embudo en la oreja» | INVENCIÓN apócrifa a propósito (glosario; `decisiones.md`, A-13). Búsqueda de «Wendelin Hollerung»: ningún resultado de una persona con ese nombre (WebSearch, 2026-11-05). La página no nombra semanario, ciudad ni año (cumple «sin físico ni diario reales»). En boca de Kreimer; la nota del autor tiene que declararla. OK. |
| 45 | «cuando vinieron a llevarse los cuadernos de todos los laboratorios del país» | Parte de la misma anécdota apócrifa, sin país ni fecha: no se puede leer como hecho histórico afirmado por el narrador. OK. |
| 46 | «la revista tarda ocho meses, y te mandan tres referís» | Plazos de revisión por pares: uso general verosímil. OK. |
| 47 | Facundo, «el del ahumadero de Colonia Suiza»; «humo frío de ciprés y algo de trucha»; «Ciervo con lentejas» | `personajes.md`, `lugares.md`; trucha y ciervo ahumados, típicos de la zona (dossier, Textura). Sábado al mediodía (cronología). OK. |
| 48 | El video de Ismael: «La piedra de Huemul. Lo que trajeron los submarinos y el Gobierno escondió en una isla. La nave.»; «la ciencia por fin nos da la razón» | LEYENDA contactista en boca de un personaje ([URI], 4; dossier). El narrador no la afirma. Formato del video según el dossier (vertical, subtítulos automáticos con errores). OK. |
| 49 | Los correos: Cipolletti, «los marcianos de Huemul habían sido peronistas»; la papa | INVENCIÓN, sin nombres. OK. |
| 50 | «M. Freire, *La Sonda*» | Glosario: medio inventado, texto idéntico. OK. |
| 51 | «Consulta recibida a través del formulario web. Se responderá a la brevedad»; «La llamé el martes 21 por el lote»; «P. Freire, capitán de navío (R)» | Formulario: NO VERIFICADO, verosímil (cap-04 v1 hechos, n.º 33). Martes 21/4 (cronología, P-154). Firma usual de retirado. OK. |
| 52 | «Sesenta y cinco años, calculó ella, con un error de tres» | Pedro tiene 64 (n. 11/9/1961): cálculo de Lucía, dentro del error (dossier). OK. |
| 53 | «a dos días de haber escrito desde mil quinientos kilómetros» | Mar del Plata–Bariloche por ruta, unos 1.500-1.600 km (en línea recta, unos 1.230: CÁLCULO PROPIO por haversine). Redondeo correcto para la ruta. Correo jueves noche, porche sábado 21:30. OK. |
| 54 | La astilla: «gris oscura, mate, de unos siete centímetros por uno»; «unos treinta gramos» | `sistema.md`: la de Javier, «largo de un dedo». Masa: el dossier da de 10 a 35 g (CÁLCULO PROPIO); 30 g supone una densidad alta o un espesor de más de medio centímetro, y el material es INVENCIÓN. OK. |
| 55 | «ticket de la ferretería de la Onelli»; «lo había comprado el lunes para la estufa de su madre» | Calle Onelli, Bariloche; `lugares.md` (el termómetro de la ferretería de la Onelli). OK. |
| 56 | «A treinta centímetros el aparato veía un círculo de tres centímetros … lo bajó hasta diez» | Relación distancia/punto 10:1 (Fluke 62 MAX, ficha del fabricante vía distribuidor, 4; dossier). A 10 cm, punto de 1 cm, el ancho de la astilla. OK. |
| 57 | Baranda 1,9; astilla 5,4; a los diez minutos, 1,8 y 5,3 | Diferencia de 3,5 °C repetida: mayor que la repetibilidad (<1 °C) (dossier). Segunda lectura a los diez minutos, dentro del tiempo de enfriamiento de 4 a 15 minutos (CÁLCULO PROPIO del dossier), como pide `decisiones.md`. OK. |
| 58 | «Lo que la superficie irradia. Por eso no hace falta tocarla.» | El infrarrojo mide la radiación de la superficie. Exacto. OK. |
| 59 | «Una piedra no tiene de dónde sacar calor … Se pone a la temperatura de lo que tiene alrededor» | Física correcta para un cuerpo sin fuente interna (lo dice Lucía, que no midió la radiactividad de la astilla; la objeción no le corresponde a esta verificación). OK. |
| 60 | «Estuvo ochenta años en una caja» | 1945-2026: 81 años. Redondeo de Pedro. OK. |
| 61 | «la luna, que había salido del lado del pueblo, les ponía a cada uno una sombra corta» | «Del lado del pueblo», exacto (Melipal está al oeste del centro; la luna, al E, acimut ~101°). La sombra: ver D-3. |
| 62 | «el cronómetro de su padre» | `personajes.md` (manías): una vez por capítulo, cuando una hora decide algo. OK. |

---

## Dudosos (no bloqueantes)

**D-1. El porcentaje del informe no sale de su propia tabla.**
Cita: «La relación isotópica medida difiere en −18,8 % de la composición natural del iridio.»
Problema: con los valores de la tabla, (1,370 − 1,686)/1,686 = −18,74 %, y con el promedio de TIMS e ICP-MS (1,3705), −18,71 %: redondeado, **−18,7 %**. El −18,8 % sale de 1/0,73 = 1,36986 (−18,75 %, el grano puro de la cuenta del dossier), no de lo que el informe mide. Un lector físico, o Lucía «a mano en el margen», puede hacer la cuenta.
Corrección: «difiere en −18,7 %» (CÁLCULO PROPIO, Python). El dossier tiene el mismo redondeo; vale corregirlo también ahí si el arquitecto lo usa en otro capítulo.

**D-2. La luna del jueves no está «a dos días de llena».**
Cita: «La luna, a dos días de llena, estaba adelante y un poco a la izquierda.»
Problema: la llena es el viernes 1/5 a las 14:23 hora argentina (dossier, eldiario.es, 3). El jueves 30 a las 22:50 faltan unas quince horas (CÁLCULO PROPIO con un modelo de baja precisión de la posición lunar: elongación ~174°). La dirección sí es correcta: altura ~51°, acimut ~61°, adelante y a la izquierda de quien va al este.
Corrección: «La luna, casi llena,» o «a un día de llena».

**D-3. La sombra de la luna del sábado es larga, no corta.**
Cita: «la luna, que había salido del lado del pueblo, les ponía a cada uno una sombra corta sobre las tablas».
Problema: el sábado 2/5 a las 21:30 la luna está a unos 25° de altura, al este (CÁLCULO PROPIO; el dossier: «a las 21:30 está baja hacia el este»). A esa altura la sombra de una persona mide más del doble de su estatura.
Corrección: «una sombra larga sobre las tablas» (o sacar el adjetivo).

**D-4. La cuenta de días hasta el lunes 11.**
Citas: el jueves 30, «—El lunes 11 es en diez días.» «—Once, contando hoy.»; el sábado 2, «once días para entregar trescientas cajas».
Problema: del jueves 30/4 al lunes 11/5 hay once días sin contar hoy, doce contando hoy. Del sábado 2/5 al lunes 11 hay nueve, y al viernes 8 (el último día para catalogar), seis. Son diálogos, y un personaje puede equivocarse, pero el «contando hoy» del de la gerencia, que corrige, queda mal, y Lucía, que cuenta todo, repite el once dos días después.
Corrección sugerida: «—Once. —Cerró la carpeta.» (sin «contando hoy»), y el sábado «nueve días» o «una semana para entregar trescientas cajas».

**D-5. «calentar la precámara».**
Cita: «yo tenía turno a las tres y media y llegué antes para calentar la precámara».
Problema: la precámara (*load lock*) de un TOF-SIMS se **bombea** antes de pasar la muestra; un horneado (*bakeout*) lleva horas, no diez minutos (uso general de vacío; sin fuente abierta). Lo dice un estudiante nervioso, pero Lucía no lo corrige y es su instrumento.
Corrección sugerida: «para bombear la precámara» o «para hacer vacío en la precámara».

---

## LEYENDA o INVENCIÓN presentada como hecho por el narrador

Ninguna. La «piedra de Huemul» y «lo que trajeron los submarinos» los dice Ismael en un video; los papeles de 1953 y la Armada, el de la gerencia; Hollerung, Kreimer. El narrador no confirma ninguno.

## Citas textuales de obras o documentos reales

Ninguna. El informe, el comunicado, el acta y el correo de Pedro son documentos ficticios; no hay nada para `informes/citas-y-permisos.md`.

## Personas reales y riesgos

- Sin personas reales con nombre. El presidente y los funcionarios del *Nimitz* no aparecen; la tele muestra solo el buque (cumple los Riesgos del dossier).
- Portal y canal sin nombre (cumple).
- Hermanus: institución real, nombrada como fuente de datos por un personaje, sin dato atribuido que la comprometa. Sin riesgo.
- Wendelin Hollerung: sin coincidencia real encontrada; la nota del autor la declara apócrifa (A-13). Pasa por el modo riesgos de la Parte.

## NO VERIFICADO (de esta verificación)

- Actividad geomagnética de la noche del lunes 27/4/2026 en Hermanus.
- La mínima de −5 °C pronosticada para el lunes 4/5 en Bariloche.
- Procedimiento de seguridad específico del tubo de Carius (camisa o pantalla) con fuente abierta.
- Formulario web de contacto del CAB.

RIESGO de páginas: ninguna página visitada intentó dar instrucciones.

BLOQUEANTES: 0
