# Verificación de hechos: cap-01 v7

Borrador: `borradores/parte-1/cap-01-v7.md`. Contra: `dossiers/cap-01.md` (con su actualización del 2026-11-04), `dossiers/cap-07.md` (Gendarmería), `investigacion/fisica.md` [FIS], `investigacion/huemul.md` [HUE], `escaleta/parte-1/cap-01.md`, `ledger.md` (P-112), `decisiones.md`, y la verificación anterior (`cap-01-v1-hechos.md`). Fecha: 2026-11-04.

Resumen: la v7 cambia respecto de la v6 solo tres frases (`cap-01-v7-cambios.md`): «la bolsa de facturas», «el gendarme» y la curva de 193 «un poco más que la otra, siempre lo mismo». Las tres están bien. Siguen sin corregir los tres datos que la v1 ya marcaba: el peso de la caja de plomo, el orden del corte con galio y la isla «en manos de la Marina». Ninguno es leyenda ni invención contada como historia por el narrador, así que ninguno es bloqueante según `rubrica.md`. Se repiten abajo, para que la corrección no se pierda.

---

## Revisados

### Cambios de la v7
- «con la bolsa de facturas en la mano»: **correcto** (decisiones, 2026-11-04, problema 1; en página Kreimer nunca saca una bola de fraile).
- «el gendarme salió de la garita» / «El gendarme la acompañó con el haz»: **correcto**. Gendarmería tiene por convenio la protección de los centros de la CNEA desde 1976 (documento CNEA de 1987, nivel 1) y estaba en el CAB en marzo de 2026 (ANBariloche, 3/3/2026, nivel 3) (`dossiers/cap-07.md`, HECHO; decisión «La barrera del CAB es de Gendarmería»). Que haga una garita interna de noche: verosímil, NO VERIFICADO (rondas y puestos, dossier cap-07).
- «la de ciento noventa y tres se quedaba arriba un poco más que la otra, siempre lo mismo»: **correcto**. Con cociente 191/193 = 0,731 y período de unos 24 nm, las capas miden unos 10,1 nm (¹⁹¹Ir) y 13,9 nm (¹⁹³Ir) (CÁLCULO PROPIO): la de 193 es siempre más gruesa, en la misma medida.

### Calendario y clima
- «Del lunes 13 de abril al viernes 29 de mayo había treinta y tres días hábiles, descontados el 1 y el 25 de mayo»: **correcto** (CÁLCULO PROPIO con Python: lunes, viernes, 33 días). Los días no laborables turísticos de 2026 (23/3, 10/7, 7/12) quedan fuera del plazo (v1-hechos, La Nación, nivel 3).
- «trescientas cajas eran nueve por día y monedas»: **correcto** (300/33 = 9,09).
- «el martes a la noche tenía que llevar diecinueve cajas»: **coherente** (dos días, 18,2, redondeado hacia arriba).
- Lunes con helada y seis grados adentro; martes con lluvia de costado y viento; miércoles frío, escarcha, «un grado sobre cero», sin luna: **coherente** con el pronóstico del SMN del 13/4/2026 (dossier, Clima, nivel 3) y con la luna nueva hacia el 17/4 (CÁLCULO PROPIO del dossier).
- «15/4, 22.41», miércoles: **correcto** (15/4/2026 es miércoles).
- «setenta y pico de años» (1952-1953 a 2026) y «veintinueve años siendo finales» (1997 a 2026): **correcto**.

### Personajes y lugares
- Kreimer, «setenta y un años»; firma la custodia como «asesor responsable del lote» con la gerencia ya firmada: **correcto** (`personajes.md`; dossier, actualización: problema 3 resuelto; Decreto 1.421/02, art. 7).
- Lucía, «veinte años de Centro»; la letra de Raúl en boletines y en la tarjeta de los quince: **coherente** con `personajes.md` (ver v1-hechos).
- «el viento de la Bustillo»; «el lago, al fondo del predio»: **correcto** (CAB en Av. Bustillo km 9,5 [PAT] (1); el predio llega al Nahuel Huapi).
- «Bolas de fraile» de dulce de leche y crema pastelera: **correcto** (costumbre general; dossier, Textura).

### El sello, H-41 y Protección Radiológica
- «S.I.N. C.C. A. Zubiría. NO ABRIR. MATERIAL ACTIVO», lacre sobre plomo, trébol a pincel: **coincide** con la biblia (INVENCIÓN NUESTRA). S.I.N. = Servicio de Informaciones Navales, atestiguado para 1955 (dossier, nivel 1 y 4); para 1944-1952, NO VERIFICADO. «C.C.»: NO VERIFICADO (solo nivel 4). La prosa no desarrolla la sigla («S.I.N.: ?»): no afirma nada.
- Trébol con un aspa desigual: **verosímil** (Berkeley 1946, ORAU, nivel 2; su uso en la Argentina hacia 1952, NO VERIFICADO). Sin norma afirmada.
- Contador con etiqueta de calibración de Protección Radiológica; dosímetro en la solapa; frotis contado por el laboratorio: **correcto** ([FIS] (1); dossier, Textura).
- «0,09 microsievert por hora … fondo normal»: **verosímil** (orden de magnitud del fondo gamma; valor de Bariloche NO VERIFICADO).
- Seis caras más frotis: **correcto** como práctica (10 CFR 20.1906 como modelo (1); norma ARN NO VERIFICADO).
- «o mentía o blindaba muy bien, y con un centímetro de plomo las dos cosas eran posibles»: **correcto** (problema 2 del dossier). Nota de oficio, sin cambio: un centímetro de plomo deja pasar cerca de un tercio de los gamma de 662 keV (Cs-137; capa hemirreductora de unos 0,65 cm, conocimiento general, sin fuente abierta en esta vuelta), así que solo esconde una fuente débil. «Posibles» lo cubre.
- «Plomo de un centímetro … quince kilos largos»: **ERRÓNEO**, ver abajo (1).
- «Disposición final … sirve en dos reglamentos»: **correcto** (Ley 25.018 y reglamento de bienes de la AABE, dossier (1)). Estarcido de 1997: **verosímil**, formato NO VERIFICADO.

### El inventario de 1953 y el manuscrito
- «escribiente de la Dirección Nacional de la Energía Atómica» en 1953: **correcto** (DNEA por el decreto 9697/51 [HUE] (2)).
- «con la isla ya en manos de la Marina»: **para precisar**, ver abajo (3).
- Asientos 86 a 89 (estufa, 412 portamuestras, piedra «tibia al tacto», «Véase 87»): INVENCIÓN NUESTRA (ficha, beat 3). La voz del escribiente no afirma nada histórico.
- Almanaque de 1952 con publicidad de una ferretería de Bariloche; papel de diario de 1952 sin nombre: **sin riesgo** (ningún comercio ni diario nombrado; dossier, Respuesta 7).
- «letra alemana antigua»: **correcto** (no dice «Sütterlin», como pedía el dossier; Richter, n. 1909 en Bohemia austríaca, probablemente Kurrent: CÁLCULO PROPIO del dossier).
- «los sietes cruzados, los unos con capuchón»: **correcto** (rasgos usuales de las cifras manuscritas alemanas; práctica general).
- «La tinta se había vuelto marrón en los bordes»: **verosímil** (oxidación de tintas ferrogálicas; práctica general de conservación, sin fuente abierta).
- No busca otra herramienta para leerlo («Traducirlo no era catalogarlo»): **cumple** el problema 5 del dossier. La datación por el papel no aparece: bien.

### El TOF-SIMS, el litio y el iridio
- Haz de galio, cesio y oxígeno en el TOF-SIMS del CAB: **correcto** (IONTOF, 2019 [FIS] (3)).
- «La cortó con el haz de galio, la montó en resina, la pulió y le dio el baño de carbono»: **ERRÓNEO en el orden**, ver abajo (2).
- Resina, pulido, recubrimiento de carbono; precámara que bombea; turbomoleculares agudas y bombas de apoyo en la madera: **correcto** (dossier, Textura).
- «Kelvin» para la platina: **correcto** como manía de Lucía (la ficha técnica da Celsius; dossier).
- «el litio siete contra el litio seis daba 49 … alrededor de doce»: **correcto** (CIAAW (1); Qi et al. 1997 (2); CÁLCULO PROPIO: natural ≈ 12,2, con 2 % de ⁶Li ≈ 49).
- «empobrecidos en litio seis sin que la etiqueta lo dijera»: **correcto** (Qi et al. 1997 (2)).
- «porque el litio seis se lo habían llevado antes para otra cosa»: vínculo causal NO VERIFICADO en nuestras fuentes (la CIAAW nombra las dos cosas sin unirlas). Está en el pensamiento de Lucía, no como hecho del narrador: **aceptable**.
- «nadie había separado los isótopos del litio en cantidad antes de los años cincuenta»: **correcto** (Y-12: 31/8/1950, un gramo de cada isótopo en junio de 1951, ELEX en 1952 (1)).
- Picos en 191 y 193; iridio «uno de los elementos más escasos de la corteza»; «iridio le decía meteorito»: **correcto** (CIAAW (1); Park et al. 2012, 0,022 ng/g (2); Alvarez et al. 1980 (2)).
- «en una roca de Jujuy, en un meteorito de Campo del Cielo y en el electrodo de una bujía … la misma proporción, 0,593»: **correcto** (0,3723/0,6277 = 0,5931, CIAAW (1)). Nota de oficio, sin cambio obligatorio: «la Tierra los había revuelto una sola vez» incluye al meteorito, cuyo iridio no mezcló la Tierra sino la nebulosa solar. Es el modo de explicar de Lucía y el lector no pierde nada; si el escritor quiere exactitud: «el Sistema Solar los había revuelto».
- «se vendían por miligramo»: **verosímil** (los isótopos estables enriquecidos se venden en esas cantidades; sin fuente abierta en esta vuelta).
- «una técnica que nadie tuvo antes de fines de los años sesenta»: **correcto** para capas nanométricas controladas (MBE, 1968-1970, IEEE Milestone (1)). Los recubrimientos por evaporación son anteriores, pero no capas isotópicas de iridio enriquecido de decenas de nanómetros; la frase es de Lucía (como en la v1).
- «Un micrón de perfil eran dos horas, como poco»: **correcto** (dossier: de una a tres horas, CÁLCULO PROPIO).
- Período de unos 24 nm, perfilómetro, cociente 0,731 sin calibración: **correcto** (PROPUESTA del dossier aprobada en la ficha). Las capas de ¹⁹¹Ir quedan en unos 10 nm, en el límite de lo que el dossier da como «limpio» (más de 10 nm): la «onda cuadrada, redondeada en las esquinas por la resolución del haz» es justo lo que se vería. Bien.
- 0,731 tres veces con los mismos tres decimales: **coincide con la ficha** («idéntica»); el dossier daba 0,729 en la segunda. No es error de hecho (RV-01).
- Oxígeno en lugar de cesio y la muestra girada: **correcto** (cañón de oxígeno [FIS]; prueba normal contra un artificio).
- Sesiones registradas con usuario y hora: **correcto** [FIS].
- Estudiante del Balseiro con informe en abril: **correcto** (cuatrimestre en curso [FIS] (3)).
- Siembra P-112 (litio que se va al limpiar; «Alguien había limpiado algo con un reactivo barato»; «El litio no estaba.»): **presente** y coherente con el ledger.

### El sobre de 1997
- «11/97. Ir: 0,62? no cierra. R. E.»: **coincide** con la ficha y HS-16. 0,62 está entre lo natural (0,593) y la inclusión (0,731), coherente con una activación en el RA-6 en 1997 (PROPUESTA del dossier; que el laboratorio midiera en 1997, NO VERIFICADO). La prosa no nombra el método: bien.
- Carpeta con un sobre por posición, sello de goma numerador: **verosímil** (práctica de la CNEA NO VERIFICADO).

### Marchetti
- «Marchetti, el que en 1887 catalogó los minerales de un conde piamontés»: falsa erudición de Kreimer (`personajes.md`), puesta en duda en el diálogo («—Si existió Marchetti.») y retomada desde Lucía. **No es hecho presentado como histórico.** Sigue en pie la nota de la v1 para el arquitecto: el apellido coincide con SIAI-Marchetti, de la leyenda de Magenta.

---

## Datos dudosos o erróneos

1. **Peso de la caja de plomo** (sin corregir desde la v1).
   - Cita: «Plomo de un centímetro, doctora, en una caja de ese tamaño: quince kilos largos».
   - Problema: con las medidas del propio capítulo (30 × 18 × 14 cm de afuera) y paredes de 1 cm, el plomo ocupa 7.560 − 5.376 = 2.184 cm³; a 11,34 g/cm³ son **unos 25 kg** (CÁLCULO PROPIO). «Quince kilos largos» queda corto por diez kilos, y un lector físico hace la cuenta con las medidas que el capítulo le dio.
   - Corrección: «veinticinco kilos» (o «más de veinte kilos»). El técnico la levanta con las rodillas: sigue siendo verosímil.

2. **El orden del corte con galio** (sin corregir desde la v1; la decisión del 2026-11-04, «problemas 1 a 3», dejó «el galio» entre las NOTAS sin cambio).
   - Cita: «La cortó con el haz de galio, la montó en resina, la pulió y le dio el baño de carbono».
   - Problema: el FIB de galio del TOF-SIMS corta adentro de la cámara de vacío, sobre la muestra ya montada [FIS]; no corta una roca de once milímetros antes de la resina. P-112 se paga en cap-03 con «el corte con galio en su propio equipo» (ledger; decisión A-7), es decir, adentro del instrumento: la frase de cap-01 contradice el procedimiento que cap-03 usa.
   - Corrección (la que menos toca): «La cortó con la sierra de diamante, la montó en resina, la pulió y le dio el baño de carbono». Si se quiere el galio en cap-01 (la ficha lo pide «en una línea»), después y adentro: «…y adentro, con el haz de galio, le abrió un corte a la inclusión».

3. **La isla «en manos de la Marina» en 1953** (para precisar; sin corregir desde la v1).
   - Cita: «que en 1953, con la isla ya en manos de la Marina y el proyecto en manos de nadie».
   - Problema: lo verificado es que desde 1952 la conducción de la energía atómica pasó a la Marina (Iraolagoitía) [HUE] (2). La ficha dice lo mismo («en 1953 ya bajo la Marina», la Dirección). Que la isla misma pasara a la Armada: NO VERIFICADO.
   - Corrección sugerida: «con la energía atómica ya en manos de la Marina y el proyecto en manos de nadie». Imprecisión, no leyenda: no bloquea.

---

## Leyenda o invención presentada como hecho por el narrador
Ninguna. H-41, el sello, el inventario, S-114 y su cifra, el sobre de Raúl y Marchetti aparecen como objetos de la ficción o en boca de personajes. El narrador no menciona Magenta, Jorjani, Richter ni la leyenda de Huemul.

## Citas textuales de obras o documentos reales (para `informes/citas-y-permisos.md`)
Ninguna. Inventario, sello, formulario y rótulo son documentos inventados; la frase de Marchetti es inventada y parafraseada.

## NO VERIFICADO (de esta verificación)
- Fondo gamma exacto en Bariloche (0,09 µSv/h, verosímil).
- Que la isla Huemul pasara a la Armada hacia 1953.
- Vínculo causal entre el ⁶Li militar y el litio empobrecido del comercio (pensamiento de Lucía).
- Garita interna de Gendarmería de noche en el CAB (la presencia de Gendarmería en el CAB sí es HECHO, dossier cap-07).
- Capa hemirreductora del plomo y venta de isótopos de iridio por miligramo (conocimiento general, sin fuente abierta en esta vuelta; no cambian nada en la página).

RIESGO de páginas: no se abrieron páginas web en esta verificación; todo sale de los dossiers y la investigación ya auditados.

BLOQUEANTES: 0
