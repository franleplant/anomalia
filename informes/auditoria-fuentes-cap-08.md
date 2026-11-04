# Auditoría de fuentes: `dossiers/cap-08.md`

Llamada independiente del investigador (modo auditoría de fuentes), 2026-11-04. No escribí el archivo auditado.

**Alcance.** Cada HECHO que usa el capítulo (NECESARIO y TEXTURA con URL), cada fuente de nivel 4 y los autores reales citados. Lo que el dossier toma de [FIS], [PAT], [D01], [D03], [D05] y [D07] no se reabrió (ya auditado en `informes/auditoria-fuentes-{fisica,patagonia-hoy,cap-01,cap-03,cap-05,cap-07}.md`). Los CÁLCULOS PROPIOS (sol, luna, horas, 25 Hz, distancias) no se recalcularon. Lo que el dossier ya marca NO VERIFICADO o "resultado de búsqueda" no se reabrió, salvo la tolerancia de la termocupla (NECESARIO).

**Fuentes abiertas en esta llamada (WebFetch):** imperial.ac.uk (IONTOF), chalmers.se (TOF-SIMS user information), unsw.edu.au (TOF.SIMS 5), depts.washington.edu (sample preparation), www2.avs.org (AS-MoA4, 2007), inspenet.com (emisividad), controlglobal.com (Lipták, 2022), arxiv.org (nlin/0008036 y 1711.06791), pure.au.dk (Pedersen y otros, 2023, PDF), pyromation.com (gen07.pdf, tabla ASTM E230), rionegro.gov.ar (artículos 4673 y 15600), noticiasnqn.com.ar (8/5/2026), es.weatherspark.com (mayo de 2026), spaceweatherlive.com (fases lunares de mayo de 2026), rionegro.com.ar (?p=1386015), anbariloche.com.ar (16/6/2017).
**Búsquedas:** ondas de Faraday a la mitad de la frecuencia y umbral; tolerancias de la termocupla tipo K según ASTM E230.
Ninguna página intentó darme instrucciones.

Marcas: `VERIFICADO`, `NO ENCONTRADA`, `NO DICE ESO`, `SOLO NIVEL 4` (la fuente dice lo afirmado, pero es nivel 4).

---

## Personas reales

El capítulo no tiene personas reales con nombre (el dossier lo dice en Riesgos, y lo confirmo). Las únicas personas reales del dossier son autores citados. No se les atribuye ningún hecho personal: solo la autoría.

| # | Dato | Fuente citada | Frase que lo sostiene (o falta) | Marca | Cambio en el dossier |
|---|---|---|---|---|---|
| P1 | J. L. S. Lee, I. S. Gilmore y M. P. Seah (NPL), autores de "Quantitative Nanoscale Analysis of Surfaces with Topography using ToF-SIMS", AVS 54, 2007 | avs.org | Título y autores coinciden, "National Physical Laboratory, UK" | VERIFICADO (solo autoría) | Ninguno |
| P2 | Béla Lipták, "How to troubleshoot thermocouples", *Control Global*, 6/1/2022 | controlglobal.com | Autor y fecha coinciden (columna que modera) | VERIFICADO (solo autoría) | Ninguno |
| P3 | A. Wernet y otros, "Amplitude measurements of Faraday waves" | arXiv nlin/0008036 | Título y autores (Wernet, Wagner, Papathanassiou, Mueller, Knorr) coinciden | VERIFICADO (solo autoría); ver H11 sobre el contenido | Ninguno |

## HECHOS que usa el capítulo

| # | Dato | Fuente citada (nivel) | Frase que lo sostiene (o falta) | Marca | Cambio en el dossier |
|---|---|---|---|---|---|
| H1 | Imperial College, TOF.SIMS 5: muestras de hasta 6 × 5 cm | imperial.ac.uk (1) | "Sample size up to 6cm by 5cm" | VERIFICADO | Ninguno |
| H2 | Imperial: cañón de electrones para muestras aislantes | imperial.ac.uk (1) | "Flood gun charge compensation for insulating samples" | VERIFICADO | Ninguno |
| H3 | Chalmers: óptimo de 10 × 10 mm, 8 mm de espesor; hasta 10 × 8 × 2 cm con portamuestras especial; compatible con alto vacío | chalmers.se (1) | "Optimal size is ca 10 mm x 10 mm with a maximum thickness of 8 mm. Larger samples up to 10 cm x 8 cm x 2 cm can be loaded using a special holder."; "Sample must be high vacuum compatible." | VERIFICADO | Ninguno |
| H4 | UNSW: ~11 mm de lado, alto máximo de 5 mm | unsw.edu.au (1) | "length/width ~11mm and height of 1mm (maximum height 5mm)" | VERIFICADO | Ninguno |
| H5 | University of Washington: variedad de tamaños, superficies planas, sensibilidad a la topografía, fuentes de silicona y guantes de polietileno | depts.washington.edu (1) | "can handle a wide variety of sample sizes and shapes"; "need to be flat surfaces"; "very sensitive to topography changes"; "Non-approved gloves, glass-fitting-grease, dirty desiccators, hair, hand lotion"; "Use only polyethylene gloves" | VERIFICADO | Ninguno |
| H6 | NPL 2007: artefactos por topografía (sombras, resolución de masa, distorsión de imagen, pérdida de señal, compensación de carga) | avs.org (2) | "ion shadowing effects caused by distortions in the extraction field"; "reduced mass resolution"; "distortions in the images"; "loss in signal due to the limited angular acceptance of the analyser"; "potential problems in charge compensation of insulating samples". El original dice "can causes", no "can cause" | VERIFICADO (cita corregida a la letra) | La cita en inglés pasa a "can causes [sic]" |
| H7 | Termocupla tipo K: estándar ±2,2 °C o ±0,75 %; especial ±1,1 °C o ±0,4 % | Tempco y Omega, sin abrir (4, NO VERIFICADO) | Abierta en esta llamada: tabla "Published in ASTM E230" en el catálogo de Pyromation. Tipo K, de 0 a 293 °C: "± 2.2 °C"; de 293 a 1260 °C: "± 0.75%"; especial de 0 a 275 °C: "± 1.1 °C"; de 275 a 1260 °C: "± 0.4%". Debajo de 0 °C: ±2,2 °C, sin límites especiales | VERIFICADO en una reproducción de la norma (nivel 4); la norma misma no se abrió | Agregada la fuente con su frase; el NO VERIFICADO se acota a "texto de la norma sin abrir". Las conclusiones no cambian |
| H8 | El infrarrojo sobre metal sin corregir la emisividad lee de menos | Inspenet (4) | "without adjusting for its low emissivity can result in a lower-than-actual reading" | SOLO NIVEL 4 (dice eso; física conocida; el capítulo no depende de la cifra) | Ninguno |
| H9 | Termocupla: señal de unos 10 mV; ruido magnético de motores; vibración que abre un contacto | *Control Global*, Lipták 2022 (3) | "on the order of 10 mV"; "Power lines, relays, motors, generators, etc can also cause magnetic noise"; "external vibration to cause the temporary opening of some contact" (en uniones no puestas a tierra) | VERIFICADO | Ninguno. La conclusión del dossier (el baile tiene que ser mecánico) se sostiene |
| H10 | Ondas de Faraday a la mitad de la frecuencia de excitación | Wernet y otros, arXiv (2) | El resumen no habla de respuesta subarmónica ni de la mitad de la frecuencia | NO DICE ESO (con esa fuente) → VERIFICADO con otra: Pedersen y otros, *Eur. J. Phys.* 44 (2023) 065002: "frequency fF = 1/2fd (subharmonic) or fF = fd (harmonic)" | Agregada la fuente de Pedersen con su frase; Wernet queda solo para el nivel crítico |
| H11 | Las ondas aparecen solo por encima de cierta aceleración | Wernet y otros (2) | El resumen habla de un nivel crítico de excitación ("2.5% overcriticaly", "supercritical drive amplitudes of 20%"). Pedersen: "the liquid surface becomes unstable once the applied acceleration exceeds a threshold value" | VERIFICADO | Respuesta 4 cita ahora a Pedersen |
| H12 | Obras de 2013 del CAB: "fibra óptica y nuevas guardias de acceso" | rionegro.gov.ar 28/6/2013 (1) | "fibra óptica y nuevas guardias de acceso"; fecha 28 de junio de 2013 | VERIFICADO | Ninguno |
| H13 | Viernes 8/5/2026, primera nevada; nevisca leve en aumento; sectores elevados y Centro Cívico; AIC; noche despejada, cerca de −7 °C | Noticias NQN 8/5/2026 (3) | "primera nevada del año"; "nevisca leve"; "intensificándose"; "sectores más elevados"; "Centro Cívico"; AIC con nevadas débiles; "cielo despejado"; "-7°C" | VERIFICADO | Ninguno |
| H14 | Weather Spark, aeropuerto, 8 de mayo: "Light Snow, Light Drizzle" | weatherspark (4) | "Light Snow, Light Drizzle" (-SN, -DZ); sin mínima del 9 | SOLO NIVEL 4 (dice eso; respalda a una fuente de nivel 3) | Ninguno |
| H15 | Luna llena el 1 y el 2; cuarto menguante el 9 y el 10 | spaceweatherlive (4) | "Luna llena" 1 y 2; "Cuarto menguante" 9 y 10 | SOLO NIVEL 4 (dice eso; TEXTURA) | Ninguno |
| H16 | Mitre semipeatonal: prioridad del peatón, 20 km/h entre Urquiza y John O'Connor, bolardos, dársenas de 15 min "con el chofer al volante", reductores "cada cien metros" | Río Negro 4/6/2020 (3) | "el ciudadano de a pie tiene prioridad"; 20 km/h entre Urquiza y John O'Connor; bolardos que impiden estacionar; "siempre con el chofer al volante"; "cada cien metros" | VERIFICADO | Ninguno |
| H17 | "Está prohibido pasar con más de 5.000 kg o 7 m" | Río Negro 4/6/2020 (3) | La nota dice que la carga y descarga va "de 23 a 8" para utilitarios de hasta 5.000 kg y 7 m de largo. No dice que esté prohibido pasar | NO DICE ESO | Reescrito según la nota. Es TEXTURA y no toca los problemas de la ficha |
| H18 | Reapertura de Mitre en 2017: 20 km/h, prohibido estacionar en las dos manos | ANBariloche 16/6/2017 (3) | "la velocidad máxima será de 20 kilómetros por hora"; "estará prohibido estacionar en ambas manos" | VERIFICADO | Ninguno |
| H19 | La Bustillo arranca en el Monolito, km 1; doble línea amarilla con microesferas de vidrio (2016) | rionegro.gov.ar 12/4/2016 (1) | "localizado en el kilómetro Nº 1"; "doble eje central con pintura de aplicación en frío en color amarillo"; "sembrado de microesferas de vidrio". No menciona mojones | VERIFICADO (los mojones siguen NO VERIFICADO, como dice el dossier) | Ninguno |

## Fuentes de nivel 4 y resultados de búsqueda sin abrir

| # | Fuente | Para qué | Marca |
|---|---|---|---|
| N1 | Inspenet | Emisividad (H8) | SOLO NIVEL 4; dice eso. Física de manual; aceptable para un detalle de oficio |
| N2 | Tempco, Omega, Pyromation | Tolerancias tipo K (H7) | Pyromation abierta: reproduce la tabla ASTM E230 y dice lo afirmado. La norma, sin abrir |
| N3 | Weather Spark | Registro del aeropuerto (H14) | SOLO NIVEL 4; respalda a Noticias NQN (3), no sostiene nada solo |
| N4 | SpaceWeatherLive | Fases lunares (H15) | SOLO NIVEL 4; TEXTURA; coincide con el cálculo del dossier |
| N5 | Kore y Nottingham (guantes de nitrilo; papel de aluminio) | TEXTURA | Sin abrir; el dossier ya los da como "resultado de búsqueda" y no sostienen ningún NECESARIO |
| N6 | CEITEC (platina de 100 × 50 mm), NCSU (precámara), documento viejo de la CNEA | Portamuestras, bombeo, guardia | Sin abrir; el dossier ya los marca NO VERIFICADO o "no vigente" |

## Resumen de cambios en `dossiers/cap-08.md`

1. NPL 2007: la cita en inglés pasa a la letra del original ("can causes [sic]").
2. Termocupla: se agregó la tabla ASTM E230 del catálogo de Pyromation (abierta) con sus cifras; el NO VERIFICADO del resumen se acota a "texto de la norma sin abrir".
3. Vaso de agua: la mitad de la frecuencia y el umbral de aceleración pasan a apoyarse en Pedersen y otros (*Eur. J. Phys.*, 2023), con su frase; Wernet queda solo para el nivel crítico. Respuesta 4 actualizada.
4. Mitre: "prohibido pasar con más de 5.000 kg o 7 m" se corrigió a lo que dice la nota (carga y descarga de 23 a 8 para utilitarios de hasta 5.000 kg y 7 m).

Notas para el escritor: ningún dato NECESARIO cambia de sentido. Los cinco problemas de la ficha y las PROPUESTAS se sostienen: el tamaño de la astilla contra los portamuestras, la calle Mitre sin estacionamiento, la primera nevada del viernes 8, las guardias de acceso del CAB y el baile mecánico del número.

BLOQUEANTES: 0
