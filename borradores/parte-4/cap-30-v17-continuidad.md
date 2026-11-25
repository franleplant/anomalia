# Continuidad: cap-30 v17 («Vista al frente»)

Modo revisión. Leídos: `borradores/parte-4/cap-30-v17.md`, `cap-30-v17-cambios.md`, `cap-30-v15-continuidad.md` (la revisión anterior), `escaleta/parte-4/cap-30.md`, `.trabajo/contexto-previo-cap-30.md`, las filas de cap-30 de `biblia/cronologia.md` (dom 19 y lun 20), las filas del glosario de la boca de tierra, la barcaza y la playa de la galería, las filas del ledger con anclas de cap-30, `libro.py sabe cap-31` (solo las filas de cap-30) y `dossiers/cap-30.md`. Citas de otros archivos entre ‹ ›; entre « », solo texto de la v17.

La v17 no es ensamblada por el juez: es la v16 (= `capitulos/cap-30.md`) con cinco correcciones sin juez. El `diff` contra la v16 da cinco líneas (111, 123, 135, 155 y 255), las mismas de `cap-30-v17-cambios.md`. El resto de la página es el que revisaron las v13 y v15. Aquí se revisan esas cinco líneas, se vuelve a comprobar el punto 3 y se comprueban todas las anclas.

## 1. Reglas del objeto (punto 3)

Sin cambios desde la v15; ninguna de las cinco líneas toca un uso:
- **Sábado, la ladera de noche:** lámparas, no el núcleo («Pedro tuvo la lámpara quieta en el cuadro hasta que otra se le acercó y las dos se fueron juntas para adentro.»). Sin costo. OK.
- **El bote de la tarde:** Tomás corta por vigilancia («De día nos ven desde la boca.»). La línea 123 cambia el gesto de Pedro, no lo que hace: sigue mirando agua, no el núcleo. OK.
- **La noche en la playa (R15, Segunda Ley):** la línea 155 cambia la llegada, no el uso. El uso sigue entero: «Pedro recorrió la franja con el casco en la cabeza, el casco contra la pared de la cámara, como se lo había contado Lucía, y buscó dónde iba a frenar si se les soltaba.»; costo en el reloj de Anselmo («La aguja grande estaba lejos de donde Pedro la había visto al bajar.») y en el cuerpo («la mano no se le abrió»). OK.
- **Lunes:** «Pedro levantó los prismáticos para ella y para nada más.» Sin costo. OK.
- Nada se resuelve con el objeto, nada fuera de la Anomalía, nada revelado antes de tiempo.

## 2. Las cinco líneas (puntos 1, 2 y 6)

- **L. 111 (sale «Nadie llamó.»):** la ficha (beat 4) tiene ‹Nadie lo llama.›, pero el dato sigue implícito: lo que encontró Gendarmería lo sabe esa noche por la secretaria («A la noche, por el mismo teléfono, la secretaria le leyó el acta de los gendarmes»). Ninguna fila de memoria depende de la frase. OK.
- **L. 123:** «Pedro puso la línea de la lancha contra la de las boyas y no le encontró la razón.» La pista de P-088 sigue en página (Pedro compara las dos líneas y no entiende), pero el ancla del ledger cambia: ver A-1.
- **L. 135 (sale «el helicóptero era de ellos»):** el dictado sigue enlazando («Iban a cargar en la playa. Lucía tardó en repetir eso último.» / «—El plan la descartaba.»). Ningún capítulo posterior nombra el helicóptero (grep sobre `capitulos/`), y la página todavía lo ata a los de afuera por Tomás («—Ese ruido no es de acá —dijo Tomás.») y por la caleta de las lanchas, que viene enseguida. No hay pago perdido. Pero la memoria y la ficha lo dan por dicho: ver A-2.
- **L. 155:** «al pie, una franja angosta de canto rodado que a dos pasos del agua se iba a lo hondo.» Sale «la playa de la galería» del cruce, pero el lugar ya está nombrado a mediodía («volvió por encima de la playa de la galería») y a la tarde («pegada a la playa de la galería»). La franja de canto rodado es la misma que Pedro pisa después («Caminó por la franja tanteando con las botas.») y lo de «un paso más afuera, el fondo dejaba de estar» no choca con «a dos pasos del agua»: es la misma caída vista desde el bote y desde el agua. Coincide con la cronología (dom 19, noche: ‹tantea la franja de canto rodado (un paso más afuera no hay fondo›). OK.
- **L. 255:** «Olaciregui habló con la voz del Centro Naval, la de pedir té.» Sin efecto de continuidad. OK.

## 3. Problemas

No hay bloqueantes.

### A-1. El ancla de P-088 cambió (AJUSTA; obligatorio en el cierre)
- Cita: «Pedro puso la línea de la lancha contra la de las boyas y no le encontró la razón.»
- El ledger, P-088, cierre de cap-30, tiene como ancla ‹Pedro siguió con los ojos la línea de la lancha y la de las boyas, una contra otra, y no le encontró la razón.›. Es la única ancla de la v16 que no está letra por letra en la v17 (comprobadas las nueve anclas del ledger que estaban en la v16). La siembra no se pierde para el lector: la pista entera sigue en página. Pero en cuanto la v17 pase a `capitulos/cap-30.md`, `libro.py siembras` la va a dar por perdida y la va a anotar como bloqueante.
- Sugerencia: en el cierre, reemplazar en la columna `ancla` de P-088 la frase vieja por «Pedro puso la línea de la lancha contra la de las boyas y no le encontró la razón.» y, en la nota de cierre de cap-30, cambiar ‹Pedro siguió con los ojos…› por la misma frase. No hace falta restaurar la frase vieja en la página (el corrector la sacó como gesto de relleno). La ficha (P-088 y beat 4: ‹Pedro sigue el bote con los ojos›) describe, no cita; se puede dejar.

### A-2. El helicóptero ya no es «de ellos» en página (AJUSTA; memoria del libro)
- Cita (v16, línea que sale): ‹el helicóptero era de ellos›. En la v17, el helicóptero queda solo como «—Ese ruido no es de acá —dijo Tomás.»
- Todavía lo dan por dicho: `biblia/cronologia.md`, dom 19/7, tarde, de vuelta (‹el helicóptero es de ellos›); `quien-sabe-que.md`, cap-30, las filas de Pedro (‹el helicóptero del mediodía es de ellos›) y de Lucía (‹el helicóptero es de ellos›); la ficha, decisión del beat 4 (‹las lanchas, la sonda pegada a la costa, el helicóptero›) y Caroline (‹Pedro deduce que el helicóptero es de Wade›).
- Ningún capítulo posterior lo usa, así que no rompe nada. Sugerencia: en el cierre, quitar el helicóptero del dictado en la cronología y en las dos filas de `quien-sabe-que.md` (Pedro lo ve y Tomás dice que no es de acá; ni Pedro lo atribuye ni Lucía lo sabe por él). Las fichas futuras no pueden suponer que Lucía sabe del helicóptero de Wade por cap-30.

## 4. Promesas (punto 4)

- **Anclas del ledger presentes en la v16:** nueve. Ocho siguen letra por letra en la v17, entre ellas «El doctorcito firma.» (P-049), «El americano medía la orilla.» (P-088, primera ancla) y «Quedate lejos esta semana.». La novena es P-088 (A-1).
- **Pagos con siembra previa:** sin cambios desde la v15. Ningún pago sin siembra.
- Lo que la ficha dice que siembra (P-088, P-105, P-092, P-074, P-516, P-049 como progreso sin oferta) sigue en página.

## 5. Trama (punto 5)

Sin ROMPE. Las correcciones no tocan hechos de la historia secreta ni de las facciones; lo único que se pierde es la atribución explícita del helicóptero (A-2), que no tiene pago.

## 6. Costuras

No aplica (no es ensamblada por el juez).

BLOQUEANTES: 0
AJUSTA: 2
