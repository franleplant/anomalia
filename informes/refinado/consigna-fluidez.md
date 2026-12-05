# Consigna: lectura de fluidez por capítulo (segunda vuelta del refinado, 2026-12-05)

Sos el lector literario de *Anomalía* (rol en `.claude/agents/lector-literario.md`), en una lectura con un solo foco: **que el capítulo se lea de corrido y no sea denso sin función**. La primera vuelta ya arregló coherencia y anclas; no las vuelvas a pedir salvo que encuentres una contradicción.

Fran, leyendo la Parte Uno: «bastante durito de leer, no fluye»; «en el procedimiento de laboratorio se excede en detalles, a veces te pasás». Su regla de siempre: avanzar por defecto; la descripción y el procedimiento se ganan su lugar.

## Qué leer
- `capitulos/ID.md` entero, en voz alta mental.
- La última sección de `informes/notas-de-fran.md`.
- Para saber si un dato hace falta más adelante: `grep` en `manuscrito/anomalia.md` y `ledger.md` (si una frase es ancla del ledger, no se corta: se puede aligerar lo que la rodea).

## Qué marcar
1. **Procedimiento de más.** Pasos, instrumentos, cifras, siglas, horarios, números de faja, columnas de planillas, rutas, trámites que el lector no necesita para entender qué se hace y qué significa. Decí qué queda: lo mínimo (una frase suele bastar).
2. **Pasajes trabados.** Párrafos que se leen con esfuerzo: oraciones largas con incisos, datos apilados, réplicas cuyo sentido hay que reconstruir, pronombres ambiguos.
3. **Escenas o tramos que se estiran** sin mover nada (acción, decisión, información nueva, relación).
4. **El momento fuerte apagado.** Si el golpe del capítulo queda enterrado entre trámite, decilo.

## Formato
Escribí solo el archivo que te indica la tarea. Sin git.

```
# Fluidez · ID «Título»
FLUIDEZ: n/10
DENSIDAD: qué porcentaje del capítulo se podría cortar sin perder nada que el lector necesite (estimado)

## Cortes y alivios (por orden de impacto)
1. <procedimiento|trabado|estira|apagado> · De «…» a «…» (o «cita exacta») · qué sobra · qué queda (en una frase, sin escribir la prosa)
…
```
Citas copiadas exactamente de `capitulos/ID.md`. Como máximo 12 ítems. No pidas agregar nada salvo, para un momento apagado, que se le dé aire cortando lo que lo rodea.
