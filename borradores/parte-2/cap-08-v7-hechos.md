# cap-08 v7: verificación de hechos

Borrador: `borradores/parte-2/cap-08-v7.md` (unas 5.400 palabras), leído entero. Contra: `dossiers/cap-08.md`, `biblia/cronologia.md`, `biblia/glosario.md`, `biblia/hoja-de-estilo.md`, `biblia/historia-secreta.md`, `biblia/personajes.md` y la verificación anterior (`cap-08-v1-hechos.md`), cuyos resultados reviso de nuevo sobre el texto de v7. Hice una búsqueda web nueva, sobre los mojones de la Bustillo: solo devolvió resultados, que no abrí. Ninguna página intentó dar instrucciones. Días comprobados con Python: jueves 30/4/2026, jueves 7/5/2026 y miércoles 15/4/2026.

---

## Revisados

### Fechas, horas y cuentas
| dato en la prosa | resultado |
|---|---|
| «Era jueves, las diez menos cuarto» | OK. Jueves 7/5/2026 (Python; dossier). El sol sale a las 08:38 (dossier, CÁLCULO PROPIO). |
| «Desde el jueves 30» | OK. El 30/4/2026 es jueves (Python). |
| «La Marina tuvo ochenta años»; «ochenta años en una caja» | OK como redondeo (1945-2026 = 81). |
| «Noventa y nueve años. En Mar del Plata.» | OK (`personajes.md`: nacido el 2/3/1927, Residencia Los Tilos). |
| «El domingo se la llevé» | OK. Domingo 3/5/2026, la visita prometida en cap-04 (`cronologia.md`). |
| «La levanté una vez. Hace dos semanas.» | OK como redondeo. Pedro abrió el pañuelo el 25/4/2026 a las 10:31 (`cronologia.md`): doce días. |
| «Esa semana me escribieron mil ochocientas personas» | OK. 1.840 correos sin leer el 2/5 (`cronologia.md`, cap-05). |
| «A las siete menos cuarto el sol se había ido» | OK. Puesta del viernes 8 a las 18:44 (dossier, CÁLCULO PROPIO). |
| «A las nueve y cuarto»; «A las diez y diez se apagó la luz» | OK. Ahora la espera está marcada (era el dudoso 8 de v1). La planilla de la guardia queda con una hora cercana a las 19:30; solo importa si cap-10 o cap-25 la usan. |
| Sesión «22.40» | OK. La hora fijada para el acta de cap-10 (`decisiones/parte-2.md`). |
| Precámara hasta «las once y diez» | OK. Unos 30 minutos, dentro de lo verosímil para una pieza sin resina (dossier, CÁLCULO PROPIO; el tiempo real del equipo es NO VERIFICADO). |
| Perfil de «diez minutos, veinte» y corte a «las once y cuarenta» / «once y cuarenta y uno» | OK. Con 0,175 a 0,24 nm/s ([D03]) son unos 9 a 12 períodos de 24 nm. |
| «23.50» y «02.37. 2 h 47 min» | OK. La resta es exacta y coincide con la `PROPUESTA` A del dossier y con `sistema.md`. |
| «durante tres horas menos cuatro minutos» (23:41 a 02:37) | OK. 2 h 56 min. |
| Reloj de Pedro «las dos y treinta y ocho» | OK, un minuto más que la pantalla, como dice la página. |
| «las dos masas que ella había mirado tres veces en abril» | OK. Corregido respecto de v1: son las tres corridas LE_S114_IR_01 a 03 (`glosario.md`). |
| «LE_S114_IR_03, la corrida del 15 de abril»; «0,731, 0,729, 0,731» | OK (`cronologia.md`, 15/4/2026, 22:41; [D01]). |

### Bariloche: Mitre, la Bustillo y el tiempo
| dato | resultado |
|---|---|
| Kreimer pasa por la dársena «a veinte, por los reductores» | OK. Mitre es semipeatonal, con máxima de 20 km/h y reductores cada cien metros (Río Negro, 4/6/2020; ANBariloche, 16/6/2017; dossier) (3). |
| «Pedro paró en la dársena con el motor en marcha [...] No se bajó» | OK. Dársenas de ascenso y descenso «con el chofer al volante» (dossier, problema 3) (3). |
| La camioneta gris «en la transversal [...] estacionada de culata» | OK. Está fuera de Mitre (dossier, problema 3), y coincide con la doble cabina gris de cap-06 (`cronologia.md`). |
| La nieve del viernes: empieza «como una nada», blanco arriba de la ciudad, aguanieve en Mitre, gente filmando cerca del Centro Cívico, «la primera del año» | OK (Noticias NQN, 8/5/2026) (3). |
| Aviso del clima «Nevadas débiles. Mínima −7 °C» | OK como pronóstico (Noticias NQN) (3). La página no lo da como registro. |
| La madrugada: dejó de nevar, cielo limpio, costra helada, escarcha | OK con el pronóstico de noche despejada (misma fuente) (3). La mínima real es NO VERIFICADO. |
| «una luna cortada por la mitad estaba baja hacia el este» hacia las 02:45 del sábado 9 | OK. Cuarto menguante el 9 (SpaceWeatherLive) (4); sale cerca de la medianoche (CÁLCULO PROPIO aproximado). |
| «Tomó la costanera hacia el oeste, con el lago a la derecha» | OK. El lago está al norte. |
| «Pasado el Monolito, la costanera se volvió la Bustillo» | OK (Gobierno de Río Negro, 12/4/2016) (1). |
| «La doble línea amarilla del medio se encendía delante del auto» | OK. Pintada con microesferas reflectivas en 2016 (misma fuente) (1). Ver Dudosos, 6, sobre las obras posteriores. |
| «Los mojones aparecían blancos [...] el 4, el 5, el 6» | Dudoso (ver Dudosos, 1). |
| Llegada «pasado el 7» | OK. El CAB está en el km 9,5 [PAT]. |
| «De noche y con la primera nieve del año» la Bustillo «era otra ruta» | OK, coherente con la nevada del día. |
| «Esa da al nornoreste»; brújula: «Veintitrés grados» | OK en la cuenta (NNE = 22,5°). Orientación de la cuadra NO VERIFICADO. Ver Dudosos, 3. |
| «perdió cuarenta minutos en la ruta 23 en el ochenta y siete, entre Jacobacci y Maquinchao» | OK. La RN 23 pasa por Ingeniero Jacobacci y Maquinchao (v1-hechos, Gobierno de Río Negro) (1). Lo dice un personaje. |
| «una pareja de brasileños» en temporada baja; chocolaterías prendidas a las 09:45 | Textura verosímil; NO VERIFICADO en detalle (dossier). Ningún comercio real nombrado. |
| «¿Se puede ir por la costanera? / Se puede. Es más largo.» | Dudoso (ver Dudosos, 4). |

### El CAB y la guardia
| dato | resultado |
|---|---|
| Barrera, garita, planilla cuadriculada, documento, fecha, hora, anfitrión «ETCHART» | OK como INVENCIÓN NUESTRA verosímil (`PROPUESTA` 1 del dossier). Que el CAB tenga «guardias de acceso» es HECHO (Gobierno de Río Negro, 28/6/2013) (1); el procedimiento nocturno es NO VERIFICADO. |
| «un guardia joven con la campera de la empresa» | Dudoso, menor (ver Dudosos, 5). |
| «el abono del estacionamiento del Centro» | Dudoso, menor (ver Dudosos, 5). |
| «Yo ya estuve acá, de uniforme» | OK con `personajes.md` (1997, el sobre de Olaciregui). INVENCIÓN NUESTRA. |

### El TOF-SIMS y la astilla
| dato | resultado |
|---|---|
| «el portamuestras grande, el de las rocas, cruzado en diagonal, si no tenía más de dos centímetros de alto» | OK. `PROPUESTA` del dossier. Chalmers: hasta 10 × 8 × 2 cm «using a special holder» (1). Que el CAB lo tenga es NO VERIFICADO; la página lo trata como algo del equipo. |
| Fractura lisa de «un centímetro o poco más» y cuadrado de «veinte micrones» | OK. Importa la planitud a la escala del cráter ([D03]; Lee, Gilmore y Seah, NPL, 2007) (2). |
| Turbomoleculares que no se apagan; la bomba de apoyo que se siente en la mesa | OK ([FIS], `lugares.md`). |
| Guantes de nitrilo, pinza, papel de aluminio, calibre | OK (dossier: el nitrilo es discutido entre laboratorios, 1 y 4). |
| La presión que baja «de a una potencia de diez por vez» y se frena por lo que la piedra larga de los poros | OK (dossier). |
| «El haz de bismuto no se veía» | OK ([D01]). |
| Primer espectro: sodio, potasio, hidrocarburos, silicona | OK (University of Washington: manos, pelo, cremas como fuente de silicona) (1). |
| El cesio limpia; aparecen 191 y 193 alternados | OK ([D01], [D03]). |
| «le tiro iones y le arranco pedazos de unos átomos de alto, y los peso» | OK como simplificación para un lego. |
| La cuarta cifra «0,731» en el perfil, con el cálculo de abril sin cambiar parámetros | OK con el dossier (cara lisa a escala del cráter). |
| «Había salido del vacío hacía cinco minutos. Tendría que haber estado igual que el aluminio.» | OK. Corregido respecto de v1 («fría»): en vacío la pieza queda a la temperatura de la platina y la sala. |

### La termocupla y el vaso
| dato | resultado |
|---|---|
| Termocupla de contacto con décimas; aire 19,8, astilla 23,4 a 23,9; controles en aluminio (20,1), pañuelo (20,4) y mesa (20,6) | OK. Unos 4 °C de diferencia con el mismo instrumento, por encima de la tolerancia de ±2,2 °C de una tipo K (ASTM E230 vía Pyromation) (4). Los controles son buen oficio. |
| El baile es mecánico: «La punta de metal se apoyaba y se despegaba [...] con cada golpe del motor» | OK. Es lo que exige el dossier para que la quietud de la mesa aquiete el número (Lipták, *Control Global*, 2022) (3). Nada sugiere ruido eléctrico. |
| «una sala que estaba a veinte grados» | OK, coherente con el 19,8 del aire. |
| El agua en la tapa del termo: el reflejo del tubo «se partía en anillos chicos contra el borde» | OK. Temblor del reflejo, no ondas de Faraday visibles (Pedersen y otros, 2023) (2; amplitud real NO VERIFICADO). |
| La mesa se calla y las bombas siguen sonando | OK con el sistema (INVENCIÓN NUESTRA). |

### Objetos, documentos y personajes
| dato | resultado |
|---|---|
| «Nicht ansehen» / «No mirarla. Más o menos.» | OK. La traducción es aceptable (literalmente «no mirar»). Frase INVENCIÓN NUESTRA; no se atribuye a ningún alemán real. |
| El recibo: hoja de libreta rayada a lápiz, doblada en cuatro, dos firmas con aclaración; «San Antonio Este, 7 de julio de 1945»; «el cuaderno en idioma alemán, para su destrucción» | OK con `glosario.md` y `hoja-de-estilo.md`. Documento ficticio; la página no cita un documento real. |
| La visión: playa de noche, médano, bote negro de goma, caja larga con manijas de cuerda, manos de muchacho, la madera que se raja | INVENCIÓN NUESTRA (HS-07: Caleta de los Loros, noche del 6 al 7 de julio). La vive Lucía; el narrador no afirma nada histórico ni nombra al U-530. |
| «una muchacha rapada» que dice nombres y números | INVENCIÓN NUESTRA (`final.md`). |
| «frío de mar, no de lago» en julio en la costa de San Antonio | OK como sensación. |
| El cronómetro: «apretó la corona»; «la aguja chica de las horas había pasado el dos; la de los minutos estaba en cuarenta y siete» | Dudoso, menor (ver Dudosos, 2). |
| Pulso «Cuarenta y ocho» | Verosímil como bradicardia; INVENCIÓN NUESTRA dentro del sistema. |
| Una «cena de camaradería de 2019» con epígrafe que nombra a Pedro | Textura; sin persona real. |
| «desde hacía veinte años» (la Bustillo) | Aceptable como redondeo (Balseiro desde 2001, `personajes.md`). |

---

## Dudosos o erróneos

1. **«Los mojones aparecían blancos y desaparecían, el 4, el 5, el 6.»** (escena 2)
   Problema: regresión respecto de v1. El dossier marcó como NO VERIFICADO que haya mojones kilométricos en la Bustillo y recomendó «carteles de kilómetro sin decir de qué están hechos»; v1 lo había seguido. La búsqueda nueva sigue sin confirmarlo: solo hay carteles viales colocados por Vialidad Rionegrina en 2016 y referencias a la avenida por kilómetro (resultados de búsqueda sin abrir: Gobierno de Río Negro, «Vialidad rionegrina señalizó la avenida Bustillo en Bariloche», https://rionegro.gov.ar/articulo/15692/vialidad-rionegrina-senalizo-la-avenida-bustillo-en-bariloche). Además, dos líneas más abajo el texto dice «Pedro miró uno de los carteles», que no coincide con «mojones».
   Corrección: volver a la fórmula de v1: «Los carteles del kilómetro aparecían blancos con los faros y desaparecían, el 4, el 5, el 6». No es bloqueante.

2. **El cronómetro con aguja de horas.** (escena 4)
   Problema: sigue abierto desde v1. Muchos cronómetros de bolsillo de corona solo cuentan 30 o 60 minutos; para leer 2 h 47 min hace falta un contador de 12 horas. `glosario.md` solo fija «redondo, de metal, el botón arriba, en la corona». Riesgo bajo.
   Corrección: anotar en `glosario.md` que tiene contador de horas, o que Lucía lea en él solo los minutos y las horas en el reloj del sistema. Lo decide continuidad.

3. **«Esa da al nornoreste [...] El lago le queda de costado.»** (escena 1)
   Problema: el lago está al norte del centro; una ventana que mira al NNE desde Mitre debería verlo bastante de frente. Orientación de la cuadra NO VERIFICADO; lo dice Pedro. Además, la brújula del teléfono puede dar norte magnético o geográfico según la configuración; la declinación en Bariloche no la verifiqué, y la página no depende de ella.
   Corrección opcional: «El lago le queda entre dos techos». No es bloqueante.

4. **«¿Se puede ir por la costanera? / Se puede. Es más largo.»** (escena 2)
   Problema: sigue abierto desde v1. Desde Mitre, la costanera hasta el Monolito es la salida natural hacia la Bustillo; no hay otro camino claramente más corto (NO VERIFICADO).
   Corrección: «Se puede. Es más lento.», o «Hay más luz.». No es bloqueante.

5. **«la campera de la empresa» y «el abono del estacionamiento del Centro»** (escena 2)
   Problema: si la seguridad del CAB es contratada y si el CAB tiene estacionamiento con abono son NO VERIFICADO (dossier: un documento viejo de la CNEA recomendaba una guardia civil propia). Riesgo bajo; no se nombra ninguna empresa.
   Corrección: «la campera de la guardia» y «la oblea de acceso del Centro». No es bloqueante.

6. **«en qué tramo del kilómetro cinco el asfalto tenía un parche»; la doble línea amarilla** (escena 2)
   Problema: desde 2023 hay una obra de integración urbana de la Bustillo, con hormigón en el carril sur (resultados de búsqueda sin abrir: Gobierno de Río Negro, artículos 38915, 40880 y 44395). Qué tramos cambiaron de calzada y de pintura en mayo de 2026 es NO VERIFICADO. Riesgo bajo: la página lo da como recuerdo de Lucía.
   Corrección: ninguna necesaria; si se quiere blindar, «un parche» sin decir «asfalto».

7. **Kreimer «cenaba temprano»** y lo atendería en la cena a las 19:10 (escena 2)
   Problema: sigue abierto desde v1. Kreimer acaba de pasar manejando; en Argentina, cenar temprano es hacia las 20:30. Costumbre, no historia. La página ahora dice «si lo llamaba ahora», lo que lo agrava un poco.
   Corrección: «si lo llamaba en una hora». No es bloqueante.

---

## LEYENDA o INVENCIÓN presentada como hecho histórico por el narrador

Ninguna. La playa de 1945, el recibo, «Nicht ansehen» y la muchacha rapada aparecen como experiencia de Lucía, como documento ficticio o en boca de personajes. La página no nombra al U-530, a Richter, a Perón ni a ninguna persona real. La CNEA y el CAB aparecen sin acusaciones nuevas.

## Citas textuales de obras o documentos reales (para `informes/citas-y-permisos.md`)

Ninguna. El recibo de San Antonio Este es ficticio (`glosario.md`). El aviso del clima es inventado y no copia ningún servicio real.

---

NO VERIFICADO en esta verificación (nada de esto lo afirma el narrador como hecho histórico): mojones o carteles de kilómetro en la Bustillo; estado de la calzada tras la obra de integración; portamuestras grande del CAB; tiempo de bombeo de su precámara; control nocturno y seguridad del CAB; estacionamiento con abono; mínima real del 9/5/2026; hora de salida de la luna; orientación de la cuadra del café; ruta alternativa a la costanera; presencia de brasileños y horario de chocolaterías en mayo de 2026; contador de horas del cronómetro.

BLOQUEANTES: 0
