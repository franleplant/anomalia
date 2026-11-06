# Auditoría de fuentes: `dossiers/cap-13.md`

Llamada independiente del investigador (modo auditoría de fuentes), 2026-11-05. No escribí el archivo auditado.

**Alcance.** Cada HECHO que usa el capítulo (NECESARIO y TEXTURA con URL o referencia), cada fuente de nivel 4 sobre la que se apoya un dato del capítulo y los autores reales citados. Lo que el dossier toma de [MDP45], [AAS], [UB], [D00] y [D12] no se reabrió (ya auditado en `informes/auditoria-fuentes-{mar-del-plata-1945,anomalia-atlantico-sur,u-boats,cap-00,cap-12}.md`); eso incluye Sander et al. (2018) y el testimonio de Bochi de Paesani. Los CÁLCULOS PROPIOS de sol, luna y marea no se recalcularon; sí se revisaron los datos de entrada de la marea (tide-forecast) y se repitieron las consultas de modelo (Open-Meteo, SRTM, Nominatim) que el dossier cita. Lo que el dossier ya marca NO VERIFICADO o "resultado de búsqueda, no abierto" no se reabrió, salvo los tres estudios del termómetro y la tabla de Brown et al., que sostienen datos de la escena 5.

**Fuentes abiertas en esta llamada:** rionegro.gov.ar (programa 416; artículos 23122, 59126 y 49168); pmc.ncbi.nlm.nih.gov (PMC2658295, PMC9740153, PMC7582437, PMC8407948); bumc.bu.edu (PDF de Brown et al., NEJM 2012); tide-forecast.com (San Antonio Este, emitida el 5/11/2026); archive-api.open-meteo.com (41,0° S, 64,1° O, 26 a 28/5/2026); api.opentopodata.org (SRTM 30 m, cinco puntos al oeste del caserío); nominatim.openstreetmap.org (Punta Mejillón). nejm.org y mdpi.com respondieron 403; springer redirigió a un login.
**Búsquedas:** Dzien et al. 2021; Chen et al. 2022; Brown et al. 2012; tide-forecast San Antonio Este.
Ninguna página intentó darme instrucciones.

Marcas: `VERIFICADO`, `NO ENCONTRADA`, `NO DICE ESO`, `SOLO NIVEL 4` (la fuente dice lo afirmado, pero es nivel 4).

---

## Personas reales

El capítulo no tiene personas reales con nombre a las que se atribuya un hecho (Riesgos del dossier; lo confirmo). Bochi de Paesani aparece solo como LEYENDA heredada de [D00], ya auditada. "Mario José Franco" es el nombre de un camino en OSM, sin hecho atribuido. Las demás son autores citados, solo por autoría.

| # | Dato | Fuente citada | Frase que lo sostiene (o falta) | Marca | Cambio en el dossier |
|---|---|---|---|---|---|
| P1 | M. Harrison y M. Williams, *Emerg Med J* 2007; 24(6): 444–445; resumen de los criterios de Hodges y Warlow (1990) | PMC2658295 | Cita y autores coinciden; los criterios se atribuyen a Hodges y Warlow | VERIFICADO (solo autoría) | Ninguno |
| P2 | Brown, Brugger, Boyd y Paal, "Accidental Hypothermia", *NEJM* 2012 | PDF bumc.bu.edu; PubMed (búsqueda) | "N Engl J Med 2012;367:1930-8" | VERIFICADO (solo autoría) | Se agregaron volumen y páginas |
| P3 | Chen et al., *IJERPH* 2022, 19, 15883 | PMC9740153 | Anming Chen, Jia Zhu, Qunxiong Lin, Weiqiang Liu | VERIFICADO (solo autoría) | Se agregó la URL |
| P4 | Dzien et al., *Wien Klin Wochenschr* 2021 | PMC7582437 | Cornelius Dzien y otros; en línea el 23/10/2020, vol. 133 (2021) | VERIFICADO (solo autoría) | Se agregaron volumen, páginas y URL |
| P5 | PMC8407948 (sin autores en el dossier) | PMC8407948 | Goggins, Tetzlaff, Young y Godwin, *Applied Ergonomics* 98: 103576 (2022) | VERIFICADO | Se agregaron autores y revista |

## HECHOS que usa el capítulo

| # | Dato | Fuente citada (nivel) | Frase que lo sostiene (o falta) | Marca | Cambio en el dossier |
|---|---|---|---|---|---|
| H1 | Caleta a 132 km de Viedma por RN 3 y RP 52 de ripio; por la RP 1, 145 km | rionegro.gov.ar, programa 416 (1) | "a 132 km de Viedma"; "ruta Provincial Nº 52, de ripio"; "tras recorrer 145 km por dicho camino" | VERIFICADO | Ninguno |
| H2 | Nombre oficial del área | ídem (1) | "Caleta de los Loros Pozo Salado - Punta Mejillón" | VERIFICADO | Ninguno |
| H3 | Los loros anidan en los acantilados costeros, sobre todo de octubre a marzo | ídem (1) | "Los loros barranqueros anidan en los acantilados costeros"; "especialmente entre octubre y marzo" | VERIFICADO | Ninguno. Nota: la página habla de concentraciones visibles; "a fines de mayo no hay colonia" es una inferencia razonable, no una frase de la fuente |
| H4 | Carteles de 2017 en Pozo Salado y en la entrada este, cerca de la RP 1, con leyendas preventivas y mapa | rionegro.gov.ar, art. 23122 (1) | "7 de diciembre de 2017"; "en el ingreso a la zona de playa en Pozo Salado"; "en el ingreso a la Caleta por el Este, en cercanías a la Ruta Provincial 1"; "tiene leyendas preventivas" y "una representación cartográfica de la zona" | VERIFICADO | Ninguno |
| H5 | Hospital "Dr. Aníbal Serra": fundado en 1936, edificio de fines de 2002, nodo de derivación para Valcheta y Sierra Grande; nota del 11/5/2026 | rionegro.gov.ar, art. 59126 (1) | "nació en 1936"; "Su edificio actual, inaugurado a fines de 2002"; "nodo de derivación para localidades vecinas como Valcheta y Sierra Grande"; "11 de mayo de 2026" | VERIFICADO | Ninguno |
| H6 | Hospitales provinciales con tomógrafo a abril de 2024; San Antonio Oeste no figura | rionegro.gov.ar, art. 49168 (1) | Bariloche 2016, General Roca 2016, Viedma (Zatti) 2017, Cipolletti 2017, Choele Choel 2023, El Bolsón por instalar; "25 de abril de 2024"; San Antonio Oeste no se menciona | VERIFICADO | Ninguno |
| H7 | Criterios de AGT de Hodges y Warlow (presenciado, amnesia anterógrada, sin alteración de conciencia, sin foco, sin epilepsia, < 24 h, sin traumatismo) | PMC2658295 (2) | "The attack was witnessed and reported"; "There was obvious anterograde amnesia during the attack"; "There was an absence of clouding of consciousness"; y los otros cuatro | VERIFICADO | Ninguno |
| H8 | Precipitantes: esfuerzo, natación, relaciones sexuales, Valsalva | ídem (2) | "physical exertion and valsalva-like manoeuvres"; natación y relaciones sexuales en la lista de factores previos | VERIFICADO | Ninguno |
| H9 | Estudios del caso (electro, laboratorio, glucemia, tomografía) y pronóstico bueno, apoyo a paciente y familia | ídem (2) | ECG, hemograma, urea y electrolitos, glucemia capilar normales; tomografía de cerebro en la sala de neurología; "the prognosis of TGA is very good" | VERIFICADO | Ninguno |
| H10 | Hipotermia: temperatura central < 35 °C; HT I consciente y tiritando, 32–35 °C; HT II conciencia alterada, sin temblor, < 32 a 28 °C | Brown et al., NEJM 2012, tabla 2 (2) | "core temperature of less than 35°C"; "HT I  Conscious, shivering  35 to 32°C"; "HT II  Impaired consciousness, not shivering  <32 to 28°C" | VERIFICADO | El dossier lo tenía como NO VERIFICADO de primera mano: subió a HECHO con la frase |
| H11 | Tratamiento del leve | ídem, tabla 2 (2) | "Warm environment and clothing, warm sweet drinks, and active movement (if possible)" | VERIFICADO | El dossier decía "criterio general, NO VERIFICADO": se reemplazó por la frase de la tabla |
| H12 | Con ambiente frío, la frente marca menos que la axila y la boca | Chen et al. 2022, PMC9740153 (2) | "There are significant differences between the forehead and axillary temperatures, as well as the forehead and oral temperatures, when the ambient temperature is low"; frente 0,5 °C por debajo | VERIFICADO | Se agregó el rango de ambiente del estudio (14–32 °C): "frío" ahí es 14 °C, no la noche de la caleta |
| H13 | La medición en la puerta del hospital con frío subestima la temperatura | Dzien et al., PMC7582437 (2) | "Body temperature is systematically underestimated when taken at the forehead and at the entrance of a building" | VERIFICADO | Se sacó "NO VERIFICADO el texto completo" |
| H14 | Quien viene del frío necesita minutos de reposo antes de que la lectura sirva | PMC8407948 (2) | "must allow for an indoor acclimatization period" (unos 2 a 9 minutos con menos de 20 °C afuera) | VERIFICADO | Autores agregados |
| H15 | Datos de calibración de la marea: tide-forecast, San Antonio Este, noviembre de 2026; rango ~4,4 m (6,42 y 2,03 m) con la luna de 10–11 días | tide-forecast.com (4) | Miércoles 18/11/2026: bajamar 12:08, 2,03 m; pleamar 18:25, 6,42 m (luna nueva hacia el 9/11) | SOLO NIVEL 4 | Ninguno: el dossier ya lo da como CÁLCULO PROPIO con ±1 h y NO VERIFICADO con tabla oficial. No se recalculó |
| H16 | Calibración 2: temperaturadomar.pt, San Antonio Oeste, mayo de 2027 | temperaturadomar.pt (4) | No reabierta | SOLO NIVEL 4 (no auditada) | Ninguno; la serie 1 basta para el orden de magnitud |
| H17 | Clima del 26 al 28 de mayo (viento norte el 26 y el 28; el 27 rota al SO 227° a las 15, SSO 195° a las 16, SSE 160° a las 18; 14,8 °C a las 15, 11,9 a las 18, 10,9 a las 20, 10,1 a las 22; 98 % de nubes a la noche; sin lluvia) | Open-Meteo ERA5 (4) | Consulta repetida: los mismos valores, hora por hora; precipitación total 0 | SOLO NIVEL 4 (dato de modelo) | Ninguno: el dossier ya lo rotula como reanálisis y NO VERIFICADO con estación |
| H18 | Caserío de Punta Mejillón en 41°00,8′ S, 64°09,8′ O, rotulado hamlet; cabo Punta Mejillón al este | OSM (4) | Nominatim: hamlet en −41,0128, −64,1626; cape en −41,0300, −64,0876 | SOLO NIVEL 4 | Ninguno |
| H19 | Altura de la barranca al oeste del caserío (SRTM) | opentopodata SRTM 30 m (1 como dato; lectura propia) | Puntos repetidos: 14–16 m junto al caserío, 23 m a ~1,5 km, 35 m a ~3 km tierra adentro del borde | VERIFICADO (orden de magnitud) | Ninguno. Los puntos no coinciden exactamente con los del dossier; el orden de 15 m en el primer kilómetro se sostiene |
| H20 | Proveeduría y acceso a camping en el caserío; acantilados mapeados de 64°15,3′ a 64°10,0′ O | OSM, Overpass (4) | No repetida la consulta de Overpass | SOLO NIVEL 4 (no auditada) | Ninguno; ningún hecho del capítulo depende solo de esto |

## Fuentes de nivel 4

Tide-forecast, temperaturadomar, Open-Meteo, OSM. Todas sostienen cálculos o textura y el dossier las rotula como nivel 4, modelo o CÁLCULO PROPIO, con su NO VERIFICADO al lado. Ningún HECHO sobre una persona real se apoya en ellas.

## Cambios hechos en `dossiers/cap-13.md`

1. Hipotermia (Brown et al.): se agregaron volumen y páginas, la tabla 2 leída en el PDF con sus frases, y el tratamiento del HT I citado de la tabla. Se sacaron los dos NO VERIFICADO de esa línea.
2. Termómetro de frente: se agregaron URL, volumen y autores de los tres estudios (Goggins et al. para PMC8407948), el rango de ambiente de Chen y las frases que lo sostienen. Se sacó "NO VERIFICADO el texto completo".
3. Lista final de NO VERIFICADO: se sacaron "tabla del sistema suizo leída en Brown et al." y "textos completos de los estudios del termómetro de frente".

Notas para el escritor: ningún dato NECESARIO cambia de sentido. Las horas de marea, la barranca al oeste del caserío, el hospital sin tomógrafo y la AGT probable se sostienen. Los loros "de octubre a marzo" son de la fuente; "en mayo no hay colonia" es una inferencia razonable. El aparato de la frente miente para abajo con fuente.

BLOQUEANTES: 0
