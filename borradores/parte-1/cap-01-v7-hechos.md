# cap-01 v7: verificación de hechos

Borrador: `borradores/parte-1/cap-01-v7.md`. Contra: `dossiers/cap-01.md` (y [FIS], [HUE], [PAT] por cita del dossier), `cap-01-v5-hechos.md` y `cap-01-v7-cambios.md`. Fecha: 2026-11-03.
Niveles de fuente: (1) primario u oficial, (2) académico, (3) prensa establecida, (4) lo demás.

---

## Estado de lo señalado en v5

- **B-1 (técnica de fines de los sesenta): RESUELTO.** Ahora dice «con un control de espesor que en 1952 no tenía nadie». Es aceptable: lo que el texto describe (cuarenta períodos con capas de unos 10 y 14 nm, con el mismo cociente dentro de ±0,01) pide una precisión que las multicapas de 1940 (DuMond y Youtz, período ~10 nm, con difusión entre capas) no daban. La oración siguiente («había que tener antes los isótopos separados, en cantidad») es un requisito, no afirma que no existieran.
- **C-1 (pared sur): RESUELTO** («pared norte»).
- **C-2 (capas de veinte nanómetros): RESUELTO** («capas tan finas»).
- **C-3 (geometría): RESUELTO.** Inclusión de unos 80 µm, cráter de 20 µm, segundo punto a 40 µm, tercera corrida al lado del primer cráter: caben en el grano y queda inclusión sin medir. 80 µm se ve con lupa de mano.
- **C-4 («Ayer salió la resolución»): SIGUE.** Ver C-1 abajo.
- **C-5 (litio empobrecido): REESCRITO**, ver C-2 abajo.
- **C-6 (se pulverizan igual): SIGUE**, sin cambios; matiz menor, no se corrige por fuerza.

---

## Bloqueantes

Ninguno.

---

## Errores y dudas (CORREGIR, no bloqueantes)

### C-1. «Ayer salió la resolución» cae en domingo
**Cita:** Kreimer, el lunes 13/4: «Te traje algo más que facturas. Ayer salió la resolución.»
**Problema:** el 12/4/2026 es domingo (comprobado con Python). Una resolución de gerencia no sale un domingo. Ya estaba en v5 (C-4) y en continuidad (N-1); la v7 no lo tocó porque no estaba en el brief.
**Corrección:** «El viernes salió la resolución» (cuadra además con «su cuenta del viernes»). «Lo pedí ayer» del martes (= lunes 13) y la fecha 13/04/2026 del formulario están bien.

### C-2. «los reactivos de litio de laboratorio venían empobrecidos desde los años cincuenta»
**Cita:** «Conocía la historia: los reactivos de litio de laboratorio venían empobrecidos desde los años cincuenta y la etiqueta no lo decía.»
**Problema menor:** la frase es más fuerte que lo verificado. HECHO: en 1997, siete de 39 reactivos comerciales estaban empobrecidos en ⁶Li sin que la etiqueta lo dijera (Qi et al. 1997, resumen en USGS, https://pubs.usgs.gov/publication/70019577, visto en búsqueda) (2); la CIAAW dice que circula en el comercio litio con apenas 2 % de ⁶Li y que en 1993 expresó preocupación por esos materiales (https://ciaaw.org/lithium.htm, abierta) (1). Que se haya detectado en muestras comerciales desde 1958 lo dice un artículo de Holden en *Chemistry International* (IUPAC, 2010, https://publications.iupac.org/ci/2010/3201/3_holden.html; visto en búsqueda, respondió 403): NO VERIFICADO. «Venían» (todos) generaliza: eran algunos.
**Corrección sugerida:** «algunos reactivos de litio venían empobrecidos desde los años cincuenta y la etiqueta no lo decía». La conclusión de Lucía (contaminación posterior a 1952) no cambia y sigue apoyada en Y-12 (dossier, HECHO (1)).

### C-3. «Más chico que un grano de arena» con 80 µm (opcional)
Con la inclusión agrandada a 80 µm, el punto ya es del tamaño de la arena muy fina (62,5 a 125 µm, escala de Wentworth; dato general, sin fuente abierta en esta llamada). Como comparación coloquial con un grano de arena común (de 0,25 a 0,5 mm) sigue valiendo. No se corrige por fuerza.

---

## Observación para el arquitecto (no bloqueante, ya anotada en v5)

El 24 de marzo de 2026 es el Día Nacional de la Memoria por la Verdad y la Justicia, a 50 años del golpe (ver `cap-01-v5-hechos.md`, Observación). La v7 mantiene «la gacetilla del 24 de marzo, la del aniversario» y «Prensa quería una foto el 24 de marzo». No hay entrada en `decisiones.md` que lo resuelva. Sigue pendiente para el arquitecto; no afecta la verdad de ningún dato de la prosa.

---

## Revisados

| # | Cita breve | Resultado |
|---|---|---|
| 1 | Lunes 13/4, martes 14/4, miércoles 15/4; «13/04/2026. Ayer.»; «14/4, 17.40» | Bien (Python). |
| 2 | «Ayer salió la resolución» (lunes) | Domingo: C-1. |
| 3 | «Disposición final antes de fin de mayo» / «Seis semanas» | Bien. 29/5/2026 viernes; 46 días. Doble sentido real (Ley 25.018; reglamento AABE) (1). |
| 4 | «nacimos por decreto en mayo del cincuenta y uno, dos meses después de aquel anuncio» | Bien (Decreto 9697/51, 22/5/1951; anuncio 24/3/1951; dossier). |
| 5 | Gacetilla del 24 de marzo, del aniversario; foto de enero; lote despachado en diciembre | Bien como INVENCIÓN NUESTRA (`facciones.md` §6.1; R-7). Ver Observación. |
| 6 | Rótulos de 1952, 1978 y 2025 | Bien como INVENCIÓN NUESTRA (dossier, Textura). |
| 7 | Pared norte con lago, álamos amarillos, sol bajo a media mañana | Bien. Lago al norte (costa sur del Nahuel Huapi, `lugares.md`). Sol a mediodía de mediados de abril a 41° S: unos 40° de altura (CÁLCULO PROPIO); «bajo» es relativo, aceptable en otoño. |
| 8 | Helada el lunes a la mañana; martes lluvia desde el mediodía con ráfagas; miércoles frío y claro | Bien (pronóstico SMN del 13/4, ANBariloche) (3). |
| 9 | «Cerca de las siete, con el sol ya detrás del cerro» | Bien (ocaso 19:20; dossier [PAT]). |
| 10 | «el lago a la izquierda, negro, sin luna» (madrugada del 15/4) | Bien. Luna nueva hacia el 17/4/2026 (dossier, CÁLCULO PROPIO); a la 1:40 no hay luna. Lago a la izquierda yendo al este: bien. |
| 11 | Sello «S.I.N. C.C. A. Zubiría. NO ABRIR. MATERIAL ACTIVO» | INVENCIÓN NUESTRA en un objeto de la ficción; la prosa no explica la sigla. S.I.N. atestiguado para 1955, NO VERIFICADO para 1944-1952; «C.C.» NO VERIFICADO (nivel 4). Aceptable. Zubiría: modo riesgos. |
| 12 | Trébol pintado a mano en negro, una aspa más gruesa | Bien como invención. Trébol de 1946 (Berkeley, ORAU) (2); uso en la Argentina hacia 1952 NO VERIFICADO; no se afirma norma. |
| 13 | Caja de plomo 30 × 18 × 14 cm, «quince kilos por lo menos» | Bien (CÁLCULO PROPIO, 11,3 g/cm³: 13 kg con paredes de 0,5 cm, 25 kg con 1 cm). |
| 14 | Detector con etiqueta de calibración, dosímetro en la solapa | Bien (División Protección Radiológica del CAB, dossier [FIS]) (1). |
| 15 | Contacto en las seis caras + frotis contado después en el laboratorio; «Media hora larga» | Bien (práctica del dossier; modelo 10 CFR 20.1906 (1); norma ARN NO VERIFICADO). |
| 16 | Fondo 0,11 µSv/h; caras de 0,10 a 0,12 | Verosímil (fondo ambiental típico); valor del CAB NO VERIFICADO. |
| 17 | «o miente o tiene buen plomo» | Bien (problema 2 del dossier). |
| 18 | Formulario: solicitante Kreimer, autoriza la gerencia, entrega Lucía | Bien: PROPUESTA del dossier; circuito real NO VERIFICADO, no se presenta como norma. |
| 19 | Kreimer «asesor del directorio para el lote» | INVENCIÓN NUESTRA (R-6); figura ad honorem real (Decreto 1.421/02, art. 7) (1). |
| 20 | Facturas: medialunas de manteca y de grasa, bolas de fraile, vigilantes; panadería de la Bustillo | Bien (costumbre general). |
| 21 | Diario de 1952, «medio titular sobre el precio de la carne», sin nombre | Bien (genérico; dossier, Riesgos). |
| 22 | «letra alemana antigua, de escuela […] una ese larga que bajaba por debajo del renglón» | Bien; sin «Sütterlin», como pide el dossier. |
| 23 | Traductor: «No se detectó texto»; no busca otra herramienta | Verosímil (nivel 4, dossier); cumple el problema 5. |
| 24 | Tinta de pluma, sin el surco de la bolita | Bien (dossier, Textura). |
| 25 | «c. 1950-1952 por contexto (envuelto con diario de 1952)» | Bien (problema 4). |
| 26 | Inclusión en resina, pasta de diamante, carbono; la resina desgasa | Bien (dossier, Textura); tiempo de bombeo sin cifra. |
| 27 | TOF-SIMS, precámara, turbomoleculares y bombas de apoyo; bismuto para analizar, cesio para cavar | Bien (dossier [FIS]) (3). |
| 28 | Inclusión de ~80 µm, cráter de 20 µm, segundo punto a 40 µm | Bien, coherente (ver C-3 de v5 resuelto); C-3 opcional. |
| 29 | Litio superficial ⁷Li/⁶Li ≈ 49; natural 12 | Bien (CIAAW (1), CÁLCULO PROPIO del dossier). |
| 30 | «reactivos de litio […] empobrecidos desde los años cincuenta» | Matiz: C-2. |
| 31 | Limpieza: pulverizar 20 min, romper vacío, alcohol isopropílico, recarbonar, blanco antes y después | Bien (práctica general; dossier). |
| 32 | Masas 191 y 193, «los dos isótopos del iridio» | Bien (únicos estables, CIAAW) (1). |
| 33 | La de 193 «se quedaba arriba un poco más» | Bien (cociente 191/193 = 0,73; PROPUESTA del dossier). |
| 34 | Interferencias: hidruros de osmio y platino | Bien (dossier). |
| 35 | «El iridio de la Tierra tenía una sola proporción […] en cualquier roca» | Bien (CIAAW 0,3723(9)/0,6277(9)) (1). |
| 36 | «Iridio, nada; la roca tenía tan poco que el equipo no lo veía» | Bien (0,022 ng/g, Park et al. 2012) (2). |
| 37 | «con un control de espesor que en 1952 no tenía nadie» | Bien (ver B-1 resuelto). |
| 38 | «había que tener antes los isótopos separados, en cantidad» | Bien como requisito; disponibilidad de iridio enriquecido en 1952 NO VERIFICADO, la prosa no lo afirma. |
| 39 | «los dos isótopos del mismo elemento se pulverizan igual» | Bien en lo esencial; matiz de fraccionamiento (C-6 de v5), despreciable para ±0,01. |
| 40 | 0,731 / 0,729 / 0,731; ~24 nm por par; unas cuarenta repeticiones en el primer micrón | Bien (PROPUESTA del dossier; 24 × 40 = 960 nm). |
| 41 | Perfilómetro el miércoles da el tamaño; martes sin cifra en nm | Bien (coherente con el dossier: profundidad desde el cráter). |
| 42 | Duración de las corridas (medianoche a 1:40; 20:45 a 22:41) | Bien (una a tres horas por micrón, CÁLCULO PROPIO del dossier). |
| 43 | Registro del equipo con usuario, fecha, hora; películas de litio de otro grupo; aleación de circonio | Bien (dossier [FIS]). |
| 44 | Estudiante del Balseiro en abril | Bien (cuatrimestre en curso). |
| 45 | «se te va el último colectivo» a las 22:20 | NO VERIFICADO el horario; no se afirma hora. |
| 46 | «Esas cosas de la Marina» | Bien (uso coloquial por la Armada). |
| 47 | Mate prohibido, termo en cada escritorio | Bien (`lugares.md` §1, invención de ambiente). |

---

## LEYENDA o INVENCIÓN NUESTRA presentadas como hecho histórico por el narrador

Ninguna. El lote, la gacetilla, H-41, el sello, Kreimer, S-114 y la cifra son INVENCIÓN NUESTRA dentro de la ficción; el narrador no los presenta como historia documentada. Richter no se nombra; el manuscrito queda «Autor no identificado».

## Citas textuales de obras o documentos reales (para `informes/citas-y-permisos.md`)

Ninguna. «Puesta en valor» es jerga administrativa; Qi et al. no aparece.

## NO VERIFICADO en este borrador

Detección de litio empobrecido en reactivos comerciales desde 1958 (Holden, 403); disponibilidad de iridio enriquecido en 1952; horario del último colectivo; fondo radiológico del CAB; fraccionamiento de masa del iridio; heredados del dossier: norma ARN y circuito de retiro, S.I.N. y «C.C.» para 1944-1952, trébol en la Argentina hacia 1952.

BLOQUEANTES: 0
