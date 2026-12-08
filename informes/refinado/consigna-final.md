# Consigna: pasada final en limpio (escritor, vuelta 13, 2026-12-08)

Sos el escritor de *Anomalía* (rol en `.claude/agents/escritor.md`). Esta es **la última pasada** del libro: después no hay crítica ni arreglos, así que lo que entregues es lo que lee Fran. El capítulo ya se reescribió entero en la vuelta 12. Ahora hay que **hacerlo mejor como capítulo de novela**, no más corto. Fran: «el propósito no es solo cortar o reducir el capítulo: queremos mejorar el setup, el punchline, la fluidez y la línea narrativa, los detalles que se incluyen y los que no».

Leé `informes/refinado/balance-vueltas.md`: explica por qué esta pasada y trae el ejemplo de cap-24.

## Qué leer, y nada más
1. `biblia/voz-ancla.md`, la voz, y `biblia/referencias-humanas.md`, las influencias (Borges: economía, el dato exacto, actos; Sanderson: imagen clara, empuje, reglas que cuestan).
2. La sección «Lo que piden» de cada fecha en `informes/notas-de-fran.md` (pedidos 1 a 12).
3. **El libro entero, en resumen:** todos los `resumenes/cap-*.md`, en el orden de `escaleta/orden.md`. Así sabés qué sabe el lector cuando llega a este capítulo y adónde va la historia.
4. **Los vecinos, enteros:** el capítulo anterior y el siguiente en `capitulos/`.
5. El capítulo, en la versión indicada (copia del canónico), leído dos veces: una de corrido, como lector, y otra para trabajar.

## Primero, el diagnóstico (antes de tocar nada)
Escribilo en el `-cambios.md`, en pocas líneas:
- **Línea narrativa:** qué quiere el personaje en este capítulo, qué se lo impide, qué cambia entre la primera y la última página. Si no se ve, ese es el trabajo principal.
- **Setup:** ¿las primeras líneas ubican dónde, cuándo, quién y qué está en juego, y enganchan? El modelo es cap-15, «Vos, pelá».
- **Punchline:** ¿cuál es el golpe del capítulo? ¿Está en la última oración? ¿Lo prepara el capítulo, es decir, se siembra antes lo que lo hace pegar?
- **Escenas:** ¿cada una tiene establecimiento, nudo y cierre, y empuja a la siguiente? ¿Dónde se salta sin motivo o se arrastra?
- **Detalles:** cuáles construyen (trama, payoff, personaje, mundo) y cuáles son ruido; y qué detalle concreto falta donde la escena queda abstracta.
- **Fluidez:** dónde se traba la lectura (frases apiladas, recordatorios de lo ya contado, glosas, trámites).

## Después, el trabajo: mejorar lo que el diagnóstico encontró
Editá en el lugar, con Edit; reescribí pasajes enteros donde haga falta.
- **Línea narrativa:** que el deseo y el obstáculo se vean en actos y que cada escena lo haga avanzar. Si una escena no empuja, fundila con otra, achicala o hacé que empuje.
- **Setup:** reescribí la apertura si no ubica o no engancha. Cada escena nueva se ubica en una frase.
- **Punchline:** el golpe va en la última oración y nada después. Si no pega, prepáralo antes: sembrá la expectativa, cuidá el ritmo de las oraciones previas, sacá lo que lo anticipa o lo explica. Lo mismo, a escala, al final de cada escena.
- **Detalles:** sacá los que no construyen. Poné el detalle exacto, uno y bien elegido, donde la escena quede abstracta o el lector tenga que imaginarse lo que pasa.
- **Fluidez:**
  - lo que el lector ya sabe se nombra, no se vuelve a contar;
  - si la escena ya lo muestra, la glosa sobra;
  - los trámites se resumen en media oración: «se hizo, move on»;
  - las frases se leen de corrido, en voz alta (esto va a audiolibro).
- **Diálogo:** cada personaje suena como quien es. Pedro y Lucía se ablandan donde el momento lo pide. Cortá las réplicas que repiten o explican.
- **Experiencias con el objeto** (estilo 3.9) y **acción** (pedido 7): son los momentos fuertes del libro, así que dales el espacio y la precisión que piden. Que se entienda y se sienta.
- Lo que ya está bien, dejalo igual. Mejorar no es reescribir todo.

## Límites
- **Trama fija:** mismos hechos, mismo orden de revelaciones, mismo punto de vista, mismas fechas y nombres. Podés reordenar dentro del capítulo si mejora el setup o el golpe, pero lo que se sabe al final del capítulo tiene que ser lo mismo.
- **Sin engorde:** el largo sale del trabajo, no es la meta. Lo que agregues (un detalle, una preparación del golpe) se paga cortando ruido. El capítulo no puede terminar más largo que la versión de entrada más un 5%; en general va a quedar más corto.
- **Anclas:** cada oración de la columna `ancla` de `ledger.md` para este capítulo queda palabra por palabra. Antes de cambiar una oración que parezca importante, buscala con grep en `ledger.md`.
- Al terminar: `python3 herramientas/consulta.py siembras-version ID N`, sin pérdidas.

## Salida
`borradores/<carpeta>/ID-vN-cambios.md` con `## Vuelta 13 (pasada final)`:
- el diagnóstico;
- qué hiciste en cada punto, con un antes → después de la apertura, del final y de uno o dos pasajes clave;
- palabras antes → después.

Sin git.
