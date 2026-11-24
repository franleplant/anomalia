# cap-26 v14: continuidad (modo revisión)

Base: `borradores/parte-4/cap-26-v14.md` (= v13 cerrado en `capitulos/cap-26.md` + las cinco correcciones de `cap-26-v14-cambios.md`; v15 es idéntica a v14). Contra: ficha, `.trabajo/contexto-previo-cap-26.md` (con cap-25 en v16), cronología, glosario, ledger, `biblia/sistema.md`, dossier, `biblia/hoja-de-estilo.md`. Revisé el texto entero y, en detalle, lo que cambió desde v10 (la última revisión completa, `cap-26-v10-continuidad.md`) y lo que el recierre de cap-25 v16 deja a este capítulo.

## Reglas del objeto (punto 3)

El objeto no está en escena; ningún uso. Se leen sus reglas en documentos de otros:
- R15: «Quedó de pie, ausente, 11 minutos.» (el marinero R., desde la escotilla; «Él no tocó nada.»), y Lucía: «Yo lo medí, en la galería. A un palmo, sin tocar.» (cap-22). Coincide. La cifra pasó de letras a número en el documento inserto: lo pide la hoja de estilo (‹cualquier número dentro de un documento inserto›).
- Contacto: «Los que lo sujetaban por la madera, cuando rolaba, nada. Los que le tocaban lo de adentro, horas.» Coincide con `sistema.md` §2 y con la tabla de usos.
- R16: «El objeto no se mira. Sin fundamento experimental; norma de seguridad» y «Mirarlo cobraba.». Coincide. Nadie trata la traducción literal como nueva (Lucía y Pedro la saben desde cap-05).
- Silesia: «En Silesia daba poco.» y «Contactos de horas para que se parara un péndulo, nunca dos veces igual.». Sin cambios desde v10 (A-8 de v10, ya en el cierre).
- R11: «Adler, el treinta de junio. Lo entregaron al mar.». Con la corrección A-2 de v14 («Las dos entradas siguientes las leyeron sin que nadie dijera nada: el Doktor, el aparejo de torpedos.»), Adler aparece una sola vez, en la entrada de horas. Coincide con la cronología (fila del 30/6/1945) y con el orden de los epígrafes de la Parte (28/6, el Doktor; 29/6, el aparejo).
- La cifra: «Cuatro horas y media sin nadie al timón». El barco anduvo sin gobierno: R19 no se toca.
- Primera Ley: ninguna regla resuelve nada. Segunda Ley: no aplica. Nada antes de tiempo: Parte Cuatro, el sentido de la bitácora entra a tiempo.
- El teléfono de la empresa: nadie lo prende ni prende el horno («Facundo miró la puerta del horno, donde desde la mañana dormía el teléfono de la empresa»). Ninguna señal nueva para Hollis.

## Problemas

Ninguno bloqueante. Comprobado contra lo que deja cap-25 v16 (contexto previo, «Para el próximo capítulo» y A-17 a A-21):
- Lucía llega en el auto de Facundo, con el teléfono apagado en la consola («lo había dejado apagado en la consola del auto») y la llave de la cinta verde; vuelve por la 40 «con el lago a la derecha» (la ida, a la izquierda).
- Pedro no oyó en cap-25 la acusación a Gastón ni H-41 (A-19): en la mesa nadie le da nada por dicho. «Ya podés decirlo, Gastón» es el único cobro de PF-02, como pide la foto. Lucía no le dice «Ernesto» a Pedro.
- Dekker: sale de cap-25 sin «De manual» ni el abogado (A-20); cap-26 no los cobra. «La traducción es de la empresa. […] La hice yo, pero es de ellos.» y, con C-3 de v14, «En la traducción que hice para ellos dice personal.»: un solo dueño. «En la traducción de la empresa pusimos desmayo.» no choca.
- Las hojas: «sobre un paño de cocina limpio» (el repasador de cap-25), «cosidas por el doblez con un hilo encerado» (cap-24). Lucía ve las costuras por primera vez acá.
- P-519: siembra en cap-25 v16, textual (‹Ni si a mi papá también.›, `capitulos/cap-25.md`); pago en «¿A mi papá también?», el cronómetro girado («Iba por los doce minutos.») y «Sí.».
- P-168: «Eran treinta.», con la última «la de la sala, la de la noche del 3 de mayo»: hojas 1 a 30, sin la 31.
- Gastón ya no corta en «…» (N-1 de v10 resuelto); la réplica sigue teniendo el contenido de P-020.
- «pick-up» con guion, como el glosario.
- Anclas del ledger: todas las que estaban en `capitulos/cap-26.md` (v13) siguen en v14 (comprobado con las funciones de `libro.py`: P-007, P-021, P-059, P-145, P-172), y siguen P-039 («—La guardia —dijo Pedro, sin darse vuelta.»), P-069 («La llave de la cinta verde quedó puesta en la puerta de vidrio.») y P-016.
- Los textos de la tabla de la hoja de estilo coinciden: «Vigía: Marinero Javier Freire», «Ana Levín, Breslau», *Nicht ansehen* en cursiva en el diálogo.

Corrección sin juez (no bloquea; para el corrector):
- **C-1. A quién pertenece el «Sí.».** v12 quitó «Kreimer se puso los anteojos.» (gesto repetido). Ahora la réplica viene justo después de una acción de Lucía: «Lucía giró el cronómetro sobre el escritorio hasta dejarle la esfera de frente. Iba por los doce minutos.» y después «—Sí.». Por convención, una réplica que sigue a la acción de un personaje es de ese personaje; se entiende que es de Kreimer por el sentido, y el «Ella» siguiente ayuda, pero es el pago de P-519 (el ledger: ‹Kreimer empieza una anécdota, mira el cronómetro y dice «Sí.»›). Sugerencia: un sujeto antes de la réplica, sin gesto nuevo de anteojos (por ejemplo, que la réplica abra con Kreimer mirando la esfera, o «—Sí —dijo Kreimer.»).

## Deriva (punto 5)

Nada ROMPE. De v13 (cerrado, recierre de la alfa del 2026-11-24) a v14 no hay deriva de trama: solo las cinco correcciones. Para el recierre sobre v14:

- **A-1. Notas del ledger y de la foto que citan la redacción vieja.** No son anclas (no las mide `libro.py siembras`), pero ya no son textuales: P-088 (‹una pickup subió por el desvío a paso de hombre, con las luces bajas›), P-125 y P-126 (‹Quedó de pie, ausente, once minutos.›; la página dice «Quedó de pie, ausente, 11 minutos.»), P-030 (Adler ‹nombrado sin leerse› en ‹el Doktor, el aparejo de torpedos, Adler›: ahora la lista es «el Doktor, el aparejo de torpedos.» y Adler solo en la entrada de horas). En `escaleta/estado-hilos/cap-26.md` (l. 205), las notas para el corrector sobre ‹la traducción que hicimos para la fundación› y ‹A las once fue a prender el horno grande› quedan resueltas por v14. Las fichas futuras no cambian: la cronología (filas del 27/6 y del 30/6/1945) ya dice lo mismo que la página.

Notas (sin acción de continuidad):
- **N-1.** «Dekker entró a las siete y media»: la ficha dice 20:00; la cronología ya tiene 19.30 (fila del lun 6/7/2026). Manda la página.
- **N-2.** La lista de Pfister no cambió desde v10: coincide nombre por nombre con `capitulos/cap-26.md` y con las edades que repite cap-37.

BLOQUEANTES: 0
AJUSTA: 1
