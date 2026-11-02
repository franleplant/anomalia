# Investigación de fondo: la Anomalía del Atlántico Sur (AAS)

Tema 5 de la Fase 0. La AAS real: extensión, evolución, efectos, ciencia y leyenda, y qué lugares de la novela quedan dentro en 1945, en 1952 y hoy.

**Nota de método.** Las cifras de intensidad por lugar y por año que no llevan otra fuente son **cálculo propio** con el modelo IGRF-14 (International Geomagnetic Reference Field, 14.ª generación, IAGA, fines de 2024; cubre 1900-2030; https://www.ncei.noaa.gov/products/international-geomagnetic-reference-field), evaluado en la superficie (altura 0) el 1 de julio de cada año, con la biblioteca de Python `ppigrf` 2.1.0. Para 1945 y 1952 el modelo es el definitivo (DGRF), calculado décadas después con los datos de observatorios y relevamientos de la época; el primer IGRF se adoptó recién en 1968 (época 1965), así que en 1945 nadie tenía estos números. Como borde de la anomalía uso la isolínea de **32.000 nT**, la convención de Pavón-Carrasco y De Santis (2016, *Frontiers in Earth Science* 4:40, doi 10.3389/feart.2016.00040). El borde es una convención, no una frontera física. Una nanotesla (nT) es una milmillonésima de tesla; 1.000 nT = 1 microtesla (µT), que es la unidad que muestran los celulares.

Para comparar: en Londres el campo es de unos 49.100 nT; en Lisboa, unos 44.000 nT (IGRF-14, 2026).

---

## HECHO

### Qué es
- La AAS es la región donde el campo magnético terrestre es más débil en la superficie. Va de Sudamérica al sudoeste de África. Los físicos argentinos la llaman **AMAS** (Anomalía Magnética del Atlántico Sur) (Gianibelli et al., "La red de observatorios magnéticos permanentes de la República Argentina", *Latinmag Letters* 3, 2013, https://www.geofisica.unam.mx/LatinmagLetters/LL13-03-SP/A/OA02.pdf).
- Su origen está en el límite entre el núcleo y el manto (la ESA ubica el núcleo externo "a unos 3.000 km" bajo nuestros pies; la cifra de 2.900 km no está en la nota de la ESA): hay "parches de flujo invertido", zonas donde las líneas del campo entran al núcleo en lugar de salir, algo que en el hemisferio sur no debería pasar (ESA, "Swarm reveals growing weak spot in Earth's magnetic field", 13/10/2025, https://www.esa.int/Applications/Observing_the_Earth/FutureEO/Swarm/Swarm_reveals_growing_weak_spot_in_Earth_s_magnetic_field). Weijia Kuang (NASA Goddard) la describe como la consecuencia de que el dipolo pierde dominio y crece en esa región un campo local de polaridad invertida (NASA, "NASA Researchers Track Slowly Splitting 'Dent' in Earth's Magnetic Field", 17/8/2020, https://www.nasa.gov/missions/icon/nasa-researchers-track-slowly-splitting-dent-in-earths-magnetic-field/).
- Por encima de la anomalía las partículas atrapadas en los cinturones de radiación de Van Allen bajan más cerca de la Tierra (así lo dice la NASA: bajan las partículas, no "los cinturones"). Los protones atrapados llegan a las alturas donde orbitan los satélites (400-1.000 km). Ese es su efecto práctico principal (NASA 2020; ESA, "Swarm probes weakening of Earth's magnetic field", 20/5/2020, https://www.esa.int/Applications/Observing_the_Earth/FutureEO/Swarm/Swarm_probes_weakening_of_Earth_s_magnetic_field).

### Intensidad mínima y posición del centro (cálculo propio, IGRF-14, superficie)

| año | mínimo (nT) | posición del mínimo | superficie terrestre con F < 32.000 nT |
|---|---|---|---|
| 1900 | 25.420 | 22,0° S, 37,0° O (Atlántico, frente a Bahía, Brasil) | 9,0 % |
| 1925 | 25.170 | 24,0° S, 42,3° O | 9,9 % |
| **1945** | **24.710** | **26,0° S, 45,5° O** (Atlántico, unos 250 km al sur de Santos, Brasil) | **11,6 %** |
| **1952** | **24.440** | **26,0° S, 45,8° O** | **12,7 %** |
| 1965 | 23.980 | 26,3° S, 49,3° O (costa de Santa Catarina) | 14,8 % |
| 1980 | 23.490 | 26,5° S, 51,8° O (sur de Brasil) | 16,8 % |
| 2000 | 22.860 | 26,3° S, 54,8° O (Misiones, Argentina) | 19,1 % |
| 2020 | 22.210 | 26,3° S, 59,0° O (Formosa/Chaco) | 20,9 % |
| **2025** | **22.055** | **26,3° S, 60,0° O** | **21,5 %** |
| **2026** | **22.020** | **26,3° S, 60,3° O** (centro-norte del Chaco, cerca de Tres Isletas) | **21,6 %** |

- El fondo es muy plano: en Asunción (Paraguay) el campo es de 22.070 nT, a 45 nT del mínimo. La posición exacta del mínimo depende de la resolución del modelo; conviene decir "sobre el Chaco y el Paraguay" y no un pueblo.
- Las cifras coinciden con las de la ESA: el mínimo bajó de unos 24.000 nT en 1970 a 22.000 en 2020, y la anomalía creció y se corrió al oeste unos 20 km por año (ESA 2020). Cálculo propio: entre 1945 y 2026 el mínimo se corrió 14,8° de longitud a 26° S, unos 1.470 km en 81 años, **18 km por año** (0,18° por año); y se ahondó unos **33 nT por año**.
- **Extensión en 1945** (isolínea de 32.000 nT): de 52° S a 11,5° N y de 104° O a 22° E. Cubría toda la Argentina al norte de Santa Cruz, el Atlántico Sur entero y llegaba por el norte hasta la latitud de Cabo Verde. **En 2026**: de unos 63° S a 15° N y de 161° O a 40° E (cálculo propio).
- La superficie creció de forma constante desde que hay mediciones de intensidad (Pavón-Carrasco y De Santis 2016). Con Swarm, entre 2014 y 2025 creció en un área de casi la mitad de la Europa continental (ESA 2025; Finlay, Kloss y Gillet, "Core field changes from eleven years of Swarm satellite observations", *Physics of the Earth and Planetary Interiors*, 2025, doi 10.1016/j.pepi.2025.107447). Mi cálculo da +1,1 % de la superficie terrestre entre 2015 y 2025, unos 5,5 millones de km², coherente con esa cifra.

### Los dos lóbulos y el crecimiento del lóbulo africano
- La ESA informó en 2020 que en los cinco años anteriores había aparecido un segundo centro de intensidad mínima al sudoeste de África, y que la AAS podía partirse en dos celdas (ESA 2020). La NASA dijo lo mismo: el "valle" se partió en dos lóbulos (NASA 2020).
- Desde 2020 un sector del Atlántico al sudoeste de África se debilita más rápido que la anomalía en conjunto. Chris Finlay (DTU): "It's changing differently towards Africa than it is near South America" ("Cambia de manera distinta hacia África que cerca de Sudamérica"). Swarm muestra un parche de flujo invertido que se mueve hacia el oeste por debajo de África (ESA 2025).
- Cálculo propio (superficie): el segundo mínimo local aparece en IGRF-14 hacia 2010, en el océano, a unos 41° S, 1° O (a 2.100 km al sudoeste de Lüderitz). Valores: 24.620 nT (2010), 23.860 (2020), 23.420 (2025), 23.330 (2026). **Se ahonda unos 80 nT por año, más del doble de rápido que el lóbulo sudamericano** (unos 31 nT por año en 2020-2026).
- En la superficie el segundo lóbulo es todavía un mínimo secundario dentro de una sola región por debajo de 32.000 nT; la separación en dos se ve más clara a la altura de los satélites. (Inferencia de mi cálculo y de los mapas de ESA y NASA; no encontré una cifra publicada para la superficie).

### El estado en 1945: qué se sabe y con qué
- **Modelos.** Para 1945 el campo se conoce por el DGRF 1945 (dentro de IGRF-14) y por gufm1, el modelo de Jackson, Jonkers y Walker que cubre 1590-1990 a partir sobre todo de observaciones inéditas de navegantes mercantes y militares (bitácoras de barcos) ("Four centuries of geomagnetic secular variation from historical records", *Phil. Trans. R. Soc. A* 358, 2000, doi 10.1098/rsta.2000.0569; título, autores y revista verificados en Crossref; el artículo no abrió en la auditoría, así que el período 1590-1990 y el peso de las bitácoras quedan sin cotejar con el texto). Los dos coinciden en lo grueso; el detalle fino en el Atlántico Sur es menos seguro que hoy porque el hemisferio sur tenía (y tiene) menos observatorios (Gianibelli et al. 2013).
- **Mapas de la época.** La Carnegie Institution de Washington publicó en 1947-1948 las cartas del campo y su variación secular de 1905 a 1945 (E. H. Vestine et al., *Description of the Earth's Main Magnetic Field and Its Secular Change, 1905-1945*, Carnegie Inst. Publ. 578; catálogo HathiTrust https://catalog.hathitrust.org/Record/001485608). Parte de esos datos oceánicos los juntó el *Carnegie*, un bergantín construido casi sin hierro para medir el campo, que recorrió los océanos entre 1909 y 1929 y explotó en Apia (Samoa) el 29/11/1929 (https://dtm-ocean.carnegiescience.edu/node/114). **Auditoría:** ni la página de Carnegie Science ni el catálogo de HathiTrust abrieron en la auditoría de fuentes; los datos del *Carnegie* y de la Publ. 578 quedan NO VERIFICADOS hasta abrir una fuente. En 1945 el mínimo del Atlántico Sur estaba en las cartas como una zona de intensidad baja; **el nombre "Anomalía del Atlántico Sur" no existía**.
- **Observatorios que medían en julio de 1945.** Pilar (Córdoba, fundado en 1904) y Orcadas del Sur (1905), del Servicio Meteorológico Nacional, con registros analógicos hasta 2011 y 2012 respectivamente (que en Pilar fueran magnetogramas en papel fotográfico: NO VERIFICADO; la fuente dice solo "registros analógicos"); La Quiaca (1917-1970) (Gianibelli et al. 2013). Del otro lado del Atlántico, Hermanus (Sudáfrica) funcionaba desde el 1 de enero de 1941; se mudó de Ciudad del Cabo porque la electrificación del ferrocarril suburbano hacía "casi imposibles" las observaciones exactas; registraba con variómetros Askania de registro fotográfico (Kotzé, "Hermanus Magnetic Observatory: a historical perspective of geomagnetism in southern Africa", *History of Geo- and Space Sciences* 9, 2018, https://hgss.copernicus.org/articles/9/125/2018/hgss-9-125-2018.pdf).
- **Actividad geomagnética la noche del desembarco.** Índice Kp (GFZ Potsdam, valores definitivos, https://kp.gfz.de/app/files/Kp_ap_since_1932.txt): el 6 de julio de 1945 entre las 06 y las 09 UT hubo una tormenta moderada (Kp 6−); a la tarde bajó (Kp 2 entre las 18 y las 24 UT). **La noche del 6 al 7 fue tranquila**: Kp 1 a 2 entre las 00 y las 12 UT del 7. Un magnetograma de Pilar de esa noche mostraría un campo quieto.
- **Tiempo profundo.** La AAS no es nueva ni única:
  - En sitios de la Edad del Hierro junto al río Limpopo (frontera de Sudáfrica con Zimbabue y Botsuana), los pisos de arcilla de chozas y graneros quemados en rituales de limpieza de aldeas registraron el campo al pasar de 1.000 °C. Entre 1225 y 1550 la intensidad cayó un 30 %, de forma abrupta. Los autores proponen que la anomalía es recurrente y está ligada a la estructura del manto bajo África (Tarduno et al., "Antiquity of the South Atlantic Anomaly and evidence for top-down control on the geodynamo", *Nature Communications* 6:7865, 2015, doi 10.1038/ncomms8865; nota de prensa en https://phys.org/news/2015-07-south-africa-iron-age-magnetic.html).
  - Con 41 nuevas determinaciones de intensidad en materiales arqueológicos del noroeste argentino, un equipo del IGEO (CSIC-Universidad Complutense de Madrid) concluyó que la AAS actual nació bajo el océano Índico hacia el año 1000 y migró al oeste cruzando África hasta Sudamérica; que hubo un episodio parecido en el primer milenio, con el mismo recorrido; y que es "probablemente la expresión más reciente de un proceso geomagnético recurrente" (Gómez-Paccard et al., "Tracing the origins and recurrence of the South Atlantic Anomaly: A 2000-year absolute paleointensity record from central South America", *PNAS*, 4/5/2026, doi 10.1073/pnas.2536503123; nota de la UCM: https://www.ucm.es/patron-electromagnetico-hemisferio-sur-igeo). Que un trabajo anterior del mismo grupo feche la llegada de la anomalía a Sudamérica hacia 1600-1650: NO VERIFICADO (la nota de la UCM no da fechas para la llegada; el resumen de *PNAS* tampoco). El resumen de *PNAS* (Europe PMC) describe el episodio anterior como una anomalía de baja intensidad que se movió al oeste entre los años 1 y 850, del Índico hacia el norte de Sudamérica.
- El dipolo terrestre perdió cerca de un 9 % de su intensidad en los últimos 200 años (ESA 2020).

### Descubrimiento como zona de radiación
- El detector de rayos cósmicos del Explorer 1 (1958; investigador principal James A. Van Allen, Universidad de Iowa) "estaba saturado buena parte del tiempo", y el experimento llevó al descubrimiento de la primera de las zonas de partículas atrapadas, después llamadas cinturones de Van Allen (NASA NSSDC, https://nssdc.gsfc.nasa.gov/nmc/experiment/display.action?id=1958-001A-01). Que el contador marcara a veces 30 conteos por segundo y a veces cero, que los ceros salieran de las pasadas a más de 2.000 km sobre Sudamérica y que el Explorer 3, con grabador, lo confirmara: NO VERIFICADO en fuente de nivel 1 a 3 (solo lo dice Wikipedia, https://en.wikipedia.org/wiki/Explorer_1, sin cita para ese pasaje). Un artículo de A. J. Dessler de 1959 (*JGR* 64:713) explicó el efecto de la anomalía magnética sobre la radiación atrapada.
- **Argus (1958).** El 27 y el 30 de agosto y el 6 de septiembre de 1958 Estados Unidos hizo tres pruebas nucleares a gran altura sobre el Atlántico Sur, lanzadas desde el USS *Norton Sound* (Task Force 88: nueve buques, unos 4.500 hombres), para probar la idea de Nicholas Christofilos de que una explosión muy alta crearía un cinturón de radiación artificial; el gobierno las hizo públicas en la primavera boreal de 1959 (Lawrence Livermore National Laboratory, https://st.llnl.gov/news/look-back/operation-argus). Una hoja de datos oficial de 1982 habla de cargas de "1 a 2 kt" elevadas a unas 300 millas (ficha ARGUS, https://rminucleardocs.icaad.ngo/en/entity/7kf2di1xhdd?page=2). Los misiles X-17A, la potencia exacta de 1,7 kt y las coordenadas (Argus I a 38,5° S, 11,5° O, la latitud de Mar del Plata; Argus II a 49,5° S, 8,2° O; Argus III a 48,5° S, 9,7° O) solo están en fuentes de nivel 4 (https://en.wikipedia.org/wiki/Operation_Argus; https://www.nuclearweaponarchive.org/Usa/Tests/Argus.html): NO VERIFICADO en nivel 1 a 3 (el informe DNA 6039F del DTRA no abrió). Las alturas difieren según la fuente (de unos 160 a casi 800 km).

### Efectos en satélites y naves (verificados)
- Los protones de alta energía provocan en los satélites "single event upsets" (fallas momentáneas: un bit que cambia, un equipo que se reinicia) y, si golpean un componente clave, daño permanente. Los operadores suelen apagar los sistemas no esenciales al cruzar la zona (NASA 2020).
- La Estación Espacial Internacional cruza la AAS; está blindada y los astronautas están a salvo, pero los instrumentos exteriores sufren. GEDI, un lídar de la NASA montado afuera, registra "parpadeos" en sus detectores (uno cada millón de disparos) y sus placas de alimentación se reinician más o menos una vez por mes, con un par de horas de datos perdidos. Bryan Blair (NASA): "These events cause no harm to GEDI" (NASA 2020).
- El Hubble no hace ninguna observación científica ni de calibración mientras cruza la AAS, por el ruido que la radiación induce en los instrumentos (STScI, *Hubble Space Telescope Primer*, ciclo 11, https://ssb.stsci.edu/cdbs/perigee/jyounger/cp_primer/Ch_2_Systemoverview4.html).
- El satélite argentino SAC-C (CONAE, lanzado el 21/11/2000) llevaba un magnetómetro danés, heredero del de Ørsted, y un magnetómetro escalar de helio de la NASA. Perdió la comunicación el 15/8/2013 (eoPortal, https://www.eoportal.org/satellite-missions/sac-c). Que uno de sus objetivos fuera cartografiar la zona de campo más bajo "centrada sobre la Argentina y el Atlántico Sur": NO VERIFICADO (eoPortal no lo dice; la página de Purucker en NASA, https://core2.gsfc.nasa.gov/research/mag_field/purucker/mag_missions.html, no abrió).
- Desde 2013 la misión Swarm de la ESA (tres satélites) mide el campo con precisión y es la fuente principal de las cifras actuales (ESA 2020, 2025).

### Efectos en la superficie (para un personaje)
Resumen honesto: **en tierra la AAS no se siente**. La ESA lo dice así: en la superficie no hay motivo de alarma (ESA 2020); la NASA: hoy no tiene impacto visible en la vida diaria (NASA 2020).

- **Brújulas.** Funcionan. Lo que orienta la aguja es la componente horizontal del campo, y en la AAS no es especialmente baja: en Mar del Plata es de unos 16.600 nT, en Bariloche 18.800 nT; en Londres, 19.600 nT (cálculo propio, 2026). Lo que sí cambia es la **declinación** (el ángulo entre el norte magnético y el geográfico) y su deriva con los años, y la **inclinación**: en el hemisferio sur el extremo norte de la aguja tiende a subir. Las brújulas se fabrican "balanceadas" por zonas: antes había cuatro o cinco zonas; hoy Suunto usa dos (hemisferio norte y sur) más modelos globales (Suunto, "Understanding balancing zones", https://www.suunto.com/Support/Compasses-feature-index/Understanding-balancing-zones/). Una brújula europea de 1945 en la Patagonia se inclinaría y rozaría (inferencia razonable; un testimonio de foro sobre Nueva Zelanda dice que había que inclinarla y golpearla para que la aguja asentara; anecdótico).
- **Declinación en los lugares de la novela** (cálculo propio; E = la aguja apunta al este del norte verdadero):

| lugar | 1945 | 2026 |
|---|---|---|
| Caleta de los Loros | 8,5° E | 0,9° O |
| Mar del Plata | 1,9° E | 8,6° O |
| Bariloche / Huemul | 13,7° E | 5,6° E |
| Villa La Angostura | 13,8° E | 5,6° E |
| Capilla del Monte | 5,1° E | 7,1° O |
| Lüderitz | 22,6° O | 17,4° O |

  Una carta náutica de 1945 usada hoy en Mar del Plata, sin corregir, desvía el rumbo más de 10°.
- **Magnetómetro de celular.** Cualquier teléfono con brújula mide el campo total en microteslas. En Mar del Plata debería mostrar unos 23 µT; en Bariloche unos 25 µT; en Capilla del Monte unos 22 µT; en Europa, 44-49 µT. Los sensores de teléfono tienen errores de varios µT, así que distinguen la AAS de Europa pero apenas distinguen Bariloche de Mar del Plata (inferencia técnica; NO VERIFICADO con una fuente específica sobre precisión).
- **Radiación y partículas.** La atmósfera frena todo. Mediciones en vuelo a 13 km de altura a través de la AAS (misión "Atlantic Kiss") no encontraron aumento de dosis; los autores concluyen que la idea de dosis mayores ahí no tiene hasta ahora respaldo científico (Meier et al., *Scientific Reports* 13, 2023, https://www.nature.com/articles/s41598-023-36190-5). Al nivel del suelo el efecto es todavía menor.
- **Radio.** Hay efectos sutiles, medibles con instrumentos, no con una radio de mesa: precipitación de partículas asociada a tormentas magnéticas en la AAS, detectada por mediciones de fase de ondas VLF (Abdu, Batista, Piazza y Massambani, "Magnetic storm associated enhanced particle precipitation in the South Atlantic Anomaly: Evidence from VLF phase measurements", *JGR* 86, 1981, doi 10.1029/JA086iA09p07533; título y datos verificados en Crossref; el rango de 70-110 km y el trayecto VLF de la Argentina a Brasil con descenso del nivel de reflexión: NO VERIFICADO, la página de Mackenzie que se citaba para eso es el trabajo de Gough de 1975). Van Zele (*GeoActa* 35, 2010, https://revistas.unlp.edu.ar/geoacta/article/download/13604/12465/48497) parte de que la precipitación en la AAS produce "un mayor incremento de los sc a la noche" y encuentra que en Vassouras (Brasil, dentro de la AAS) los comienzos súbitos suelen tener más amplitud que en observatorios equivalentes, "excepto entre la medianoche y el amanecer", cuando suelen registrarse las mínimas amplitudes normalizadas. Gough (1975): ver CONTROVERSIA.
- **Aparatos electrónicos en tierra.** Ningún efecto documentado. Los "single event upsets" son un problema de la órbita.
- **Lo que NO produce:** no hace fallar GPS, celulares ni autos; no causa enfermedades; no se ve ni se siente; no hace girar brújulas; no produce auroras (las de mayo de 2024 vistas en el sur argentino fueron por una tormenta solar, no por la AAS). Los centelleos de GPS en Brasil vienen sobre todo de la anomalía ecuatorial de la ionosfera, que es otro fenómeno (NO VERIFICADO en fuente primaria para este dossier; es la distinción habitual en la literatura).
- **Lo que sí produce en el espacio y le pasa a gente:** los astronautas ven destellos de luz con los ojos cerrados (fosfenos) desde Apolo 11; el experimento ALTEA en la ISS los estudió con un casco con detectores de partículas y EEG (ESA, "Radiation and life"; la auditoría no encontró esa página: NO VERIFICADO). Que el grupo de Livio Narici señale la AAS como región de alto flujo de protones atrapados: NO VERIFICADO (sin fuente citada). Un preprint de 2026 sostiene que en la AAS harían falta mecanismos adicionales para explicar los destellos (Švecová, Bobík y Pastirčák, arXiv 2608.11761, preprint, sin revisión). Que la tasa de destellos sea mayor dentro de la AAS: NO VERIFICADO en fuente primaria.

### Quién la estudia en la Argentina y con qué
- **Red de observatorios magnéticos permanentes** (Gianibelli et al. 2013):
  - **Pilar (PIL)**, Córdoba, desde 1904, y **Orcadas del Sur (ORC)**, desde 1905: Servicio Meteorológico Nacional (SMN), en INTERMAGNET (la red mundial de observatorios digitales) con el sistema INDIGO (magnetómetros de compuerta de flujo, "fluxgate", y magnetómetro de precesión protónica). Que Orcadas se modernizara en cooperación del SMN con el British Geological Survey y el Instituto Real Meteorológico de Bélgica: NO VERIFICADO (Gianibelli et al. 2013 no lo dice).
  - **Trelew (TRW)**, Chubut, desde 1957, y **Las Acacias (LAS)**, cerca de La Plata, desde 1961: Departamento de Geomagnetismo y Aeronomía de la Facultad de Ciencias Astronómicas y Geofísicas de la UNLP (departamento creado en 1949). Las Acacias registra solo la intensidad total F. Gianibelli et al. (2013) dicen que Trelew registra en digital desde 1993 "hasta el presente". Que figure en INTERMAGNET entre 2000 y 2019 y hoy como "cerrado" (índice de observatorios del BGS, sin URL): NO VERIFICADO; si sigue midiendo por fuera de la red: NO VERIFICADO.
  - Base Belgrano II (Antártida), mediciones de F desde 2009; El Zonda (San Juan, UNSJ), 2006-2012.
  - En Belgrano II la variación secular observada fue de −80,4 nT por año (el modelo daba −78,5) (Gianibelli et al. 2013).
  - Julio C. Gianibelli (UNLP-SMN) publicó trabajos sobre el monitoreo y pronóstico de la AMAS (*Bollettino di Geofisica* 51, 2010).
- **CONICET-UBA:** María Andrea Van Zele estudió cómo la AAS modifica la respuesta geomagnética a las tormentas y a las compresiones de la magnetósfera (*GeoActa*, 2010 y 2012).
- **Centro Atómico Bariloche (CNEA):** el CAB es un sitio de LAGO (Latin American Giant Observatory), la red de detectores Cherenkov de agua que mide rayos cósmicos secundarios. Hernán Asorey y colegas modelaron el flujo de partículas en el suelo de Bariloche con variaciones del campo geomagnético; los componentes de neutrones y muones son sensibles a esos cambios (arXiv 1704.07681, https://arxiv.org/pdf/1704.07681; arXiv 1703.05337). Es lo más cerca del laboratorio de Lucía que tiene la ciencia real.
- **Arqueomagnetismo:** las 41 mediciones del noroeste argentino del trabajo de *PNAS* 2026 (equipo del IGEO de Madrid; entre los 19 autores hay investigadores con filiación en el CONICET y en universidades nacionales argentinas, según el registro de Europe PMC; qué institución aportó cada muestra: NO VERIFICADO).
- **Satélites:** CONAE con el SAC-C (2000-2013); hoy los datos de Swarm son públicos.

---

## LEYENDA

- **"El Triángulo de las Bermudas del espacio."** Apodo de prensa y divulgación (por ejemplo, la revista *BBC Science Focus*, https://www.sciencefocus.com/magazine/new-issue-the-bermuda-triangle-of-space). Las fallas de los satélites tienen explicación física completa. Escritores de lo paranormal la vinculan con desapariciones y fallas inexplicables (lo sostienen blogs y podcasts de divulgación; ninguna fuente científica).
- **"Se viene la inversión de los polos."** La difunden notas de prensa y videos. La ciencia discute el tema sin afirmarlo (ver CONTROVERSIA).
- **"Alerta en Argentina: la NASA advirtió que la anomalía crece y puede traer graves consecuencias."** Titulares de medios argentinos (*El Cronista*, *LM Neuquén*) que atribuyen a la NASA una advertencia de "graves consecuencias" (https://www.cronista.com/informacion-gral/alerta-en-argentina-la-nasa-advirtio-que-una-anomalia-esta-creciendo-y-podria-traer-graves-consecuencias). El cuerpo de la nota de *El Cronista* se apoya sobre todo en datos de la ESA, habla de satélites, GPS, comunicaciones y más radiación en vuelos, y aclara que no hay "alerta roja"; la NASA (2020) dice que hoy no hay impacto visible en la vida diaria. La nota de *LM Neuquén* no se abrió en la auditoría.
- **"Las computadoras de los astronautas se cuelgan sobre el Atlántico Sur."** Lo repiten Wikipedia y divulgación (las laptops del transbordador a comienzos de los noventa). No encontré la fuente primaria de NASA: NO VERIFICADO. Lo verificado es lo de GEDI y los apagados preventivos.
- **Más radiación para pasajeros y tripulaciones de avión sobre Sudamérica.** Se dice en divulgación; las mediciones en vuelo lo desmienten (Meier et al. 2023).
- **Brújulas que enloquecen, "energía" y "portal" en el Uritorco.** Lo sostienen guías locales y la literatura contactista (se atribuye al místico brasileño Trigueirinho la difusión de la idea de una ciudad intraterrena, Erks; atribución NO VERIFICADA, sin fuente citada). No encontré ninguna medición magnética publicada que muestre una anomalía local en el cerro. Lo real es que Capilla del Monte está más cerca del mínimo de la AAS que cualquier otro lugar de la novela (ver Mapa).
- **Daños a la salud en la población por la AAS.** Sin ningún respaldo.

## CONTROVERSIA

- **¿Anuncia una inversión del campo?** Pavón-Carrasco y De Santis (2016) la titulan "la clave de una posible inversión geomagnética" y describen un parche invertido que crece en el límite núcleo-manto. Brown et al. ("Earth's magnetic field is probably not reversing", *PNAS* 115, 2018) comparan el estado actual con excursiones e inversiones pasadas y concluyen que lo más probable es que no se esté invirtiendo. Tarduno (2015) advierte que sus datos no permiten predecir una inversión. Gómez-Paccard (2026): estas anomalías pueden debilitarse o desaparecer y sus mecanismos y escalas de tiempo son en gran parte impredecibles.
- **¿Hay más ionización en la ionosfera baja sobre la AAS?** Abdu et al. (1981) la asocian a tormentas magnéticas (ver Radio); que Abdu et al. (1981, 2005) la encontraran de noche incluso en días quietos: NO VERIFICADO (no se abrieron los artículos). Gough (1975; trayecto VLF NWC-São Paulo, https://dspace.mackenzie.br/handle/10899/38095) identificó ionización por partículas en la anomalía sudafricana por su continuación después de una tormenta, pero no encontró indicios en VLF del aumento esperado después de una tormenta en la anomalía brasileña. Un trabajo de 2017 (taller ISWI) con un nivel de referencia de la región D 1-3 km más bajo dentro de la anomalía: NO VERIFICADO (sin URL; la ruta probable en UNOOSA no abre).
- **¿Cuándo nació el segundo lóbulo?** La ESA (2020) dice "en los últimos cinco años"; otras notas de prensa dicen "desde que Swarm está en órbita" (2013). Mi cálculo con IGRF-14 en superficie lo muestra hacia 2010.
- **Alturas de Argus:** 160/292/749 km (Guinness; no abierto en la auditoría), 200/256/539 km (sociedad filatélica de Tristán da Cunha; no abierto), 100/182/466 millas (Nuclear Weapon Archive), unos 170/310/794 km (Wikipedia, hoy), "unas 300 millas" para las tres (ficha oficial ARGUS de 1982). Todas salvo la ficha son de nivel 4.
- **Fechas de los datos de la Edad del Hierro africana:** 1000-1500 (nota de prensa), 1000-1650 (resumen de congreso) o 1000-1850 (LiveScience).

---

## Mapa: qué lugares de la novela quedan dentro

Intensidad total F en la superficie, en nT (cálculo propio, IGRF-14, 1 de julio). Dentro = F < 32.000 nT. Coordenadas aproximadas; para Caleta de los Loros uso 41,0° S, 64,1° O (costa norte del Golfo San Matías, a unos 130 km de Viedma; coordenada exacta NO VERIFICADA, el error en F es de decenas de nT).

| lugar | 1945 | 1952 | 2020 | 2026 | ¿dentro? | inclinación 2026 |
|---|---|---|---|---|---|---|
| Caleta de los Loros (Golfo San Matías) | 29.370 | 28.760 | 24.480 | 24.190 | sí, siempre | −43° |
| Mar del Plata | 27.140 | 26.660 | 23.260 | 23.050 | sí, siempre | −44° |
| Mar del Sur | 27.310 | 26.820 | 23.350 | 23.130 | sí, siempre | −44° |
| Bariloche | 31.120 | 30.510 | 25.630 | 25.280 | sí, desde ~1936 | −42° |
| Isla Huemul | 31.130 | 30.520 | 25.630 | 25.280 | sí, desde ~1936 | −42° |
| Villa La Angostura | 31.050 | 30.450 | 25.570 | 25.220 | sí, desde ~1936 | −42° |
| Capilla del Monte | 26.590 | 26.210 | 22.600 | 22.350 | sí, siempre | −35° |
| Buenos Aires | 26.350 | 25.930 | 22.740 | 22.530 | sí | −41° |
| Lüderitz / Shark Island (Namibia) | **32.120** | 31.710 | 26.710 | 26.230 | **no en 1945** (en el borde); sí desde ~1948 | −66° |
| Hermanus (Sudáfrica, observatorio) | 31.880 | 31.380 | 25.360 | 25.080 | sí desde ~1944 | −64° |
| *Magenta (Italia), referencia* | 45.380 (1945); 44.940 (1933) | | | 47.790 | no | |
| *Baja Silesia (Walim, complejo Riese)* | 47.180 | | | 49.830 | no | |
| *Londres* | 47.020 | | | 49.110 | no | |

Serie larga (cálculo propio):

| lugar | 1900 | 1906 | 1933 | 1945 | 1970 | 2000 | 2026 |
|---|---|---|---|---|---|---|---|
| Mar del Plata | 29.950 | 29.680 | 27.970 | 27.180 | 25.580 | 24.140 | 23.070 |
| Bariloche | 34.820 | 34.490 | 32.230 | 31.170 | 29.070 | 26.980 | 25.300 |
| Capilla del Monte | 28.870 | 28.650 | 27.300 | 26.610 | 25.100 | 23.610 | 22.370 |
| Lüderitz | 34.430 | 34.320 | 32.930 | 32.140 | 30.370 | 27.910 | 26.270 |

Lecturas que importan para la trama:
1. **Orden de profundidad hoy** (más débil primero): Capilla del Monte (22.350) < Mar del Plata (23.050) < Caleta de los Loros (24.190) < Bariloche, Huemul y Villa La Angostura (25.220-25.280) < Lüderitz (26.230). El mismo orden valía en 1945.
2. **Distancia al mínimo de 2026:** Capilla del Monte 660 km; Mar del Plata 1.330 km; Caleta 1.680 km; Bariloche 1.940 km.
3. **Ritmo de caída por año (2020-2026):** Bariloche −59 nT; Lüderitz −80 nT; Caleta −48 nT; Mar del Plata −36 nT; Capilla del Monte −42 nT. La anomalía se ahonda más rápido en Bariloche que en Mar del Plata, porque el mínimo se corre hacia el oeste, hacia la cordillera.
4. **Entre 1945 y 2026** el campo bajó un 18 % en Caleta de los Loros, un 15 % en Mar del Plata, un 19 % en Bariloche y un 18 % en Lüderitz.
5. **El borde en el Atlántico en 1945:** un barco que bajaba por el meridiano de 25° O entraba en la zona de menos de 32.000 nT hacia los **10° N**, a la altura de Cabo Verde, antes de cruzar el ecuador; por el meridiano de 35° O, hacia los 6,5° N.
6. **Lüderitz en 1906** (34.320 nT) estaba **fuera** de la AAS, con un campo casi igual al de Bariloche ese año (34.490). Lüderitz quedó dentro recién hacia 1948. Pero, según Tarduno (2015) y Gómez-Paccard (2026), el sur de África estuvo bajo una anomalía parecida entre los siglos XI y XVI.

---

## Cronología del tema

| fecha | hecho | fuente |
|---|---|---|
| primer milenio d. C. | Un episodio de baja intensidad parecido a la AAS nace bajo el Índico y migra al oeste | Gómez-Paccard et al. 2026 |
| hacia 1000 | Nace bajo el Índico la anomalía actual | Gómez-Paccard et al. 2026 |
| 1225-1550 | Caída abrupta del 30 % en el valle del Limpopo (chozas quemadas) | Tarduno et al. 2015 |
| 1590-1990 | Período de gufm1, con bitácoras de barcos | Jackson et al. 2000 |
| 1600-1650 | La anomalía llega a Sudamérica (NO VERIFICADO) | atribuido al IGEO; no está en la nota de la UCM ni en el resumen de *PNAS* |
| siglo XIX | Se identifica la zona de campo bajo al sudeste de Sudamérica | ESA 2025 |
| 1904 / 1905 | Abren los observatorios de Pilar y Orcadas | Gianibelli et al. 2013 |
| 1909-1929 | El *Carnegie* mide el campo en los océanos; explota en Apia | Carnegie Science |
| hacia 1936 | Bariloche queda dentro de la isolínea de 32.000 nT | cálculo propio |
| 1/1/1941 | Abre el observatorio de Hermanus | SANSA; Kotzé 2018 |
| 6/7/1945 | Tormenta geomagnética moderada (Kp 6−, 06-09 UT); la noche del 6 al 7 es quieta | GFZ, índice Kp |
| 1945 | Mínimo: 24.710 nT a 26° S, 45,5° O (en el mar, frente a Santos) | cálculo propio |
| 1947-1948 | Carnegie Inst. publica las cartas del campo de 1905-1945 | Vestine et al., Publ. 578 |
| hacia 1948 | Lüderitz queda dentro | cálculo propio |
| 1949 | Se crea el Departamento de Geomagnetismo y Aeronomía (UNLP) | Gianibelli et al. 2013 |
| 1952 | Mínimo: 24.440 nT, en el mismo lugar | cálculo propio |
| 1957 | Abre el observatorio de Trelew | Gianibelli et al. 2013 |
| 1958 | Explorer 1: el detector satura; se descubren los cinturones de Van Allen (que enmudeciera sobre Sudamérica: NO VERIFICADO) | NASA NSSDC |
| ago-sep 1958 | Argus: tres pruebas nucleares en la alta atmósfera del Atlántico Sur | LLNL; ficha ARGUS 1982 |
| 1959 | Dessler explica el efecto de la anomalía sobre la radiación atrapada | *JGR* 64 |
| 1961 | Abre Las Acacias | Gianibelli et al. 2013 |
| 1968 | Se adopta el primer IGRF | IAGA |
| 1970 | Mínimo: unos 24.000 nT | ESA 2020 |
| 2000 | Lanzamiento del SAC-C; el mínimo pasa sobre Misiones | eoPortal; cálculo propio |
| hacia 2010 | Aparece el segundo mínimo al sudoeste de África | cálculo propio; ESA 2020 |
| nov 2013 | Lanzamiento de Swarm | ESA |
| mayo 2020 | La ESA anuncia el segundo centro y la posible división | ESA 2020 |
| ago 2020 | La NASA: "el valle se partió en dos lóbulos" | NASA 2020 |
| 2020 | Mínimo: unos 22.200 nT, sobre Formosa y Chaco | ESA 2020; cálculo propio |
| fines de 2024 | IGRF-14 | IAGA |
| oct 2025 | ESA: la AAS creció casi media Europa desde 2014; el sector africano se debilita más rápido | ESA 2025; Finlay et al. 2025 |
| 4/5/2026 | *PNAS*: la AAS es recurrente; datos del noroeste argentino | Gómez-Paccard et al. 2026 |
| 30/6-1/7/2026 | Actividad geomagnética: Kp 5− entre las 15 y las 21 UT del 30; Kp 4+ entre las 00 y las 03 UT del 1 (21 a 24 hora argentina) | GFZ, índice Kp |
| 22-23/7/2026 | Noche quieta (Kp 1,7 a 3); tormenta menor el 23 entre las 15 y las 21 UT (Kp 5) | GFZ, índice Kp |
| 2026 | Mínimo: unos 22.020 nT sobre el Chaco | cálculo propio |

---

## Oro narrativo

1. **La anomalía caminó hacia la novela.** En 1945 el centro estaba en el mar, frente a Santos (26° S, 45,5° O). En 2026 está tierra adentro, sobre el Chaco argentino: recorrió unos 1.470 km hacia el oeste a 18 km por año, y sigue hacia la cordillera. (Cálculo propio, coherente con ESA 2020). *Uso:* la regla R8 tiene una causa física concreta; Ramiro puede trazar la ruta del centro año por año, y el objeto "se despierta" porque la anomalía se le acerca. Bariloche pierde campo más rápido que Mar del Plata.

2. **Capilla del Monte es el lugar de la novela más hondo en la anomalía.** 22.350 nT, a 660 km del mínimo, más débil que Mar del Plata (23.050) y que Bariloche (25.280). *Uso:* el grupo del Uritorco tiene razón por la razón equivocada; su "portal" coincide con el campo más débil de todos los lugares del libro. Un regalo para la facción y una tensión con R8: si el objeto llegara a Capilla, sería más fuerte que en la galería. **Ojo:** el plan dice que en Mar del Plata "la Anomalía es más honda"; es cierto respecto de Bariloche, no en general (ver Notas para el arquitecto).

3. **Pilar grababa esa noche.** El observatorio de Pilar (Córdoba, 1904) y el de Hermanus (Sudáfrica, 1941) registraban el campo en julio de 1945: Hermanus con variómetros de registro fotográfico (Kotzé 2018); Pilar en analógico hasta 2011 (que fuera en papel fotográfico: NO VERIFICADO). El índice Kp muestra que el 6 de julio de 1945 a la mañana hubo una tormenta magnética moderada y que la noche del 6 al 7 fue quieta (GFZ; Gianibelli et al. 2013). *Uso:* un magnetograma de Pilar del 7/7/1945 en un archivo del SMN, con una marca que no corresponde a ninguna tormenta, es una prueba física que nadie pensó en destruir. Y los dos observatorios, uno a cada lado del Atlántico, prefiguran el par Patagonia-Lüderitz.

4. **Lüderitz estaba afuera en 1906 y en 1945.** En 1906 tenía 34.320 nT, igual que Bariloche; en julio de 1945, 32.140 nT: en el borde, a 140 nT de la isolínea. Entró hacia 1948. Pero el sur de África estuvo bajo una anomalía parecida entre 1225 y 1550 (Tarduno 2015), y el lóbulo africano es hoy el que más rápido se ahonda: −80 nT por año. *Uso:* la piedra de Shark Island pudo grabar en 1906 en un campo "normal", débilmente, como el objeto en Silesia; o despertó siglos antes, cuando la anomalía pasaba por África. Su despertar de 2026 se explica por el lóbulo que se le acerca. Ver Notas para el arquitecto.

5. **Chozas quemadas que guardan el campo.** En el Limpopo, en la Edad del Hierro, las comunidades purificaban las aldeas quemando chozas y graneros; los pisos de arcilla, a más de 1.000 °C, fijaron la dirección y la fuerza del campo de ese momento, y muestran una caída del 30 % entre 1225 y 1550 (Tarduno et al. 2015). *Uso:* una imagen perfecta para un libro sobre testigos: el fuego como grabador. Martha Boois, geofísica, puede conocer el trabajo; es la versión científica de "la piedra que recuerda".

6. **La anomalía es recurrente y viene del Índico.** Nació hacia el año 1000 bajo el Índico, cruzó África y llegó a Sudamérica (la fecha de 1600-1650: NO VERIFICADO); en el primer milenio hubo otra que hizo el mismo camino (Gómez-Paccard et al., *PNAS*, mayo de 2026, con 41 mediciones de cerámica y materiales quemados del noroeste argentino). *Uso:* noticia real del mismo año de la novela; Ramiro puede leerla en mayo de 2026. "Ya pasó antes, por el mismo camino": una pregunta para el epílogo (¿quién estaba debajo la vez anterior?) que no exige inventar nada.

7. **El contador que enmudeció sobre Sudamérica.** En 1958 el detector del Explorer 1 estaba saturado buena parte del tiempo, y así se descubrieron los cinturones de Van Allen (NASA NSSDC). Que marcara cero precisamente en las pasadas altas sobre Sudamérica: NO VERIFICADO en nivel 1 a 3 (solo Wikipedia); hasta confirmarlo, el escritor no lo pone en boca del narrador como hecho. *Uso:* metáfora y epígrafe: el instrumento que no registra nada porque registra demasiado. Encaja con las ausencias de los personajes.

8. **Argus: bombas atómicas a la latitud de Mar del Plata.** En agosto y septiembre de 1958 Estados Unidos detonó en secreto tres cargas nucleares a cientos de kilómetros de altura sobre el Atlántico Sur, para fabricar cinturones de radiación artificiales (LLNL; ficha ARGUS 1982). Que la primera fuera a 38,5° S, la latitud de Mar del Plata: solo en fuentes de nivel 4, NO VERIFICADO. *Uso:* prueba real de que las potencias usaron el Atlántico Sur como laboratorio secreto en los años del ocultamiento; los herederos de Paperclip pueden citarla. Siembra posible para un memo de la Parte Uno o Tres.

9. **Horas perdidas de verdad, en órbita.** El lídar GEDI de la NASA, en la ISS, pierde un par de horas de datos cada mes cuando su alimentación se reinicia sobre la AAS; el Hubble no observa mientras la cruza; los satélites apagan sistemas al entrar (NASA 2020; STScI). Los astronautas ven destellos con los ojos cerrados (ALTEA). *Uso:* la analogía científica más limpia del costo del objeto: dentro de la anomalía, los instrumentos pierden tiempo y ven luces. Lucía puede usarla para explicarle a Pedro lo que les pasa, sabiendo que es solo una analogía.

10. **Las noches de la novela en el índice Kp.** La noche del 30 de junio al 1 de julio de 2026 (cap-22) hubo actividad geomagnética real (Kp 4+ entre las 21 y las 24 hora argentina; Kp 5− esa tarde). La noche del 22 al 23 de julio de 2026 (clímax y epílogo) fue quieta (Kp 1,7-3); la tormenta menor llegó el 23 entre las 15 y las 21 UT (GFZ). *Uso:* en el cap-22 un escéptico tiene una explicación natural para la caída de los magnetómetros de Ramiro y de Hermanus; en el clímax no la hay: la caída del 23 a la mañana en Lüderitz no se explica por clima espacial. Mejor así.

Otros detalles útiles, fuera de los diez:
- La declinación cambió de signo: en 1945 la brújula en Caleta de los Loros apuntaba 8,5° al este del norte; hoy, casi al norte exacto. En Mar del Plata pasó de 1,9° E a 8,6° O. Un mapa de 1945 lleva al lugar equivocado si nadie corrige.
- La U-530 (o cualquier barco que bajara por el Atlántico central) entró en la zona de menos de 32.000 nT hacia los 10° N, antes del ecuador.
- En la Antártida argentina (Belgrano II) el campo cae 80 nT por año (Gianibelli et al. 2013).
- El nombre científico local, AMAS, y la isolínea "de treinta y dos mil" son jerga verosímil para Ramiro.

---

## Textura

- **Vocabulario:** nanotesla, microtesla, gamma (unidad antigua igual a 1 nT, la que usaría un geofísico en 1945), isolínea, isodinámica (curva de igual intensidad), declinación, inclinación, variación secular, magnetograma, variómetro, fluxgate (compuerta de flujo), magnetómetro de precesión protónica, Overhauser, índice Kp, tormenta geomagnética, comienzo súbito, AMAS, lóbulo, parche de flujo invertido, límite núcleo-manto, INTERMAGNET, IGRF, DGRF, Swarm.
- **Objetos:** en 1945, una brújula de bitácora de un buque de la Armada con su tabla de desvíos; una carta náutica del Servicio de Hidrografía Naval con la declinación anotada y su variación anual en una rosa; magnetogramas en papel fotográfico revelados a diario en Pilar. Hoy: un magnetómetro fluxgate portátil en un trípode no magnético; el celular con una app de sensores que marca "23,1 µT"; el portal de datos de INTERMAGNET con curvas por minuto; los mapas de Swarm con la mancha azul que se estira hacia África.
- **Sensaciones:** ninguna. La anomalía no se siente, no se oye, no tiene olor. Ese es el dato a respetar: todo lo que los personajes sientan lo pone el objeto, no la AAS.
- **Lugares:** el observatorio de Pilar, en la llanura cordobesa, con casillas de madera y bronce (nada de hierro); Las Acacias, cerca de La Plata; la casilla de Trelew; Hermanus, sobre el mar, al este de Ciudad del Cabo, un predio protegido por ley para que las mediciones sigan siendo posibles (Kotzé 2018; la página de SANSA sobre la "limpieza magnética", https://archive.www.sansa.org.za/2018/11/14/keep-hermanus-magnetically-clean-for-a-better-world, no abrió: que sea una ordenanza local, NO VERIFICADO); Keetmanshoop (Namibia), donde el observatorio KMH funciona en cooperación de SANSA y el GFZ alemán desde 2006 según el GFZ (Kotzé 2018 dice 2005), a 1.065 m de altura (https://www.gfz.de/en/section/geomagnetism/infrastructure/geomagnetic-observatories/keetmanshoop); que esté en el aeropuerto: NO VERIFICADO. Martha Boois es de Keetmanshoop: hay un observatorio magnético real en su ciudad.
- **Diferencia horaria para el epílogo:** Argentina usa UTC−3 todo el año; Namibia, UTC+2 todo el año desde la Namibian Time Act de 2017. Diferencia: **5 horas**. Las 23:00 del 22 de julio en Villa La Angostura son las 04:00 del 23 en Lüderitz. (La ley namibia: dato conocido, sin verificar en el texto de la ley en este dossier).

---

## Riesgos

- **Personas reales vivas citadas:** Chris Finlay (DTU), Miriam Gómez-Paccard y F. J. Pavón-Carrasco (IGEO), John Tarduno (Rochester), Weijia Kuang, Terry Sabaka y Bryan Blair (NASA), Hernán Asorey (LAGO/CNEA), María Andrea Van Zele (CONICET), Julio C. Gianibelli (UNLP). Se pueden citar por lo que publicaron. **No se les puede atribuir** opiniones sobre el objeto, ni participación en la trama, ni mediciones inventadas. Si un personaje cita un trabajo real, la cita tiene que decir lo que el trabajo dice.
- **Ramiro y el CAB:** si Ramiro trabaja en algo parecido a LAGO en el CAB, que sea un personaje inventado en un grupo genérico; no usar el nombre de investigadores reales del CAB ni sugerir que la red LAGO detectó algo.
- **Instituciones:** no atribuir al SMN, a la UNLP ni a la CONAE el ocultamiento de datos. El magnetograma de Pilar de 1945 puede existir en un archivo, pero que alguien lo haya escondido es INVENCIÓN NUESTRA.
- **Alarmismo:** el narrador no debe afirmar efectos de la AAS en la superficie (salud, aparatos, brújulas locas). Si un personaje los cree, va como creencia del personaje.

---

## Notas para el arquitecto (posibles choques con la biblia y el plan)

1. **"A Mar del Plata, donde la Anomalía es más honda" (cap-10, gancho).** Mar del Plata (23.050 nT) es más honda que Bariloche (25.280) y que Caleta de los Loros (24.190), pero **Capilla del Monte es más honda todavía** (22.350), y el fondo real está sobre el Chaco y el Paraguay (22.020). Sugerencia: "más honda que acá" o "más cerca del fondo".
2. **R8 y Capilla del Monte.** Con R8 ("más fuerte donde el campo es más débil"), el lugar de la novela donde el objeto sería más fuerte es Capilla del Monte. Conviene decidirlo a propósito (por ejemplo, por qué la Custodia nunca lo llevó hacia el norte, o qué haría el Umbral si lo supiera).
3. **Shark Island en 1906 "bajo el lóbulo africano".** En 1906 no había lóbulo africano y Lüderitz estaba fuera de la AAS (34.320 nT); entró hacia 1948. El segundo mínimo aparece hacia 2010. Opciones compatibles con la ciencia: (a) la piedra grabó débilmente en 1906, como el objeto en Silesia; (b) el sur de África estuvo bajo una anomalía entre los siglos XI y XVI (Tarduno 2015; Gómez-Paccard 2026), y la piedra viene de entonces; (c) la piedra despierta en 2026 porque el lóbulo africano se ahonda a 80 nT por año.
4. **Hermanus "registra la caída" (cap-22) y "Su magnetómetro registró la caída" (epílogo).** Plausible y real como instrumento. En el cap-22 el Kp de esa noche fue 4+: una caída se podría atribuir a actividad geomagnética, cosa que un escéptico va a decir. En la noche del 22 al 23 de julio el Kp fue bajo.
5. **La tripulación pierde horas "al entrar en la Anomalía"**: en 1945 la entrada por el Atlántico central estaba hacia los 10° N (25° O), antes del ecuador.
6. **Javier en 1945 dentro de la AAS:** confirmado. Caleta de los Loros tenía 29.370 nT (dentro con margen).

---

## NO VERIFICADO
- Coordenadas exactas de Caleta de los Loros (usé 41,0° S, 64,1° O).
- Si Trelew sigue midiendo fuera de INTERMAGNET después de 2019, y su paso por INTERMAGNET en 2000-2019.
- Qué institución argentina aportó cada muestra del trabajo de *PNAS* 2026 (hay coautores del CONICET y de universidades nacionales).
- Agregados por la auditoría de fuentes (ver `informes/auditoria-fuentes-anomalia-atlantico-sur.md`):
  - Llegada de la anomalía a Sudamérica hacia 1600-1650.
  - Explorer 1: ceros en las pasadas altas sobre Sudamérica y confirmación del Explorer 3 (solo Wikipedia).
  - Argus: coordenadas, potencia exacta de 1,7 kt y misiles X-17A (solo nivel 4).
  - SAC-C: objetivo de cartografiar la zona de campo mínimo sobre la Argentina.
  - Cooperación del BGS y del Instituto Real Meteorológico de Bélgica en Orcadas.
  - Magnetogramas en papel fotográfico en Pilar en 1945.
  - Abdu et al.: ionización nocturna en días quietos y trayecto VLF Argentina-Brasil; trabajo ISWI 2017.
  - Grupo de Narici sobre la AAS; página de la ESA sobre ALTEA.
  - Trigueirinho como difusor de Erks.
  - Datos del *Carnegie* y de la Publ. 578 de Vestine (las fuentes no abrieron).
  - Hermanus: que la protección sea una ordenanza local; Keetmanshoop en el aeropuerto.
- Las caídas de laptops en el transbordador o la ISS por la AAS (fuente primaria de NASA).
- Que la tasa de fosfenos de los astronautas sea mayor dentro de la AAS.
- Precisión de los magnetómetros de celular.
- Texto de la Namibian Time Act de 2017.
- Si el *Carnegie* hizo travesías por el Atlántico Sur frente a la Argentina (probable por su cobertura de 80° N a 61° S, sin confirmar).
