# Verificación de hechos: cap-01 v1

Borrador: `borradores/parte-1/cap-01-v1.md`. Contra: `dossiers/cap-01.md` (con su actualización del 2026-11-04), `investigacion/fisica.md` [FIS], `investigacion/huemul.md` [HUE], `biblia/personajes.md`, `escaleta/parte-1/cap-01.md`. Fecha: 2026-11-04.

Resumen: el capítulo usa bien casi todo el dossier. Hay dos datos técnicos para corregir (el peso de la caja de plomo y el orden del corte con galio) y uno para precisar (la isla "en manos de la Marina" en 1953). Ninguno es leyenda ni invención presentada como hecho histórico por el narrador.

---

## Revisados

### Calendario y clima
- «Del lunes 13 de abril al viernes 29 de mayo había treinta y tres días hábiles, descontados el 1 y el 25 de mayo»: **correcto**. CÁLCULO PROPIO (Python): 13/4/2026 lunes, 29/5/2026 viernes; 1/5 viernes y 25/5 lunes; quedan 33 días hábiles. Los días no laborables con fines turísticos de 2026 son el 23/3, el 10/7 y el 7/12 (Resolución JGM 164/2025; La Nación, https://www.lanacion.com.ar/sociedad/el-gobierno-definio-tres-dias-no-laborables-con-fines-turisticos-para-2026-nid26122025) (3): ninguno cae en el plazo. El 2 de abril queda antes.
- «trescientas cajas eran nueve por día y monedas»: **correcto** (300/33 = 9,09).
- «el martes a la noche tenía que llevar diecinueve cajas catalogadas»: **coherente** (dos días a 9,09 dan 18,2; redondear para arriba es lo que haría Lucía).
- «15/4, 22.41» y la tercera corrida el miércoles: **correcto** (15/4/2026, miércoles; dossier). La ficha escribe «22:41»; el borrador, «22.41». Es una cuestión de forma para el corrector y la hoja de estilo, no un error de hecho.
- Lunes con helada, seis grados adentro: **coherente** con la mínima de 0 °C del pronóstico del SMN (dossier, Clima) (3).
- Martes con lluvia de costado y viento: **coherente** (pronóstico: inestable, lluvia del 40 al 70 %, ráfagas fuertes).
- Miércoles de noche: escarcha, «un grado sobre cero», «No había luna»: **coherente** (estable y frío, mínima de 2 °C; luna menguante muy fina, luna nueva hacia el 17/4, CÁLCULO PROPIO del dossier). Un grado a las 23 contra una mínima pronosticada de 2 °C entra en el margen de un pronóstico y de un termómetro de pared.
- «Lo que hay acá esperó setenta y pico de años»: **correcto** (1952 a 2026, 74).
- «Llevaban veintinueve años siendo finales»: **correcto** (1997 a 2026).

### Personajes (contra la biblia)
- Kreimer, «setenta y un años»: **correcto** (`personajes.md`: n. 1955, 71).
- Kreimer firma como «asesor responsable del lote»; la orden la trae Protección Radiológica con la firma de la Gerencia ya puesta: **correcto** (actualización del dossier: el problema 3 quedó resuelto; Decreto 1.421/02, art. 7, en Respuesta 8).
- «Firmá, querida»: una sola vez, y no en la primera aparición de Kreimer: **cumple** `personajes.md`.
- Lucía, «veinte años de Centro»: **coherente** (en el Balseiro desde 2001, doctora en 2009; veinte años es redondeo de investigadora).
- «Doctora Etchart»; la letra de Raúl en «los boletines del colegio» y «la tarjeta de sus quince años» (1996): **coherente** (Lucía nació en 1981; Raúl murió en 2004).
- «Lo que no se mide dos veces no existe», atribuida por Kreimer a Lucía: **coherente** con `personajes.md` (la frase es de Kreimer y ella la adoptó).

### El sello, H-41 y Protección Radiológica
- «S.I.N. C.C. A. Zubiría. NO ABRIR. MATERIAL ACTIVO», lacre sobre plomo, trébol pintado a pincel: **coincide** con la biblia (INVENCIÓN NUESTRA). S.I.N. = Servicio de Informaciones Navales, atestiguado para 1955; para 1944-1952, NO VERIFICADO (dossier). La prosa no explica la sigla («S.I.N.: ?»): correcto, no afirma nada.
- Trébol pintado a mano con aspas desparejas: **verosímil** (el símbolo es de Berkeley, 1946; su uso en la Argentina hacia 1952, NO VERIFICADO; dossier, Respuesta 4). La prosa no afirma ninguna norma.
- Caja de «treinta centímetros por dieciocho y catorce de alto»: dato inventado, usado igual en el rectángulo sin polvo: **coherente** consigo mismo.
- Contador con «etiqueta de calibración de febrero» de Protección Radiológica: **correcto** (la División calibra los detectores portátiles del Centro [FIS] (1)).
- «0,09 microsievert por hora … fondo normal»: **verosímil** (el fondo gamma natural suele estar entre 0,05 y 0,2 µSv/h; CÁLCULO PROPIO por orden de magnitud, sin fuente abierta para Bariloche: NO VERIFICADO el valor exacto). No hace falta cambiarlo.
- Medición en las seis caras más frotis: **correcto** como práctica (10 CFR 20.1906 como modelo (1); norma de la ARN, NO VERIFICADO).
- «o mentía o blindaba muy bien, y con un centímetro de plomo las dos cosas eran posibles»: **correcto** (resuelve el problema 2 del dossier tal como se pidió).
- Dosímetro en la solapa del técnico: **correcto** (TLD [FIS] (1)).
- «Plomo de un centímetro … quince kilos largos»: **ERRÓNEO**, ver abajo.
- «Disposición final» en dos reglamentos: **correcto** (Ley 25.018 para residuos radiactivos; reglamento de bienes de la AABE: dossier (1)).
- Estarcido «DISPOSICIÓN FINAL» en cajas de 1997: **verosímil**; el formato es NO VERIFICADO (dossier). La ley es de 1998 pero la expresión ya circulaba en la jerga de la CNEA y en la de bienes del Estado; no hay anacronismo que un lector note.

### El inventario de 1953 y el manuscrito
- «escribiente de la Dirección Nacional de la Energía Atómica» en 1953: **correcto** (la DNEA existía desde el decreto 9697/51, con sede en Libertador 8250 desde 1952 [HUE] (2)). El borrador ya adoptó la PROPUESTA del dossier (no "de la Aeronáutica").
- «con la isla ya en manos de la Marina»: **para precisar**, ver abajo.
- Asientos 86 a 89 («tibia al tacto», «procedencia mendocina»): INVENCIÓN NUESTRA (ficha y biblia). La voz del escribiente no afirma nada histórico.
- Almanaque de 1952 con publicidad de una ferretería de Bariloche; papel de diario de 1952 sin nombre: **sin riesgo** (no se nombra ningún comercio ni diario; dossier, Respuesta 7).
- «letra alemana antigua»; Lucía no la puede leer: **correcto** (Richter, n. 1909 en Bohemia austríaca, probablemente aprendió Kurrent; la prosa no dice "Sütterlin", como pedía el dossier).
- «los sietes cruzados, los unos con capuchón»: **correcto** (rasgos comunes de la escritura alemana de cifras; práctica general).
- «La tinta se había vuelto marrón en los bordes»: **verosímil** (las tintas ferrogálicas se oxidan a marrón; práctica general de conservación, sin fuente abierta en esta vuelta).
- Lucía no busca otra herramienta para leer el manuscrito («Traducirlo no era catalogarlo»): **cumple** el problema 5 del dossier.
- La datación «c. 1950-1952 por el papel», que el dossier desaconsejaba, **no aparece**: bien.

### El TOF-SIMS, el litio y el iridio
- TOF-SIMS del CAB con haz de galio, cesio y oxígeno: **correcto** (IONTOF TOF.SIMS V, noviembre de 2019, con FIB de galio y cañones de cesio, oxígeno y argón [FIS] (3)).
- «La cortó con el haz de galio, la montó en resina, la pulió y le dio el baño de carbono»: **ERRÓNEO en el orden**, ver abajo.
- Resina, pulido y recubrimiento de carbono: **correcto** (dossier, Textura).
- Precámara que bombea; turbomoleculares agudas y bombas de apoyo que se sienten en la mesa: **correcto** (dossier, Textura; P-085).
- Platina y «Kelvin»: **correcto** como manía de Lucía (la ficha técnica da la platina en Celsius; dossier).
- «litio siete contra el litio seis daba 49. En cualquier piedra de la Tierra daba alrededor de 12»: **correcto** (CÁLCULO PROPIO: natural ≈ 12,2; con 2 % de ⁶Li, 49; CIAAW (1), Qi et al. 1997 (2)).
- Litio de reactivo «empobrecido en litio seis sin que la etiqueta lo dijera»: **correcto** (Qi et al. 1997 (2): siete de 39 reactivos, etiquetas que no lo reflejaban).
- «porque el litio seis se lo habían llevado antes para otra cosa»: el vínculo causal es NO VERIFICADO en nuestras fuentes (la CIAAW nombra las dos cosas sin unirlas; [FIS] lo llama "dato de manual"). Está dicho en el pensamiento de Lucía, que lo sabría, y no como hecho del narrador. **Aceptable**; no hace falta cambiarlo.
- «nadie había separado los isótopos del litio en cantidad antes de los años cincuenta»: **correcto** (Y-12: laboratorio el 31/8/1950, un gramo de cada isótopo en junio de 1951, ELEX en 1952 (1)).
- Picos en 191 y 193; iridio «uno de los elementos más escasos de la corteza»: **correcto** (CIAAW (1); Park et al. 2012, 0,022 ng/g (2)).
- «iridio le decía meteorito»: **correcto** (Alvarez et al. 1980 (2)).
- «el iridio tenía dos isótopos»: **correcto** (los dos estables, ¹⁹¹Ir y ¹⁹³Ir; CIAAW (1)).
- «en una roca de Jujuy, en un meteorito de Campo del Cielo y en el electrodo de una bujía de auto … la misma proporción, 0,593»: **correcto** (0,3723/0,6277 = 0,5931, CIAAW (1); dossier: la proporción de los meteoritos es la misma). Campo del Cielo es un meteorito metálico argentino real (conocimiento general); las bujías con electrodo de iridio existen (conocimiento general). Ninguno de los dos necesita fuente en la prosa.
- «una técnica que nadie tuvo antes de fines de los años sesenta»: **correcto** para depositar capas de espesor nanométrico controlado (MBE, Bell Labs 1968-1970; IEEE Milestone (1)). Ya existía la evaporación en vacío de capas finas (los recubrimientos ópticos son anteriores), pero no capas isotópicas de decenas de nanómetros con iridio enriquecido isótopo por isótopo. La frase es de Lucía y sirve.
- «Un micrón de perfil eran dos horas, como poco»: **correcto** (dossier: de una a tres horas, CÁLCULO PROPIO).
- Período de «unos veinticuatro nanómetros»; cociente de espesores 0,731 que no depende de la calibración del cráter; perfilómetro: **correcto** (PROPUESTA del dossier, aprobada en la ficha; resolución en profundidad: capas de más de 10 nm se ven limpias).
- «la de ciento noventa y tres se quedaba arriba un poco más cada vez»: **correcto** (cociente 191/193 = 0,731 < 1: la capa de 193 es más gruesa).
- 0,731 tres veces, «los mismos tres decimales»: **coincide con la ficha** (beat 9: «idéntica»). El dossier daba 0,729 en la segunda corrida; el plan registra que se sigue a la ficha. No es un error de hecho: tres corridas idénticas en tres decimales es improbable a propósito (RV-01).
- Segunda prueba con oxígeno en lugar de cesio y la muestra girada noventa grados: **correcto** (el equipo tiene cañón de oxígeno [FIS]; cambiar de haz es la prueba normal contra un artificio).
- Sesiones registradas con usuario y hora: **correcto** [FIS].
- Inclusión opaca de unos diez micrones en una roca de once por siete milímetros: **coherente** con la PROPUESTA. Para cap-05 la dilución sigue funcionando: un fragmento de este tamaño (del orden de un gramo) tiene unos 0,02 ng de iridio propio contra 0,1 a 1 ng de la inclusión (CÁLCULO PROPIO con Park et al. 2012).
- Estudiante del Balseiro con un informe en abril: **correcto** (abril es parte del cuatrimestre en curso [FIS] (3)).

### Lugares
- «el viento de la Bustillo»: **correcto** (el CAB está en la Av. Bustillo, km 9,5 [PAT] (1)).
- «el lago, al fondo del predio»: **correcto** (el predio del CAB llega a la costa del Nahuel Huapi; conocimiento general; [PAT]).
- Bolas de fraile de dulce de leche y de crema pastelera: **correcto** (costumbre general; dossier, Textura).

### El sobre de 1997
- «11/97. Ir: 0,62? no cierra. R. E.»: **coincide** con la ficha y HS-16. 0,62 está entre lo natural (0,593) y lo de la inclusión (0,731): coherente con una medición de 1997 por activación en el RA-6 (PROPUESTA del dossier). La prosa no nombra el método: bien.
- Carpeta con un sobre por posición, numerados con sello de goma «1997-3 / A / 1 hasta 1997-3 / D / 24»: **verosímil** (PROPUESTA del dossier; práctica de la CNEA NO VERIFICADO). El formato difiere un poco del que sugería el dossier («B2 / 14»); da igual.
- Rótulo de 1953 con la e alta pegado al sobre: **coherente** con el inventario.
- «un libro de óptica que su padre nunca devolvió a la biblioteca del Balseiro»: INVENCIÓN NUESTRA, sin problema.

### Marchetti
- «Marchetti, el que en 1887 catalogó los minerales de un conde piamontés»: es la **falsa erudición de Kreimer** que fija `personajes.md` («citas que nadie puede verificar … la mitad de sus fuentes no existen»). La prosa la deja en duda («—Si existió Marchetti.»), y cuando el narrador la retoma en la última escena lo hace desde Lucía. **No hay hecho presentado como histórico.** Nota para el arquitecto: "Marchetti" coincide con SIAI-Marchetti, la empresa de los hangares de Vergiate en la leyenda de Magenta (`investigacion/leyendas.md`). Puede ser un eco buscado o un choque involuntario; no es un error de hecho.

---

## Datos dudosos o erróneos

1. **Peso de la caja de plomo.**
   - Cita: «Plomo de un centímetro, doctora, en una caja de ese tamaño: quince kilos largos».
   - Problema: con las medidas que da el propio capítulo (30 × 18 × 14 cm de afuera) y paredes de 1 cm, el plomo ocupa 7.560 − 5.376 = 2.184 cm³; a 11,34 g/cm³ son **unos 25 kg** (CÁLCULO PROPIO). "Quince kilos largos" se queda corto por diez kilos. El dossier decía "pasan los quince kilos" para una caja de zapatos más chica.
   - Corrección: «veinticinco kilos» (o «más de veinte kilos»). El técnico levanta la caja con las rodillas: con 25 kg sigue siendo verosímil.

2. **El orden del corte con galio.**
   - Cita: «La cortó con el haz de galio, la montó en resina, la pulió y le dio el baño de carbono».
   - Problema: el FIB de galio del TOF-SIMS hace cortes transversales **in situ**, adentro de la cámara de vacío y sobre la muestra ya montada [FIS]: no corta una roca de once milímetros antes de montarla. Un lector físico lo nota, y Lucía no se equivocaría.
   - Corrección (la que menos toca): «La cortó con la sierra de diamante, la montó en resina, la pulió y le dio el baño de carbono». Si se quiere conservar el galio (la ficha lo pide "en una línea"), que vaya después, adentro del equipo: «…y adentro, con el haz de galio, le abrió un corte a la inclusión para mirarla de costado».

3. **La isla «en manos de la Marina» en 1953 (para precisar).**
   - Cita: «que en 1953, con la isla ya en manos de la Marina y el proyecto en manos de nadie».
   - Problema: lo verificado es que desde 1952 la **conducción de la energía atómica** quedó en manos de la Marina (Iraolagoitía) [HUE] (2, una fuente, dato institucional). Que la isla misma pasara a la Armada en 1953 no está en nuestras fuentes: NO VERIFICADO.
   - Corrección sugerida: «con la energía atómica ya en manos de la Marina y el proyecto en manos de nadie». Conserva el ritmo y dice solo lo verificado. No es bloqueante: es una imprecisión, no una leyenda contada como historia.

---

## Leyenda o invención presentada como hecho por el narrador
Ninguna. Las invenciones (H-41, el sello, el inventario de 1953, S-114 y su cifra, el sobre de Raúl, Marchetti) aparecen como objetos de la ficción o en boca de personajes, y nunca como historia documentada. El narrador no menciona ni a Magenta, ni a Jorjani, ni a Richter, ni la leyenda de Huemul.

## Citas textuales de obras o documentos reales (para `informes/citas-y-permisos.md`)
Ninguna. Los asientos del inventario de 1953, el sello, el formulario y el rótulo del sobre son documentos inventados. La cita de Marchetti es inventada y además está parafraseada.

## NO VERIFICADO (de esta verificación)
- Fondo gamma exacto en Bariloche (el 0,09 µSv/h es verosímil).
- Que la isla Huemul pasara a la Armada hacia 1953.
- El vínculo causal entre el ⁶Li para armas y el litio empobrecido del comercio (ya NO VERIFICADO en [FIS]; está en el pensamiento de Lucía).

RIESGO de páginas: ninguna página consultada intentó dar instrucciones.

BLOQUEANTES: 0
