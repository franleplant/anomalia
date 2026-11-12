# Continuidad: cap-13 v5 (modo revisión)

Sobre `borradores/parte-2/cap-13-v5.md` (unas 3.935 palabras). Es una corrección sin juez sobre v4 (`cap-13-v5-cambios.md`): resuelve B-1 (b) de `cap-13-v3-continuidad.md` y los CORREGIR de `cap-13-v4-mecanico.md`. Revisada contra la ficha `escaleta/parte-2/cap-13.md`, el dossier `dossiers/cap-13.md` y `.trabajo/contexto-previo-cap-13.md` (la foto después de cap-12 y `libro.py sabe cap-13`). También contra `biblia/sistema.md`, `biblia/historia-secreta.md` HS-07, `biblia/cronologia.md`, `biblia/glosario.md`, `ledger.md` y `decisiones.md`, que no tiene entradas nuevas desde v3, y contra `capitulos/cap-00.md` (el alba). Lo que v3 ya tenía bien y no cambió no se vuelve a detallar: ver `cap-13-v3-continuidad.md` §3 y §4. La versión no la ensambló el juez, pero las costuras de las correcciones se revisan igual (punto 6).

## 1. Usos del objeto (punto 3)

| # | uso | regla | costo en página | estado |
|---|---|---|---|---|
| U-1 | Escena 2: Lucía para el kilo con los dedos desnudos («El kilo se paró en la mitad del arco, inclinado hacia el mar, con la tanza tirante.») | R5, R8, R2 | «Diecinueve con diez» contra «veintiuno y medio» | Bien (`sistema.md` §4 y §6; PF-04) |
| U-2 | Escena 3: «Lucía cerró la mano sobre la astilla.» / «El auto se detuvo en seco» | R5, R18, R1 | dentro de sus horas | Bien. R5 ya se vio en cap-00, cap-07 y cap-12; no viola la Primera Ley |
| U-3 | El relevo: «—Lo mismo. Que no se mueva.»; ella deja de pedir y «La cola del auto no bajó ni un dedo.» | R14, sin explicar | — | Bien. No resuelve nada: lo que sostiene el auto es el fondeo |
| U-4 | Lucía pide ver: «Apretó el cronómetro con el pulgar. Movió los labios. Levantó la mano.» | R7, R20, R2 | unas 4 h 30 («Volví antes que usted. Media hora, más o menos.») | Costo bien. Lo que trae: ver B-1 |
| U-5 | Pedro sostiene solo; «El auto no acusó el peso cuando se agachó.»; «Pedro aflojó los hombros, y el auto crujió.» | R5, R2, R17 | unas 5 h; «Treinta y cuatro con tres» | Bien. El brazo de Hollis: ver A-8 |
| U-6 | El 18 de julio: «La mano izquierda la tenía en el bolsillo, apretando algo, y firmó con la otra.» | R13, R20 | — | Coincide con HS-07 |
| U-7 | Nada se revela antes de tiempo | — | — | No se dice que *graba* ni que *está vivo*; la bitácora no aparece; PF-03 no se toca |

Segunda Ley: el costo pesa (la hipotermia leve, la guardia, la tomografía que rechaza, la separación). Correcto.

**Lo que resolvió v5:** B-1 (b). La pregunta del alba ya no llega a los oídos de Javier («Fue derecho al correntino y le habló al oído. No oí qué.»), y eso coincide con cap-00 (*unas pocas palabras que no llegaron hasta la manta*). N-6 de v3 (el cielo de las 15:20) se retira: el dossier da entre 63 y 69 % de nubes a la tarde, así que el médano al sol y el «cielo gris» pueden convivir.

## 2. Problemas

### B-1. Los ojos de la playa siguen sin una fuente que el sistema permita (punto 3, R13). BLOQUEANTE (heredado de v1 y v3; espera una decisión)
- Citas: «Había un muchacho tirado en la arena, arriba de donde llegaba el agua. Boca arriba, con los ojos abiertos. No parpadeaba.» / «Una voz de oficial, de pie, le mandó abrirle el puño al chico sin tocarlo con los dedos.» / «Después no vi nada. Cuando volví a tener ojos, el mar se había ido.»
- Lucía ve a Javier desde afuera mientras él está ausente. El testigo graba solo a quien lo toca con la piel (`sistema.md` R13), y en la playa los únicos que lo tocan son Javier, que está ausente, y Brandt (HS-12), si el puño se abre antes de que se vaya el camión. Montiel usa el pañuelo y no cuenta. La página ya es compatible con la opción de Brandt, pero `decisiones.md` sigue sin registrarla. Sin esa entrada, la escena es una excepción a R13 y a `decisiones.md` 2026-11-02 (R-26: *no vea a Javier por los ojos de Dalldorf o de Montiel*), y `CLAUDE.md` no admite excepciones sin una decisión registrada. El lector lo nota en cap-19 y en cap-22, cuando aprende que el testigo graba solo a quien lo toca.
- Sugerencia: no hace falta cambiar la página. Falta una entrada del arquitecto en `decisiones.md`: el puño que se abre llega en un fragmento por los ojos de Brandt (R20), y nadie lo dice en página. Si el arquitecto elige otra fuente, hay que cambiar las tres citas.

### B-2. Dos réplicas pegadas en un solo párrafo (punto 6, costura del corte de v5). BLOQUEANTE
- Cita, líneas 229 y 230 sin la línea en blanco que las separa: «—Eso lo dice mi viejo —dijo—. Está en el cuaderno de Rosa.» y «—¿Y usted? —dijo Lucía—. ¿Vio algo?»
- v5 sacó *Pedro creía que la palabra astilla era suya, desde la cocina del Puerto.* (v3) con las líneas en blanco que lo rodeaban, y las dos réplicas quedaron juntas. `libro.py compilar` las une en un solo párrafo con dos personajes que hablan, y el lector lo ve.
- Sugerencia: poner una línea en blanco entre las dos. Es una corrección, no pasa por el juez.

### N-1. «Eso lo dice mi viejo» después de «Guárdelo usted» (punto 2). NOTA, más fuerte en v5
- Cita: «—Eso lo dice mi viejo —dijo—. Está en el cuaderno de Rosa.»
- Ahora que no está la pregunta del alba, lo último que cuenta Lucía antes de esa línea es «Guárdelo usted. Para que se acuerde de lo que firmó», y esa frase no está en el cuaderno de Rosa. Del cuaderno son «Usted estaba de guardia» (cap-02, que Pedro leyó) y «El chico guardó la astilla» (cap-04), y Lucía dijo la primera dos párrafos antes. Pedro afirma algo que no sabe, si «Eso» se lee como la última frase.
- Sugerencia: anclarlo a la frase, por ejemplo: *—«Usted estaba de guardia.» Eso lo dice mi viejo. Está en el cuaderno de Rosa.*

### N-2. «El auto lo sostuvo usted. Cinco horas.» (punto 1). NOTA (viene de v1)
- Cita: «El auto lo sostuvo usted. Cinco horas.»
- `sistema.md` §6: él sostiene el auto un minuto y medio, y las cinco horas son su ausencia. Ninguna ficha posterior tiene que tomar cinco horas como el tiempo que el auto estuvo quieto.

### N-3. La hoja 31 con «mar abierto» en la cabeza de Pedro (punto 2). NOTA (viene de v1)
- Cita: «Lo que había visto en la hoja 31 era agua negra, de noche, y detrás de las manos del muchacho, mar abierto hasta donde se veía.»
- Es el interior de Lucía en la página de Pedro, y «mar abierto» no figura ni en la hoja 31 (cap-08) ni en lo que ella le contó en Necochea (cap-12). Sugerencia: que lo diga ella en voz alta.

### N-4. «Pedro no lo vio terminar.» después de contar cómo terminó (punto 2). NOTA (viene de v1)
- Cita: «se clavó donde él la había dejado. Pedro no lo vio terminar.»
- Si Pedro no lo vio, la narración no puede saber que la rueda se clavó. Sugerencia: cortar en «la cola bajó un poco» y que la rueda se vea a la vuelta.

### N-5. ¿Quién dice «Que sea a algo»? (punto 6). NOTA (viene de v3)
- Cita: «—Cuando saque la mano me voy a ir igual —dijo, con los ojos en la playa, abajo—. Que sea a algo.»
- La réplica es de Lucía, pero abre párrafo con un «dijo» sin sujeto y se lee como de Pedro. Sugerencia: «—dijo Lucía, con los ojos en la playa, abajo—».

### N-6. «la marea abajo, como hoy a la mañana» (punto 1). NOTA (viene de v1)
- Cita: «Era de noche, la marea abajo, como hoy a la mañana.»
- El dossier pone la pleamar hacia las 08:30, y la página dice que a la mañana el mar estaba bajando («El mar ya bajaba»), no abajo. Lo exacto sería *bajando, como hoy a la mañana*.

## 3. Promesas (punto 4)

- **Siembra lo que pide la ficha:**
  - P-038: «—Lo mismo. Que no se mueva.»
  - P-052: «un hombre joven y flaco tenía un cuaderno de tapas duras abierto contra el antebrazo, y no miraba a nadie: escribía.»
  - P-053: «La presidenta de la Fundación Pfister para la Ciencia, Caroline Pfister Wade»
  - P-066: «cambio de manos: el auto no se movió»
  - P-100: «—Mi padre, a los dieciocho, me miraba.»
- **Paga, en todo o en parte:**
  - P-095: «Usted estaba de guardia».
  - P-003, progreso: «Guárdelo usted. Para que se acuerde de lo que firmó».
  - P-111, progreso: «Cuatro horas, por lo que bajó.»
  - P-040, progreso: «Nado todas las mañanas. Hoy no.»
  - **P-114 ya no se paga:** ver A-12.
- **Pistas:**
  - PF-04 se sostiene: «¿más mar, más resto?».
  - PF-07 la dice el médico: «—Lo más probable es una amnesia global transitoria —dijo el médico—.»
  - RV-02 en la visión.
  - RV-03: la cara de Zubiría de cerca, en la pieza del 18 de julio.
  - PF-03 no se toca.
- **Ledger:**
  - Ningún pago sin siembra.
  - El ledger no tiene anclas de cap-13, así que ninguna se pierde.
  - Las dos anclas de P-114 son de cap-04 y no dependen de este capítulo.
- **Recordatorios: todo bien.**
  - Kreimer en la foto, sin nombre: «el doctor de anteojos de la sala, el que había parado el camión de la Armada con una frase».
  - Hollis reconocido sin nombre: «Es el del Centro —dijo Lucía, bajo—. El de la nevada. El de Necochea.»
  - El recibo en la guantera, sin transcribir.
  - Rosa y su cuaderno, en boca de Pedro.
  - El teléfono de Pedro, visto desde afuera.
  - La patente sale de la planilla.

## 4. Deriva para las fichas futuras (AJUSTA)

A-1 a A-11 siguen de `cap-13-v3-continuidad.md` §5. v4 y v5 no cambiaron el texto del que salen, salvo lo que se indica en A-7 y A-11. A-12 es nueva.

- **A-1. Pedro sabe del robo y lo lee como vigilancia.** Cita: «Los del garaje de su madre sabían qué cajas llevarse —dijo Pedro—.» Al cierre va una fila en `quien-sabe-que.md`.
- **A-2. La guardia de cuatro asoma en escena antes de cap-26:** «se despertó a la hora de siempre, de noche cerrada». La página no da la hora ni el café. Cap-20 y cap-26 no tienen que presentar el hábito como nuevo, y `personajes.md` tiene que registrar esta aparición.
- **A-3. Malena va a San Antonio Oeste el jueves 28:** «—Mañana viene Malena —dijo Pedro.» y «Malena no había hecho ninguna pregunta.» Pedro la llamó desde su propio teléfono, así que con P-107 la Custodia sabe que está en la guardia. Ninguna ficha puede ubicar a Malena en otro lado ese día.
- **A-4. El auto de Pedro se va con Lucía a Bariloche:** «—Lléveselo. Por la 23. Malena me lleva a mí.» El recibo queda en la guantera: «Debajo de la carta estaba el papel de su padre, doblado como siempre. No lo sacó. Cerró la guantera.» Cap-15, cap-16 y cap-18 tienen que decidir dónde está el recibo.
- **A-5. La astilla queda con Lucía:** «—La astilla la tengo yo —dijo Lucía, y se tocó el bolsillo del pantalón—. En el pañuelo.»
- **A-6. Lo que vio Hollis:** la prueba del kilo, el fondeo, una mujer que no parpadeaba, el brazo que no llegó a la consola y «—*Leave it* —dijo, hacia la pick-up.» No vio qué había bajo la mano. La página no dice si los cree muertos (`sistema.md` §6 dice *creyendo que los mató*): ninguna ficha tiene que darlo por dicho.
- **A-7. Lo que saben Lucía y Pedro después del relato** (cambia en v5): ya **no** saben la pregunta del alba. Del alba saben esto: llegó una camioneta sin luces, un oficial de capote le habló al oído al correntino y el correntino dijo «Sí, señor». Lo demás sigue como en v3: el muchacho tirado con los ojos abiertos, la orden de abrirle el puño sin tocarlo, el pañuelo y el bolsillo del pantalón, las cuatro horas, la pieza con la estufa, «Usted estaba de guardia», la mano en el bolsillo y «Guárdelo usted. Para que se acuerde de lo que firmó». En página nadie nombra a Zubiría ni a Montiel. Ninguna ficha puede hacer que Lucía o Pedro citen «¿El chico guardó la astilla?» como algo que vio ella.
- **A-8. El brazo de Hollis se detiene por decisión suya, no por el objeto:** «Pedro lo miró, sin otro gesto. El brazo se paró antes de llegar.» y «Retiró el brazo sin tocar a nadie.» Ninguna ficha puede decir que el objeto paró a Hollis.
- **A-9. A Dekker se lo ve solo en una foto.** `personajes.md` tiene que decir «en una foto». Cap-23 y cap-25 no pueden hacer que Lucía lo haya visto en persona.
- **A-10. El auto de la barranca es el de Pedro.** `facciones.md` (Wade, Fuerza) todavía dice *el auto de Lucía*: hay que corregir esa línea.
- **A-11. Extensión:** unas 3.935 palabras contra 6.000 de objetivo (66 %, por debajo del piso del 70 %). La Parte Dos sigue por debajo.
- **A-12. P-114 se queda sin un capítulo que la pague** (nueva, por el corte de v5). La ficha (beat 11, Promesas que paga), `decisiones.md` 2026-11-04 A-11 y la fila P-114 del ledger (pago: *cap-13 (su dueño: Zubiría a Montiel), cap-24*) ponen acá la pregunta entera y la media línea sobre la palabra «astilla». v5 sacó las dos para no contradecir cap-00. La auditoría del ledger ya marca que la ficha de cap-24 no tiene la frase, y cap-18 solo le da un progreso («Rev. 9/70. […] Se deja.»). Sin una entrada nueva, la siembra de cap-04 (la entrada de Rosa y la coincidencia *Era la palabra que Pedro usaba para adentro…*) se pierde. No es ROMPE: HS-07 sigue igual (Zubiría pregunta al alba y Javier no lo oye). Lo que falta es una entrada del arquitecto en `decisiones.md` que diga por qué otra fuente grabada llega la pregunta entera y en qué capítulo (cap-22 por Brandt, cap-24 o cap-26 por el núcleo), y que corrija la ficha de cap-13 (beat 11, Emoción de la escena 4, Exposición 3, Promesas que paga) y la fila P-114.

BLOQUEANTES: 2
AJUSTA: 12
