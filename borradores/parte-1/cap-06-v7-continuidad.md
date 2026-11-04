# Continuidad: cap-06 v7 («La loza buena»)

Revisado contra `escaleta/parte-1/cap-06.md`, `.trabajo/contexto-previo-cap-06.md` (foto después de cap-05 y lo que cada personaje sabe antes de cap-06), `biblia/cronologia.md`, `biblia/glosario.md`, `ledger.md`, `biblia/sistema.md` (R15, R16, §9), `biblia/hoja-de-estilo.md` (tabla de textos que se repiten) y `dossiers/cap-06.md`. Para ver qué cambió y por qué consulté `cap-06-v7-cambios.md`, `cap-06-v5-continuidad.md` y la fila de `decisiones.md` del 2026-11-04 (N-1, N-5 y N-9).

Criterio de citas: entre « » va solo texto copiado de `cap-06-v7.md`. El texto anterior (v5, v6 o el canónico) va en `código`.

**Qué cambió.** v7 es el canónico (`capitulos/cap-06.md`, igual a v5 y v6) con tres sustituciones y nada más, comprobado con un diff: N-1 (la ladera «arriba, entre los árboles»), N-5 («el ciprés chisporroteaba al prender») y N-9 («—Cortó el hilo con los dientes—»). Las tres coinciden letra por letra con lo que pidió `decisiones.md`. El resto del capítulo ya lo revisó `cap-06-v5-continuidad.md` y lo volví a leer entero. No hay ensamblado de juez, así que el punto 6 no corresponde.

## Reglas del objeto (punto 3)

**Usos del objeto: uno sin contacto (R15) y ninguno con contacto.**

1. **Los once minutos en la ventana.** R15 se muestra por primera vez y sin entender. La espera de las cuatro a las seis no le cobra nada: cobra la ladera, desde que la vista se le queda ahí: «La vista se le fue del camino al agua y del agua a la ladera, arriba, entre los árboles, adonde la tierra se había cerrado, y ahí paró, en lo que el visitante venía a preguntarle todos los años sin preguntárselo.» Se cumplen las condiciones de `sistema.md` (núcleo, campo hondo de 2026, vigilia, unos dos kilómetros con la ladera a la vista). Los minutos llegan en blanco, que es lo que toca a esa distancia. El costo se ve en las cosas y en el cuerpo: «El reloj de la cocina marcaba las seis y dieciséis.», «La taza de la izquierda tenía encima una luz gris, pareja, la misma que la otra.», «A Tomás le dolía la cadera de estar parado, y no se acordaba de haber estado parado tanto.» No hay ningún efecto físico (§9).
   - Con N-1 la escena queda mejor atada. A las seis y cinco la ladera tiene luz «en la parte de arriba, en las copas», que es adonde se le va la vista. Al volver, «En la ladera de enfrente la parte de arriba también estaba oscura». La luz que se fue del lugar que miraba mide la pérdida sin que nadie lo diga. También coincide con cap-00, donde la boca estaba `unas decenas de metros arriba, entre los árboles`.
2. **Los relojes no hacen nada (R-24).** Los atrasa él: «le corrió el minutero para atrás, hasta las seis y seis, que era la hora que él tenía en el cuerpo». La radio lo desmiente a la noche. Tomás lo explica con la vejez (PF-07): «Así empezaba, pensó, a su edad.» La posdata no une los relojes con la ladera.
3. **R16, de fondo.** «Tomás sabía dónde estaba el pie de la ladera porque lo miraba todas las noches.» Se muestra y no se explica.
4. **Escena 3.** No hay pérdida en página. Tomás mira el pie de la ladera atento al motor, no a lo que hay adentro, y el capítulo cierra en la imagen. Los minutos de más que marcan los relojes a las nueve quedan fuera de página (A-5 de v5, ya en la cronología).
5. **Nada antes de tiempo.** No se dice que el objeto está vivo ni que graba. No aparecen `galería`, `cueva`, `boca de agua` ni `casco`. «arriba, entre los árboles» ubica la tierra que se cerró en la ladera, sin boca ni distancia, y `decisiones.md` (N-1) lo eligió a propósito frente al `al pie` anterior, que acercaba la mirada a la boca de agua. Ninguna regla resuelve nada. El costo pesa (Segunda Ley): «Lo que no le gustaba era pensar que alguien entrara a la casa en uno de esos ratos y lo encontrara de pie en la ventana, con la boca abierta.»

## Problemas

### A-1. El ancla de P-060 en el ledger ya no está en el texto (AJUSTA, para el cierre)

La primera ancla de P-060 en `ledger.md` es `La vista se le fue del camino al agua y del agua a la ladera, al pie, adonde la tierra se había cerrado, y ahí paró`. Con N-1 el texto dice ahora:

> «La vista se le fue del camino al agua y del agua a la ladera, arriba, entre los árboles, adonde la tierra se había cerrado, y ahí paró»

`libro.py siembras` va a fallar en esa ancla. El cambio es deliberado (`decisiones.md`, N-1), así que se corrige el ledger y no el capítulo. **Sugerencia (modo cierre):** reemplazar el ancla por la frase de arriba, copiada exacta. Las otras dos anclas de P-060 siguen en el texto.

### Notas para el cierre (no cuentan)

- **N-a. P-025 en el ledger.** La descripción todavía dice `deriva de cap-06, N-1: «al pie» acerca la mirada al agua más de lo que revelaciones.md §4 quiere antes de cap-22`. Esa deriva ya está resuelta en v7. Hay que sacarla o decir que se resolvió con «arriba, entre los árboles». La cita del progreso, «adonde la tierra se había cerrado», sigue en el texto.
- **N-b. La foto `escaleta/estado-hilos/cap-06.md`.** En Voces, la línea de la panadera cita `—cortó el hilo con los dientes—` en minúscula, y ahora es «—Cortó el hilo con los dientes—». La nota N-1 de la sección de AJUSTA quedó vieja. La fila H-01 sigue valiendo.
- **N-c. La cronología** (fila del 3/5, 18:05 a 18:16) cita «adonde la tierra se había cerrado», que sigue en el texto. Se puede agregar «arriba, entre los árboles», pero no hace falta.
- **N-d. Pedidos de `decisiones.md` que siguen abiertos y no dependen de v7:** P-002 en el ledger todavía dice `el sedán gris` de cap-07 y `la pick-up gris y el sedán gris de cap-07 pueden leerse como el mismo seguidor` (A-6: el sedán pasa a blanco). En el glosario faltan el reloj de Anselmo (A-9) y `el vecino` sin la nota de los dos vecinos (N-7).
- **N-e. El pie y lo de arriba.** Al anochecer Tomás mira la tierra que se cerró «arriba, entre los árboles». De noche sabe «dónde estaba el pie de la ladera porque lo miraba todas las noches» y oye el motor «del agua al pie de la ladera». No se contradicen: mira la ladera entera todas las noches y el motor está en el agua. Ninguna ficha debe leer «el pie» como el lugar donde se cerró la tierra.

### Comprobado sin problema

- **Datos.** Domingo 3 de mayo de 2026, primer domingo del mes. Las setenta y tres visitas van de 1953 a 2025, con dos cambios de visitante (el glosario: Zubiría, su segundo, Olaciregui). Tomás tiene dieciséis años en la primera visita y en noviembre de 1952, y la escuela de 1943 cuadra con mayo de 1936. El narrador no dice su edad. La oreja derecha es «la buena». El reloj de Anselmo tiene «la tapa de níquel pelada en el borde y un tiento de cuero trenzado en lugar de cadena». «LA FÍSICA DE LOS MARCIANOS» coincide con el glosario y con cap-05. El Cruce, la Chola, el guardaganado, la huella, los coihues, el ueste, el bajo de los juncos y el colectivo de Chile están escritos como en el glosario.
- **N-5.** «el ciprés chisporroteaba al prender» deja la estufa en brasas callada a las nueve, que es lo que pide el dossier (problema 3) para que el motor se oiga a dos kilómetros.
- **N-9.** «—¿La de Hitler? —Cortó el hilo con los dientes—.» es solo corrección de estilo y no cambia nada de continuidad. La ancla de P-020 (`¿La de Hitler?`) sigue en el texto.
- **Punto de vista.** Todo es de Tomás. Hollis es «el caballero», sin nombre y sin estados interiores, y su única palabra es «*Okay*». La panadera, el vecino y el chofer se ven desde afuera. No hay anticipaciones.
- **Promesas (punto 4).** Siembra P-017, P-019, P-047, P-060 y P-076, y hace avanzar P-002, P-020, P-024, P-025 y P-120. No paga nada. Todas las anclas de cap-06 en el ledger están en v7 letra por letra (P-017, P-019, P-020, P-047, P-076 y P-120), salvo la de P-060 (A-1).
- **Trama (punto 5).** Sin deriva nueva. N-1 deja el capítulo más cerca de cap-00 y de `revelaciones.md` §4. HS-17 (el té suspendido) y `facciones.md` §6.2 (Hollis en Villa La Angostura, la lancha sin luces) siguen como en v5.

BLOQUEANTES: 0
AJUSTA: 1
