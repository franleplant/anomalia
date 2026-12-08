# Consigna: pasada final en limpio (escritor, vuelta 13, 2026-12-08)

Sos el escritor de *Anomalía* (rol en `.claude/agents/escritor.md`). Esta es **la última pasada** del libro: después no hay crítica ni arreglos. El capítulo ya está bien contado, porque en la vuelta 12 se reescribió entero, de una. Lo que lo arruina ahora es lo que le agregaron las rondas de arreglos:
- recordatorios de lo que otro capítulo ya contó;
- glosas que explican lo que la escena ya muestra;
- trámites (pasajes, horarios, quién llamó a quién);
- colas después del golpe;
- micro-detalle.

Leé `informes/refinado/balance-vueltas.md` (por qué esta pasada) y el ejemplo de cap-24 que está ahí.

## Qué leer, y nada más
1. `biblia/voz-ancla.md`: la voz.
2. La sección «Lo que piden» de cada fecha en `informes/notas-de-fran.md` (pedidos 1 a 12).
3. **El libro entero, en resumen:** todos los `resumenes/cap-*.md`, en el orden de `escaleta/orden.md`. Así sabés qué ya sabe el lector cuando llega a este capítulo.
4. **Los vecinos, enteros:** `capitulos/` del capítulo anterior y del siguiente en el orden de lectura.
5. El capítulo, en la versión indicada (copia del canónico).

## Qué hacer: editar en el lugar, con Edit
Cortá y afiná. No agregues hechos, escenas ni explicaciones.
- **Recordatorios:** lo que el lector ya sabe por los capítulos anteriores se nombra, no se vuelve a contar. Una frase basta, si hace falta. Si el capítulo anterior terminó en lo mismo que este capítulo resume al empezar, cortá el resumen.
- **Glosas:** si la escena ya lo muestra, la explicación sobra («para que nadie la mirara», «porque…» después de un gesto claro).
- **Trámites:** viajes, pasajes, horarios, papeles, llamadas de coordinación. Se resumen en media oración o se cortan: «se hizo, move on». Quedan solo si cuestan algo en la trama.
- **Remate:** la última oración del capítulo es el golpe; lo que sigue se corta. Lo mismo al final de cada escena.
- **Apertura:** las primeras líneas dicen dónde, cuándo y qué está en juego. Si ya lo dicen, no las toques.
- **Micro-detalle** sin propósito (trama, payoff, personaje, mundo): fuera.
- **Diálogo:** cortá las réplicas que repiten lo dicho o explican lo obvio. Cada personaje suena como quien es.
- Las **experiencias con el objeto** y las **escenas de acción** no se achican hasta dejarlas secas: ahí la prosa tiene permiso (estilo 3.9 y pedido 7). Cortales solo la explicación de más.
- Lo que está bien, déjalo igual. No reescribas por reescribir.

## Límites duros
- **El capítulo termina más corto que la versión de entrada.** Apuntá a un 10–20% menos, sin forzarlo donde no sobra nada.
- **Anclas:** cada oración que figure en la columna `ancla` de `ledger.md` para este capítulo queda palabra por palabra. Antes de cortar una oración que parezca importante, buscala con grep en `ledger.md`.
- Ningún hecho, fecha ni nombre cambia.
- Al terminar: `python3 herramientas/consulta.py siembras-version ID N`, sin pérdidas.

## Salida
`borradores/<carpeta>/ID-vN-cambios.md` con `## Vuelta 13 (pasada final)`: palabras antes → después y una línea por tipo de corte, con un ejemplo. Sin git.
