# cap-01 v11: verificación de hechos

Borrador: `borradores/parte-1/cap-01-v11.md`. Contra: `dossiers/cap-01.md` (y [FIS], [HUE], [PAT] por cita del dossier), `cap-01-v7-hechos.md` (última verificación) y `cap-01-v11-cambios.md`. Fecha: 2026-11-03.
Niveles de fuente: (1) primario u oficial, (2) académico, (3) prensa establecida, (4) lo demás.

Leí el borrador entero. Comparado con v7 (`diff`), los cambios de prosa son: «gris opaco», «El viernes salió la resolución», «numerés» y «enamorés» (voseo), fragmentos con verbo («y le dio limpio», «estaba limpio», «De iridio no había nada», «tuvo que pasar por la precámara»), «algunos reactivos de litio», el diálogo de los kelvin y «con guantes de látex». Todos los datos se volvieron a revisar, no solo los cambiados.

---

## Estado de lo señalado en v7

- **C-1 («Ayer salió la resolución» caía en domingo): RESUELTO.** Ahora «El viernes salió la resolución». El viernes previo al lunes 13/4/2026 es el 10/4/2026 (comprobado con Python: viernes). Cuadra con «su cuenta del viernes».
- **C-2 (litio empobrecido generalizado): RESUELTO.** Ahora «algunos reactivos de litio de laboratorio venían empobrecidos desde los años cincuenta». Ver Revisados, 30.
- **C-3 («más chico que un grano de arena» con 80 µm): SIGUE**, opcional; no se corrige por fuerza.
- **Observación del 24 de marzo (Día de la Memoria, 50 años del golpe): SIGUE** para el arquitecto; no afecta la verdad de ningún dato.

---

## Bloqueantes

Ninguno.

---

## Errores y dudas (no bloqueantes)

### D-1. «¿A cuántos grados tenés la platina?» / «No son grados, son kelvin» (nuevo en v11)
**Dato:** desde la 13.ª CGPM (1967, Resolución 3), la unidad de temperatura termodinámica se llama «kelvin», símbolo K, y no «grado Kelvin»: «the unit of thermodynamic temperature is denoted by the name "kelvin" and its symbol is "K"» (BIPM, https://www.bipm.org/en/committees/cg/cgpm/13-1967/resolution-3, abierta) (1). La corrección de Lucía es correcta como pedantería de física.
**Matiz:** la ficha técnica del TOF.SIMS del CAB da la platina en grados Celsius (−150 a 600 °C) [FIS, dossier, HECHO] (3). Es decir, si el estudiante preguntaba por la lectura del equipo, «grados» (Celsius) era una pregunta legítima; la corrección es manía de Lucía, no del instrumento, que es exactamente lo que dice el dossier. La prosa no da cifra ni afirma en qué unidad muestra el software. **Aceptable; no se corrige.**

### D-2. «Más chico que un grano de arena» (C-3 de v7, opcional)
Sin cambios. Comparación coloquial; vale.

---

## Revisados

| # | Cita breve | Resultado |
|---|---|---|
| 1 | Lunes 13/4, martes 14/4, miércoles 15/4; «13/04/2026. Ayer.»; «14/4, 17.40» | Bien (Python). |
| 2 | «El viernes salió la resolución» (dicho el lunes) | Bien: viernes 10/4/2026 (Python). Resuelve C-1 de v7. |
| 3 | «Disposición final antes de fin de mayo» / «Seis semanas» | Bien. 29/5/2026 viernes; 46 días desde el 13/4. Doble sentido real (Ley 25.018; reglamento AABE) (1). |
| 4 | «nacimos por decreto en mayo del cincuenta y uno, dos meses después de aquel anuncio» | Bien (Decreto 9697/51, 22/5/1951; anuncio 24/3/1951; dossier). |
| 5 | Gacetilla del 24 de marzo, del aniversario; foto de enero; lote despachado en diciembre | Bien como INVENCIÓN NUESTRA (`facciones.md` §6.1). 24/3/2026 martes. Ver Observación. |
| 6 | Rótulos de 1952, 1978 y 2025; LOTE HUEMUL con código de barras | Bien como INVENCIÓN NUESTRA (dossier, Textura). |
| 7 | Pared norte con lago, álamos amarillos, sol bajo | Bien. Lago al norte (costa sur del Nahuel Huapi); otoño. |
| 8 | Helada el lunes a la mañana; martes lluvia desde el mediodía con ráfagas; miércoles frío y claro | Bien (pronóstico SMN del 13/4, ANBariloche) (3). |
| 9 | «Cerca de las siete, con el sol ya detrás del cerro» | Bien (ocaso 19:20; dossier [PAT]). |
| 10 | «por la Bustillo, con el lago a la izquierda, negro, sin luna» (madrugada del 15/4) | Bien. Luna nueva hacia el 17/4/2026 (dossier); del CAB (km 9,5) hacia el centro se va al este y el lago queda a la izquierda. |
| 11 | Sello «S.I.N. C.C. A. Zubiría. NO ABRIR. MATERIAL ACTIVO» | INVENCIÓN NUESTRA; la prosa no explica la sigla. S.I.N. atestiguado para 1955, NO VERIFICADO para 1944-1952; «C.C.» NO VERIFICADO (nivel 4). Aceptable. Zubiría: modo riesgos. |
| 12 | Trébol pintado a mano en negro, una aspa más gruesa | Bien como invención. Trébol de 1946 (Berkeley, ORAU) (2); uso en la Argentina hacia 1952 NO VERIFICADO; no se afirma norma. |
| 13 | Caja de plomo «gris opaco», 30 × 18 × 14 cm, «quince kilos por lo menos» | Bien. El plomo oxidado es gris opaco; peso: CÁLCULO PROPIO del dossier (11,3 g/cm³: unos 13 kg con paredes de 0,5 cm, 25 kg con 1 cm). |
| 14 | Detector con etiqueta de calibración (febrero, un año), dosímetro en la solapa | Bien (División Protección Radiológica del CAB, dossier [FIS]) (1); período de calibración anual verosímil, no se afirma norma. |
| 15 | Contacto en las seis caras + frotis contado después; «Media hora larga» | Bien (práctica del dossier; modelo 10 CFR 20.1906 (1); norma ARN NO VERIFICADO). |
| 16 | Fondo 0,11 µSv/h; caras de 0,10 a 0,12 | Verosímil (fondo ambiental típico); valor del CAB NO VERIFICADO. |
| 17 | «o miente o tiene buen plomo» | Bien (problema 2 del dossier). |
| 18 | Formulario: solicitante Kreimer, autoriza la gerencia, entrega Lucía; fecha del pedido | Bien: PROPUESTA del dossier; circuito real NO VERIFICADO, no se presenta como norma. |
| 19 | Kreimer «asesor del directorio para el lote» | INVENCIÓN NUESTRA (R-6); figura ad honorem real (Decreto 1.421/02, art. 7) (1). |
| 20 | Facturas: medialunas de manteca y de grasa, bolas de fraile, vigilantes; panadería de la Bustillo | Bien (costumbre general). |
| 21 | Diario de 1952, «medio titular sobre el precio de la carne», sin nombre | Bien (genérico; dossier, Riesgos). |
| 22 | «letra alemana antigua, de escuela […] una ese larga que bajaba por debajo del renglón» | Bien; sin «Sütterlin», como pide el dossier. La ese larga de la letra alemana manuscrita baja del renglón. |
| 23 | Traductor: «No se detectó texto»; no busca otra herramienta | Verosímil (nivel 4, dossier); cumple el problema 5. |
| 24 | Tinta de pluma, sin el surco de la bolita | Bien (dossier, Textura). |
| 25 | «c. 1950-1952 por contexto (envuelto con diario de 1952)» | Bien (problema 4). |
| 26 | Inclusión en resina, pasta de diamante, carbono; la resina desgasa | Bien (dossier, Textura); tiempo de bombeo sin cifra. |
| 27 | TOF-SIMS, precámara, turbomoleculares y bombas de apoyo; bismuto para analizar, cesio para cavar | Bien (dossier [FIS]) (3). |
| 28 | Inclusión de ~80 µm, cráter de 20 µm, segundo punto a 40 µm | Bien, coherente; D-2 opcional. |
| 29 | Litio superficial ⁷Li/⁶Li ≈ 49; natural 12 | Bien (CIAAW (1), CÁLCULO PROPIO del dossier). |
| 30 | «algunos reactivos de litio de laboratorio venían empobrecidos desde los años cincuenta y la etiqueta no lo decía» | Bien. Qi et al. 1997 (7 de 39 reactivos, etiquetas sin aviso) (2); CIAAW (1); producción de ⁶Li desde 1950-1952 en Oak Ridge/Y-12 (1). «Desde los años cincuenta» es coherente con Y-12; la detección desde 1958 sigue NO VERIFICADO, pero la frase ya no generaliza. |
| 31 | Limpieza: pulverizar 20 min, romper vacío, guantes de látex, alcohol isopropílico, paño sin pelusa, recarbonar, blanco antes y después | Bien (práctica general; dossier). Guante de látex: dossier, INVENCIÓN NUESTRA («El guante de látex basta»). |
| 32 | Masas 191 y 193, «los dos isótopos del iridio» | Bien (únicos estables, CIAAW) (1). |
| 33 | La de 193 «se quedaba arriba un poco más» | Bien (cociente 191/193 = 0,73; PROPUESTA del dossier). |
| 34 | Interferencias: hidruros de osmio y platino | Bien (dossier). |
| 35 | «El iridio de la Tierra tenía una sola proporción […] en cualquier roca» | Bien (CIAAW 0,3723(9)/0,6277(9)) (1). |
| 36 | «De iridio no había nada; la roca tenía tan poco que el equipo no lo veía» | Bien (0,022 ng/g, Park et al. 2012) (2). |
| 37 | «con un control de espesor que en 1952 no tenía nadie» | Bien (B-1 de v5 resuelto; MBE 1968-1970, IEEE (1)). |
| 38 | «había que tener antes los isótopos separados, en cantidad» | Bien como requisito; disponibilidad de iridio enriquecido en 1952 NO VERIFICADO, la prosa no lo afirma. |
| 39 | «los dos isótopos del mismo elemento se pulverizan igual» | Bien en lo esencial; fraccionamiento de masa despreciable para ±0,01. |
| 40 | 0,731 / 0,729 / 0,731; ~24 nm por par; unas cuarenta repeticiones en el primer micrón | Bien (PROPUESTA del dossier; 24 × 40 = 960 nm). |
| 41 | Perfilómetro el miércoles da el tamaño; martes sin cifra en nm | Bien (profundidad desde el cráter, dossier). |
| 42 | Duración de las corridas (medianoche a 1:40; 20:45 a 22:41) | Bien (una a tres horas por micrón, CÁLCULO PROPIO del dossier). |
| 43 | Registro del equipo con usuario, fecha, hora; películas de litio de otro grupo; aleación de circonio | Bien (dossier [FIS]). |
| 44 | «¿A cuántos grados tenés la platina?» / «No son grados, son kelvin» | Bien como manía de Lucía; kelvin, no «grado Kelvin», desde 1967 (BIPM, CGPM 13, Res. 3) (1). La platina del equipo se especifica en °C [FIS] (3). Ver D-1. |
| 45 | Estudiante del Balseiro en abril | Bien (cuatrimestre en curso, dossier [FIS]) (3). |
| 46 | «se te va el último colectivo» a las 22:20 | NO VERIFICADO el horario; no se afirma hora. |
| 47 | «Esas cosas de la Marina» | Bien (uso coloquial por la Armada). |
| 48 | Mate prohibido, termo en cada escritorio | Bien (`lugares.md` §1, invención de ambiente). |
| 49 | «Lo que no se mide dos veces no existe»; seminarios del Balseiro | Frase del personaje, INVENCIÓN NUESTRA; no se atribuye a nadie real. |
| 50 | Puente grúa a ocho metros, vidrio armado, puerta corrediza de chapa | INVENCIÓN NUESTRA de ambiente; verosímil para un pabellón industrial de época. |

---

## LEYENDA o INVENCIÓN NUESTRA presentadas como hecho histórico por el narrador

Ninguna. El lote, la gacetilla, H-41, el sello, Kreimer, S-114 y la cifra son INVENCIÓN NUESTRA dentro de la ficción; el narrador no los presenta como historia documentada. Richter no se nombra; el manuscrito queda «Autor no identificado».

## Citas textuales de obras o documentos reales (para `informes/citas-y-permisos.md`)

Ninguna. «Puesta en valor» y «disposición final» son jerga administrativa, no citas.

## NO VERIFICADO en este borrador

Detección de litio empobrecido en reactivos comerciales desde 1958 (Holden, 403); disponibilidad de iridio enriquecido en 1952; horario del último colectivo; fondo radiológico del CAB; heredados del dossier: norma ARN y circuito de retiro, S.I.N. y «C.C.» para 1944-1952, trébol en la Argentina hacia 1952.

BLOQUEANTES: 0
