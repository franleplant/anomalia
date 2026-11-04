# Continuidad: cap-06 v9 («La loza buena»)

Revisado contra `escaleta/parte-1/cap-06.md`, `.trabajo/contexto-previo-cap-06.md` (la foto después de cap-05 y lo que sabe cada personaje antes de cap-06), `biblia/cronologia.md`, `biblia/glosario.md`, `ledger.md`, `biblia/sistema.md` (R15, R16 y §9), `biblia/hoja-de-estilo.md` (Números y fechas, y la tabla de textos que se repiten) y `dossiers/cap-06.md`. Para saber qué cambió consulté `cap-06-v9-cambios.md` y `cap-06-v7-continuidad.md`.

Criterio de citas: entre « » va solo texto copiado de `cap-06-v9.md`. Las versiones anteriores y el ledger van en `código`.

**Qué cambió.** Lo comprobé con un diff. v9 es igual a v7 salvo una sustitución, la del CORREGIR mecánico de v8 (en la hoja de estilo, los años van en cifras): `Un año, el noventa y seis, el visitante había venido con chofer.` pasó a «Un año, 1996, el visitante había venido con chofer.». Frente al canónico (`capitulos/cap-06.md`), v9 tiene las tres sustituciones de `decisiones.md` (N-1, N-5 y N-9) y esta. Volví a leer el capítulo entero. No hay ensamblado de juez, así que el punto 6 no corresponde.

## Reglas del objeto (punto 3)

**Usos del objeto: uno sin contacto (R15) y ninguno con contacto.** v9 no cambia nada de esto.

1. **Los once minutos en la ventana.** Es la primera vez que se muestra R15, y Tomás no la entiende. La espera no le cobra nada. Cobra la ladera, cuando la vista se queda ahí: «La vista se le fue del camino al agua y del agua a la ladera, arriba, entre los árboles, adonde la tierra se había cerrado, y ahí paró, en lo que el visitante venía a preguntarle todos los años sin preguntárselo.» Se cumplen las condiciones de `sistema.md`: el núcleo despierto, el campo hondo de 2026 y unos dos kilómetros con la ladera a la vista. Los minutos son en blanco. El costo se ve en las cosas y en el cuerpo: «El reloj de la cocina marcaba las seis y dieciséis.», «La taza de la izquierda tenía encima una luz gris, pareja, la misma que la otra.», «A Tomás le dolía la cadera de estar parado, y no se acordaba de haber estado parado tanto.» No hay ningún efecto físico (§9).
2. **Los relojes no hacen nada.** Los atrasa él: «le corrió el minutero para atrás, hasta las seis y seis, que era la hora que él tenía en el cuerpo». A la noche la radio lo desmiente. Tomás lo explica con la vejez (PF-07): «Así empezaba, pensó, a su edad.» La posdata no une los relojes con la ladera.
3. **R16, de fondo.** «Tomás sabía dónde estaba el pie de la ladera porque lo miraba todas las noches.» Se muestra y no se explica.
4. **Escena 3.** No hay pérdida en página. Tomás mira el pie de la ladera atento al motor y no a lo que hay adentro. Los minutos de más que marcan los relojes a las nueve («Esta vez eran más.») quedan fuera de página, como ya registra la cronología.
5. **Nada antes de tiempo.** No se dice que el objeto está vivo ni que graba. No aparecen `galería`, `cueva`, `boca de agua` ni `casco`. Ninguna regla resuelve nada. El costo pesa (Segunda Ley): «Lo que no le gustaba era pensar que alguien entrara a la casa en uno de esos ratos y lo encontrara de pie en la ventana, con la boca abierta.»

## Problemas

### A-1. El ancla de P-017 en el ledger ya no está en el texto (AJUSTA, para el cierre). Nuevo en v9

La primera ancla de P-017 en `ledger.md` es `Un año, el noventa y seis, el visitante había venido con chofer.` Después del CORREGIR de v8 el texto dice:

> «Un año, 1996, el visitante había venido con chofer.»

`libro.py siembras` va a fallar en esa ancla. El cambio es correcto: la hoja de estilo pide los años en cifras, y la ficha (beat 7, P-017), la cronología (`1996, primer domingo de mayo`) y las fichas de cap-14, cap-16, cap-18, cap-21, cap-27 y cap-34 dicen 1996. El dato no cambia, así que el capítulo queda como está y se corrige el ledger. Las otras dos anclas de P-017 siguen en el texto letra por letra. **Sugerencia (modo cierre):** en P-017, reemplazar la primera ancla por «Un año, 1996, el visitante había venido con chofer.» y, en la descripción, `el noventa y seis` por `1996`.

### A-2. El ancla de P-060 en el ledger sigue vieja (AJUSTA, para el cierre). Viene de v7

Es la A-1 de `cap-06-v7-continuidad.md` y sigue sin corregir. El ledger todavía tiene `La vista se le fue del camino al agua y del agua a la ladera, al pie, adonde la tierra se había cerrado, y ahí paró`. Por la decisión N-1 de `decisiones.md`, el texto dice:

> «La vista se le fue del camino al agua y del agua a la ladera, arriba, entre los árboles, adonde la tierra se había cerrado, y ahí paró»

`cap-06-v9-cambios.md` hace bien en no volver a «al pie». **Sugerencia (modo cierre):** reemplazar el ancla por la frase de arriba, copiada exacta. Las otras dos anclas de P-060 («El reloj de la cocina marcaba las seis y dieciséis.» y «y no se acordaba de haber estado parado tanto») siguen en el texto.

### Notas para el cierre (no cuentan)

- **N-a. Descripción de P-025 en el ledger.** Todavía dice `deriva de cap-06, N-1: «al pie» acerca la mirada al agua más de lo que revelaciones.md §4 quiere antes de cap-22`. Esa deriva se resolvió en v7, así que hay que sacarla o anotar que se resolvió con «arriba, entre los árboles».
- **N-b. Foto `escaleta/estado-hilos/cap-06.md`.** En Voces todavía cita `—cortó el hilo con los dientes—` en minúscula, y el texto dice «—Cortó el hilo con los dientes—». La rehace el cierre. La ancla de P-020 (`¿La de Hitler?`) no se ve afectada.
- **N-c. Pedidos abiertos de `decisiones.md` que no dependen de v9.** Siguen pendientes los de la N-d de `cap-06-v7-continuidad.md`: el sedán de cap-07 en P-002, y el reloj de Anselmo y `el vecino` en el glosario.
- **N-d. «1996» en el pensamiento de Tomás.** La cifra va en el discurso indirecto libre de un hombre que fecha sus cartas en cifras («3 de mayo de 2026.»), y no suena ajena a su voz. El tono hablado de `el noventa y seis` se pierde, pero es lo que pide la hoja de estilo.

### Comprobado sin problema

- **Datos.** Domingo 3 de mayo de 2026, primer domingo del mes. Las setenta y tres visitas van de 1953 a 2025, con dos cambios de visitante (glosario: Zubiría, su segundo y Olaciregui). Tomás tenía dieciséis años en noviembre de 1952 y en la primera visita. La escuela de 1943 cuadra con su nacimiento en mayo de 1936. El narrador no dice su edad. La oreja «buena» es la derecha (en cap-00 quedó sordo del lado izquierdo). El reloj de Anselmo tiene «la tapa de níquel pelada en el borde y un tiento de cuero trenzado en lugar de cadena». «LA FÍSICA DE LOS MARCIANOS» y la foto de la credencial con el pelo largo coinciden con cap-05 y con la foto de cap-05 (la filtración del jueves 30). El Cruce, la Chola, la huella, el guardaganado, los coihues, el ueste, el bajo de los juncos, el muelle de tablas, el colectivo de Chile y «P. D.» se escriben como en el glosario. La carta va en bloque citado, con la fecha en cifras. 1996 coincide con la cronología y con todas las fichas que lo usan.
- **Horas.** Están en letras en la narración y en el diálogo («las seis y cinco», «las seis y dieciséis», «las nueve menos doce»). En cifras quedan solo la fecha de la carta y ahora el año.
- **Punto de vista.** Todo es de Tomás. Hollis es «el caballero», sin nombre ni estados interiores. La panadera, el vecino y el chofer se ven desde afuera. Nadie actúa sobre algo que no sabe: Tomás reconoce «lote de Huemul» por la ventana de 1951 y no nombra a Lucía. No hay anticipaciones.
- **Promesas (punto 4).** Siembra P-017, P-019, P-047, P-060 y P-076, y hace avanzar P-002, P-020, P-024, P-025 y P-120. No paga nada. Todas las anclas de cap-06 en el ledger están en v9 letra por letra (P-019, P-020, P-047, P-076 y P-120, y las otras de P-017 y P-060), salvo las dos de A-1 y A-2.
- **Trama (punto 5).** No hay deriva nueva. HS-17 (el té suspendido) y `facciones.md` §6.2 (Hollis en Villa La Angostura, la lancha sin luces) siguen como en v7.

BLOQUEANTES: 0
AJUSTA: 2
