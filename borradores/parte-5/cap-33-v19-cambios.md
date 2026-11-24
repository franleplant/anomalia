# cap-33 v19: cambios (modo 3, corrección sin juez)

## Siembra perdida P-521: no corregida (falso positivo)

Pedido: restaurar «la mano que tenía en la rodilla se fue cerrando, un dedo y después otro, hasta q[uedar en puño]» (P-521) en cap-33.

No se tocó el texto. v19 queda idéntica a v18.

Motivo:
- Esa frase nunca estuvo en cap-33: no aparece en ninguna versión `cap-33-v*.md`. Es el ancla del **progreso en cap-34** (alfa, v11), y está en `capitulos/cap-34.md` y en `cap-34-v11` a `v16`.
- El ledger (fila P-521, cierre de cap-33 sobre v18) dice expresamente: «Los dedos no se cierran en cap-33 ("Olaciregui siguió en el agua, con la mano cerrada."): el progreso de los dedos sigue para cap-34.» Ponerla en cap-33 adelantaría el progreso, duplicaría la imagen de cap-34 y gastaría antes de tiempo el pago de cap-37 («Los dedos se iban cerrando de a uno.»).
- El ancla propia de cap-33 en P-521, «En la orilla, Olaciregui le dio la espalda al de los guantes.», está intacta en v19.

Causa probable: `libro.py siembras` busca todas las anclas de la fila en el capítulo de la columna de siembra (cap-33), aunque la segunda ancla es de un progreso en cap-34. Para continuidad: anotar el ancla de cap-34 de modo que el chequeo la busque en cap-34 (o ajustar `fuentes_de_siembra`/`anclas_de`). No es un cambio de prosa.
