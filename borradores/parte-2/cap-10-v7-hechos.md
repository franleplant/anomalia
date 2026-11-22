# cap-10 v7: verificación de hechos

Borrador: `borradores/parte-2/cap-10-v7.md`. Contra: `dossiers/cap-10.md` (con su actualización del 2026-11-04; sin cambios desde entonces), la ficha `escaleta/parte-2/cap-10.md`, `biblia/cronologia.md` (filas del 12 al 16/5/2026 y del 3/5), `biblia/sistema.md` (R5, R8, R9, R10, R17, tabla de usos), `capitulos/cap-07.md` y los informes anteriores `cap-10-v1-hechos.md` y `cap-10-v5-hechos.md`. Fecha: 2026-11-22.

Resumen: el texto de v7 es idéntico al de v6 y al de v5 (comprobado con `diff`: sin diferencias), y v5 ya se verificó dato por dato (`cap-10-v5-hechos.md`, BLOQUEANTES: 0). Releí el capítulo entero y volví a contrastar cada dato contra la biblia actual, que cambió después del 13/11 (`sistema.md`, `cronologia.md`, la ficha): ningún cambio de la biblia vuelve falso un dato de la página. Siguen abiertas las dos correcciones menores heredadas de v1, que no bloquean. No hay LEYENDA ni INVENCIÓN NUESTRA presentada como hecho histórico, ni citas textuales de obras o documentos reales.

Días de la semana (comprobados en v5 con Python, sin cambios): mar 12, mié 13, vie 15 y sáb 16/5/2026; mié 22/4/2026; jue 30/4/2026; dom 3/5/2026; mar 18, jue 20 y mar 25/11/1997.

---

## Revisados

### Escena 1: la orden y el acta (miércoles 13/5/2026)

| # | cita breve | resultado |
|---|---|---|
| 1 | «La pedía la fiscalía y la firmaba un juez federal» | OK. CPPF arts. 90, 143, 144; sistema acusatorio en Bariloche desde el 4/11/2024 (dossier, nivel 1). |
| 2 | «Le dio una copia de la orden» | OK. Art. 145. |
| 3 | «para el laboratorio, la sala y el pabellón viejo» / la orden «hablaba del laboratorio y no de ella» | OK. Art. 144 (lugares); requisa personal con orden propia (art. 137). |
| 4 | «Los motivos copiaban la denuncia de la CNEA» | OK. Dossier, problema 3. |
| 5 | «el 22 de abril a las tres y doce y el 3 de mayo en horario nocturno» | OK contra la cronología actual (22/4, 03:12; dom 3/5, 23:50) y `cap-07` («Hoy es el 3 de mayo»). La fecha del 7/5 de la actualización del dossier quedó superada por la tercera reescritura de la Parte Uno (cronología, nota del 2026-11-05). |
| 6 | «dos agentes de la Federal», «el comisario» | OK. Grado de la PFA; la orden designa la fuerza (art. 144). Delegación de la PFA en Bariloche: NO VERIFICADO (heredado); la página no lo afirma. |
| 7 | «Hacían falta dos testigos que no fueran de la fuerza» | OK. Art. 110. |
| 8 | perito con guantes de nitrilo; etiqueta de calibración de otra institución | OK. División Riesgo Radiológico y Nuclear de la PFA o ARN (dossier, nivel 1). |
| 9 | «Cero cero treinta y uno, cortada» | OK. `cap-07`: «Faja 31»; cronología 30/4 y 3/5. |
| 10 | «microsieverts» / «Por hora» | OK. Tasa de dosis en µSv/h (PROPUESTA 3 del dossier); sin cifra en página (fondo de Bariloche NO VERIFICADO). |
| 11 | «Se secuestran trescientas tres (303) cajas» | OK. Inventario dentro del acta (art. 156); letras y números, costumbre de acta (NO VERIFICADO con un modelo, sin riesgo). |
| 12 | «De la H-40 se pasaba a la H-42» | OK. INVENCIÓN NUESTRA (P-004; cronología 13/5). |
| 13 | «sus cuadernos, del 2009 al año pasado» | OK. Cronología 13/5. INVENCIÓN NUESTRA. |
| 14 | «El lote quedaba en depósito judicial, a disposición de la fiscalía» | OK. Art. 156. |
| 15 | «Lo consulto con la fiscalía» | OK. Art. 143. |
| 16 | el acta: «Preguntada por el paradero… sin aportar datos de su identidad» | OK. Jerga de acta (PROPUESTA 2 del dossier); firman los presentes (art. 146). |
| 17 | «violación de precinto, uso no autorizado de instrumental y sustracción de material sujeto a custodia» | OK como texto de la denuncia (palabra del denunciante, no nombre de delito; figuras posibles: CP arts. 254, 255, 261, dossier, nivel 1). |
| 18 | domicilio real y procesal, avisar si cambia, presentarse cuando la citen | OK en contenido (art. 66). Sin prohibición de salir (arts. 210 y 223): el viaje no es falta. Ver Corrección 1 (quién lo emite). |
| 19 | «El de la CNEA la suspendía mientras durara la causa» | OK. Decreto 467/99, art. 59 (nivel 1). Que la CNEA aplique ese decreto: NO VERIFICADO (heredado); la página no nombra el decreto. |
| 20 | «La firma digital decía las ocho y cuarto de esa mañana» | OK. Cronología: 08:15. |
| 21 | «le tocaba la defensoría oficial» | OK. Defensoría Pública Oficial ante el Juzgado Federal de Bariloche (ANBariloche, 24/2/2015, nivel 3; en `cap-10-v1-hechos.md`). |
| 22 | «Esto duerme mientras la CNEA no lo mueva» | Aceptable como juicio práctico de un personaje; no es error de hecho. |
| 23 | «A las ocho había raspado la escarcha del parabrisas» | OK. Pronóstico SMN para el 13: mínima 2 °C, riesgo de hielo a la madrugada (ANBariloche, 11/5/2026, nivel 3). Pronóstico, no registro. |
| 24 | horarios: citación a las nueve, agentes a las once, Kreimer 11:30, papeles a la una | OK. Edificio público: la regla diurna no rige (art. 141); cronología 13/5. |
| 25 | «al hombre de la túnica, el del video de Facundo» | OK. INVENCIÓN NUESTRA; continuidad con `cap-08`. |
| 26 | «Fundación Pfister» | INVENCIÓN NUESTRA (biblia). La búsqueda de homónimos es del modo riesgos. |

### Escena 2: Melipal, la nota del padre y las servilletas (martes 12 a viernes 15)

| # | cita breve | resultado |
|---|---|---|
| 27 | «Si la imputada no dormía en su casa, para un fiscal se había fugado» | Aceptable como razonamiento de Lucía (cronología 12/5); art. 66 pide mantener el domicilio. El criterio exacto de fuga: NO VERIFICADO; no lo afirma el narrador como ley. |
| 28 | «M. Freire, *La Sonda*» | OK. INVENCIÓN NUESTRA. |
| 29 | «18/11/97, 22.40 a 01.10» / «20/11, 23.05 a 01.30» / «25/11, 22.50 a 01.20» | Fechas válidas (martes, jueves, martes). «Dos horas y media, dos y veinticinco, dos y media»: exacto. |
| 30 | «en Constituyentes, la mitad» | OK. CÁLCULO PROPIO del dossier (IGRF-14, 1997): P Bariloche ≈ 4.860, Constituyentes ≈ 8.330; con 1/P (R8), 58 %. `sistema.md` (tabla de usos, Raúl con H-9): «la mitad», intuición del campo. |
| 31 | «Lucía le daba cuerda a ese cronómetro desde 2004» | OK. INVENCIÓN NUESTRA. (La ficha actual, beat 6, pide quitar la oración siguiente sobre el forro: es asunto de la ficha y del escritor, no de hechos.) |
| 32 | «Constituyentes estaba en Buenos Aires, en la otra punta del país» | «En Buenos Aires»: OK (Centro Atómico Constituyentes, San Martín). «La otra punta del país»: ver Corrección 2. |
| 33 | «Esta es la de 32.000 nanoteslas… la dibujamos nosotros» | OK. Pavón-Carrasco y De Santis 2016, «operationally delimited by the white line of 32,000 nT» (nivel 2). |
| 34 | «la mancha camina… Veinte kilómetros por año» | OK. ESA: unos 20 km/año al oeste [AAS] (1). |
| 35 | «Dieciocho es el promedio desde 1945. Ahora anda en veinte, y se ahonda» | OK. 18 km/año desde 1945 y unos 33 nT/año [AAS]. El «trabajo que me mandaste en marzo» es de Gastón (INVENCIÓN NUESTRA). |
| 36 | «al sudoeste [de África], una segunda mancha… se ahonda más rápido… esto se parte» | OK. ESA/NASA 2020: segundo mínimo al sudoeste de África, se ahonda más rápido [AAS] (1). «Se parte»: habla de Gastón, en línea con la ESA. |
| 37 | «el de Bariloche, veinticinco mil, el de abril» | OK. F ≈ 25.280 nT (IGRF-14, 2026; dossier). |
| 38 | «el de Mar del Plata, veintitrés mil» | OK. 23.050 nT (dossier). |
| 39 | «Dos mil y pico más adentro. Y Buenos Aires, más todavía» | OK. 2.230 nT; Buenos Aires 22.530 nT. |
| 40 | «Lo de Hermanus me lo sigue mandando mi amigo de allá» | OK. Observatorio magnético real de Hermanus, Sudáfrica ([AAS], nivel 2). El amigo es INVENCIÓN NUESTRA. |
| 41 | «la figura 3 de los portales» | INVENCIÓN NUESTRA (P-508). |
| 42 | «A mí me sacaron el usuario el 30 a la noche» | OK. Jue 30/4/2026; cronología (fila del 30/4, noche). |
| 43 | viernes 15, a las cinco, costanera, con luz | OK. Puesta del sol 18:37 (CÁLCULO PROPIO del dossier). |

### Escena 3: el estacionamiento (viernes 15)

| # | cita breve | resultado |
|---|---|---|
| 44 | «las siete y cuarenta y uno»; «la luz blanca de las columnas» | OK. Fin del crepúsculo civil 19:07 (dossier): de noche. LED blanco, opción segura (luminaria NO VERIFICADO, sin riesgo). |
| 45 | supermercado sin cadena ni dirección; «hacia la avenida», «colectivo» | OK. Cumple el riesgo del dossier (no nombrar cadena ni altura). |
| 46 | «en el extremo de la playa… contra el paredón del depósito» | OK. PROPUESTA de geografía del dossier. |
| 47 | «Era el de la cabina del camión»; pelo gris al ras, cara ancha, guantes de cuero | OK. `cap-07`; ficha, beat 8 (nunca «rapado»). |
| 48 | «las siete y cuarenta y cuatro» → «las ocho y ocho» | OK. 24 minutos; cronología 19:41 a 20:08. |
| 49 | «La mano dejó de tirar. Siguió cerrada… no le avanzaba un milímetro» | OK con R5 y con la tabla de usos de `sistema.md` («nunca "que la suelte"»). |
| 50 | guante sacado con los dientes; piel contra piel | OK con R9. |
| 51 | «Veinticuatro minutos. Él también» / «Volvieron a la vez» | OK con R10 y la tabla de usos (24 min cada uno; ven lo mismo). |
| 52 | «se le aflojó una rodilla… los dedos se le abrieron» | OK con la ficha (beat 9). |
| 53 | la visión: cemento frío, nieve sucia, muchacha rapada que dice nombres y números | INVENCIÓN NUESTRA. Sin lugar ni fecha reales en página. |

### Escena 4: la cabaña (sábado 16)

| # | cita breve | resultado |
|---|---|---|
| 54 | «con el primer gris en la ventana» | OK. Sale el sol 08:46-08:47; primer gris hacia las 08:15 (dossier). |
| 55 | «Allá la Anomalía es más honda. Si mi papá midió bien, allá cuesta menos» | OK con R8. Mar del Plata 2026, 1,33 (`sistema.md`, regla de bolsillo); sin cifra en página. |
| 56 | «Tengo un domicilio. Si me mudo, aviso» | OK. Art. 66. |
| 57 | «lo que Gastón había dicho de los dos lóbulos» | OK (ver 36). |
| 58 | humo blanco del escape; tranquera; Los Coihues | OK. Textura. |

---

## Correcciones sugeridas (menores, no bloqueantes; heredadas de v1, sin aplicar)

**Corrección 1: quién emite el papel del domicilio.**
- Cita: «El del juzgado le pedía un domicilio real y otro procesal, que avisara si cambiaba y que se presentara cuando la citaran.»
- Problema: en el acusatorio federal investiga el fiscal (CPPF art. 90) y los jueces no hacen actos de investigación (art. 9); la intimación del art. 66 la hace en la práctica la fiscalía. La cronología dice «los papeles del juzgado», así que no es contradicción con la biblia, solo un sabor del sistema viejo.
- Corrección: «El de la fiscalía le pedía…». Fuente: CPPF (Ley 27.063, T.O. 2019), https://www.argentina.gob.ar/normativa/nacional/ley-27063-239340/actualizacion (1), en el dossier.

**Corrección 2: «en la otra punta del país».**
- Cita: «Constituyentes estaba en Buenos Aires, en la otra punta del país.»
- Problema: Bariloche y Buenos Aires están a unos 1.600 km por ruta, no en extremos del país.
- Corrección sugerida: «a mil seiscientos kilómetros» o «del otro lado del país». Opcional.

---

## LEYENDA o INVENCIÓN NUESTRA presentadas como hecho histórico

Ninguna. La astilla y sus reglas, la Fundación Pfister, H-41, la nota de Raúl, el trabajo de Gastón, la figura de los portales, *La Sonda*, el video de la túnica y la visión quedan en la ficción contemporánea, sin atribuirse a archivos, personas o hechos reales.

## Citas textuales de obras o documentos reales (para `informes/citas-y-permisos.md`)

Ninguna. La denuncia, la orden, el acta, la nota de Raúl y el «en suspenso» de la CNEA son documentos ficticios; no reproducen texto del CPPF, del Decreto 467/99 ni de artículos científicos.

## Riesgos: personas reales

- Juez federal, fiscal y defensora oficial de Bariloche: sin nombre ni conducta impropia. Riesgo BAJO (la defensora es un cargo con titular identificable; mantenerla neutra).
- Policía Federal, CNEA, ARN: actúan conforme a la ley.
- Supermercado: sin cadena ni dirección.

## NO VERIFICADO (heredado, sin efecto en página)

1. Delegación de la PFA en Bariloche para un allanamiento.
2. Que la CNEA aplique el Decreto 467/99 a su personal.
3. Tipo de luminaria de la playa; formato exacto del acta federal acusatoria.
4. Tiempo real (no pronóstico) del 13 al 15/5/2026.
5. Criterio procesal exacto de fuga por no dormir en el domicilio.

## Fuentes

No se abrieron páginas nuevas en esta llamada: el texto es idéntico al ya verificado, y todo dato se apoya en el dossier, `cap-10-v1-hechos.md` y `cap-10-v5-hechos.md`, con sus fuentes. Ninguna página intentó dar instrucciones.

BLOQUEANTES: 0
