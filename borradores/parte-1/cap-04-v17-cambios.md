# cap-04 v17: cambios (modo 3, corrección sin juez)

Base: `cap-04-v17.md`, copia de v16 (canónico, idéntica a `capitulos/cap-04.md`).

## Pendientes atendidos

### 1. BLOQUEANTE continuidad (`cap-04-v15-continuidad.md`, problema 1): ancla perdida de P-158
Sin cambio en la prosa. El informe ofrecía dos salidas: restaurar en L53 «sin levantar los ojos del poder» o alinear el ancla del ledger con la página. El ledger ya tomó la segunda: la columna `ancla` de P-158 dice hoy «Después preguntó si el señor Javier Freire estaba en condiciones.», con la nota «(Alfa, v15: sale «sin levantar los ojos del poder»; el ancla se alinea con la página.)». Esa frase está en v17, L53, carácter por carácter:

> Después preguntó si el señor Javier Freire estaba en condiciones.

Restaurar la versión vieja rompería el ancla vigente. `libro.py siembras` da `perdidas: []`. L15 («al que no levantaba la vista de su carpeta») queda como está: el cambio sugerido allí solo hacía falta si se restauraba la frase vieja.

### 2. Siembra perdida: P-158
Es el mismo problema que el 1, y se resuelve igual: el ancla vigente está en página (L53) y la herramienta no la marca como perdida. Sin cambio.

## Lo que no se corrigió
Nada queda pendiente. v17 es igual a v16; los dos pendientes de `informes/pendientes.md` pueden marcarse RESUELTO (ledger alineado, ancla en página).
