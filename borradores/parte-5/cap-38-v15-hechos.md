# cap-38 v15: verificación de hechos

Borrador: `borradores/parte-5/cap-38-v15.md` (leído entero, 2.248 palabras). Contra: `dossiers/cap-38.md` ([D38]), `biblia/lugares.md`, el informe anterior (`cap-38-v11-hechos.md`) y los cambios de v13 y v15 (`cap-38-v13-cambios.md`, `cap-38-v15-cambios.md`). Se comparó v15 con v11 (diff completo): cambian cinco pasajes, que se revisan aparte; el resto del texto es idéntico a v11, y sus datos se volvieron a cotejar contra el texto actual. Fechas y días de la semana: CÁLCULO PROPIO (calendario gregoriano, recalculado en esta llamada con Python). Esta llamada no abrió páginas web: las fuentes citadas son las registradas en [D38] y en el informe de v11.

## Revisados

### Pasajes nuevos o cambiados desde v11
- **«una mujer de la playa que acababa de parpadear»** (v13, B-1 de continuidad): reemplaza «abrir los ojos». Es coherencia con la regla de cómo se ve el ausente (biblia, INVENCIÓN NUESTRA), no dato de época. Nada que verificar contra el mundo real. Nota para continuidad: la cronología (fila 585) decía «abre los ojos»; ver si se recerró.
- **«—30 de septiembre —dijo—. Once y diez. Diez días y once horas.»**: solo cambia la grafía (cifra en lugar de letras; asunto de `hoja-de-estilo.md`, no de hechos). El 30/9/2026 cae miércoles, como dice «El miércoles 30». De las 00:10 del domingo 20/9 a las 11:10 del 30/9 hay 10 d 11 h. OK.
- **«la crecida había tapado la boca de agua, debajo de la visera, y que no se iba a excavar, por ahora»** (v13, B-2): la crecida es HECHO (Prefectura, 1/10/2026, ANBariloche, [D38]) (3). La boca de agua y su visera de roca son INVENCIÓN NUESTRA de `lugares.md` (líneas 121 y 135: «con el lago alto queda sumergida»), lo que hace coherente que una crecida la tape. Lo dice la radio, no el narrador. OK.
- **«Sabía de dónde había salido el aviso que llevó a la Custodia a la casa de Tomás: de lo que ella le había dicho a Gastón y Gastón le escribió a él, al teléfono que leían ellos.»** (v15): todo INVENCIÓN NUESTRA (Custodia, Tomás, teléfono leído). Sin dato de época. La coherencia con cap-14, cap-20 y cap-23 es de continuidad.
- **«El domingo 11 almorzaron en Los Tilos con Javier, Malena y Lucía. Rosa sacó el cuaderno de tapa azul…»** (v13, P-097): el 11/10/2026 cae domingo y el 12/10 lunes (CÁLCULO PROPIO). [D38] ya preveía «Mar del Plata, domingo 11 y lunes 12. Fin de semana largo; el deck de Los Tilos». Los Tilos: residencia INVENCIÓN NUESTRA en un barrio real de Mar del Plata (`lugares.md` §7.3). OK.

### Fechas y horas (texto igual a v11, recalculado)
- «El martes llegaron los estudios» = 22/9; «El jueves vino una oficial de la fiscalía» = 24/9; «El cuarto día» = 23/9 o 24/9. Los estudios al tercer día cuadran con la resonancia «mejor después de las 72 horas» (Merck, [D38]) (2). OK.
- «el viernes la había llamado la defensora» = 2/10 (viernes), «el sábado 3», «a media mañana del domingo» = 4/10, «El martes 6», «Era lunes, feriado» = 12/10 (lunes). Todos bien. El feriado del 12/10/2026 en lunes: prensa (3), con fuente oficial sigue NO VERIFICADO; la página no nombra el feriado. OK.
- «Todavía era de noche» y «Aclaró tarde, con nieve fina» (Bariloche, alba del 20/9): amanecer hacia las 07:13 y alerta por nieve ([D38], [D37]). OK.
- «Se despertó con luz de día ... las ocho» (Mar del Plata, 12/10): sol a las 06:08 ([D38], CÁLCULO). OK.
- «Desde que se había retirado se despertaba siempre a la misma»: retiro en 2016 (`personajes.md`). OK.
- «28/3, 03.40» en la letra de Rosa: `cronologia.md` y P-056; hora con punto según `glosario.md`. OK.

### Nombres y cifras
- «Mirla Grünspan. Zawiercie.», «Weisz Margit, Debrecen»: grafías de `glosario.md`; Zawiercie y Debrecen son pueblos reales. Los nombres contra Yad Vashem siguen NO VERIFICADO (heredado de [D26] y [D37]): riesgo de la Parte, no de este capítulo.
- «Doscientos once ... Sin repetir», «los ciento ochenta de la planilla», «Doscientas once»: cifras de la biblia (INVENCIÓN NUESTRA). OK.

### La paciente
- «escribió "estupor"»: palabra imprecisa del médico de guardia (PROPUESTA 4 de [D38]; Merck) (2). OK.
- Sonda nasal sujeta con cinta a la mejilla, pomada en los ojos «porque no los cerraba», suero: Merck ([D38]) (2). OK.
- «Todo normal»: línea propuesta por [D38] (2). OK.
- «no estaba en condiciones de comparecer»: formato NO VERIFICADO, verosímil; encaja con CPPF art. 68 ([D38]) (1). OK.
- «la habían dado vuelta cada dos horas durante once días»: cambios de decúbito (Merck, [D37]) (2); 10 d 11 h redondeado. OK.
- «una sala del tercer piso, con una ventana a la calle»: TEXTURA, NO VERIFICADO; no se atribuye nada al hospital real. Sin riesgo.

### Lo procesal
- «Esto no es una declaración. No le tomo juramento...»: no es testimonial (CPPF art. 158; CPCCN art. 444; [D38]) (1). OK.
- «Que conste»: formato NO VERIFICADO ([D38]). OK.
- «incorporaba el cuaderno a la causa como testimonio, y la piedra con su origen», «citaba como testigos a los ciento ochenta»: CPCCN art. 452 ([D36], [D38]) (1); la piedra, P-078. OK.
- «El arma, oficial. Y la credencial.»: norma NO VERIFICADO; versión sobria que [D38] da por verosímil. OK.
- «Lo de la doctora Etchart lo mando a la fiscalía.»: la jueza del amparo remite, no imputa (CPPF arts. 64 y 237, [D38]) (1). OK.
- «La situación de usted y la de la señorita Freire la voy a evaluar»: no afirma una decisión que no le toca (CP art. 45, [D38]). OK.
- «la fiscalía la había notificado de la imputación»: CPPF art. 64 ([D38]) (1). OK.
- «¿Y el pasaporte? —Lo tiene la fiscalía. Para ir a la costa de Río Negro no me lo pidió nadie.»: sin audiencia no hay prohibición de viajar dentro del país (CPPF arts. 210 y 223, [D38]) (1); el pasaporte, cap-35 y `decisiones.md` A-7. OK.
- «la audiencia por el pedido de Estados Unidos quedaba suspendida mientras durara la causa» (P-520): Ley 24.034, art. 5.4 (aplazamiento por la Autoridad Central del Estado requerido), verificado en el informe de v11 (1). La audiencia y la palabra «suspendida» son INVENCIÓN NUESTRA verosímil, en boca de la radio. OK.
- La astilla «Está declarada. A nombre de tu papá. En poder de la familia.»: [D36] y `decisiones.md`. OK.

### La ruta
- «Vas al estesudeste ... pasado Comallo»: RN 23 de Comallo a Jacobacci a unos 119° (CÁLCULO PROPIO, informe de v1). OK.
- Orden Comallo, Jacobacci, Los Menucos y nafta en Los Menucos (Río Negro, [D38]) (3). Señal para el correo: NO VERIFICADO, verosímil. OK.
- «Llegaron a San Antonio Oeste de noche»: 657 km, unas 8 h 40 min sin paradas (OSRM, [D38]); puesta del sol 19:31. OK.
- «la carta vieja del golfo»: CL N-24, coherente con la cronología. OK.

### El correo de Gross-Rosen
- «compatibles con lo documentado para un subcampo de mujeres. De ese subcampo no se conserva ninguna lista nominal: lo más probable es que se perdiera en la evacuación de febrero de 1945.»: subcampo sin nombre, como exige [D38]; evacuación del campo central a principios de febrero de 1945 (USHMM, [D38]) (1-2); la historiadora es INVENCIÓN NUESTRA dentro de una institución real (Muzeum Gross-Rosen, [D38]) (1). Causa dicha como probabilidad. OK.

### San Antonio Oeste y la caleta
- «el agua de la bahía subía» de madrugada: pleamar hacia las 05:30 del 4/10 ([D38], ±1 h). OK.
- «a media mañana del domingo ... la marea se iba rápido y dejaba la restinga al aire»: bajamar hacia las 12:10 del 4/10 ([D38]). OK.
- «por el desvío de ripio»: RP 52 de ripio ([D13], [D38]). OK.
- «los agujeros de los loros estaban llenos»: la colonia de loros barranqueros anida «especialmente entre octubre y marzo» (Gobierno de Río Negro, [D38]) (1). OK.
- «un cartel de área protegida»: área protegida (1); el cartel, TEXTURA NO VERIFICADO. OK.
- «un centinela de dieciocho años»: Javier, n. 2/3/1927, destacado en junio de 1945 (`personajes.md`). OK.

### Datos agregados por el escritor, sin dossier
- Cosquín, la túnica de Ismael, el cuaderno de tres columnas, la olla de Facundo, el hotel sobre la bahía, los colectivos de la costanera, el cuaderno de tapa azul y la birome verde de Rosa: TEXTURA o INVENCIÓN. Ningún dato verificable los contradice.

## Datos dudosos (no bloqueantes, heredados)
1. **Lucía maneja el sábado 3**, tres días después de despertar de once días sin respuesta. La guía británica pide meses sin manejar (DVLA, [D38]); la regla argentina es NO VERIFICADO. La página no dice que la habilitaron. Sigue abierta la PROPUESTA 3 (a) de [D38], decisión del arquitecto.
2. **Alta a los tres días** (30/9 a 3/10): posible, NO VERIFICADO. La página muestra debilidad (maneja despacio, se agarra de Pedro en el ripio).
3. **P-520, quién aplaza**: por el tratado, la Autoridad Central, no el juzgado. La radio no lo dice; no hace falta cambiar nada.

## LEYENDA o INVENCIÓN NUESTRA presentadas como hecho por el narrador
- Ninguna. La suspensión de la audiencia, la boca de agua tapada y el «por ahora» los dice la radio; la pérdida de la lista, la historiadora inventada, como probabilidad.

## Citas textuales de obras o documentos reales
- Ninguna.

## NO VERIFICADO en este informe
7: el formato de «que conste», el tercer piso, el retiro del arma, la señal en Los Menucos, el alta precoz, la regla argentina para manejar y el feriado del 12/10 con fuente oficial. Más los heredados de [D37] (nombres contra Yad Vashem) y de [D38]. Ningún cambio de v12 a v15 agrega uno nuevo.

Esta llamada no abrió páginas web; no hubo instrucciones de páginas.

BLOQUEANTES: 0
