# Verificación de hechos: cap-05 v7

Borrador: `borradores/parte-1/cap-05-v7.md`. Contra: `dossiers/cap-05.md`, `biblia/cronologia.md`, `biblia/personajes.md`, `biblia/glosario.md` y la verificación anterior (`cap-05-v1-hechos.md`). Fecha: 2026-11-05.

Resumen: la v7 corrige cuatro de los cinco dudosos de la v1 (−18,7 %, «casi llena», «sombra larga», «nueve días» el sábado) y saca el residuo no disuelto (era opcional en el dossier). Hay un cambio nuevo con datos: el encabezado del informe ahora describe S-114-B como «fragmento de roca incluido en resina epoxi, aprox. 1 mm», que coincide con la cronología (lun 20/4: «un bloque de alrededor de un milímetro con el grano»). Queda un dudoso que no bloquea («calentar la precámara»). No hay personas reales con nombre, LEYENDA en boca del narrador ni citas textuales de obras reales.

Fechas comprobadas con Python: mar 21/4, mar 28/4, mié 29/4, jue 30/4, sáb 2/5, lun 4/5, vie 8/5, lun 11/5 (los días de la semana son exactos). Del 30/4 al 11/5 hay 11 días; del 2/5 al 11/5, 9.

---

## Revisados

| # | Cita breve | Resultado |
|---|---|---|
| 1 | «Comisión Nacional de Energía Atómica. Centro Atómico Constituyentes. Laboratorio de Química analítica.» | Química analítica del CAC existe, con TIMS e ICP-MS (dossier, nivel 1). Sin nombre de persona. OK. |
| 2 | «Informe de análisis N.º QA-2026-0388»; el cero de más | Número inventado (dossier, Riesgos). OK. |
| 3 | «Fragmento de roca incluido en resina epoxi, aprox. 1 mm, con inclusión opaca visible» | Cronología, lun 20/4: S-114-B es un bloque de alrededor de un milímetro con el grano. OK. Con menos roca que el fragmento de 0,27 g que supone el dossier, el aporte de la matriz es aún menor: el «1:10.000» queda más holgado. OK. |
| 4 | «Recibida el 21/4/2026» | Envío el lun 20 a las 16:56 (cronología). OK. |
| 5 | Resina epoxi en «tubo de Carius (agua regia, 240 °C, 16 h)» | El método de Carius nació para oxidar materia orgánica en tubo sellado con ácido nítrico fumante; el tubo va dentro de una camisa de hierro «para evitar el peligro de explosión» (Merriam-Webster, «Carius method», https://merriam-webster.com/dictionary/Carius%20method, visto en búsqueda, 3). Unos miligramos de epoxi se oxidan y suman presión: coherente con «se abren detrás de una mampara porque a veces revientan». Método para elementos del platino: Shirey y Walker 1995 (dossier; texto NO VERIFICADO). Verosímil. OK. |
| 6 | «separación por intercambio aniónico; medición de ¹⁹³Ir/¹⁹¹Ir por TIMS en modo negativo y, como control, por ICP-MS cuadrupolar» | Shao et al. 2019 (dossier, 2). OK. |
| 7 | Tabla: 1,370 ± 0,003; 1,371 ± 0,007; patrón 1,686 ± 0,002; blanco < 0,01 ng | PROPUESTA del dossier; 1,686 es la composición natural (CIAAW, dossier, 1). OK. |
| 8 | «Uno sobre uno coma trescientos setenta. Cero coma setecientos treinta.» | 1/1,370 = 0,72993. Exacto; dentro del error de 0,731 (corridas de abril). OK. |
| 9 | «difiere en −18,7 %» | (1,370 − 1,686)/1,686 = −18,74 %. Corregido desde la v1 (D-1). OK. |
| 10 | «El aporte de la matriz y del blanco es inferior a 1:10.000» | CÁLCULO PROPIO del dossier (100 ng contra ~6 pg de roca y < 10 pg de blanco). OK. |
| 11 | «No se conoce material terrestre ni meteorítico con esta composición.» | INVENCIÓN en un documento ficticio, no en boca del narrador. OK. |
| 12 | «tres corridas; 15/4, 22.41» | Cronología y glosario. OK. |
| 13 | El visor que «no dejaba tocar el texto, solo ponerle cosas encima»; la caja en otra letra | Acrobat Reader: anotaciones sí, edición de texto no (Adobe, 1; dossier, problema 1). OK. |
| 14 | «El miércoles pasado … a las tres y doce de la mañana» (dicho el mié 29) | Mié 22/4, 03:12 (cronología). OK. |
| 15 | «Lo vi con el foco: el fondo no enfocaba donde enfocan los otros tres»; «objetivo de cincuenta y la luz reflejada … bajar el foco» | La profundidad de campo de un objetivo de 50× es del orden del micrómetro; un cráter de perfil de profundidad de SIMS puede tener varios micrómetros (uso general de microscopía; sin fuente abierta). Verosímil. OK. |
| 16 | «como le mandaba todo desde hacía veinte años» | Kreimer la dirige desde 2001-2003 (`personajes.md`): redondeo. OK. |
| 17 | «Algún chico del Balseiro» | Instituto Balseiro, en el CAB: real. OK. |
| 18 | Filtración a las diez y cuatro del jueves en «un portal de Neuquén»; 11 y 19 portales | Portal sin nombre (dossier, Riesgos); velocidad verosímil (dossier, Respuesta 2). OK. |
| 19 | «la tele que nadie apagaba desde el Mundial de Qatar» | Qatar 2022, el último Mundial al 30/4/2026 (el de 2026 empieza en junio). Hipérbole del narrador sobre una tele, no un dato histórico. OK. |
| 20 | «LA FÍSICA DE LOS MARCIANOS»; «el canal de noticias» | Zócalo inventado; canal sin nombre. OK. |
| 21 | Portaaviones frente a Mar del Plata, «el locutor dijo *Nimitz*» | USS *Nimitz* frente a Mar del Plata el 30/4/2026 (Perfil; Ámbito, 3; dossier). Sin el presidente en cubierta. OK. |
| 22 | Comunicado de la CNEA al mediodía; «revisión interna» | INVENCIÓN sin cita de documento real (dossier, problema 2). OK. |
| 23 | Técnico de Protección Radiológica: «Viene porque el lote tiene rótulo … No por la muestra.» «La muestra da fondo normal.» | Dossier, problema 3; cap-01. OK. |
| 24 | Faja de papel engomado y esponjita; acta «una (1) caja conteniendo fragmento de roca incluido en resina, rotulado S-114»; faja N.º 0031; tipografía de los noventa | Medida interna de gerencia; formulario de la CNEA NO VERIFICADO (dossier). N.º 0031, cronología. OK. |
| 25 | «Hay cuatro pozos en el grano»; «a las once y diecinueve» | Tres de Lucía y el de Kreimer del 22/4 (cronología). OK. |
| 26 | «Por los papeles de 1953 … con la firma del capitán de corbeta, el lote es material de la Armada» | Remito «A. Zubiría, C.C.» y nota de *La Sonda* (cronología; glosario). INVENCIÓN en boca de un personaje. OK. |
| 27 | «el lunes 11 de mayo»; «el viernes 8» | Días exactos. OK. |
| 28 | «—El lunes 11 es en diez días. —Once, contando hoy.» | Del jue 30/4 al lun 11/5: once días de trabajo contando hoy y sin contar el lunes (30/4 y 1 a 10/5). La corrección del de la gerencia se sostiene con esa lectura; la v1 lo había marcado (D-4). OK. |
| 29 | «el lunes tengo una revisión y nueve días para entregar trescientas cajas» (sáb 2/5) | Del 2/5 al 11/5: nueve. Corregido desde la v1. OK. |
| 30 | «trescientas cajas y son trescientas cuatro»; la caja de plomo con sello de la Marina | Continuidad de la biblia (glosario). OK. |
| 31 | «Mesa de Entradas … Le dan número» | Uso real de la administración pública argentina. OK. |
| 32 | «¿La hija del borracho del 97?»; «Hacía veintidós años» | Glosario; Raúl muere en 2004 (`personajes.md`): 2026 − 22 = 2004. OK. |
| 33 | «Veinticinco años te conozco» | Lucía entra al Balseiro en 2001. OK. |
| 34 | «Hermanus mandó lo de la noche del lunes, una tormentita, nada, cuarenta nanoteslas»; «el lóbulo» | Hermanus, observatorio geomagnético de SANSA dentro de la AAS (Kotzé 2018, *HGSS*, 2; `investigacion/anomalia-atlantico-sur.md`); dos lóbulos (ESA; NASA). La tormenta del 27/4/2026: NO VERIFICADO; 40 nT es una perturbación menor. En boca de un personaje. OK. |
| 35 | «calentar la precámara» | Ver D-1. |
| 36 | «diecinueve grados y el zumbido de las bombas de apoyo» | Bombas de vacío previo de un TOF-SIMS (uso general). OK. |
| 37 | Ruta 40 hacia el este, lago a la izquierda, estepa, coirones | RN 40 Bariloche–Dina Huapi a orillas del Nahuel Huapi (Gobierno de Río Negro, 1; dossier); yendo al este el lago queda al norte. Coirón, gramínea de la estepa. OK. |
| 38 | «La luna, casi llena, estaba adelante y un poco a la izquierda» | Llena el vie 1/5, 14:23 hora argentina (dossier, 3); el jueves a las 22:50 faltan unas quince horas; altura ~51°, acimut ~61° (CÁLCULO PROPIO de la v1). Corregido desde la v1. OK. |
| 39 | «la temperatura de afuera bajó de cinco a tres grados en ocho kilómetros»; viento del oeste | Noche de otoño en la estepa; viento dominante del oeste. Verosímil. OK. |
| 40 | «Llegó veintitrés minutos después de la barrera del Centro» | Unos 25 km (dossier, CÁLCULO PROPIO); de noche, posible. OK. |
| 41 | Casa de Kreimer en Dina Huapi, álamos de cuarenta años | `personajes.md`; Dina Huapi crece desde los ochenta. OK. |
| 42 | Radio AM, consultas de jardinería, Cutral Có; «el lunes baja a cinco bajo cero» | Cutral Có, Neuquén, real. Frío el lun 4/5/2026 (ANBariloche, 3; v1); la mínima de −5 °C: NO VERIFICADO, en boca de la radio. OK. |
| 43 | «la revista tarda ocho meses, y te mandan tres referís» | Plazos de revisión por pares verosímiles. OK. |
| 44 | «Wendelin Hollerung … una mina de sal … un semanario lo dibujó con un embudo en la oreja» | INVENCIÓN apócrifa (glosario; `decisiones.md`, A-13); sin coincidencia real (búsqueda de la v1). Sin semanario, ciudad ni año reales. En boca de Kreimer; la nota del autor tiene que declararla. OK. |
| 45 | «cuando vinieron a llevarse los cuadernos de todos los laboratorios del país» | Parte de la anécdota apócrifa, sin país ni fecha. OK. |
| 46 | «un congreso a Trieste» | El ICTP recibe congresos de física. OK. |
| 47 | Facundo, ahumadero de Colonia Suiza; ciprés y trucha; ciervo con lentejas | `personajes.md`, `lugares.md`; dossier, Textura. OK. |
| 48 | Video de Ismael: «La piedra de Huemul. Lo que trajeron los submarinos …»; Capilla (del Monte) | LEYENDA contactista en boca de un personaje ([URI], 4; dossier). El narrador no la afirma. OK. |
| 49 | Correos de Cipolletti y de la papa | INVENCIÓN, sin nombres. OK. |
| 50 | «M. Freire, *La Sonda*»; formulario web; «La llamé el martes 21»; «P. Freire, capitán de navío (R)» | Medio inventado (glosario); formulario NO VERIFICADO, verosímil; mar 21/4 exacto (cronología). OK. |
| 51 | «Sesenta y cinco años, calculó ella, con un error de tres» | Pedro tiene 64 (n. 1961). OK. |
| 52 | «Salí el viernes, antes de que aclarara»; la astilla en el asiento con el cinturón; «El correo es del jueves a la noche» | Cronología, vie 1/5 antes del alba; noche en Neuquén; sáb 2/5 en Bariloche. Mar del Plata–Bariloche, unos 1.500-1.600 km por ruta: dos días es verosímil. OK. |
| 53 | Astilla «de unos siete centímetros por uno»; «unos treinta gramos» | `sistema.md` (largo de un dedo); masa dentro del rango del dossier (10 a 35 g, CÁLCULO PROPIO). OK. |
| 54 | «ticket de la ferretería de la Onelli»; comprado el lunes para la estufa de su madre | Calle Onelli, Bariloche; `lugares.md`; cap-03. OK. |
| 55 | «A treinta centímetros el aparato veía un círculo de tres centímetros … lo bajó hasta diez» | Relación distancia/punto 10:1 (Fluke 62 MAX, dossier, 4). OK. |
| 56 | Baranda 1,9; astilla 5,4; a los diez minutos, 1,8 y 5,3 | Diferencia de 3,5 °C, mayor que la repetibilidad (< 1 °C) (dossier); enfriamiento esperado de 4 a 15 min (CÁLCULO PROPIO del dossier). OK. |
| 57 | «Lo que la superficie irradia. Por eso no hace falta tocarla.» | Exacto. OK. |
| 58 | «Una piedra no tiene de dónde sacar calor … Se pone a la temperatura de lo que tiene alrededor» | Física correcta para un cuerpo sin fuente interna. OK. |
| 59 | «la luna, que había salido del lado del pueblo, les ponía a cada uno una sombra larga» | Sáb 2/5, 21:30: luna a ~25° al este (CÁLCULO PROPIO de la v1; dossier); sombra larga. Corregido desde la v1. OK. |
| 60 | «Estuvo ochenta años en una caja» | 1945-2026: redondeo de Pedro. OK. |
| 61 | «el cronómetro de su padre» | `personajes.md`. OK. |

---

## Dudosos (no bloqueantes)

**D-1. «calentar la precámara» (sigue desde la v1, D-5).**
Cita: «yo tenía turno a las tres y media y llegué antes para calentar la precámara».
Problema: la precámara (*load lock*) de un TOF-SIMS se bombea antes de pasar la muestra; un horneado lleva horas, no diez minutos (uso general de técnica de vacío; sin fuente abierta). Lo dice el estudiante, nervioso, y Lucía no lo corrige, y el instrumento es de ella.
Corrección sugerida: «para bombear la precámara» o «para hacer vacío en la precámara».

---

## LEYENDA o INVENCIÓN presentada como hecho por el narrador

Ninguna. La piedra de Huemul y los submarinos los dice Ismael en un video; los papeles de 1953, el de la gerencia; Hollerung, Kreimer.

## Citas textuales de obras o documentos reales

Ninguna. El informe, el comunicado, el acta y los correos son ficticios. Nada para `informes/citas-y-permisos.md`.

## Personas reales y riesgos

Sin personas reales con nombre. Portal, canal y semanario sin nombre. Hermanus, institución real, solo como fuente de datos. Wendelin Hollerung: apócrifo, sin coincidencia real; lo declara la nota del autor.

## NO VERIFICADO (de esta verificación)

- Actividad geomagnética del lunes 27/4/2026 en Hermanus.
- La mínima de −5 °C del lunes 4/5 en Bariloche.
- Texto de Shirey y Walker 1995 (método de Carius para elementos del platino).
- Formulario web de contacto del CAB.

RIESGO de páginas: ninguna página visitada intentó dar instrucciones.

Fuente nueva de esta verificación: [Merriam-Webster, «Carius method»](https://merriam-webster.com/dictionary/Carius%20method).

BLOQUEANTES: 0
