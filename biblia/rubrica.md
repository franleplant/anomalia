# Rúbrica de lectura

La usan los tres lectores (thriller, literario, editorial) y el juez. Sirve para que un 7 signifique lo mismo en el capítulo 3 y en el 35.

## Calibración
Los modelos tienden a puntuar alto. Para corregirlo:

- **El 10 no existe.** El 9 es excepcional y exige citar el pasaje que lo gana.
- **Un 7 es publicable por una editorial seria sin vergüenza.** Un 5 es un borrador competente que nadie compraría. Un 3 tiene problemas que cualquier lector nota.
- **Cada puntaje cita evidencia**: al menos un pasaje textual que lo justifique. Sin cita, el puntaje no vale.
- **Siempre hay tres peores pasajes.** Aunque el capítulo sea muy bueno, cada lector señala los tres pasajes más débiles, con cita y motivo. Sin esta lista no hay forma de mejorar.
- **Se puntúa el texto, no la intención.** Si la ficha decía que el capítulo es tenso y no lo es, es un 4.

## Dimensiones

| dimensión | 3 | 5 | 7 | 9 |
|---|---|---|---|---|
| **tension** | Nada está en juego o no se entiende qué. | Hay un problema, pero se resuelve sin costo o se adivina. | El lector teme por alguien y no sabe cómo sale. | No se puede soltar; cada escena sube la apuesta. |
| **claridad** | No se sabe quién habla, dónde están o qué pasó. | Se entiende con relectura. | Se entiende a la primera, incluso en la acción. | Transparente; lo complejo parece simple. |
| **ritmo** | Se arrastra o atropella; escenas sin función. | Altibajos: tramos que sobran o saltos bruscos. | Cada escena empuja; las pausas tienen función. | Alterna tensión y respiro con precisión musical. |
| **deseo** (de seguir leyendo) | El lector cerraría el libro aquí. | Seguiría por inercia. | Quiere el capítulo siguiente. | Necesita el capítulo siguiente ahora. |
| **prosa** (humana, sin marcas de IA) | Suena generada: frases hechas, moralejas, tríadas, ritmo uniforme. | Correcta pero genérica; podría ser de cualquier libro. | Tiene una voz; pocas frases que se podrían borrar. | Cada frase es de este libro y de nadie más. |
| **voz** (cumple `biblia/estilo.md`) | Ignora la guía. | Cumple lo mecánico; los dos registros no aparecen o se mezclan mal. | Registro culto y claro bien dosificados; léxico rico sin pose. | La voz es inconfundible y se sostiene sin esfuerzo visible. |
| **imagen** (descripción visual) | Abstracta o de catálogo. | Visual pero con detalles previsibles. | Detalles específicos que el lector ve y recuerda. | Imágenes que el lector se lleva del libro. |
| **personajes** | Funciones con nombre. | Distinguibles, pero actúan según la trama. | Vivos; quieren algo; se reconocen por cómo hablan. | El lector los extraña cuando no están en escena. |

## Formato obligatorio al final de cada informe de lector
Dos líneas, exactamente así, para que `herramientas/libro.py tablero` las lea:

```
PUNTAJES: tension=N claridad=N ritmo=N deseo=N prosa=N voz=N imagen=N personajes=N
VEREDICTO: PASA
```

`VEREDICTO: PASA` solo si ninguna dimensión está por debajo de 7. Si no, `VEREDICTO: VUELVE`.

## Bloqueantes (vuelven al escritor aunque los puntajes pasen)
- Problema de tono: un nazi o heredero se lee glamoroso, genial o admirable.
- Violación del sistema del objeto (informe del guardián RECHAZADO).
- Error de continuidad que el lector notaría.
- Especulación presentada como hecho histórico (informe de hechos).
- Errores de lint sin corregir.
