# Verificación de hechos: cap-27 v27 («El último té»)

Borrador: `borradores/parte-4/cap-27-v27.md`. Contra: `dossiers/cap-27.md` (sin cambios desde el commit a8d06aa) y lo que cita (`investigacion/u-boats.md`, `investigacion/patagonia-hoy.md`, `biblia/lugares.md`, `biblia/personajes.md`, `biblia/historia-secreta.md` HS-12 y HS-13, `biblia/sistema.md` R15, `biblia/cronologia.md`). Base anterior: `cap-27-v25-hechos.md` (BLOQUEANTES: 0).

Leí v27 entero y lo comparé con v25 (`diff`): hay **tres cambios, todos de sintaxis** (correcciones de `cap-27-v27-cambios.md`), en L243, L259 y L271. Ninguno agrega ni quita un dato de época, geografía, ciencia, rango, objeto o institución. Sin búsquedas web nuevas: los datos reales de la página siguen verificados con las fuentes del dossier. Rechequeé por calendario (Python) las fechas que dependen del día de la semana: 4/7/2026 sábado, 9/7/2026 jueves, 10/7/2026 viernes, 13/7/2026 lunes, 6/5/1984 y 5/5/1996 domingos.

## Revisados

| # | Cita breve | Resultado |
|---|---|---|
| 1 | «Jueves nueve de julio. Día de la Independencia»; «jueves y feriado» | OK. 9/7/2026 es jueves; feriado nacional (dossier, dos fuentes de nivel 3). |
| 2 | «En cinco días de neumonía» | OK. Internado el sábado 4 (`cronologia.md`). |
| 3 | Suero, moretón, cama vacía forrada en plástico, toma del oxígeno, termómetro axilar | OK como textura verosímil; camas por habitación NO VERIFICADO, sin cifra en la prosa. |
| 4 | Hospital del pueblo sin nombre; visitas y teléfono de la enfermería sin cifras | OK ([D23]). |
| 5 | «una muchacha de Zapala»; «Romina» | OK. Zapala, ciudad neuquina real; enfermera inventada, sin apellido. |
| 6 | «Nací acá, en Villa La Angostura, el nueve de mayo de mil novecientos treinta y seis»; Anselmo, lanchero | OK con `personajes.md` y `cronologia.md`. |
| 7 | «Contó la noche de noviembre de 1952»; «a los dieciséis años» | OK con HS-12 y `cronologia.md`. |
| 8 | «Acá dice que se fue en barco en el cuarenta y siete» / «Más al sur de lo que mira nadie» | INVENCIÓN NUESTRA (pista falsa P-130); no es cita de documento real. OK. |
| 9 | Lista «fotografiada en un archivo de la Marina» | INVENCIÓN NUESTRA (cap-18, HS-13); sin archivo real con nombre ni personas reales. OK. |
| 10 | «Ninguna pasa del siete»; «El primer domingo de mayo»; el «ochenta y cuatro» | OK por calendario (6/5/1984 y 5/5/1996, domingos; HS-13). |
| 11 | «En mayo el lago estaba bajo, todos los años» | Conciencia de Tomás; régimen de lago bajo en otoño NO VERIFICADO. Ver nota 1. |
| 12 | «El chofer del noventa y seis era su padre de usted» | OK con HS-13; intuición de personaje. |
| 13 | «setenta y tres años» (dos veces) | OK (noviembre de 1952 a julio de 2026). |
| 14 | «Setenta años sin abrir la boca» | OK como cifra redonda del visitante. |
| 15 | «En el año de la ceniza» | OK. Cordón Caulle, 2011 (`patagonia-hoy.md`, nivel 3); sin año ni cifra en la página. |
| 16 | Casa de té de Bariloche sin nombre; saquitos sin marca; el chofer del internacional | OK. Sin comercio ni empresa real nombrados. |
| 17 | «dos autos con patente de afuera, estacionados para el fin de semana largo» | OK. Fin de semana largo del 9 al 12/7 (Res. 164/2025 JGM, dos fuentes de nivel 3). |
| 18 | «Hay una casa en el pueblo… Atrás de la escuela» | INVENCIÓN NUESTRA (P-049), sin escuela ni calle con nombre. OK. |
| 19 | «Usted le hizo un servicio a la Patria… Hay generales que no pueden decir lo mismo» | Retórica de personaje; no atribuye nada a una persona real. OK. |
| 20 | «La de allá la levantó mi padre. Con alerce» | OK con `lugares.md` y `personajes.md`. |
| 21 | Reloj de bolsillo «de tapa de níquel con el tiento por cadena»; «Desde la cabaña no lo había abierto» | OK con `glosario.md` y `cronologia.md` (igual que v25). |
| 22 | El reloj no atrasa en el hospital; «En el Brazo, ese reloj se le atrasaba»; «Acá no atrasa» | OK con R15: el hospital, a unos 14-15 km del Brazo por ruta, queda fuera del radio (dossier, necesidad 4). |
| 23 | «Lo del cincuenta y dos lo dije una sola vez, ayer… y a la tarde el visitante lo sabía» | Coherencia interna OK (grabación jue 9 a la mañana, visita jue 9 a la tarde, llamada vie 10). |
| 24 | «Mi padre se ahogó en el 53» / «Lo mataron los que mandan al visitante» | OK con HS-12: el ahogo es la versión del pueblo; el asesinato, INVENCIÓN NUESTRA en boca de personaje. |
| 25 | «Pedro vuela hoy a la tarde, desde Bariloche» (vie 10) | OK. Vuelos frecuentes en julio ([D23]). |
| 26 | «Habían hecho juntos el camino desde Bariloche» | OK, sin cifra de distancia (80-83 km, [D16]). |
| 27 | «Del lado de Malena se cerró una puerta.» (**cambio L243**) | Sin dato real. OK. |
| 28 | «Ninguno se sentó: la señora quedó del lado del suero…» (**cambio L259**) | Sin dato real. OK. |
| 29 | «¿Cuánto aguanta un hombre de sesenta y cuatro en el agua a cinco grados, quieto?» | OK. Pedro, n. 1961: 64 años; Nahuel Huapi en invierno, 5 a 7 °C (`lugares.md`, [D23]). |
| 30 | «Sin mirar al marino, la señora sacó… una hoja cuadriculada» (**cambio L271**) | Sin dato real. OK. |
| 31 | «Un kilo, un minuto, con la astilla: veinticinco minutos, en mayo» | INVENCIÓN NUESTRA (regla de bolsillo, `sistema.md`), dicha por Lucía. No afirma nada sobre supervivencia real en agua fría. OK. |
| 32 | «Yo fui al Brazo en junio, a su cocina, y por mi teléfono supieron lo de la carta» | Hecho interno (cap-16, P-076). OK. |
| 33 | El médico: alta el lunes, a lo del vecino del bote | OK con `cronologia.md` (lunes 13/7). |
| 34 | Radio: «un día como hoy, hace ochenta y un años, un submarino alemán se había rendido en Mar del Plata» | OK. U-530, Mar del Plata, 10/7/1945 (Op-16-Z, nivel 1; [UB]); la escena es el viernes 10/7/2026: 81 años exactos. Sin nombre de submarino, tripulantes, carga ni emisora. |

## Datos dudosos o erróneos

1. **«En mayo el lago estaba bajo, todos los años»**: memoria de Tomás; régimen de lago bajo en otoño NO VERIFICADO (dossier, HS-13). Aceptable en personaje; que el narrador no lo vuelva dato general en otro capítulo. No bloqueante.

## LEYENDA o INVENCIÓN presentada como hecho histórico por el narrador

Ninguna. Las invenciones (Vogel en 1952, el asesinato de Anselmo, la lista de la Marina, las visitas de mayo, el chofer de 1996, la regla de bolsillo, la casa ofrecida) siguen en boca o en conciencia de personajes, o como hechos internos de la ficción, sin anclarse en documentos ni personas reales con nombre. La única efeméride histórica (U-530) es HECHO y se dice sin agregados.

## Citas textuales de obras o documentos reales

Ninguna. Nada para `informes/citas-y-permisos.md`.

## NO VERIFICADO que el capítulo toca (sin afirmarlo)

Camas por habitación; horario de visita; teléfono de la enfermería; duración de la internación (nivel 4); oxígeno en la cabecera; lago bajo en mayo. La prosa los usa sin cifras ni nombres, como pide el dossier.

BLOQUEANTES: 0
