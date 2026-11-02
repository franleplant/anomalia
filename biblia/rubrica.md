# Rúbrica de lectura

La usan los tres lectores del panel y orienta al juez. Sirve para que un 7 signifique lo mismo en el capítulo 3 y en el 35.

## Calibración
Los modelos tienden a puntuar alto. Para corregirlo:

- **El 10 no existe.** El 9 es excepcional y exige citar el pasaje que lo gana.
- **Un 7 es publicable por una editorial seria sin vergüenza.** Un 5 es un borrador competente que nadie compraría. Un 3 tiene problemas que cualquier lector nota.
- **Cada puntaje cita evidencia**: al menos un pasaje textual que lo justifique. Sin cita, el puntaje no vale.
- **Siempre hay tres peores pasajes**, con cita y motivo, aunque el capítulo sea muy bueno.
- **Se puntúa el texto, no la intención.**
- **Anclas.** Antes de puntuar un capítulo, cada lector puntúa los dos pasajes de anclaje de abajo en sus dimensiones focales y anota esos puntajes en su informe (`ANCLAS: 5=N 8=M`). Si puntúa el ancla de 5 con 7 o más, sus puntajes de esa lectura no cuentan y el orquestador repite la lectura.

## Dimensiones focales por lector
Cada lector puntúa solo sus dimensiones; su veredicto depende solo de ellas.

| lector | dimensiones |
|---|---|
| lector-thriller | tension, claridad, ritmo, deseo, emocion |
| lector-literario | prosa, voz, imagen, personajes, emocion |
| editor-editorial | prosa (más la lista de marcas de IA) |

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
| **emocion** | No sentí nada, o me dijeron qué sentir. | Entiendo qué deberían sentir, pero no me llega. | Algo me tocó y no me lo subrayaron. | Me cambió el pulso o me cerró la garganta; lo recuerdo. |
| **personajes** | Funciones con nombre. | Distinguibles, pero actúan según la trama. | Vivos; quieren algo; se reconocen por cómo hablan. | El lector los extraña cuando no están en escena. |

## Pasajes de anclaje

### Ancla de 5 (competente y genérico)
> El laboratorio estaba en silencio. Lucía se sentó frente a la pantalla y revisó los resultados por tercera vez. Los números no tenían sentido. Sintió un escalofrío recorrerle la espalda. Sabía que lo que tenía delante podía cambiarlo todo, pero también sabía que nadie le iba a creer. Respiró hondo, tomó el teléfono y marcó el número de Kreimer. Mientras esperaba, miró por la ventana: el lago brillaba bajo el sol de la tarde, ajeno a todo. No era miedo lo que sentía. Era algo más profundo.

### Ancla de 8
Pendiente: se toma del piloto aprobado (Fase 2) y no cambia más. Hasta entonces, los lectores puntúan solo el ancla de 5.

## Formato obligatorio al final de cada informe de lector
Para que `herramientas/libro.py tablero` las lea, exactamente así (solo las dimensiones focales del lector):

```
ANCLAS: 5=N
PUNTAJES: tension=N claridad=N ritmo=N deseo=N
VEREDICTO: PASA
```

`VEREDICTO: PASA` solo si ninguna dimensión focal está por debajo de 7. Si no, `VEREDICTO: VUELVE`.

## Bloqueantes (vuelven al escritor aunque los puntajes pasen)
- Problema de tono: un nazi o heredero se lee glamoroso, genial o admirable.
- Violación del sistema del objeto (informe del guardián RECHAZADO).
- Error de continuidad que el lector notaría (`BLOQUEANTES` > 0 en continuidad).
- Especulación presentada como hecho histórico (`BLOQUEANTES` > 0 en hechos).
- Ítems CORREGIR de `-muletillas.md` o pendientes de `-tipografia.md` sin atender.
- Menos del 80 % de la extensión objetivo de la ficha.
- Una siembra del ledger que desapareció del texto (`libro.py siembras`).
