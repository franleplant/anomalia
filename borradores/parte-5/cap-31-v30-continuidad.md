# cap-31 v30: revisión de continuidad

Leído: `borradores/parte-5/cap-31-v30.md` completo, `cap-31-v30-cambios.md`, el diff de v29 a v30, la ficha `escaleta/parte-5/cap-31.md`, `dossiers/cap-31.md`, `.trabajo/contexto-previo-cap-31.md` (lo pertinente a los cortes), el ledger (las filas con cierre de cap-31: P-026, P-030, P-032, P-033, P-039, P-050, P-054, P-055, P-067, P-068, P-072, P-075, P-088, P-089, P-092, P-094, P-134, P-175, P-177, P-178, P-179, P-181, P-182, P-184, P-188, P-503, P-504, P-517), `biblia/sistema.md` (R19 y su fila de la tabla de reglas), `capitulos/cap-33.md` y `cap-37.md` (la estación de Gastón), `cap-12.md` (R19 en página) y `cap-31-v26-continuidad.md`.

La v30 es una corrección sin juez sobre la v29 (cortes de la alfa); no es ensamblada (el punto 6 no aplica). Fuera de los seis cortes de `cap-31-v30-cambios.md`, el texto es el de la v29, ya comprobado.

## 1. Reglas del objeto (punto 3)

**Usos del objeto: ninguno.** Nadie toca el casco ni la astilla ni le pide nada:
- El cronómetro no corre: «con el cronómetro de su padre en la mano izquierda y el pulgar lejos del botón» y «Lucía tenía el cronómetro en la mano, parado. Lo guardó.»
- Frente al núcleo, sin mirar ni pagar: «Lucía le dio la espalda a la ladera.»
- R5 y R19 en las notas de Richter, sin resolver nada: «La bola queda en el aire mientras tengo la mano sobre Z —leyó Dekker.», «Z nunca empujó nada.», «Aquieta lo que alguien ve —dijo Lucía—. Nada más.»
- R4 y R11 en boca de Nadia: «Al que está ido no le tiembla nada, ni traga. Se enfría callado.»
- R15 y R16 como decisión: «Quiero que miren.»
- Segunda Ley: no aplica (nadie paga en página). Nada antes de tiempo: RV-09 por las dos líneas traducidas y el margen; el pilote no se nombra.
- Lo que cambia con los cortes: sale la única prueba en página de que no responde a un animal ni actúa sin nadie (‹Dejó al perro del sereno una noche atado al lado del cajón abierto, y nada. Los contadores solos, con el laboratorio cerrado con llave, cuentan.›). R19 queda dicha («Aquieta lo que alguien ve») y sostenida antes por cap-12 (el contador que vuelve a sonar cuando la mano de Lucía se afloja), así que cap-32 a cap-34 no resuelven con una regla que el lector no vio. Ver A-1.

## 2. Problemas

### Bloqueantes

**B-1. Se pierde el pago de P-182 y queda a medias el de P-033; «Eran sus columnas» se queda sin antecedente (punto 4).**
El corte 4 saca entera la oración ‹Dekker siguió de a pedazos: los contadores se callaban junto al cajón y volvían a contar cuando el que escribía se apartaba; faltaban horas entre un renglón y el siguiente, con los dos relojes de acuerdo.›
- **P-182** (PISTA del epígrafe de cap-11, ‹Alguien me adelanta los relojes.›: las horas que faltan en el cuaderno de Richter, R2) tiene en el ledger un solo pago, cap-31, y ese pago era ‹faltaban horas entre un renglón y el siguiente, con los dos relojes de acuerdo›. En la v30 no queda ninguna hora que falte en las notas de Richter: la pista sembrada se pierde (regla dura: ninguna siembra se pierde).
- **P-033** (los contadores que se callan, epígrafe de cap-10, ‹el 2 se calla y queda en 0›): el pago citado en el ledger era ‹los contadores se callaban junto al cajón…› y ‹Los contadores solos, con el laboratorio cerrado con llave, cuentan.›; queda solo «Desde el 28 la bola ya no se queda quieta y los contadores volvieron a contar.», que supone el silencio sin mostrarlo.
- En página: «Lucía puso la planilla del péndulo del otro lado.» / «—Siga.» / «Eran sus columnas, con otra letra y setenta y cinco años antes.» Dekker no lee nada entre el «Siga» y «sus columnas»: el lector no sabe qué columnas coinciden (la planilla de Lucía mide quietud y tiempo perdido; de Richter solo se leyó la bola).
- **Sugerencia:** devolver una oración antes de «Eran sus columnas…», por ejemplo: ‹Dekker siguió de a pedazos: los contadores se callaban junto al cajón y volvían a contar cuando el que escribía se apartaba; faltaban horas entre un renglón y el siguiente, con los dos relojes de acuerdo.› (unas 35 palabras; el capítulo quedaría en unas 2.900, cerca del objetivo de 2.800). Como mínimo: ‹Faltaban horas entre un renglón y el siguiente, con los dos relojes de acuerdo.› (paga P-182 y da antecedente a «sus columnas»; P-033 se sostiene entonces con «volvieron a contar»).

**B-2. Se pierde el ancla de P-504 y «Entonces medí un domingo.» queda sin referencia (puntos 1 y 4).**
El corte 3 saca ‹Y el pronóstico para mañana a la noche está quieto como un domingo, que es justo lo que uno quiere si va a medir algo raro…›. El ledger tiene ‹quieto como un domingo› como ancla de la siembra de P-504 (la estación de Gastón: progreso en cap-33, ‹Kp 2. Noche de sobra quieta›, que retoma el pronóstico; pago en cap-37, la caída de las dos y catorce que ‹no tenía explicación natural›). Sin el pronóstico, cap-31 ya no dice que la noche del 22 va a estar quieta, que es lo que hace que una caída en el registro no se pueda culpar al sol; `libro.py siembras` va a fallar con esa ancla. Además la réplica que queda, «—Entonces medí un domingo.», contesta a «¿Y si no se mueve?» con una imagen que ya nadie preparó: el lector no sabe qué quiere decir «un domingo».
- **Sugerencia:** devolver media línea a Gastón: ‹—Primera vez en veinte años que mido algo con público —dijo Gastón, por la gata—. Y el pronóstico para mañana está quieto como un domingo.› (unas 10 palabras). Paga el ancla, le da referente a «medí un domingo» y deja la tormenta implícita. Si se prefiere no devolverla, el cierre tiene que cambiar el ancla de P-504 y cap-33 pierde lo que retoma.

### AJUSTA

**A-1. R19 en página y la memoria que cita texto que salió (para el cierre y el arquitecto).** Con el corte 4 salen el perro del sereno y los contadores con el laboratorio cerrado. El desarme de PF-05 para Dekker se sostiene («Pfister escribe *Aufhebung der Trägheit*», «Z nunca empujó nada.», «Es palabra de Pfister.»), y R19 queda dicha por Lucía, pero sin prueba de Richter de que no responde a un animal. Hay que alinear la memoria: el segmento de cap-31 de P-175 en el ledger cita ‹Dejó al perro del sereno una noche atado al lado del cajón abierto, y nada.›; la fila R19 de la tabla de `biblia/sistema.md` (ya marcada en la A-1 de la v26) cita ‹Un perro también mira.› y ‹Pfister probó con perros en Silesia, y tampoco.›, y ahora tampoco tiene el perro del sereno. Si cap-32 a cap-34 necesitan «ni un perro» como regla vista, el escritor puede devolver la mitad del corte (‹Dejó al perro del sereno una noche atado al lado del cajón abierto, y nada.›, 14 palabras); si no, el cierre lo anota y el arquitecto corrige la fila.

**A-2. El retén, en el ledger (para el cierre).** El segmento de cap-31 de P-055 dice que el jefe del retén deja pasar los colectivos ‹hasta el estacionamiento de la senda del Parque, de ahí a pie, sin camionetas›. La v30 dice «los colectivos pasaban hasta el estacionamiento de la senda del Parque, y camionetas, ninguna. Si en la senda aparecía un fierro, volvían todos para acá.»: el «a pie» queda implícito en la senda, y salen la condición de los choferes descansados y ‹—Caminamos —dijo Ismael.›. No contradice cap-32 ni cap-33 (la caravana llega por la senda); el cierre ajusta la descripción del progreso.

### NOTAS (no cuentan)

- **N-1.** El corte 6 deja a Facundo trayendo el cartón que Lucía acaba de nombrar («Facundo guarda el cartón de las cajas de trucha. Abajo aísla mejor que una manta.» → «Facundo trajo de la cocina la pila de cartones de las cajas de trucha»): coherente. Sale el Respiro de la ficha (Facundo y Nadia sobre las mantas); es decisión del pendiente, no de continuidad.
- **N-2.** El corte 5 deja a Dekker con «En junio la Custodia le prometió a Caroline hundirlo…»: lo que Dekker sabe del almuerzo no cambia (P-088 intacta en sus anclas).
- **N-3.** Anclas que siguen letra por letra: P-072 («Prometeme que no lo vas a tocar.», «En serio, Pedro.», «Te lo prometo.»), P-503 («Ahí no se sienta nadie.», «Él es el seguro.», «Entonces no hay seguro.»), P-504 salvo B-2 («Primera vez en veinte años que mido algo con público», «Cada segundo, toda la noche, con la hora.»). Los pagos de P-075, P-094, P-177, P-178, P-179, P-184, P-188 y P-517 no tocados por los cortes.

## 3. Trama

Ninguna deriva ROMPE. El reparto de la noche del 22 (Tomás, Lucía y Pedro en la lancha del vecino), el plan de la rampa, la franja y el seguro siguen como en la v29.

BLOQUEANTES: 2
AJUSTA: 2
