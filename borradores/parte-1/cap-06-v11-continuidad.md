# Continuidad: cap-06 v11 («La loza buena»)

Revisado contra `escaleta/parte-1/cap-06.md`, `.trabajo/contexto-previo-cap-06.md` (la foto después de cap-05 y lo que sabe cada personaje antes de cap-06), `biblia/cronologia.md`, `biblia/glosario.md`, `ledger.md`, `biblia/sistema.md` (R15, R16 y §9), `biblia/hoja-de-estilo.md` y `dossiers/cap-06.md`. Para saber qué cambió consulté `cap-06-v11-cambios.md`, `cap-06-v9-continuidad.md`, `decisiones.md` (deriva de cap-06, filas A-1 a A-9, N-1, N-5, N-7 y N-9) y `capitulos/cap-00.md` (la boca de la galería).

Criterio de citas: entre « » va solo texto copiado de `cap-06-v11.md`. Las versiones anteriores, el ledger, las decisiones y cap-00 van en `código`.

**Qué cambió.** Lo comprobé con un diff. v11 es igual a v9 salvo dos sustituciones, las dos para que el texto vuelva a coincidir con anclas del ledger:
- Línea 79: `Un año, 1996, el visitante había venido con chofer.` → «Un año, el noventa y seis, el visitante había venido con chofer.»
- Línea 61: `a la ladera, arriba, entre los árboles, adonde la tierra se había cerrado` → «a la ladera, al pie, adonde la tierra se había cerrado».

Frente al canónico (`capitulos/cap-06.md`), v11 tiene ahora solo dos de las tres sustituciones de la decisión N-1/N-5/N-9 (N-5 y N-9); la de N-1 quedó deshecha. Volví a leer el capítulo entero. No hay ensamblado de juez, así que el punto 6 no corresponde.

## Reglas del objeto (punto 3)

**Usos del objeto: uno sin contacto (R15) y ninguno con contacto.** Los dos cambios no tocan ningún uso, pero el de la línea 61 cambia hacia dónde mira Tomás cuando cobra R15 (ver B-1).

1. **Los once minutos en la ventana.** Primera vez que se muestra R15, sin entenderla. La espera no cobra; cobra la ladera cuando la vista se queda ahí: «La vista se le fue del camino al agua y del agua a la ladera, al pie, adonde la tierra se había cerrado, y ahí paró, en lo que el visitante venía a preguntarle todos los años sin preguntárselo.» Condiciones de `sistema.md` §8: núcleo despierto, campo hondo de 2026, unos dos kilómetros. Minutos en blanco; el costo se ve en las cosas y en el cuerpo: «El reloj de la cocina marcaba las seis y dieciséis.», «La taza de la izquierda tenía encima una luz gris, pareja, la misma que la otra.», «A Tomás le dolía la cadera de estar parado, y no se acordaba de haber estado parado tanto.» Ningún efecto físico (§9).
2. **Los relojes no hacen nada.** Los atrasa él: «le corrió el minutero para atrás, hasta las seis y seis, que era la hora que él tenía en el cuerpo». A la noche la radio lo desmiente. Él lo explica con la vejez (PF-07): «Así empezaba, pensó, a su edad.» La posdata no une los relojes con la ladera.
3. **R16, de fondo.** «Tomás sabía dónde estaba el pie de la ladera porque lo miraba todas las noches.» Se muestra y no se explica.
4. **Escena 3.** Sin pérdida en página; Tomás atiende al motor, no a lo que hay adentro. Los minutos de más de las nueve («Esta vez eran más.») quedan fuera de página, como registra la cronología.
5. **Nada antes de tiempo.** No se dice que el objeto está vivo ni que graba. No aparecen `galería`, `cueva`, `boca de agua` ni `casco`. Ninguna regla resuelve nada. El costo pesa: «Lo que no le gustaba era pensar que alguien entrara a la casa en uno de esos ratos y lo encontrara de pie en la ventana, con la boca abierta.»

## Problemas

### B-1. «al pie» vuelve a poner la tierra cerrada donde cap-00 no la pone (BLOQUEANTE, punto 1; regresión de la decisión N-1). Nuevo en v11

> «La vista se le fue del camino al agua y del agua a la ladera, al pie, adonde la tierra se había cerrado, y ahí paró»

Contradice cap-00: `La boca estaba unas decenas de metros arriba, entre los árboles` (es además ancla de P-025 en el ledger), y la tierra que se cierra es esa boca (`La boca ya no estaba. En su lugar había un derrumbe de tierra suelta y piedras partidas`). El lector de cap-00 sabe que la tierra se cerró arriba, no al pie. Contradice también `decisiones.md` (deriva de cap-06, N-1, 2026-11-04), que eligió corregir el capítulo precisamente por esto ("deja en página un dato contra cap-00 en la primera vez que el lector ve a Tomás mirar la ladera") y descartó cerrar sin tocar. Y suma con la escena 3 («Venía de abajo de la ladera, del agua al pie de la ladera, a dos kilómetros.»): la tierra cerrada al pie y la lancha al pie acercan la mirada a la boca de agua antes de lo que permite `revelaciones.md` §4 (antes de cap-22 nadie dice dónde está la galería).

El escritor de v11 lo cambió para que coincidiera el ancla vieja del ledger, y lo avisó en `cap-06-v11-cambios.md`. La que estaba mal era el ancla, no el texto (A-2 de `cap-06-v7-continuidad.md` y de `cap-06-v9-continuidad.md`).

**Sugerencia:** volver a la frase de la decisión N-1, la de v9 y el canónico: `La vista se le fue del camino al agua y del agua a la ladera, arriba, entre los árboles, adonde la tierra se había cerrado, y ahí paró`. El resto del párrafo queda igual. El ancla se corrige en el cierre (A-1).

### A-1. El ancla de P-060 en el ledger tiene que cambiar, no el texto (AJUSTA, para el cierre). Viene de v7

La primera ancla de P-060 en `ledger.md` sigue siendo `La vista se le fue del camino al agua y del agua a la ladera, al pie, adonde la tierra se había cerrado, y ahí paró`. Mientras siga así, `libro.py siembras` la va a marcar como siembra perdida cada vez que el texto cumpla N-1, y el escritor la va a "restaurar" otra vez (es lo que pasó entre v9 y v11). **Sugerencia (modo cierre, la hace continuidad):** reemplazar esa ancla por `La vista se le fue del camino al agua y del agua a la ladera, arriba, entre los árboles, adonde la tierra se había cerrado, y ahí paró`, copiada del texto cerrado; y en la descripción de P-025 sacar `deriva de cap-06, N-1: «al pie» acerca la mirada al agua más de lo que revelaciones.md §4 quiere antes de cap-22` o anotar que se resolvió con `arriba, entre los árboles`. Las otras dos anclas de P-060 («El reloj de la cocina marcaba las seis y dieciséis.» y «y no se acordaba de haber estado parado tanto») están en el texto.

### Notas (no cuentan)

- **N-a. «el noventa y seis» está bien.** «Un año, el noventa y seis, el visitante había venido con chofer.» coincide con el ancla de P-017 en el ledger y con la decisión N-1/N-5/N-9 de `decisiones.md`, que dice expresamente que «el noventa y seis» no se toca. El dato es el mismo que la cronología (`1996, primer domingo de mayo`) y las fichas de cap-14, cap-16, cap-18, cap-20, cap-27 y cap-34. Es la A-1 de `cap-06-v9-continuidad.md`, que ya no corre: el CORREGIR de v8 iba contra una decisión. El aviso de `cap-06-v11-cambios.md` tiene razón en algo: la hoja de estilo pide años en cifras y no registra la excepción, así que el mecánico lo va a volver a marcar. **Pedido al corrector (cierre):** anotar en `biblia/hoja-de-estilo.md` que un año dicho por un personaje en el habla o en su pensamiento puede ir en letras (`el noventa y seis`, cap-06), o que el mecánico de cap-06 lo deje como DUDA y no como CORREGIR.
- **N-b. Foto `escaleta/estado-hilos/cap-06.md`.** Sigue pendiente lo de la N-b de v9: en Voces, `—cortó el hilo con los dientes—` en minúscula; el texto dice «—Cortó el hilo con los dientes—». Y si la foto o el resumen citan la frase de la línea 61, tienen que tomar la versión del cierre.
- **N-c. Pedidos abiertos de `decisiones.md` que no dependen de v11.** Siguen los de cierre: P-002 (el sedán blanco de cap-07), el reloj de Anselmo, `el vecino` y `el muelle de tablas` en el glosario.

### Comprobado sin problema

- **Datos.** Domingo 3 de mayo de 2026, primer domingo del mes. Setenta y tres visitas (1953 a 2025), dos cambios de visitante. Tomás tenía dieciséis años en noviembre de 1952; la escuela de 1943 cuadra con su nacimiento en mayo de 1936; el narrador no dice su edad. La oreja «buena» es la derecha. El reloj de Anselmo: «la tapa de níquel pelada en el borde y un tiento de cuero trenzado en lugar de cadena». «LA FÍSICA DE LOS MARCIANOS» y la credencial con el pelo largo coinciden con cap-05 y con la foto de cap-05 (filtración del jueves 30). El Cruce, la Chola, la huella, el guardaganado, los coihues, el ueste, el bajo de los juncos, el muelle de tablas, el colectivo de Chile y «P. D.» como en el glosario. La carta va en bloque citado, un párrafo por línea, con la fecha en cifras, igual que en la tabla de textos que se repiten. Las cifras de los relojes de la noche coinciden con A-5 de `decisiones.md` y con la cronología.
- **Horas.** En letras en la narración y el diálogo; en cifras solo la fecha de la carta.
- **Punto de vista.** Todo es de Tomás. Hollis es «el caballero», sin nombre ni estados interiores. La panadera, el vecino y el chofer, desde afuera. Tomás reconoce «lote de Huemul» por la ventana de 1951 (contexto previo: lo vio en el Laboratorio 2) y no nombra a Lucía. Sin anticipaciones.
- **Promesas (punto 4).** Siembra P-017, P-019, P-047, P-060 y P-076; hace avanzar P-002, P-020, P-024, P-025 y P-120. No paga nada. Todas las anclas de cap-06 en el ledger están en v11 letra por letra, incluida la primera de P-017. La primera de P-060 está en el texto solo porque el texto volvió a la frase equivocada (B-1 y A-1).
- **Trama (punto 5).** No hay deriva nueva fuera de B-1. HS-17 (el té suspendido) y `facciones.md` §6.2 (Hollis en Villa La Angostura, la lancha sin luces) siguen como en v9.

BLOQUEANTES: 1
AJUSTA: 1
