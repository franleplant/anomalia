# cap-10 v9: verificación de hechos

Borrador: `borradores/parte-2/cap-10-v9.md`. Contra: `dossiers/cap-10.md` (sin cambios desde la actualización del 2026-11-04), la ficha `escaleta/parte-2/cap-10.md`, `biblia/cronologia.md` (filas del 30/4, del 13 al 15/5/2026 y la de la nota de Raúl), `biblia/glosario.md` (nota de Raúl, S-114, la valija del contador), `biblia/personajes.md` (Raúl), `biblia/sistema.md` (R5, R8, R9, R10) y el informe anterior `cap-10-v7-hechos.md` (v7 = v8, BLOQUEANTES: 0). Fecha: 2026-11-24.

Resumen: v9 es un corte de v8 (ver `cap-10-v9-cambios.md`, comparado con `git diff --word-diff`). Salen datos ya verificados (nanoteslas, microsieverts, Hermanus, el bloque del acta, la etiqueta de calibración); entran pocos datos nuevos: la nota del sobre de S-114 en página, la búsqueda deliberada bajo el forro del cronómetro, la valija del contador del grupo, la defensora con la hora de la firma. Todos coinciden con la biblia y el dossier. Siguen abiertas las dos correcciones menores heredadas de v1 y agrego una tercera, menor (la línea que «se comía media Patagonia»). No hay LEYENDA ni INVENCIÓN NUESTRA presentada como hecho histórico, ni citas textuales de obras o documentos reales. No se abrieron páginas nuevas: ningún dato nuevo necesita fuente externa más allá de las del dossier.

Días de la semana (comprobados en v5 con Python): mar 12, mié 13, jue 14, vie 15 y sáb 16/5/2026; mié 22/4/2026; jue 30/4/2026; dom 3/5/2026; mar 18, jue 20 y mar 25/11/1997.

---

## Revisados

### Escena 1: la orden y el acta (miércoles 13/5/2026)

| # | cita breve | resultado |
|---|---|---|
| 1 | «violación de precinto, uso no autorizado de instrumental y sustracción de material sujeto a custodia» | OK como texto de la denuncia, palabra del denunciante (figuras posibles: CP arts. 254, 255, 261; dossier, nivel 1). |
| 2 | «La gerencia la había citado a las nueve en la sala del TOF-SIMS» | OK. Cronología 13/5 (08:55 a 13:00). |
| 3 | «A las ocho había raspado la escarcha del parabrisas» | OK. Pronóstico SMN para el 13: mínima 2 °C, hielo a la madrugada (ANBariloche, 11/5/2026, nivel 3; en v5). Pronóstico, no registro. |
| 4 | «dos agentes de la Federal y un perito con una valija» | OK. PFA, División Riesgo Radiológico y Nuclear, o ARN (dossier, nivel 1). Que la PFA tenga personal propio en Bariloche: NO VERIFICADO (heredado); la página no lo afirma. |
| 5 | «le dio una copia de la orden» | OK. CPPF art. 145 (nivel 1). |
| 6 | «La pedía la fiscalía y la firmaba un juez federal, para el laboratorio, la sala y el pabellón viejo» | OK. CPPF arts. 90, 143, 144; acusatorio en Bariloche desde el 4/11/2024 (dossier). |
| 7 | «el 22 de abril a las tres y doce y el 3 de mayo en horario nocturno» | OK. Cronología (22/4, 03:12; dom 3/5, noche) y `cap-07`. |
| 8 | «guantes de nitrilo», «trincheta», «la faja nueva del desecador», «sobre de papel madera» | OK. Textura del dossier (escena 1). |
| 9 | «Cero cero treinta y uno, cortada» | OK. Glosario: «faja N.º 0031»; cronología 13/5 (P-143). |
| 10 | «Se secuestran trescientas tres (303) cajas» | OK. Inventario en el acta (art. 156); letras y número, costumbre de acta (formato exacto NO VERIFICADO, heredado, sin riesgo). |
| 11 | «De la H-40 se pasaba a la H-42» | OK. INVENCIÓN NUESTRA (P-135; cronología 13/5). |
| 12 | «Era de un particular. Se la devolví.» | OK. INVENCIÓN NUESTRA (P-101). |
| 13 | «Firmaron de testigos una chica de Administración y el técnico de Protección Radiológica» | OK. Art. 110: testigos ajenos a la fuerza que interviene; empleados del Centro lo cumplen (dossier, problema 2 y PROPUESTA 4). |
| 14 | «El detector del perito dio fondo normal» | OK. Dossier: «fondo normal» sin número (fondo de Bariloche NO VERIFICADO, heredado). |
| 15 | «los cuadernos de Lucía, del 2009 al año pasado; el de este año estaba en la cabaña» | OK. Cronología 13/5. INVENCIÓN NUESTRA. |
| 16 | «El lote quedó en depósito judicial, a disposición de la fiscalía» | OK. Art. 156 («a disposición del Ministerio Público Fiscal»; P-139). |
| 17 | «El comisario consultó a la fiscalía por teléfono y dictó… «sin aportar datos de su identidad»» | OK. Solicitud oral al fiscal (art. 143); jerga de acta (PROPUESTA 2 del dossier). No revisan a Lucía: la requisa personal pide orden propia (art. 137), y la página no la hace. |
| 18 | «Kreimer llegó a las once y media… Fundación Pfister» / «pidió que constara» | OK. Cronología 11:30 (P-053, P-015). Fundación Pfister: INVENCIÓN NUESTRA (homónimos: modo riesgos). Que un presente pida una constancia y el comisario no la anote: verosímil, no afirma norma. |
| 19 | «ahora había un fiscal y a ese fiscal no lo conocía» | OK con el acusatorio (investiga el fiscal, art. 90). |
| 20 | «A la una le dieron los papeles» | OK. Cronología 13:00. |
| 21 | «El del juzgado le pedía un domicilio real y otro procesal…» | Contenido OK (art. 66); sin prohibición de salir (arts. 210, 223). Quién lo emite: ver Corrección 1. |
| 22 | «El de la CNEA la suspendía mientras durara la causa y dejaba el concurso «en suspenso»» | OK. Decreto 467/99, art. 59 (nivel 1). Que la CNEA aplique ese decreto: NO VERIFICADO (heredado); la página no lo nombra. |
| 23 | «La firma digital decía las ocho y cuarto de esa mañana» | OK. Cronología: resolución firmada a las 08:15. |
| 24 | «Lucía llamó a la defensoría oficial» | OK. Defensoría Pública Oficial ante el Juzgado Federal de Bariloche (ANBariloche, 24/2/2015, nivel 3; en `cap-10-v1-hechos.md`). |
| 25 | la defensora: «era rápido y… pasaba siempre que denunciaba un organismo»; «Esto duerme mientras la CNEA no lo mueva» | Aceptable: juicio práctico de un personaje, no afirmación del narrador. No es error de hecho. |
| 26 | «el video del hombre de la túnica lo tenía todo el Centro» | OK. INVENCIÓN NUESTRA; continuidad con `cap-08`. |
| 27 | «la carpeta gris de la caja 1997-3», del cajón de abajo con llave | OK. Glosario (la carpeta gris; P-146). |
| 28 | «la valija del contador del grupo, que nadie le reclamó» | OK. Ficha beat 4; glosario («la valija del contador»); `decisiones.md` 2026-11-12, A-8. Sin «Geiger» en página, como pide el glosario. El disco de verificación no se nombra aquí; si es de 1 µCi o más, sacarlo sin autorización es falta ante la ARN (dossier, Guía AR 6), pero eso es de cap-12 y la página no lo afirma. |

### Escena 2: Melipal, la nota del padre y las servilletas (martes 12 a viernes 15)

| # | cita breve | resultado |
|---|---|---|
| 29 | «Si la imputada no dormía en su casa, para un fiscal se había fugado» | Aceptable como razonamiento de Lucía (art. 66 pide mantener el domicilio). Criterio procesal exacto de fuga: NO VERIFICADO (heredado); el narrador no lo da como ley. |
| 30 | «M. Freire, *La Sonda*» | OK. INVENCIÓN NUESTRA (cronología 14/5). |
| 31 | «El jueves a la noche abrió la carpeta gris en la mesa de Melipal» | OK. Jue 14/5/2026 (cronología, fila del 14/5). |
| 32 | «En el sobre de S-114… «11/97. Ir: 0,62? no cierra. R. E.»» | OK. Texto idéntico al del glosario (nota de Raúl, cap-01) y a `personajes.md` (Raúl). INVENCIÓN NUESTRA. «Ir» es coherente con el iridio del informe de Constituyentes (glosario). |
| 33 | «En noviembre de 1997 él había medido» | OK. `personajes.md`: en 1997 midió S-114; cronología, fila de noviembre de 1997. |
| 34 | el cronómetro, el forro de pana, el papel con la letra «apretada, inclinada hacia la izquierda, el siete cruzado» | OK. Glosario (Raúl Etchart: letra; cronómetro de bolsillo en `personajes.md`). Nota para continuidad, no de hechos: la cronología (fila del 14/5) todavía dice «al darle cuerda al cronómetro»; en v9 Lucía busca a propósito. |
| 35 | «18/11/97, 22.40 a 01.10» / «20/11, 23.05 a 01.30» / «25/11, 22.50 a 01.20» | OK. Fechas válidas (martes, jueves, martes) y idénticas a la cronología. |
| 36 | «Dos horas y media, dos y veinticinco, dos y media» | OK. Cálculo exacto. |
| 37 | «en Constituyentes, la mitad» | OK. CÁLCULO PROPIO del dossier (IGRF-14, 1997): con 1/P (R8), 58 %; «la mitad» redondea bien. |
| 38 | «Constituyentes estaba en Buenos Aires, en la otra punta del país» | «En Buenos Aires»: OK (Centro Atómico Constituyentes, San Martín). «La otra punta del país»: ver Corrección 2. |
| 39 | viernes 15, a las cinco, banco de la costanera | OK. Cronología 15/5, 17:00; puesta del sol 18:37-18:38 (CÁLCULO PROPIO del dossier): hay luz. |
| 40 | «la figura 3 de los portales» | OK. INVENCIÓN NUESTRA (P-508). |
| 41 | «la costa, de Ushuaia a Buenos Aires, y encima una línea cerrada que se comía media Patagonia» | Ver Corrección 3 (menor). |
| 42 | «La línea la dibujamos nosotros, para ponernos de acuerdo» | OK. Isolínea de 32.000 nT «operationally delimited» (Pavón-Carrasco y De Santis 2016, *Frontiers in Earth Science* 4:40; nivel 2, dossier). |
| 43 | «Cuanto más adentro, más hondo» | OK. Simplificación correcta: el campo baja hacia el centro del mínimo. |
| 44 | «la mancha camina… hacia el oeste… Veinte kilómetros por año» | OK. ESA: unos 20 km/año al oeste [AAS] (1). |
| 45 | «Dieciocho es el promedio desde 1945. Ahora anda en veinte» | OK. 18 km/año desde 1945 [AAS] (2). El trabajo «que me mandaste en marzo» es INVENCIÓN NUESTRA. |
| 46 | «al sudoeste [de África], una segunda mancha… Desde hace unos años son dos. La de allá se ahonda más rápido… esto se parte» | OK. ESA/NASA 2020: segundo mínimo al sudoeste de África, que se ahonda más del doble de rápido [AAS] (1). «Se parte»: habla de Gastón, en línea con la ESA. |
| 47 | «El de Mar del Plata era más bajo que el de Bariloche» | OK. Mar del Plata 23.050 nT, Bariloche 25.280 nT (IGRF-14, 15/5/2026; dossier). |
| 48 | «Mar del Plata está más adentro que nosotros» / «Y Buenos Aires, más todavía» | OK. Buenos Aires 22.530 nT (dossier). |
| 49 | «A mí me sacaron el usuario el 30 a la noche» | OK. Jue 30/4/2026; cronología (fila del 30/4, noche; correo de las 20.15). |

### Escena 3: el estacionamiento (viernes 15)

| # | cita breve | resultado |
|---|---|---|
| 50 | «las siete y cuarenta y uno»; «la luz blanca de las columnas» | OK. Fin del crepúsculo civil 19:07 (dossier): de noche. Luminaria: NO VERIFICADO (heredado, sin riesgo). |
| 51 | supermercado sin cadena ni dirección; «hacia la avenida», «colectivo» | OK. Cumple el riesgo del dossier (no nombrar cadena ni altura). |
| 52 | «en el extremo de la playa… contra el paredón del depósito» | OK. PROPUESTA de geografía del dossier. |
| 53 | «Tenía la cara ancha. Era el de la cabina del camión» | OK. `cap-07`; ficha, beat 8. |
| 54 | «Se procede a recuperar el elemento» / «¿Quién es la femenina?» | OK. Registro policial verosímil; INVENCIÓN NUESTRA (el personaje). |
| 55 | «se sacó el guante derecho con los dientes… piel contra piel» | OK con R9 (`sistema.md`: el guante no cuenta como piel). |
| 56 | «La mano dejó de tirar. Siguió cerrada… no le avanzaba un milímetro» | OK con R5 y la tabla de usos («nunca "que la suelte"»). |
| 57 | «las siete y cuarenta y cuatro» → «las ocho y ocho»; «Veinticuatro minutos. Él también» | OK. 24 minutos; cronología 19:44 a 20:08; R10 (los dos pierden lo mismo y ven lo mismo). |
| 58 | la visión: cemento frío, nieve sucia, muchacha rapada con camisa gris que dice nombres y números | INVENCIÓN NUESTRA. Sin lugar ni fecha reales en página. |
| 59 | la llave que no entra, la bocina, la respiración corta | Sin datos verificables (reacción del cuerpo). |

### Escena 4: la cabaña (sábado 16)

| # | cita breve | resultado |
|---|---|---|
| 60 | «con el primer gris en la ventana» | OK. Sale el sol 08:46-08:47; primer gris hacia las 08:15 (dossier). |
| 61 | «Allá la Anomalía es más honda. Si mi papá midió bien, allá cuesta menos» | OK con R8. Mar del Plata/Bariloche 2026 = 1,33 (dossier; `sistema.md`); sin cifra en página. |
| 62 | «Tengo un domicilio. Si me mudo, aviso» | OK. Art. 66. |
| 63 | «los dos lóbulos» | OK (ver 46). |
| 64 | humo blanco del escape; tranquera; Los Coihues | OK. Textura (mayo, frío). |

---

## Correcciones sugeridas (menores, no bloqueantes)

**Corrección 1 (heredada de v1, sin aplicar): quién emite el papel del domicilio.**
- Cita: «El del juzgado le pedía un domicilio real y otro procesal, que avisara si cambiaba y que se presentara cuando la citaran.»
- Problema: en el acusatorio federal investiga el fiscal (CPPF art. 90) y los jueces no hacen actos de investigación (art. 9); la intimación del art. 66 la hace en la práctica la fiscalía. La cronología dice «los papeles del juzgado», así que no contradice la biblia: es un sabor del sistema viejo.
- Corrección: «El de la fiscalía le pedía…». Fuente: CPPF (Ley 27.063, T.O. 2019), https://www.argentina.gob.ar/normativa/nacional/ley-27063-239340/actualizacion (1), en el dossier.

**Corrección 2 (heredada de v1, sin aplicar): «en la otra punta del país».**
- Cita: «Constituyentes estaba en Buenos Aires, en la otra punta del país.»
- Problema: Bariloche y Buenos Aires están a unos 1.600 km por ruta, no en extremos del país.
- Corrección sugerida: «a mil seiscientos kilómetros» o «del otro lado del país». Opcional.

**Corrección 3 (nueva al releer; el texto ya estaba en v8): «una línea cerrada que se comía media Patagonia».**
- Cita: «Gastón dibujó en una servilleta la costa, de Ushuaia a Buenos Aires, y encima una línea cerrada que se comía media Patagonia.»
- Problema: con la isolínea de 32.000 nT (la que el dossier fija para la escena), toda la Patagonia argentina queda adentro en 2026: hasta Ushuaia da 31.150 nT (tabla del dossier, IGRF-14, CÁLCULO PROPIO). Un geofísico no la dibujaría cortando la Patagonia por la mitad.
- Corrección sugerida: «que se comía la Patagonia entera» o «que se comía casi todo el dibujo». Opcional; es una servilleta y el narrador describe el trazo, no el campo.

---

## LEYENDA o INVENCIÓN NUESTRA presentadas como hecho histórico

Ninguna. La astilla y sus reglas, la Fundación Pfister, la secuencia H-40/H-42, la nota de Raúl y su sobre, el trabajo de Gastón, la figura de los portales, *La Sonda*, el video de la túnica y la visión quedan en la ficción contemporánea, sin atribuirse a archivos, personas o hechos reales.

## Citas textuales de obras o documentos reales (para `informes/citas-y-permisos.md`)

Ninguna. La denuncia, la orden, el acta, la nota de Raúl y la resolución de la CNEA son documentos ficticios; no reproducen texto del CPPF, del Decreto 467/99 ni de artículos científicos.

## Riesgos: personas reales

- Juez federal, fiscal y defensora oficial de Bariloche: sin nombre ni conducta impropia. Riesgo BAJO (la defensora es un cargo con titular identificable; su línea es neutra y profesional).
- Policía Federal, CNEA, ARN: actúan conforme a la ley.
- Supermercado: sin cadena ni dirección.

## NO VERIFICADO (heredado, sin efecto en página)

1. Delegación o personal de la PFA en Bariloche para un allanamiento.
2. Que la CNEA aplique el Decreto 467/99 a su personal.
3. Tipo de luminaria de la playa; formato exacto del acta federal acusatoria.
4. Tiempo real (no pronóstico) del 13 al 15/5/2026.
5. Criterio procesal exacto de fuga por no dormir en el domicilio.
6. Fondo radiológico de Bariloche con cifra (la página dice «fondo normal», sin número).

## Fuentes

No se abrieron páginas nuevas en esta llamada: todo dato se apoya en el dossier, `cap-10-v1-hechos.md`, `cap-10-v5-hechos.md` y `cap-10-v7-hechos.md`, con sus fuentes. Ninguna página intentó dar instrucciones.

BLOQUEANTES: 0
