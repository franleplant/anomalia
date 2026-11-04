# Dossier cap-10 — La muñeca

Ficha: `escaleta/parte-2/cap-10.md`. Fecha: 2026-11-04.
Parte de la investigación de fondo y de los dossiers anteriores, y no los repite: **[FIS]** = `investigacion/fisica.md`; **[AAS]** = `investigacion/anomalia-atlantico-sur.md`; **[PAT]** = `investigacion/patagonia-hoy.md`; **[D01]** = `dossiers/cap-01.md`; **[D05]** = `dossiers/cap-05.md`. Cuando un dato ya está ahí, se cita y no se copia.

Convención: **HECHO** lleva fuente y nivel: (1) documento primario u oficial, (2) académico, (3) prensa establecida, (4) lo demás. **NECESARIO** = lo piden los beats o la Exposición; **TEXTURA** = color opcional (el escritor usa uno o dos, no la lista). **CÁLCULO PROPIO** dice con qué se calculó. **NO VERIFICADO** = lo busqué y no lo encontré con fuente; no se usa como hecho. **PROPUESTA** = invención nueva para que la resuelva el arquitecto.

Días de la semana comprobados con Python: miércoles 13, jueves 14, viernes 15 y sábado 16 de mayo de 2026.

---

## Antes de escribir: cinco problemas de la ficha

1. **Desde el 4 de noviembre de 2024, Bariloche está en el sistema acusatorio federal.** La investigación la dirige un fiscal, no el juez. El juez (con funciones de garantías) **autoriza** el allanamiento **a pedido del fiscal**; la denuncia de la CNEA va a la fiscalía. "Una orden de un juez federal de Bariloche" sigue siendo correcto, pero el papel tiene que decir que la pidió el Ministerio Público Fiscal (ver HECHO). Si el comisario lee "a requerimiento de la Fiscalía…", el procedimiento es el real.

2. **La orden no se lee: se entrega en copia.** El código manda entregar copia a quien está a cargo del lugar e invitarlo a presenciar el registro (CPPF, art. 145). El comisario puede leer el encabezado en voz alta, pero el gesto que exige la ley es darle la hoja. Y hacen falta **dos testigos que no sean de la fuerza** (art. 110). En un pabellón del CAB los testigos más a mano son dos empleados del Centro: si uno es un colega, Lucía firma su mentira delante de él.

3. **Las sesiones del 22/4 y del 8/5 no salen del allanamiento: vienen con la denuncia.** (La fecha 8/5 ya no aplica a la ficha rediseñada: es el 7/5 a las 22:40.) Los registros del software son de la CNEA; la denuncia los adjunta y la orden los transcribe entre los motivos. Lo que Lucía oye en boca del comisario es la orden (sus motivos), no el acta. El acta es lo que se escribe después: lo que se encontró, lo que se secuestró, la respuesta de ella. La lista de cajas con «trescientas tres» es el **inventario del secuestro** (art. 156), dentro del acta. Así funciona el beat 2 tal como está, con una palabra cambiada.

4. **"Fijar domicilio" es procesal (penal); la suspensión es administrativa (CNEA). Son dos papeles.** El penal: en su primera intervención, la imputada denuncia domicilio real y fija domicilio procesal (art. 66). Prohibirle salir de la ciudad es una **medida de coerción** que solo puede imponer un juez, a pedido del fiscal, **en audiencia** (arts. 210 y 223): no puede venir en un acta de allanamiento. El administrativo: la CNEA la suspende por el art. 59 del Decreto 467/99 (proceso originado en hechos del servicio) [D05]. Ninguno de los dos papeles le prohíbe viajar. **El viaje de cap-10 a cap-15 no es una falta.** Conviene que la "línea que lee dos veces" sea la ausencia de esa prohibición o la frase de art. 66 ("mantendrá actualizados esos datos"): si se muda, tiene que avisar; si viaja, no.

5. **Viernes 15 a las 19:00 todavía no es noche cerrada.** Puesta del sol 18:37, fin del crepúsculo civil 19:07, fin del náutico hacia las 19:40 (CÁLCULO PROPIO). El pronóstico del SMN para ese viernes era sol y "muy escasa nubosidad" (ver HECHO). Cielo despejado, sin luna (luna nueva el 16), con el resplandor todavía en el oeste detrás de los cerros: el estacionamiento tiene las luces prendidas y el cielo azul oscuro. Si la ficha quiere "ya de noche", correr la escena a las 19:30 o más tarde, o decir "recién oscurecido". La escarcha en el asfalto a esa hora, con un día de sol, es poco probable salvo en sombra; esa noche sí helaba más tarde (ver Textura).

---

## HECHO

### El sistema procesal (escena 1; necesidades 1-3)

- **NECESARIO. El código acusatorio rige en Bariloche desde el 4/11/2024.** La Resolución 216/2024 del Ministerio de Justicia dispuso "la plena entrada en vigencia del CPPF en la [jurisdicción] de General Roca, a partir del 4 de noviembre" (Resolución PGN 65/2024, considerandos, https://www.mpf.gob.ar/resoluciones/pgn/2024/PGN-0065-2024-001.pdf) (1); misma fecha en MPF-UNISA, "Cronograma de implementación progresiva del CPPF" (https://www.mpf.gob.ar/unisa/como-sera-la-implementacion-del-sistema-acusatorio/) (1) y en Palabras del Derecho, 15/7/2024 (https://www.palabrasdelderecho.com.ar/articulo/5232/...) (4). Bariloche está en esa jurisdicción: la PGN 65/2024 crea en el distrito fiscal General Roca una "sede descentralizada" con asiento en San Carlos de Bariloche, con dos auxiliares fiscales, y dice que las fiscalías anteriores "dejarán de existir como tales" desde el 4/11 (1); el Juzgado Federal de Primera Instancia de San Carlos de Bariloche depende de la Cámara Federal de General Roca (Diario Judicial, 12/8/2026, https://www.diariojudicial.com/news-104145-bariloche-tiene-nuevo-juez-federal) (3).
- **NECESARIO. Quién investiga y quién autoriza.** "El Ministerio Público Fiscal tiene a su cargo la investigación de los delitos" (CPPF, art. 90); los jueces "no pueden realizar actos de investigación" (art. 9). La orden de allanamiento la pide el fiscal por escrito u oralmente, con lugar, finalidad y motivos (art. 143); el juez la dicta por escrito, con identificación de la investigación, "la indicación detallada del lugar o lugares", la finalidad, el día y **la autoridad que la ejecuta** (art. 144). Texto del CPPF (Ley 27.063, T.O. Decreto 118/2019): https://www.argentina.gob.ar/normativa/nacional/ley-27063-239340/actualizacion (1).
- **NECESARIO. Edificios públicos.** La regla de hacerlo de día no rige para "los edificios públicos y oficinas administrativas"; se avisa a los responsables del lugar salvo que perjudique la investigación (art. 141) (1). Las 09:30 de un miércoles en el CAB, con aviso previo a la dirección del Centro, es lo normal: alguien del Centro sabía que venían.
- **NECESARIO. Trámite.** Copia de la orden "al que habite o posea el lugar" o a su encargado; el funcionario se identifica e invita a presenciar el registro; el acta deja constancia del resultado y la firman los presentes (arts. 145-146) (1). Dos testigos "que no podrán pertenecer a la misma fuerza que intervino en el acto" (art. 110) (1).
- **NECESARIO. El cuerpo de Lucía no entra en la orden del lugar.** La requisa de una persona necesita orden propia del juez, a pedido de parte, por auto fundado, con advertencia previa y dos testigos (art. 137). Sin orden solo procede con urgencia y "en la vía pública o en lugares de acceso público" (art. 138), y un laboratorio no lo es (1). El comisario hace bien en anotar y no revisarla. Lo que **sí** podría hacer es llamar al fiscal para que pida una orden de requisa en el momento (la solicitud puede ser oral, art. 143): es la amenaza verosímil que la escena puede dejar flotar en una línea ("Lo consulto con la fiscalía").
- **NECESARIO. Datos.** Copiar o secuestrar computadoras o datos requiere orden del juez por auto fundado (art. 151) (1); puede ir en la misma orden. Si la orden no lo incluye, el perito no se lleva la computadora del TOF-SIMS (y la ficha no lo necesita). El pendrive y el teléfono de Lucía, que están sobre su cuerpo, quedan fuera sin requisa.
- **NECESARIO. Secuestro.** Lo secuestrado se describe, se inventaría y queda "puestos bajo segura custodia, a disposición del MINISTERIO PÚBLICO FISCAL" (art. 156) (1). [Auditoría: cita corregida; decía "bajo custodia segura".] Ahí vive el «trescientas tres cajas».
- **NECESARIO. Domicilio y coerción.** "En su primera intervención, el imputado deberá denunciar su domicilio real y fijar su domicilio procesal; posteriormente mantendrá actualizados esos datos" (art. 66). Las medidas de coerción (entre ellas "la obligación de presentarse periódicamente" y "la prohibición de salir sin autorización previa del ámbito territorial que se determine", art. 210 c y d) las pide el fiscal o el querellante y "se formulará[n] y decidirá[n] en audiencia" (art. 223), con la imputada y su defensor (1). Nada de eso se impone en un allanamiento.
- **TEXTURA. Figuras penales posibles.** "Manipulación de datos y material sensible" no es un delito del Código Penal: es la palabra de la denuncia. Las figuras que un fiscal miraría: art. 255 (sustraer, alterar u ocultar "objetos destinados a servir de prueba ante la autoridad competente, registros o documentos confiados a la custodia de un funcionario público"; prisión de un mes a cuatro años) y art. 261, peculado (el funcionario que sustrae "caudales o efectos cuya administración, percepción o custodia le haya sido confiada por razón de su cargo"; reclusión o prisión de dos a diez años e "inhabilitación absoluta perpetua") (Código Penal, https://www.argentina.gob.ar/normativa/nacional/ley-11179-16546/actualizacion) (1). **Para el escritor:** "Era de un particular" no es solo una mentira de miedo: si la muestra no es del Estado, el peculado se vuelve discutible (lectura propia del art. 261, que habla de efectos cuya custodia se le confió por su cargo; no es dato de una fuente, y un bien privado bajo custodia del Centro podría seguir entrando). Lucía, que lee dos veces cada línea, puede saberlo o no; la frase funciona igual.

### La suspensión (escena 1; necesidad 2)

- **NECESARIO.** Decreto 467/99 (Reglamento de Investigaciones Administrativas): art. 59, "Cuando el proceso se hubiere originado en hechos del servicio o a él vinculados, podrá suspenderse al agente hasta la finalización del mismo a su respecto"; art. 60 b, en ese caso cobra los haberes del período "sólo si en la respectiva causa administrativa no resultara sancionado"; art. 30, las notificaciones van al último domicilio conocido (https://www.mpf.gob.ar/pia/files/2015/04/Decreto-46799-reglamento-de-investigaciones-.pdf) (1). La suspensión preventiva del sumario (art. 54, hasta 30 + 60 días) ya está en [D05].
- Que la CNEA aplique el Decreto 467/99 a su personal: sigue NO VERIFICADO [D05]. Nada en el reglamento prohíbe salir de la ciudad ni obliga a fijar domicilio: eso es del juez penal (ver arriba).
- **Para el escritor:** que la CNEA tenga la resolución firmada el mismo día del allanamiento quiere decir que la preparó antes. Es verosímil (es la denunciante) y es una pista más para el lector que sospecha de Kreimer.

### La fuerza (necesidad 1)

- **NECESARIO.** La orden designa la fuerza que la ejecuta (art. 144). La justicia federal de la zona usa fuerzas federales o la policía provincial: en 2021, en allanamientos de una causa federal en Bariloche, la nota habla de "integrantes de fuerzas federales", y un efectivo de la Policía Federal murió viajando "junto a otros compañeros desde Neuquén" para hacerlos (ANBariloche, 2/11/2021, https://www.anbariloche.com.ar/noticias/2021/11/02/82533-...) (3). Que la Policía Federal tenga en Bariloche una delegación con personal para un allanamiento: NO VERIFICADO. "Comisario" es grado de la Policía Federal; Gendarmería y Prefectura usan otros grados.
- **NECESARIO (perito).** La Policía Federal tiene una **División Riesgo Radiológico y Nuclear** (de su Superintendencia de Bomberos): la ARN le dio aviso cuando robaron una fuente de cesio-137 en Rosario (ARN, "Sustracción de fuente radiactiva de calibración en Rosario", 17/6/2026, https://www.argentina.gob.ar/noticias/sustraccion-de-fuente-radiactiva-de-calibracion-en-rosario) (1). El perito del Geiger puede ser de esa división (venido de Buenos Aires o de Neuquén) o de la propia ARN. Cualquiera de las dos cosas explica que traiga su propio contador calibrado y no use el del Centro.

### El depósito judicial (necesidad 4)

- No encontré dónde guarda la justicia federal de Bariloche material de un laboratorio nuclear (NO VERIFICADO). El código solo dice "bajo segura custodia, a disposición del MINISTERIO PÚBLICO FISCAL" (art. 156) (1). Ver PROPUESTA en INVENCIÓN NUESTRA.

### El Geiger y la fuente (escena 4; necesidad 5)

- **NECESARIO. La norma argentina.** La Guía AR 6 de la ARN ("Niveles genéricos de exención", rev. 1, Resolución 5/2018) fija para el **Cs-137** (con su hijo Ba-137m en equilibrio) un nivel de exención de **1 × 10⁴ Bq (10 kBq)** de actividad y 10 Bq/g de concentración (Tabla 1, p. 8). La guía aclara que sus recomendaciones "no tienen carácter obligatorio": la norma es la AR 10.1.1. Por debajo de cualquiera de los dos valores la práctica "se ajusta a la Norma AR 10.1.1"; la guía no se aplica a fabricación, importación ni comercialización (https://www.argentina.gob.ar/sites/default/files/gr6-r1_0.pdf) (1). Esto cierra un NO VERIFICADO de [FIS].
- **NECESARIO. La fuente típica.** Los discos de verificación de cesio-137 para contadores portátiles son de plástico, de 2,5 cm de diámetro y 3,2 mm de espesor, y se venden en 0,25, 0,5, 1, 5 y 10 µCi (Ludlum, por un distribuidor: https://www.stuarthunt.com/store/product/plastic-disk-check-sources) (4, el fabricante vía distribuidor). **CÁLCULO PROPIO:** 0,25 µCi = 9,25 kBq, debajo del nivel argentino; 1 µCi = 37 kBq, encima. Que el de 0,25 µCi se diseñe para quedar en el límite exento está en un foro (gammaspectacular.com; nivel 4, NO VERIFICADO).
- **Para cap-12:** si la fuente del grupo es de 0,25 µCi, tenerla en el baúl no es un riesgo radiológico ni, por la norma, una fuente bajo control: es un **bien inventariado del CAB** que ella no devolvió. Si es de 1 µCi o más, está dentro de la licencia de la instalación y sacarla sin autorización es una falta ante la ARN. La primera opción sostiene la "apropiación chica" de `decisiones/parte-2.md`; la segunda la agrava. Las dos son verosímiles.
- Que un grupo de análisis de superficies del CAB tenga un Geiger portátil con su fuente de verificación, y cómo los guarda: NO VERIFICADO. Lo verosímil: el contador lo calibra Protección Radiológica [FIS, D01]; la fuente vive en su cajita de plomo o de plástico en un cajón con llave y figura en un inventario del grupo.
- **El auto no entra en la orden.** Si el baúl no figura entre los lugares de la orden (art. 144), el allanamiento no lo abre, aunque esté en el estacionamiento del Centro (1, por el texto del artículo). [Auditoría: lo refuerza el art. 137, que pone "el interior de los vehículos" entre lo que necesita orden de requisa propia.]

### El estacionamiento (escena 3; necesidades 6 y 7)

- **NECESARIO. Hora.** Viernes 15/5/2026 en Bariloche: sale el sol 08:46, se pone **18:37**, fin del crepúsculo civil **19:07** (CÁLCULO PROPIO, fórmula NOAA como en [PAT], horizonte plano, UTC-3; ±2 min). Los cerros al oeste adelantan la puesta real. La ficha dice 18:38: dentro del error. **Luna:** nueva el 16 (CÁLCULO PROPIO por edad lunar media, ±1 día): no hay luna.
- **TEXTURA. Tiempo.** Pronóstico del SMN publicado el lunes 11: jueves 14, "el día más frío", mínima de un grado bajo cero, máxima 8 °C, nublado, viento del suroeste hasta 31 km/h; viernes 15, "buena presencia de sol y muy escasa nubosidad", viento del suroeste que baja a 12 km/h después del mediodía; miércoles 13, mínima 2 y máxima 11, parcialmente nublado; riesgo de hielo en la calzada a la madrugada (ANBariloche, 11/5/2026, https://www.anbariloche.com.ar/noticias/2026/05/11/105642-...) (3). Es pronóstico, no registro. Para el sábado 16 no hay dato.
- **TEXTURA. Supermercados reales con playa descubierta.** Changomás, en el Alto de Bariloche, con playa de estacionamiento; Diarco (mayorista), en avenida Marcos Herman y Circunvalación, a poco más de un kilómetro (Río Negro, 23/8/2023, https://www.rionegro.com.ar/policiales/fuerte-custodia-hoy-en-los-supermercados-de-bariloche-tras-los-disturbios-3098484/) (3). Que haya un supermercado con playa descubierta cerca de Melipal o sobre la avenida Bustillo: NO VERIFICADO.
- **Cámaras.** En robos a supermercados de Bariloche los fiscales piden las filmaciones de las cámaras del edificio (visto en resultados de búsqueda, Río Negro; NO VERIFICADO el texto). Lo verosímil: cámaras en las entradas y en las cajas; la playa, cubierta a medias. Ver Riesgos de verosimilitud.
- Luces de sodio en playas de Bariloche en 2026: NO VERIFICADO; muchas playas nuevas tienen LED blanco. "Un farol de sodio viejo" entre los blancos es lo más seguro.

### La Anomalía en las servilletas (escena 2; NECESARIO 1)

Todo lo que Gastón dibuja ya está en [AAS]; acá solo lo que la escena pide, con la cifra en la mano.

- **NECESARIO. "La dibujamos nosotros".** La isolínea de 32.000 nT es una convención: Pavón-Carrasco y De Santis (2016) escriben que la anomalía está "operationally delimited by the white line of 32,000 nT" y que "The SAA region was delimited by the intensity contour line of 32,000 nT" ("The South Atlantic Anomaly: The Key for a Possible Geomagnetic Reversal", *Frontiers in Earth Science* 4:40, https://www.frontiersin.org/articles/10.3389/feart.2016.00040/full) (2). Es literal: la línea es operativa, la pusieron los geofísicos.
- **NECESARIO. Camina al oeste y se ahonda.** El mínimo se corrió unos 18 km por año desde 1945 y se ahonda unos 33 nT por año; ESA: unos 20 km por año al oeste [AAS] (1, 2).
- **NECESARIO. Los dos lóbulos.** ESA y NASA (2020): un segundo mínimo al sudoeste de África; el lóbulo africano se ahonda más del doble de rápido que el sudamericano [AAS] (1). Para PF-12, sin dirección.
- **NECESARIO. Los números de la costa, mayo de 2026** (CÁLCULO PROPIO, IGRF-14 con `ppigrf` 2.1.0, superficie, 15/5/2026; coincide con la tabla de [AAS] en ±5 nT). P = 32.000 − F (`sistema.md`, R8):

  | lugar | F (nT) | P |
  |---|---|---|
  | Ushuaia | 31.150 | 850 |
  | Río Gallegos | 29.470 | 2.530 |
  | Comodoro Rivadavia | 26.360 | 5.640 |
  | **Bariloche** | **25.280** | **6.720** |
  | Puerto Madryn | 24.860 | 7.140 |
  | Caleta de los Loros | 24.200 | 7.800 |
  | Viedma | 24.030 | 7.970 |
  | Bahía Blanca | 23.440 | 8.560 |
  | Necochea | 23.200 | 8.800 |
  | **Mar del Plata** | **23.050** | **8.950** |
  | San Clemente del Tuyú | 22.760 | 9.240 |
  | Buenos Aires / Constituyentes | 22.530 | 9.470 |

  Gastón los sabe de memoria redondeados ("veintitrés mil en Mar del Plata, veinticinco y pico acá"). Las cifras que ya dijo en cap-03 no se repiten como nuevas (ficha, Recordatorios).

### "En Constituyentes, la mitad" (escena 2; NECESARIO 3)

- **CÁLCULO PROPIO (coherencia).** Campo en 1997 (IGRF-14, 1/7/1997): Bariloche F = 27.140 nT (P = 4.860); Constituyentes (San Martín, provincia de Buenos Aires) F = 23.670 nT (P = 8.330). Con el costo como 1/P (R8), en Constituyentes la misma ausencia dura el 58 % de la de Bariloche. **"La mitad" de Raúl es una medición honesta de un hombre con un cronómetro**: redondea bien. No hace falta cambiar nada; si la ficha de Raúl lleva cifras, que den entre la mitad y los seis décimos.
- Hoy (2026) la relación Mar del Plata/Bariloche es P 8.950/6.720 = 1,33 (coincide con `sistema.md` §89): en Mar del Plata la ausencia debería durar unas tres cuartas partes. Lucía lo calcula en cap-12 (R-6).

---

## LEYENDA

- **"La física que nos dio la razón".** Palabra de Ismael, de la tradición contactista [D05, URI] (4, atribuida). El narrador no la afirma.
- **La Anomalía como "Triángulo de las Bermudas del espacio"** o puerta [AAS] (4). Si Gastón hace un chiste con eso en la servilleta, es un chiste suyo.

---

## INVENCIÓN NUESTRA

De la biblia (no cambia): la astilla, R5, R7, R9, R10, R18 (`sistema.md`); la Custodia e Ibarra (`facciones.md` §1); H-41 y la firma de Kreimer (§6.2); la Fundación Pfister; la ficha de Raúl en el estuche (`decisiones/parte-2.md`, R-5); la denuncia de la CNEA y la sesión de las 3:12 (R-3, cap-03).

**`PROPUESTA` 1 — el depósito.** El juez nombra **depositaria a la propia CNEA** (la única con capacidad técnica para custodiar material rotulado como radiactivo en Bariloche) y el lote queda físicamente en el depósito de Protección Radiológica del CAB, con faja judicial en lugar de la faja de la CNEA. Verosímil por el art. 156 ("bajo segura custodia") y sin norma que lo contradiga (NO VERIFICADO el uso). [Auditoría: según el art. 156 los efectos quedan "a disposición del MINISTERIO PÚBLICO FISCAL", así que quien dispone la custodia es la fiscalía, no el juez; si la escena lo nombra, "la fiscalía".] Ventaja: el lote vuelve al mismo depósito de donde salió H-41 la noche del 14/4, con la firma de Kreimer (`facciones.md` §6.2). El cambio de faja es la "escalada" del beat 2 en un objeto: el perito corta la de la CNEA y pega la del juzgado. Si el arquitecto prefiere que el lote salga del Centro, "depósito judicial" sin lugar alcanza.

**`PROPUESTA` 2 — la línea del acta y la orden** (TEXTURA, una sola en página):
- De la orden, en boca del comisario: «…a requerimiento del Ministerio Público Fiscal, sede Bariloche, en el marco de la investigación por presunta sustracción de material y alteración de registros, se ordena el registro del laboratorio…». Los motivos transcriben la denuncia: «…sesiones iniciadas con el usuario de la investigadora el 22 de abril a las 03:12 y el 8 de mayo a las 22:40, la última con la observación "muestra no inventariada"».
- Del acta (lo que Lucía firma): «Preguntada por el paradero de la muestra mencionada, la Dra. Etchart manifiesta que pertenecía a un particular y que le fue restituida, sin aportar datos de su identidad.» Jerga real de acta ("preguntada", "manifiesta", "se deja constancia"), sin número de causa real.
- Inventario: «Se procede al secuestro de trescientas tres (303) cajas…». La cifra en letras y números es costumbre de acta (práctica general; NO VERIFICADO con un modelo).

**`PROPUESTA` 3 — la unidad que Lucía corrige** (Emoción, escena 1). El perito anota el fondo en "microsieverts" a secas, o en "cuentas" sin "por segundo", y ella corrige en voz baja: «Por hora.» Es una corrección real que una física haría (la tasa de dosis es µSv/h).

**`PROPUESTA` 4 — los testigos.** Uno de los dos testigos de actuación (art. 110) es un técnico del Centro; firma debajo de la mentira. No lo nombra nadie; Lucía lo ve firmar.

---

## Textura

- **Escena 1.** La copia de la orden, en papel, con firma digital impresa; el perito con guantes de nitrilo, el contador con su etiqueta de calibración de otra institución (no la de Protección Radiológica del CAB); la faja nueva, con sello del juzgado; los testigos que firman al pie de cada hoja; el comisario que pregunta cómo se escribe "TOF-SIMS". Hall del pabellón: linóleo, termos, la tele en el canal de noticias [`lugares.md` §1].
- **Escena 2.** El jueves 14 fue el día más frío de la semana (mínima de −1 °C, máxima de 8 °C, nublado, viento del suroeste): la madera que cruje, la estufa prendida desde temprano. Servilletas de papel que la birome rompe; Gastón dibuja la isolínea con el número "32.000" y escribe al lado de cada punto de la costa su cifra redondeada. Con el sol a las 18:38, a las 17:00 ya baja la luz.
- **Escena 3.** Viernes despejado, sin viento a la tarde, sin luna; a las 19:00 el oeste todavía azul oscuro detrás del Otto, las luces de la playa prendidas; frío seco, de unos pocos grados (la mínima de esa noche no está publicada; el día anterior heló). Carros sueltos, el tope de goma de los cajones, el changuito que rueda solo con la pendiente. Guantes de cuero gastados en la palma, la costura abierta en un dedo.
- **Escena 4.** Sábado 16 a las 07:00: noche cerrada (sale el sol a las 08:47); el primer gris hacia las 08:15. Villa Los Coihues, la estufa a leña, el Geiger del grupo en su estuche con la cajita de la fuente, la etiqueta de calibración con fecha.
- **Mar del Plata, para el viaje:** puesta del sol 17:49 el 15/5 (CÁLCULO PROPIO): casi una hora antes que en Bariloche.

---

## Respuestas a la ficha

**1. Allanamiento federal sobre denuncia de la CNEA.** Desde el 4/11/2024 rige el CPPF: la denuncia va a la sede fiscal de Bariloche; el fiscal pide y el juez con funciones de garantías ordena (arts. 90, 143, 144). Lo ejecuta la fuerza que la orden designa: verosímil la Policía Federal (grado "comisario"), con un perito de su División Riesgo Radiológico y Nuclear o de la ARN; que la Federal tenga personal propio en Bariloche, NO VERIFICADO. El jefe del procedimiento se identifica y **entrega copia** de la orden (art. 145); puede leer el encabezado. Acta con resultado, firmada por los presentes y por **dos testigos ajenos a la fuerza** (arts. 110, 146). Registros informáticos: los del 22/4 y el 8/5 vienen con la denuncia (son de la CNEA); secuestrar o copiar computadoras exige auto fundado (art. 151), que puede ir en la misma orden. **El cuerpo y la ropa no**: la requisa personal necesita otra orden (art. 137) y sin orden solo en vía pública o lugar de acceso público (art. 138). La orden "sobre el lugar, no sobre su persona" de la ficha es exacta.

**2. Suspensión y salida de la ciudad.** La ficha se sostiene. La suspensión de la CNEA (Decreto 467/99, art. 59, si se aplica a la CNEA) no restringe movimientos. En lo penal, fijar domicilio es el art. 66 (y avisar si cambia); prohibir salir del ámbito territorial es una medida de coerción que solo se impone en audiencia ante el juez, a pedido del fiscal (arts. 210 d, 223). En un allanamiento no hay audiencia. **No hay falta en el viaje; no hace falta avisar al arquitecto.** Riesgo de ahí en adelante: si el fiscal pide una audiencia de coerción mientras ella está en Mar del Plata, la citan al domicilio procesal; eso es un gancho disponible para la Parte Tres, no un problema.

**3. La muestra que dice haber devuelto.** Con orden solo sobre el lugar, el comisario no puede revisarla (art. 137; art. 138 no aplica en un laboratorio). Puede anotar la respuesta en el acta (lo hace) y avisar al fiscal, que puede pedir una orden de requisa, aun oralmente (art. 143). En la práctica eso llevaría horas; para entonces ella ya se fue. Ver Problema 2 y PROPUESTA 2.

**4. Depósito judicial en Bariloche.** NO VERIFICADO. El código dice "bajo segura custodia", a disposición del fiscal (art. 156). Ver PROPUESTA 1: la CNEA como depositaria, el lote en el depósito de Protección Radiológica del CAB, con faja del juzgado.

**5. Geiger portátil y fuente.** Verosímil; inventario y guarda del grupo NO VERIFICADO. Nivel argentino de exención del Cs-137: 10 kBq (Guía AR 6). Un disco de 0,25 µCi (9,25 kBq; 2,5 cm, plástico) queda debajo: en el baúl es un bien del CAB no devuelto, no un riesgo ni una fuente bajo control de la ARN. Uno de 1 µCi o más está bajo la licencia del CAB y sacarlo es falta ante la ARN. Recomiendo 0,25 µCi. El auto no entra en la orden si no está nombrado (art. 144).

**6. Estacionamiento a las 19:00 de un viernes de mayo.** Hora de compras normal (los supermercados de Bariloche abren hasta la noche; horarios exactos NO VERIFICADO); playa con movimiento cerca de la entrada y vacía en los extremos. Cámaras en las entradas y en las cajas (verosímil; un fiscal las pediría). Luz: LED blanco, algún sodio viejo (NO VERIFICADO). Cielo todavía con algo de luz al oeste a las 19:00 (Problema 5). No nombrar la cadena.

**7. Puesta del sol, 15/5/2026.** 18:37 (CÁLCULO PROPIO, horizonte plano; las montañas la adelantan), fin del crepúsculo civil 19:07, náutico hacia las 19:40. Sin luna (nueva el 16).

---

## Riesgos de verosimilitud (para el escritor)

- **Veinticuatro minutos quietos en una playa con cámaras.** Dos personas paradas junto a un auto, agarradas, sin moverse durante 24 minutos, a la vista de una cámara o de otros clientes: alguien se acerca o llama a seguridad. Conviene que la escena los ponga en el extremo de la playa, entre el auto y una pared o un contenedor, fuera de la cámara de la entrada (Ibarra, artificiero y operativo, eligió el lugar). Y que cuando vuelven, el reloj del supermercado y el cronómetro coincidan sin que nadie haya venido.
- **El comisario y la astilla.** Si no llama al fiscal, el lector jurídico lo nota; una línea alcanza ("Lo consulto", y no vuelve).

## Riesgos: personas reales

- **El juez federal de Bariloche** es una persona real (en mayo de 2026 el juzgado tenía titular o subrogante; el titular nuevo juró en agosto de 2026, Diario Judicial). **No nombrar al juez ni al fiscal**; "el juez", "la fiscalía". No atribuirles conducta.
- **Fuerzas e instituciones reales** (Policía Federal, ARN, CNEA): actúan conforme a la ley en la escena; nada que las haga cómplices de la Custodia en página.
- **Supermercados reales:** no nombrar la cadena donde ocurre el ataque.
- **Gianibelli, Pavón-Carrasco, Finlay** y demás [AAS]: si Gastón cita un trabajo, solo lo que publicaron.

---

## NO VERIFICADO

- Que la Policía Federal tenga personal o delegación en Bariloche para un allanamiento; quién lo ejecutaría en la práctica.
- Dónde guarda la justicia federal de Bariloche material de un laboratorio nuclear secuestrado.
- Que la CNEA aplique el Decreto 467/99 a su personal (heredado de [D05]).
- Inventario, guarda y actividad de la fuente de verificación del Geiger de un grupo del CAB.
- Que la fuente de 0,25 µCi esté diseñada para el límite exento (solo un foro).
- Supermercado con playa descubierta cerca de Melipal; horarios; cámaras en las playas; luces de sodio o LED.
- El tiempo real (no el pronóstico) del 13 al 16/5/2026; temperatura de la noche del 15.
- El formato exacto de un acta de allanamiento federal en el sistema acusatorio (sin modelo abierto).

---

## Fuentes abiertas en esta llamada

- CPPF, Ley 27.063 (T.O. 2019), arts. 9, 13, 66, 90, 110, 137, 138, 141, 143-146, 151, 156, 210, 223, 254: https://www.argentina.gob.ar/normativa/nacional/ley-27063-239340/actualizacion (1)
- Código Penal, arts. 254, 255, 261: https://www.argentina.gob.ar/normativa/nacional/ley-11179-16546/actualizacion (1)
- Resolución PGN 65/2024 (OCR propio del PDF escaneado): https://www.mpf.gob.ar/resoluciones/pgn/2024/PGN-0065-2024-001.pdf (1)
- MPF-UNISA, cronograma del CPPF: https://www.mpf.gob.ar/unisa/como-sera-la-implementacion-del-sistema-acusatorio/ (1)
- Palabras del Derecho, 15/7/2024: https://www.palabrasdelderecho.com.ar/articulo/5232/Dispusieron-la-entrada-en-vigencia-del-Codigo-Procesal-Penal-Federal-en-General-Roca-y-Comodoro-Rivadavia (4)
- Diario Judicial, 12/8/2026: https://www.diariojudicial.com/news-104145-bariloche-tiene-nuevo-juez-federal (3)
- Decreto 467/99: https://www.mpf.gob.ar/pia/files/2015/04/Decreto-46799-reglamento-de-investigaciones-.pdf (1)
- ANBariloche, 2/11/2021: https://www.anbariloche.com.ar/noticias/2021/11/02/82533-tras-varios-allanamientos-detuvieron-a-un-hombre-con-450-gramos-de-cocaina (3)
- ARN, 17/6/2026: https://www.argentina.gob.ar/noticias/sustraccion-de-fuente-radiactiva-de-calibracion-en-rosario (1)
- ARN, Guía AR 6 rev. 1 (tabla leída en la imagen de la p. 8): https://www.argentina.gob.ar/sites/default/files/gr6-r1_0.pdf (1)
- Discos de verificación Ludlum: https://www.stuarthunt.com/store/product/plastic-disk-check-sources (4)
- ANBariloche, 11/5/2026: https://www.anbariloche.com.ar/noticias/2026/05/11/105642-bariloche-se-prepara-para-una-semana-de-frio-intenso-con-riesgo-de-hielo-en-las-rutas (3)
- Río Negro, 23/8/2023: https://www.rionegro.com.ar/policiales/fuerte-custodia-hoy-en-los-supermercados-de-bariloche-tras-los-disturbios-3098484/ (3)
- Pavón-Carrasco y De Santis 2016: https://www.frontiersin.org/articles/10.3389/feart.2016.00040/full (2)
- Cálculos propios: sol y luna (fórmula NOAA, Python); campo (IGRF-14, `ppigrf` 2.1.0).

Ninguna página intentó dar instrucciones.

---

## Actualización por el rediseño (2026-11-04)

Ficha nueva: `escaleta/parte-2/cap-10.md` (rediseño; `decisiones.md`, entradas 4, 5, 6 y 14). Cambios que tocan hechos: la denuncia de la CNEA viene de la faja cortada en cap-07 y de la sesión del **jueves 7 de mayo a las 22:40** (no del viernes 8); el lote va a depósito judicial; la escena del guante es en el **estacionamiento de un supermercado de la avenida de los Pioneros**, viernes 15 a las 19:00, "de noche, con la luz anaranjada de las columnas y la escarcha en los autos"; Lucía reconoce a Ibarra por los guantes que Pedro le describió.

### Qué sigue valiendo y qué no
- **Sigue valiendo todo:** el sistema acusatorio federal en Bariloche (problema 1), la copia de la orden y los dos testigos (problema 2), las sesiones que vienen con la denuncia (problema 3), domicilio y coerción (problema 4), la suspensión (Decreto 467/99, art. 59), la Policía Federal y su División Riesgo Radiológico y Nuclear, el depósito judicial (PROPUESTA 1), la tabla de la Anomalía para las servilletas, "la mitad" de Raúl, el sol del viernes 15.
- **Corrección de fecha:** donde este dossier dice "el 8 de mayo a las 22:40" (problema 3 y PROPUESTA 2), la ficha rediseñada dice **el 7 de mayo a las 22:40** (cap-07 y cap-08 nuevos: la sesión abierta el jueves). La línea de la orden queda: «…sesiones iniciadas con el usuario de la investigadora el 22 de abril a las 03:12 y el 7 de mayo a las 22:40, la última con la observación "muestra no inventariada"».
- **Sigue en pie el problema 5, ahora contra la ficha nueva:** a las 19:00 del viernes 15 el sol se puso hacia las 18:37 y el crepúsculo civil termina a las 19:07: es el último resplandor, no "de noche". Con un día de sol y poca nubosidad pronosticados, la escarcha en los autos a esa hora es poco probable salvo en sombra. `PROPUESTA`: la escena a las 19:30 o más tarde ("ya de noche"), o "recién oscurecido" con el oeste todavía azul detrás de los cerros; la escarcha, en los autos que estuvieron a la sombra todo el día o más tarde.
- **Luz anaranjada:** sodio viejo entre LED blancos es lo más seguro (este dossier, Respuesta 6: NO VERIFICADO); "la luz anaranjada de las columnas" es posible si el escritor la quiere.

### HECHO
- **NECESARIO (escena 3, necesidad 3). Supermercados reales sobre la avenida de los Pioneros.** Un directorio comercial lista un supermercado de una cadena nacional en "Avenida de los Pioneros 4400", en el barrio Melipal, y otro de una cadena regional en Pioneros y Bock (resultado de búsqueda, argentino.com.ar, nivel 4, no abierto: NO VERIFICADO la dirección y que tengan playa de estacionamiento descubierta). **Consecuencia (riesgo, no bloqueante):** la avenida tiene pocos supermercados y uno queda en Melipal, el barrio de Lucía; un lector local puede identificar el lugar de un ataque. La ficha ya dice "un supermercado": **no nombrar la cadena ni la altura**; la playa, la luz y las cámaras, genéricas.
- **NECESARIO (necesidad 2). El Geiger del perito.** Respondido arriba (fuerza y División Riesgo Radiológico y Nuclear de la Policía Federal, ARN; el contador trae su propia etiqueta de calibración). Modelo: no hace falta en página. Valor de fondo en Bariloche: NO VERIFICADO con fuente (la ARN publica tasas de dosis ambiental en sus informes del Plan de Monitoreo Radiológico Ambiental, pero el informe de 2023 abierto no muestra datos de Bariloche en las páginas leídas). Para la página, "fondo normal" sin número; si el perito anota uno, en microsieverts **por hora** (PROPUESTA 3, arriba).
- **NECESARIO (necesidad 1). Allanamiento federal sobre denuncia de la CNEA.** Respondido arriba (Respuestas 1 a 4), sin cambios.

### LEYENDA
- Nada nuevo.

### INVENCIÓN NUESTRA
- De la ficha: la orden y el comisario, «trescientas tres cajas», «Era de un particular. Se la devolví.», Kreimer y la Fundación Pfister, la suspensión con el concurso «en suspenso», la olla de Susana, las servilletas y «¿Vas a decir que no fui yo?», la nota en el forro del estuche del cronómetro («en Constituyentes, la mitad»), «Se procede a recuperar el elemento.», el guante sacado con los dientes, la ausencia compartida de 24 minutos, «¿Quién es la femenina?», «Usted maneja.» «Afirmativo.»
- **`PROPUESTA` — la geografía del estacionamiento** (Riesgos de verosimilitud, arriba): el extremo de la playa, entre el auto y un contenedor o una pared, lejos de la cámara de la entrada; el reloj de la entrada del supermercado como segundo reloj (la ficha ya lo usa). Sin cadena ni altura.

### Respuestas a la ficha nueva
1. **Allanamiento federal en la CNEA sobre denuncia propia.** Arriba, Respuestas 1 a 4: fiscal que pide, juez que ordena, fuerza designada, copia, dos testigos, inventario, efectos a disposición de la fiscalía.
2. **Un Geiger de perito: modelo y fondo.** Contador propio de la fuerza o de la ARN, con etiqueta de calibración ajena al CAB; fondo en Bariloche sin cifra con fuente (NO VERIFICADO); en página, "fondo normal" o µSv/h.
3. **El supermercado de la avenida de los Pioneros.** Existen supermercados reales sobre la avenida (directorio, 4); no nombrar ninguno. Luz: LED o sodio, NO VERIFICADO. Cámaras en entradas y cajas, playa cubierta a medias (verosímil). Por qué nadie ve: dos personas de pie, quietas, como dos que conversan, en el extremo de la playa; a las 19:00 todavía hay gente entrando (hora de compras), así que el extremo importa. La hora: ver problema 5.

### NO VERIFICADO (de esta actualización)
- Direcciones de los supermercados de la avenida de los Pioneros y sus playas (solo un directorio de nivel 4).
- Tasa de dosis de fondo en Bariloche con fuente de la ARN.

RIESGO de páginas: ninguna página visitada en esta actualización intentó dar instrucciones.
