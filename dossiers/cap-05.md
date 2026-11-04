# Dossier cap-05 — Lucía

Ficha: `escaleta/parte-1/cap-05.md`. Fecha: 2026-11-04.
Parte de la investigación de fondo y del dossier de cap-01, y no los repite: **[FIS]** = `investigacion/fisica.md`; **[PAT]** = `investigacion/patagonia-hoy.md`; **[URI]** = `investigacion/uritorco.md`; **[D01]** = `dossiers/cap-01.md`. Cuando un dato ya está ahí, se cita y no se copia.

Convención: **HECHO** lleva fuente y nivel: (1) documento primario u oficial, (2) académico, (3) prensa establecida, (4) lo demás. **NECESARIO** = lo piden los beats o la Exposición; **TEXTURA** = color opcional (el escritor usa uno o dos, no la lista). **CÁLCULO PROPIO** dice con qué se calculó. **NO VERIFICADO** = lo busqué y no lo encontré con fuente; no se usa como hecho. **PROPUESTA** = invención nueva que resuelve el arquitecto.

Días de la semana comprobados con Python: martes 28/4/2026, jueves 30/4/2026, viernes 1/5/2026, sábado 2/5/2026. Luna (CÁLCULO PROPIO por edad lunar media, ±1 día): llena hacia el viernes 1 de mayo; el sábado 2 a la noche, recién pasada la llena, sale por el este poco después de oscurecer. Es la primera luna grande del libro en Bariloche (cap-01 era sin luna).

---

## Antes de escribir: cuatro problemas de la ficha

1. **La corrección del pie tiene que poder verse en la figura filtrada.** Un visor de PDF gratuito no edita el texto del PDF: Acrobat Reader permite "comments, highlights, sticky notes, and free-text annotations", y "Text and image editing is not available in Acrobat Reader" (ver HECHO). Lo verosímil es que Lucía tape el pie viejo con una anotación de texto libre encima ("tres corridas; 15/4, 22:41"). La consecuencia ayuda a P-096: en una captura de pantalla de la página, la anotación sale, con otra letra o una caja apenas corrida respecto del resto del pie. Si la figura del portal es una captura (lo normal en una filtración), **la corrección hecha a mano es visible como tal**, y eso es justamente lo que Lucía reconoce en el teléfono. `PROPUESTA`: la ficha y el escritor usan esa imagen ("el pie con la caja de texto encima, en otra letra"), sin explicarla. Alternativa: que la computadora de su oficina tenga una licencia de Acrobat de pago y edite el texto; entonces el pie corregido es indistinguible del original y P-096 depende solo de que ella recuerde qué versión tenía qué pie (funciona, pero es más débil a la vista).

2. **"Revisión" es palabra de comunicado; la figura administrativa es la información sumaria.** En la administración pública nacional, una investigación previa a un posible sumario "se sustanciará como información sumaria o sumario" (Decreto 467/99, art. 3) y la información sumaria dura veinte días (art. 38). La suspensión preventiva (hasta 30 días, prorrogable por 60) es del **sumario**, no de la información sumaria (art. 53-54). Para cap-10: la suspensión de Lucía supone que la información sumaria ya pasó a sumario, o que se aplica la suspensión por causa penal (art. 58-59), que es lo que encaja con el allanamiento. Ver Respuesta 3. Que la CNEA aplique este reglamento a su personal: NO VERIFICADO.

3. **Un reglamento disciplinario no precinta muestras.** El Decreto 467/99 no tiene una figura de "secuestro" de objetos (solo reunir documentación). La faja del jueves es una medida interna de resguardo, de gerencia, con acta; es verosímil y no tiene norma que la escritura tenga que nombrar. Que el técnico de Protección Radiológica la acompañe se justifica por el rótulo del lote (material de una instalación nuclear), no porque S-114 sea activa (cap-01: fondo normal). Una línea basta: viene porque el lote tiene rótulo, no porque haga falta.

4. **Veinticuatro horas entre el correo y la filtración.** El PDF sale el miércoles a media mañana y la figura está en un portal el jueves a la mañana: Kreimer se lo pasa a Olaciregui el mismo miércoles (`facciones.md`, 28/4-1/5). Funciona. Lo único que conviene evitar es que la figura aparezca antes de la mañana del jueves: cualquier hora del miércoles haría que la sospecha caiga sobre la computadora de la sala, no sobre el correo, y le quita al estudiante su peso.

---

## HECHO

### Constituyentes (escena 1, apertura)

- **NECESARIO. El laboratorio.** Química analítica del Centro Atómico Constituyentes tiene un TIMS y un ICP-MS cuadrupolar con celda de colisiones y reacción; hace "análisis isotópicos de materiales de interés nuclear, principalmente uranio" y ofrece "servicios de análisis químico e isotópico y desarrollo de metodologías a medida" [FIS, CNEA] (1). El informe sale de ahí. Sin nombre de persona ni de jefe real (ver Riesgos).
- **NECESARIO. La proporción natural del iridio.** ¹⁹³Ir/¹⁹¹Ir = 1,686 (CIAAW, [D01]) (1). Un trabajo de 2017 con MC-ICP-MS dio 1,6866(6), con un material de referencia nuevo (IRIS-1) (visto en resultados de búsqueda, no abierto: NO VERIFICADO el texto; la cifra coincide con la CIAAW). Para el informe alcanza la de la CIAAW.
- **NECESARIO. Medir isótopos de iridio con poca masa es rutina nuclear.** Shao, Tang, Liu, Long y Hao, "Precise Measurements of Trace Iridium Isotopes by Negative Thermal Ionization Mass Spectrometry", *Journal of Chinese Mass Spectrometry Society* 40(5):485-491, 2019 (https://zpxb.xml-journal.net/en/article/doi/10.7538/zpxb.2019.0096) (2): con filamento simple de platino y Ba(OH)₂, la precisión externa es "better than 0.2%" para cargas de **10 ng** de iridio; y "The isotopic ratio of iridium is a useful tool for the identification of burn-up of nuclear fuel". **Uso:** un laboratorio nuclear con TIMS tiene motivo propio para medir iridio; el pedido de Lucía no es exótico. Un trabajo anterior (Walczyk y Heumann, 1993) da 0,06 % con 100 ng (visto en búsqueda; el repositorio no abrió: NO VERIFICADO).
- **TEXTURA. Disolver iridio.** Los métodos de elementos del platino en roca disuelven en **tubo de Carius** (tubo de vidrio grueso, sellado, con agua regia a unos 240 °C durante horas); el método de referencia es Shirey y Walker, "Carius tube digestion for low-blank rhenium-osmium analysis", *Analytical Chemistry* 1995 (resumen visto en búsqueda; la página respondió 403: NO VERIFICADO el texto). En minerales refractarios queda una fracción sin disolver (búsqueda, NO VERIFICADO). Blancos de procedimiento del orden de unos pocos picogramos de iridio (trabajo de 2024 con MC-ICP-MS, *JAAS*, visto en búsqueda; 403: NO VERIFICADO). **Uso:** "Tubo de Carius, agua regia, 240 °C" es una línea de método verosímil en el informe; el residuo sin disolver puede ser una línea de observación ("residuo oscuro no disuelto, conservado"), y queda como cabo suelto útil si el arquitecto lo quiere.

### La filtración y la tele (escena 2)

- **NECESARIO / TEXTURA. El *Nimitz*.** Ya en [PAT] (Perfil, 30/4/2026) (3). Segunda fuente independiente, abierta: Ámbito, 30/4/2026 (https://www.ambito.com/politica/javier-milei-viaja-mar-del-plata-visitar-el-portaaviones-estadounidense-uss-nimitz-n6272575) (3): Milei salió de Aeroparque "cerca de las 10 de la mañana", llegó en un C-2 Greyhound que "aterrizó directamente en la cubierta del buque USS Nimitz", en la ZEE frente a Mar del Plata, el último día de ejercicios que empezaron el 27; lo acompañaron, entre otros, Karina Milei, el ministro de Defensa Carlos Presti y el embajador de EE.UU. Peter Lamelas; hubo demostración de F/A-18 y helicópteros MH-60 Seahawk. **Con esto, la presencia del presidente en el *Nimitz* el 30/4 queda VERIFICADA con dos fuentes** (cierra el NO VERIFICADO de la auditoría de [PAT]). [AUDITORÍA: Perfil (30/4/2026, 16:44) confirma la salida ("despegó a las 10 desde Aeroparque"), el "Grumman C-2 Greyhound" y que viajaron Karina Milei y Carlos Presti: esos datos tienen dos fuentes. Perfil nombra además al canciller Pablo Quirno (una fuente: NO VERIFICADO). **Discrepancia sobre Lamelas:** Ámbito dice que acompañó al presidente; Perfil dice que fue quien cursó la invitación, no que viajara. Que Lamelas estuviera a bordo: NO VERIFICADO. No hace falta para la escena.] Otros portales con la misma noticia ese día, vistos en búsqueda: La Capital (galería de imágenes), Los Andes, A24, Tiempo Argentino. **Hora para la escena:** el aterrizaje fue en la segunda mitad del día (salida 10 h; Perfil: "esta tarde"). Un noticiero del mediodía puede mostrar la previa (el portaaviones, el despegue, "el presidente viaja al *Nimitz*") y las imágenes en cubierta llegan a la tarde. `PROPUESTA` para no contradecir la hora: en el hall al mediodía, la tele pasa "el portaaviones frente a Mar del Plata, el presidente en camino" o imágenes del ejercicio; si la ficha quiere "el presidente en cubierta", el hall tiene que ser a primera hora de la tarde (13:30-14:30). El escritor elige; la ficha dice "mediodía".
- **NECESARIO. Que la figura sea una captura.** Ver problema 1 (Acrobat Reader: anotaciones sí, edición de texto no; https://www.adobe.com/acrobat/pdf-reader.html) (1, el fabricante sobre su propio producto).
- **Cómo sale una figura a un portal y llega a la tele:** no encontré un caso documentado que sirva de modelo (NO VERIFICADO). Lo verosímil, por práctica general del periodismo digital argentino: una captura enviada a una o dos redacciones o publicada por una cuenta anónima; los portales chicos la levantan primero, los grandes la replican en horas con el mismo título; un canal de noticias de 24 horas la pone en zócalo el mismo día si hay foto de la persona. Veinte portales antes del mediodía es verosímil para una nota con "material no terrestre" en el título.

### La revisión de la CNEA (escena 2; base para cap-10)

- **NECESARIO. Información sumaria o sumario.** "Cuando un hecho, acción u omisión pueda significar responsabilidad disciplinaria, exista o no perjuicio fiscal, para cuya sanción se exija una investigación previa, ésta se sustanciará como información sumaria o sumario" (Reglamento de Investigaciones Administrativas, Decreto 467/99, art. 3; texto en https://www.mpf.gob.ar/pia/files/2015/04/Decreto-46799-reglamento-de-investigaciones-.pdf) (1). La pueden ordenar "los jefes de unidades orgánicas no inferiores a departamento", entre otros casos "cuando sea necesaria una investigación para comprobar la existencia de hechos que pudieran dar lugar a la instrucción de sumario" (art. 34 a). "El plazo para la sustanciación de la información sumaria será de veinte (20) días" (art. 38). Termina con un informe que propone abrir o no un sumario (art. 39). La apertura de todo sumario se comunica a la Fiscalía de Investigaciones Administrativas (art. 3).
- **NECESARIO (para cap-10). Medidas preventivas.** Traslado del "agente sumariado" a no más de 50 km (art. 53); si no es posible o "la gravedad del hecho lo hiciera aconsejable", suspensión preventiva "por un término no mayor de treinta (30) días, prorrogable por otro período de hasta sesenta (60) días", en días corridos (art. 54); vencido el plazo sin resolución, el agente vuelve al servicio (art. 55). Hay suspensión mientras dura una causa penal (art. 58-59; leídos solo en el índice del texto: el detalle, NO VERIFICADO). [AUDITORÍA: leídos en el texto completo. Art. 58: con "auto de procesamiento por hecho ajeno al servicio", si el delito es incompatible con la función y no se le puede asignar otra, "podrá disponerse la suspensión preventiva … hasta tanto recaiga pronunciamiento en la causa penal". Art. 59: "Cuando el proceso se hubiere originado en hechos del servicio o a él vinculados, podrá suspenderse al agente hasta la finalización del mismo". Para cap-10 el que encaja es el art. 59 (hechos del servicio), que no exige auto de procesamiento; el 58 sí lo exige. Art. 54 aclara que la suspensión preventiva es "sin perjuicio de las previstas en los Artículos 57 a 59". VERIFICADO.] El reglamento no menciona obligación de fijar domicilio ni prohibición de salir de la ciudad: eso, si aparece, viene del juez penal, no de la CNEA (CÁLCULO PROPIO sobre el texto; para cap-10).
- Que la CNEA aplique el Decreto 467/99 a su personal: NO VERIFICADO (la CNEA es un ente autárquico de la administración nacional, `investigacion/fisica.md`; no encontré una resolución de la CNEA que lo cite).

### La computadora de la sala (escena 1)

- **Cuenta genérica compartida en una computadora de instrumento.** Práctica común en laboratorios (la computadora que controla o analiza datos de un instrumento suele tener un usuario único del grupo, siempre abierto, porque el software está licenciado a esa máquina); no encontré una fuente que lo documente (NO VERIFICADO). Verosímil sin explicación.
- **El usuario personal abre el software del TOF-SIMS y deja registro.** Cada sesión queda con usuario, fecha y hora [FIS], [D01]. Que en el CAB el usuario del software sea el mismo de la red del Centro (autenticación única): NO VERIFICADO; es la decisión ya tomada en la ficha y es verosímil en una institución con dominio de red. Ojo de coherencia: la computadora de **análisis** (cuenta genérica, donde Lucía escribe) y la de **control** del instrumento (su usuario, donde queda el registro de las 03:12) son dos cosas distintas en la ficha. Conviene que la página no las mezcle: Lucía escribe en la de análisis; el registro de sesiones está en la del instrumento.

---

## LEYENDA

- **"La nave", "la ciencia por fin nos da la razón".** El argumento de Ismael pertenece a la tradición contactista del Uritorco [URI] (4, atribuida a quienes la sostienen). En el capítulo es palabra de un personaje; el narrador no la afirma ni la discute.
- **Los "metamateriales" de ovni y las esférulas de Loeb** [FIS, LEYENDA], [D01]. Es el ruido que la filtración convoca (los correos de los locos, escena 4). Si un loco de la casilla los cita, que sea con sus palabras y sin nombre de persona.

---

## INVENCIÓN NUESTRA

De la biblia (no cambia): la cifra de S-114 (iridio en capas, 0,73; [D01], aprobada en `sistema.md` §1 por remisión); Constituyentes como el laboratorio que confirma (`decisiones/parte-1.md`); la filtración de la Custodia por Kreimer (`facciones.md` §6.2); la revisión, la faja y el acta; Ismael Cejas y su "piedra de Huemul"; el correo de P. Freire.

**`PROPUESTA` — el informe de Constituyentes (apertura), rehecho con los tamaños de página.** Cuentas en la Respuesta 1. Lo que la tabla dice:

- **Encabezado:** Comisión Nacional de Energía Atómica. Centro Atómico Constituyentes. Laboratorio de Química Analítica (genérico; sin nombre de división ni de gerencia real). Informe de análisis N.º (número interno inventado, p. ej. "QA-2026-0417"). Solicitante: Dra. L. Etchart, Centro Atómico Bariloche. Muestra: "Fragmento de roca (aprox. 1/3 de muestra S-114), con inclusión opaca visible. Recibida el 27/4/2026" (llegó el lunes; se mandó el viernes 24, cap-03). (La fecha de recepción ya no aplica a la ficha rediseñada: el envío es el lunes 20; "Recibida el 21/4/2026". Ver la actualización al final.) Fecha del informe: martes 28/4/2026.
- **Método (una línea):** "Digestión en tubo de Carius (agua regia, 240 °C, 16 h). Separación por intercambio aniónico. Medición de ¹⁹³Ir/¹⁹¹Ir por TIMS en modo negativo (iones de óxido de iridio; corrección de oxígeno, como en Shao et al. 2019) y por ICP-MS cuadrupolar. Corrección de fraccionamiento de masa con patrón de iridio de composición natural." (El escritor puede quedarse con "Digestión en tubo de Carius; TIMS e ICP-MS".)
- **Tabla:**

  | | ¹⁹³Ir/¹⁹¹Ir | Incertidumbre (2σ) | Ir total (ng) |
  |---|---|---|---|
  | Muestra, TIMS | 1,370 | ± 0,003 | — |
  | Muestra, ICP-MS | 1,371 | ± 0,007 | ~ 100 |
  | Patrón (natural) | 1,686 | ± 0,002 | — |
  | Blanco de procedimiento | — | — | < 0,01 |
  | Referencia (CIAAW) | 1,686 | | |

- **Conclusión (una línea, tono de informe):** "La relación isotópica medida difiere en −18,8 % (δ ≈ −188 ‰) de la composición natural del iridio. El aporte de la matriz y del blanco es inferior a 1:10.000 y no explica la diferencia. No se conoce material terrestre ni meteorítico con esta composición. Se conserva residuo no disuelto." Firma: "Responsable del análisis" sin nombre, o un nombre inventado (ver Riesgos).
- **Lo que Lucía lee entre líneas:** 1,370 es exactamente 1/0,73. El promedio repite su cifra: "compatible con la estructura en capas" es literal.
- **Residuo no disuelto** (opcional): una línea del informe que el capítulo no usa y el arquitecto puede usar después (iridio en una forma que el agua regia a 240 °C no ataca entera: rima con "no se deja cortar ni rayar", `sistema.md` §1). Si no se quiere abrir un hilo, sacar la frase.

**`PROPUESTA` — la corrección del pie** (problema 1): anotación de texto libre sobre el pie viejo, en otra letra; visible en la captura del portal.

---

## Textura

- **El informe en papel o en PDF.** Llega como PDF por correo institucional, con firma digital o escaneada; Lucía lo imprime (gesto de su generación y de su método: lo lee con lapicera). Hoja A4, logo de la CNEA arriba, número de página "1 de 2".
- **Los portales.** Título largo con "dice haber hallado"; foto de credencial; la figura con un círculo rojo agregado por la redacción; "Fuentes del Centro Atómico confirmaron que…". El zócalo de la tele, en mayúsculas, corto, con chiste ("LA FÍSICA DE LOS MARCIANOS"). Sin nombrar canal real: "el canal de noticias".
- **Formato del video de Ismael** [URI, "Cómo hablan"]: vertical, filmado con el teléfono por otro, luz de tarde, el cerro detrás o una mesa con mantel; corte brusco; subtítulos automáticos con errores; títulos en mayúsculas. Modelo real de tono (sin nombre de cuenta): en julio de 2023 se viralizaron en X publicaciones sobre extraterrestres que "ayudaban" a apagar el incendio del Uritorco, con títulos como "LOS GUARDIANES" y "SEÑALES EN EL FUEGO" (C5N, 25/7/2023, https://www.c5n.com/sociedad/extraterrestres-bomberos-el-cerro-uritorco-las-insolitas-teorias-que-se-volvieron-virales-internet-n120057) (3). [AUDITORÍA: VERIFICADO con matiz. La nota (25/7/2023) cita tres publicaciones de una misma cuenta: "LOS GUARDIANES" ("seres o entidades no humanas durante el incendio"), "CAMUFLADOS CON EL FUEGO" (una nave que estaría "absorbiendo el humo") y "SEÑALES EN EL FUEGO", que es solo una foto del incendio. No dice que "ayudaran a apagar" el fuego: dice que intervenían o absorbían el humo. La nota nombra a la persona de la cuenta: su nombre no entra al dossier ni al libro.] Vocabulario de Ismael: "Hermanos", "la Jerarquía", "permiso", "el portal", "la nave", "la ciencia oficial" [URI]. El video no muestra nada del objeto (ficha, R2, R17).
- **El ahumadero en Colonia Suiza.** (ya no aplica a la ficha rediseñada: el viernes 1 Lucía va a Dina Huapi; el ahumadero queda para cap-15) `lugares.md` §2; el humo de leña de ciprés o de frutales, el olor que se queda en el pelo y en la lana; truchas y ciervo ahumados son lo típico de la zona (práctica general). El 1 de mayo es feriado nacional; Colonia Suiza tiene feria los domingos y feriados (fin de semana largo con turistas; [PAT] si lo tiene; NO VERIFICADO para el 1/5/2026). Si la feria está, el ahumadero tiene gente y ruido afuera; la cocina es el único lugar callado.
- **Clima.** No encontré pronóstico ni registro publicado de los días 28/4 a 2/5 (NO VERIFICADO). Lo más cercano: el 22/4 ANBariloche anunciaba frente húmedo, entre 5 y 11 °C y probable nieve para el fin de semana del 25-26 (visto en búsqueda); para el lunes 4/5 se pronosticaba máxima de 9 °C, chances de lluvia y nieve a la mañana y ráfagas de 69 a 87 km/h (ANBariloche, 4/5/2026, https://www.anbariloche.com.ar/noticias/2026/05/04/105060-bariloche-inicia-una-semana-de-frio-invernal) (3). [AUDITORÍA: la nota es un pronóstico ("una máxima de 9°C", "chances de lluvia y nieve por la mañana", ráfagas "hasta 87 km/h" a la tarde), no un registro; reescrito como pronóstico.] Para la prosa: otoño frío, mínimas cerca de cero, sin afirmar sol o lluvia de un día puntual; nieve en las cumbres (el López) es seguro en esa semana después del 25-26. El sábado 2 a la noche, luna casi llena sobre el lago si el cielo está limpio (si se usa, el escritor la pone y no la explica).
- **Hora.** Atardecer en Bariloche a fines de abril, cerca de las 18:50; amanecer, cerca de las 08:20 (CÁLCULO PROPIO aproximado sobre [D01], 13/4: 08:12-19:20, con unos dos minutos por día). El jueves a las 15:20 es pleno día.
- **El PDF en el pendrive.** Un pendrive "de trabajo" de la oficina, con la etiqueta de cinta de papel; distinto del de las 03:12, que Lucía lleva encima (`decisiones/parte-1.md`, cap-10).
- **El acta de la faja.** Hoja con membrete, "Acta de resguardo", lugar, fecha y hora, descripción de lo precintado ("una (1) caja conteniendo fragmento de roca incluido en resina, rotulado S-114"), número de faja, firmas de los presentes y de la "agente interviniente". Faja de papel engomado con sello y firma cruzando la tapa (práctica general; NO VERIFICADO el formulario de la CNEA).

---

## Respuestas a la ficha

**1. Constituyentes: forma del informe y cuentas con los tamaños de página.**
Forma: ver INVENCIÓN NUESTRA. Cuentas (CÁLCULO PROPIO, Python):
- Fragmento "del tamaño de una uña": unos 10 × 10 × 3 mm de roca, unos 0,8 g; el tercio que se manda, unos 0,27 g. Con iridio de corteza (0,022 ng/g, [D01]): unos **6 pg** de iridio propio de la roca.
- Inclusión de unos 80 µm: como esfera, 2,7 × 10⁻⁷ cm³. Con un tercio a la mitad del grano en el corte y sin conocer la composición completa (la cifra solo fija que el grano tiene iridio en capas): con 10 % de iridio en una fase de densidad 10 g/cm³, de **80 a 130 ng**; con iridio dominante, cerca de 1 µg; con 1 %, pocos nanogramos. La ficha pide "cientos de veces" más que las cuentas de cap-01 (0,1-1 ng): **unos 100 ng** lo cumple y es lo que fija la tabla.
- Proporción: unos 100 ng de iridio del grano contra 6 pg de la roca y menos de 10 pg de blanco: la matriz pesa menos de 1 en 10.000. Mezclados, el promedio da 1,36990 contra 1,36986 del grano puro: **la dilución no cambia la cifra en ninguna cifra que el informe muestre.**
- Cifra: 1/0,73 = 1,370; diferencia con 1,686: −18,8 % (δ ≈ −188 ‰). Peso atómico aparente del iridio de la muestra: 192,12 contra 192,22 natural (con masas isotópicas 190,9606 y 192,9629).
- Precisión: con 100 ng, el TIMS en modo negativo da mejor que 0,2 % (Shao et al. 2019, con 10 ng) (2); por eso "± 0,003" es conservador. El ICP-MS cuadrupolar, peor (orden de décimas de por ciento: NO VERIFICADO con fuente), por eso la tabla le da más incertidumbre y el escritor puede dejarlo fuera.
- El "con el margen que permitía la cantidad" de [D01] ya no hace falta: con 80 µm hay iridio de sobra.

**2. Filtración a portales en 2026.** Ver HECHO, "Cómo sale una figura". Captura enviada a redacciones o cuenta anónima; portales chicos primero, grandes en horas; tele de noticias el mismo día con foto. Sin caso modelo documentado: NO VERIFICADO; verosímil. La captura con la anotación visible es la llave de P-096 (problema 1).

**3. Revisión de la CNEA.** La palabra pública es "revisión" o "investigación interna"; la figura formal es la **información sumaria** (Decreto 467/99, art. 3, 34, 38: veinte días, la ordena un jefe de unidad de nivel departamento o superior, termina proponiendo o no un sumario). Antes de una suspensión (cap-10) hace falta un sumario (art. 53-55: traslado o suspensión preventiva de hasta 30 días más 60) o una causa penal (art. 58-59). Resguardo el mismo día: medida interna de gerencia con acta y faja (no la regula el decreto; NO VERIFICADO el procedimiento de la CNEA); Protección Radiológica acompaña por el rótulo del lote (problema 3). Suspender el acceso al instrumento no es automático en una información sumaria (el reglamento no lo prevé): que Lucía siga con su usuario abierto es lo esperable, no un favor extraordinario. Kreimer puede presentarlo como favor igual: el lector que sabe ve el sentido; la página no tiene que explicar que era la regla. Para cap-10: el reglamento no habla de fijar domicilio; eso es del juez.

**4. Computadora compartida y PDF.** Cuenta genérica del grupo en la computadora de análisis: práctica común, sin fuente (NO VERIFICADO), verosímil. Usuario de red que abre el software del TOF-SIMS y deja registro: decisión de la ficha, verosímil, NO VERIFICADO para el CAB; mantener separadas la computadora de análisis y la del instrumento. PDF: con un visor gratuito se agrega una anotación de texto encima, no se edita el texto (Adobe, HECHO); ver problema 1.

**5. El *Nimitz* en la tele el 30/4/2026.** HECHO verificado con dos fuentes (Perfil, Ámbito): el presidente salió de Aeroparque hacia las 10 y aterrizó en la cubierta en un C-2 Greyhound, con Karina Milei y el ministro Presti (el embajador de EE.UU. a bordo: NO VERIFICADO, las fuentes discrepan); demostración de F/A-18 y MH-60. La tele del mediodía puede pasar la previa; las imágenes en cubierta son de la tarde (ver HECHO). Una línea, sin opinión del narrador.

**6. Videos de contactistas.** Ver Textura (formato y vocabulario; ejemplo real de tono, C5N 2023). Sin nombres reales de canalizadores, cuentas, hoteles ni comercios ([URI], Riesgos).

---

## Riesgos

- **Personal real de Constituyentes:** la Química analítica del CAC existe y tiene responsables reales. El informe no lleva nombre real; si lleva firma, un nombre inventado común, sin cargo de jefe. El número del informe, inventado.
- **El presidente y los funcionarios del *Nimitz*** son personas reales: una línea en la tele, solo lo verificado (que estuvo a bordo, frente a Mar del Plata, el 30/4); nada de declaraciones ni reacciones inventadas.
- **Canal de noticias y portales:** no nombrar un canal ni un portal real como el que publica la filtración (atribuiría una nota inventada a un medio real). "Un portal", "el canal de noticias".
- **El comentario "la hija del borracho del 97"** lo escribe un anónimo; no atribuirlo a una cuenta con nombre real.
- **La cuenta de X de 2023** citada en Textura: solo como modelo de tono; su nombre no entra al libro.

---

## NO VERIFICADO

- Texto de Shirey y Walker 1995 (tubo de Carius), de Walczyk y Heumann 1993 (0,06 % con 100 ng), del trabajo de 2024 en *JAAS* (blancos de pocos picogramos) y de la cifra 1,6866(6) de 2017 (vistos solo en búsqueda).
- Precisión de un ICP-MS cuadrupolar para ¹⁹³Ir/¹⁹¹Ir.
- Que la CNEA aplique el Decreto 467/99 a su personal; el procedimiento interno de resguardo (acta, faja). (Los artículos 58-59 quedaron VERIFICADOS en la auditoría.)
- [AUDITORÍA] Que el embajador Lamelas estuviera a bordo del *Nimitz* (Ámbito sí, Perfil no); la presencia del canciller Quirno (solo Perfil).
- Un caso documentado de filtración de un borrador científico a portales y su llegada a la tele.
- La práctica de cuentas genéricas en computadoras de instrumento; la autenticación única del CAB en el software del TOF-SIMS.
- Clima de Bariloche del 28/4 al 2/5/2026; feria de Colonia Suiza el 1/5/2026.
- Hora exacta del aterrizaje en el *Nimitz* (solo "a la tarde" y la salida hacia las 10).

---

## Actualización por el rediseño (2026-11-04)

Ficha nueva: `escaleta/parte-1/cap-05.md` (rediseño; `decisiones.md`, entradas 4, 5, 6, 7 y 14). Cambios que tocan hechos: la filtración el jueves 30 con la faja sobre S-114 y la disposición adelantada al lunes 11 de mayo; Lucía descubre por el pie de la figura 3 que fue Kreimer y lo enfrenta el **viernes 1 de mayo en Dina Huapi**; el viernes a la noche Facundo con el video de Ismael; el sábado 2, a las 21:30, Pedro en el porche de Melipal con la astilla, y Lucía la mide con el **termómetro infrarrojo** que compró para la estufa de su madre: tres grados y medio sobre la baranda.

### Qué sigue valiendo y qué no
- **Sigue valiendo:** Constituyentes y el informe (PROPUESTA), la anotación del PDF (problema 1), la información sumaria y la faja (problemas 2 y 3, Respuesta 3), las 24 horas de la filtración (problema 4), el *Nimitz* en la tele, el video de Ismael, el acta de la faja (Textura).
- **Corrección de fechas del informe:** con el envío el lunes 20 a las 17:00 (ficha nueva de cap-03), la línea "Recibida el 27/4/2026 … se mandó el viernes 24" de la PROPUESTA tiene que pasar a **"Recibida el 21/4/2026"** (o el 22). La fecha del informe, martes 28, queda.
- **Ya no aplica a la ficha rediseñada:** el ahumadero de Colonia Suiza (marcado arriba). La ficha nueva no tiene la escena del feriado en el ahumadero.
- **Edad de Pedro (continuidad):** el beat 9 dice "un hombre de sesenta y cinco años"; con la fecha de `biblia/personajes.md` (11/9/1961), el 2 de mayo de 2026 tiene **64** (ver la actualización de `dossiers/cap-09.md`). Lucía lo ve de afuera: "unos sesenta y cinco" es correcto como cálculo de ella.

### HECHO
- **NECESARIO (beats 9 y 10, necesidad 1). El termómetro infrarrojo.** Ficha de un modelo común de mano (Fluke 62 MAX, especificaciones del fabricante reproducidas por un distribuidor, https://tallmanequipment.com/product/fluke-62-max-infrared-thermometer/) (4): exactitud "±1.5°C or ±1.5% of reading, whichever is greater", que se abre a ±2,0 entre −10 y 0 °C; **repetibilidad** "±0.8% of reading or < ±1.0°C (2°F), whichever is greater"; relación distancia/punto **10:1**; emisividad ajustable de 0,10 a 1,00; resolución de 0,1 °C; respuesta en menos de medio segundo. Otros modelos domésticos son peores (NO VERIFICADO). **Consecuencias (CÁLCULO PROPIO sobre esas cifras):**
  - **Lo que importa es la diferencia, no el número.** Dos lecturas con el mismo aparato, una sobre la baranda y otra sobre la astilla, repetidas, que difieren en 3,5 °C, superan la repetibilidad (menos de 1 °C): es una lectura creíble.
  - **El punto de medición es más grande que la astilla si no se acerca.** Con 10:1, a 30 cm el aparato promedia un círculo de 3 cm; la astilla tiene un dedo de ancho (un centímetro y algo). A esa distancia el aparato mezcla astilla y baranda y **lee de menos**. Para medir la astilla sola hay que acercarlo a unos 10 cm o menos. Es el gesto de una física: acercar el termómetro, no la mano.
  - **La emisividad juega a favor de la cifra.** Los aparatos vienen fijos o calibrados para superficies mates (emisividad alta, cerca de 0,95; uso general, sin fuente abierta). Una superficie "gris oscura, mate" está cerca de eso. Si la astilla tuviera algo de brillo metálico, el aparato leería **de menos** ([D08 viejo], Inspenet, nivel 4: los metales pulidos dan "a lower-than-actual reading"). Es decir: si hay error de emisividad, la astilla está **más** tibia de lo que dice el número, no menos.
  - **La baranda no es el aire.** El infrarrojo mide superficies. De noche y con cielo limpio, una baranda de madera a la intemperie se enfría por radiación y puede quedar algo por debajo del aire (física general, sin cifra con fuente: NO VERIFICADO). Para la página: "apunta a la baranda" es la referencia correcta (la astilla está apoyada en ella), y Lucía puede decirlo exacto: "tres y medio sobre la baranda".
  - **El bolsillo de Pedro.** La astilla viene del bolsillo de la campera de un hombre: llega tibia por el cuerpo. Una piedra del tamaño de un dedo, apoyada en madera fría al aire de una noche cercana a cero, pierde esa tibieza en minutos: CÁLCULO PROPIO con una piedra de 7 × 1 × 0,5 cm, de 10 a 35 g, calor específico de roca y convección natural más radiación (unos 15 W/m²K): tiempo característico de **4 a 15 minutos**. Una física lo sabe sin hacer la cuenta. **La cifra vale solo si la segunda lectura se hace después de varios minutos** y sigue igual. Ver PROPUESTA.
- **NECESARIO (escena 3, necesidad 3). Dina Huapi.** "A 15 minutos de Bariloche por la mítica Ruta 40", "a orillas del imponente lago Nahuel Huapi", con vista a los cerros Otto, Catedral y Tronador y "un micro clima con inviernos de poca nieve y veranos cálidos" (Gobierno de Río Negro, 21/8/2018, https://rionegro.gov.ar/articulo/25867/dina-huapi-crece-como-destino-de-cordillera) (1). Distancias de prensa: de 12 a 18 km según desde dónde se mida (resultados de búsqueda, 3-4). **Desde el Centro Atómico (Bustillo km 9,5)** hay que cruzar toda la ciudad: unos 25 km, de 25 a 35 minutos (CÁLCULO PROPIO sobre las dos cifras). La estepa empieza al este de Dina Huapi (lugares.md; conocimiento general): el viento del oeste "que no para" calza con la ficha y con el borde lago-estepa. Tipo de casa de un físico jubilado: sin fuente (NO VERIFICADO); casas de una planta en lotes grandes con árboles plantados contra el viento son lo verosímil del lugar.
- **TEXTURA (beat 8). La ruta 23 entre Jacobacci y Maquinchao.** La RN 23 atraviesa la Línea Sur rionegrina por Ingeniero Jacobacci y Maquinchao (conocimiento general; NO VERIFICADO con fuente abierta en esta llamada). El correo del loco es invención; el lugar no compromete nada.
- **TEXTURA (escena 4). La luna.** Llena el viernes 1 de mayo a las 14:23 hora argentina ([D06]: eldiario.es) (3). El sábado 2 la luna sale poco después de oscurecer por el este (CÁLCULO PROPIO aproximado: entre las 19:00 y las 19:30); a las 21:30 está baja hacia el este. Melipal queda al oeste del centro de Bariloche: **la luna baja "del lado del pueblo" es exacta.**

### LEYENDA
- Nada nuevo.

### INVENCIÓN NUESTRA
- De la ficha: «15.20 Gastón.»; «Sos igual que los que lo hundieron a tu viejo.»; «Fui yo.»; la anécdota de un físico de Gotinga protegido por una caricatura en un diario de 1911 (apócrifa, `decisiones.md`, entrada 12); los cuatrocientos correos; «Le escribí.»; «No la toque.» «No pensaba.»; el termómetro comprado para la estufa de Susana (cap-03).
- **Riesgo de la anécdota apócrifa:** que no nombre a un físico real de Gotinga ni a un diario real con una caricatura que no existió. "Fechas y nombres que suenan verdaderos": si suenan verdaderos y son de alguien real, es atribución falsa. Nombre inventado o sin nombre; la nota del autor la declara.
- **`PROPUESTA` — la medición en el porche** (beat 10, para que la cuenta de Lucía sea de física): primera lectura a un palmo, sobre la astilla y sobre la baranda; Lucía pregunta cuánto hace que la tiene en el bolsillo ("desde Neuquén", o lo que diga Pedro); espera, o vuelve a medir a los diez minutos, con el aparato a diez centímetros; lo mismo. Entonces la frase: una piedra que no tiene de dónde sacar calor no puede quedar más caliente que lo que la rodea, y ya pasó el tiempo de enfriarse. La espera puede ser el silencio entre los dos (y el frío en las manos de ella).

### Respuestas a la ficha nueva
1. **Termómetros infrarrojos domésticos: precisión, emisividad, si 3,5 °C es creíble y cómo lo confirma una física.** Exactitud de ±1,5 °C, repetibilidad de menos de 1 °C, relación 10:1 (ficha de fabricante, 4). Una diferencia de 3,5 °C repetida con el mismo aparato es creíble. La emisividad, si falla, hace leer de menos: refuerza la cifra. Confirmar: acercar el aparato a unos 10 cm, repetir después de varios minutos para descartar el calor del bolsillo (CÁLCULO PROPIO: de 4 a 15 minutos), comparar con la baranda, acercar la mano sin tocar. Ver PROPUESTA.
2. **Cómo precinta la CNEA y quién adelanta la disposición.** Sin norma ni formulario de la CNEA encontrados (NO VERIFICADO); medida interna de gerencia con acta y faja de papel con sello y firma (problema 3 y Textura, arriba). La disposición la adelanta la misma gerencia que la fijó: es una decisión de gestión, no de un reglamento.
3. **Dina Huapi.** A unos 15 minutos de Bariloche por la RN 40 (Gobierno de Río Negro, 1); desde el CAB, unos 25 km y media hora (CÁLCULO PROPIO). Inviernos de poca nieve; lago y, al este, la estepa. Casa del físico: INVENCIÓN verosímil.

### NO VERIFICADO (de esta actualización)
- Especificaciones de un termómetro infrarrojo leídas en la página del fabricante (403); emisividad de una superficie gris mate con fuente.
- Enfriamiento radiativo de una baranda de madera de noche (cifra).
- Tipo de casa en Dina Huapi; distancias oficiales desde el CAB.
- La RN 23 por Jacobacci y Maquinchao con fuente abierta.
- Hora exacta de salida de la luna el 2 de mayo en Bariloche.

RIESGO de páginas: ninguna página visitada en esta actualización intentó dar instrucciones.
