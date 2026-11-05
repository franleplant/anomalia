# Rúbrica de lectura

La usan los tres lectores del panel y orienta al juez. Sirve para que un 7 signifique lo mismo en el capítulo 3 y en el 35.

El escritor lee solo las dimensiones y los bloqueantes; **no lee la sección "Pasajes de anclaje"** ni `biblia/referencias-humanas.md`.

## Calibración
Los modelos tienden a puntuar alto, y más todavía la prosa de otro modelo. Para corregirlo:

- **El 10 no existe.** El 9 es excepcional y exige citar el pasaje que lo gana.
- **La vara de arriba es humana.** `biblia/referencias-humanas.md` tiene pasajes publicados de Borges (registro culto) y de Sanderson (registro claro). Un 9 en prosa, voz o imagen quiere decir que el pasaje podría estar en uno de esos libros sin desentonar. Un 8 se acerca. Si el archivo todavía no tiene pasajes pegados, el techo práctico es 8.
- **Un 7 es publicable por una editorial seria sin vergüenza.** Un 5 es un borrador competente que nadie compraría: prolijo, correcto y de nadie. Un 3 tiene problemas que cualquier lector nota.
- **Cada puntaje cita evidencia**: al menos un pasaje textual que lo justifique. Sin cita, el puntaje no vale.
- **Las citas son copias exactas.** Todo lo que va entre « » o comillas en un informe se copia del texto, carácter por carácter; nunca se parafrasea entre comillas. `libro.py citas` comprueba cada cita de seis palabras o más: si falta más del 20 %, el informe se rehace.
- **Siempre hay tres peores pasajes**, con cita y motivo, aunque el capítulo sea muy bueno.
- **Se puntúa el texto, no la intención.**
- **Anclas.** Antes de puntuar, cada lector puntúa el ancla de 5 de abajo en sus dimensiones focales y lee el pasaje de `referencias-humanas.md` de su registro. Anota los dos en su informe (`ANCLAS: 5=N ref=M`, con el puntaje más alto que le dio al ancla de 5 y el más bajo que le dio a la referencia). El ancla de 5 tiene que quedar en 5 o 6. Si un lector le pone 7 o más, el script repite la lectura una vez; si vuelve a pasar, sus puntajes de ese capítulo se descartan y se anota en la bitácora.

## Dimensiones focales por lector
Cada lector puntúa solo sus dimensiones; su veredicto depende solo de ellas.

| lector | dimensiones |
|---|---|
| lector-thriller | tension, claridad, ritmo, deseo, emocion |
| lector-literario | prosa, voz, imagen, personajes, emocion |

La **voz** se mide contra el pedido de Fran (Borges y Sanderson, ver `biblia/estilo.md`), no contra la limpieza. Una página impecable y chata es un 5 en voz. **Una página cargada también lo es** (notas de Fran del 2026-11-05): el adjetivo raro en serie, la enumeración, el inventario de objetos o de bolsillos y la descripción que frena la escena no son Borges. El Borges de este libro es economía, el dato exacto, la ironía de una línea y la trama que avanza. Cuando el texto adorna, la voz no puede pasar de 5, y el ritmo tampoco.

**Monotonía entre capítulos**: el lector literario y el thriller reciben, en `.trabajo/contexto-previo-ID.md`, cómo cerraron los capítulos anteriores. Si este capítulo cierra igual que el anterior, o repite los tics de otro personaje, se anota como peor pasaje.
| editor-editorial | prosa (más la lista de marcas de IA) |

## Dimensiones

| dimensión | 3 | 5 | 7 | 9 |
|---|---|---|---|---|
| **tension** | Nada está en juego o no se entiende qué. | Hay un problema, pero se resuelve sin costo, se adivina, o alguien cede enseguida. | El lector teme por alguien y no sabe cómo sale. | No se puede soltar; cada escena sube la apuesta. |
| **claridad** | No se sabe quién habla, dónde están o qué pasó. | Se entiende con relectura. | Se entiende a la primera, incluso en la acción. | Transparente; lo complejo parece simple. |
| **ritmo** | Se arrastra o atropella; escenas sin función. | Altibajos: tramos que sobran, descripciones o reflexiones que frenan la escena, saltos bruscos. | Cada escena empuja y casi cada párrafo mueve algo; la única pausa es corta y tiene función. | Alterna tensión y respiro con precisión musical; no sobra un párrafo. |
| **deseo** (de seguir leyendo) | El lector cerraría el libro aquí. | Seguiría por inercia. | Quiere el capítulo siguiente. | Necesita el capítulo siguiente ahora. |
| **prosa** (humana, sin marcas de IA, que fluye) | Suena generada: frases hechas, moralejas, tríadas, ritmo uniforme. | Correcta pero genérica o trabada: limpia y sin dueño, o cargada de subordinadas, comas apiladas y adjetivos que hay que releer. | Tiene una voz y se lee de corrido; pocas frases que se podrían borrar. | Cada frase es de este libro y de nadie más, y se lee sin esfuerzo; aguanta al lado de la referencia humana. |
| **voz** (el libro que pidió Fran: Borges y Sanderson) | Prosa neutra o de manual, o adorno: adjetivos raros en serie, enumeraciones, inventarios. | Limpia pero chata, o cargada: el registro culto aparece como adorno y no como inteligencia; personajes que perciben todos igual. | Economía con dueño: el dato exacto, la ironía de una línea y la idea pensada en el momento justo; la acción clara y con empuje; cada personaje mira distinto. | Un lector de Borges y uno de Sanderson reconocerían algo de lo suyo; la voz es de este libro y aguanta al lado de la referencia humana. |
| **imagen** (descripción visual) | Abstracta, de catálogo o de inventario. | Visual pero con detalles previsibles, o con demasiados detalles. | Un detalle específico por momento, que el lector ve y recuerda. | Imágenes que el lector se lleva del libro, con lo mínimo. |
| **emocion** | No sentí nada, o me dijeron qué sentir. | Entiendo qué deberían sentir, pero no me llega. | Algo me tocó y no me lo subrayaron. | Me cambió el pulso o me cerró la garganta; lo recuerdo. |
| **personajes** | Funciones con nombre. | Distinguibles, pero actúan según la trama y dicen exactamente lo que piensan. | Vivos; quieren algo, se resisten, callan algo; se reconocen por cómo hablan. | El lector los extraña cuando no están en escena. |

## Pasajes de anclaje

### Ancla de 5 (limpia y de máquina)
No rompe ninguna regla de la sección 6 de la guía y aun así es un 5: ritmo parejo, imágenes seguras, emoción por acciones de catálogo, cada párrafo cerrado con prolijidad. Es el error que este libro tiene que evitar, porque es el que los modelos producen cuando obedecen todas las reglas.

> El laboratorio quedaba en el segundo piso del pabellón de física, al fondo de un pasillo que olía a cera. Lucía llegó temprano, colgó la campera en el perchero y encendió el espectrómetro. Mientras el equipo se calentaba, preparó un café en la cocina compartida y repasó las notas del día anterior. Los valores de la muestra seguían sin cerrar. Había repetido la medición tres veces y las tres había obtenido la misma relación isotópica, una cifra que no correspondía a ningún proceso conocido. Volvió al escritorio, apoyó la taza junto al teclado y abrió la planilla. Afuera, el lago estaba quieto y gris. Pensó en llamar a Kreimer, pero decidió esperar a tener una cuarta medición. Cargó la muestra con cuidado, cerró la tapa y se quedó mirando la pantalla mientras los números empezaban a aparecer, uno por uno.

### Ancla de 5 (cargada: el otro error)
También es un 5, por el lado contrario: obedece las dosis de rasgos «cultos» y la escena no avanza. Inventario, adjetivo personificador, relativas encadenadas. Es lo que Fran rechazó el 2026-11-05.

> Se paró. Tenía la llave en el bolsillo del pantalón, el teléfono en la mano, el tubo de las pastillas en el bolsillo de adentro de la campera, contra el papel doblado, y en el otro bolsillo el bulto del pañuelo. Prendió la linterna del teléfono, la tapó con la palma y fue hasta el pie de la escalera pegado a la pared, pisando donde sabía que el piso no sonaba, entre el aparador venerable y una silla resignada que nadie había vuelto a usar desde que la casa tenía dueños que la usaban.

Cada lector puntúa las dos anclas de 5; las dos tienen que quedar en 5 o 6 (`ANCLAS: 5=N`, con el puntaje más alto de los dos).

### Referencia (techo de la escala)
Los pasajes de `biblia/referencias-humanas.md`. No hay ancla de 8 sacada del libro: el piloto no fija la vara, porque un texto del modelo juzgado por el modelo no puede mostrar lo que le falta.

## Formato obligatorio al final de cada informe de lector
Para que `herramientas/libro.py tablero` las lea, exactamente así (solo las dimensiones focales del lector):

```
ANCLAS: 5=N ref=M
PUNTAJES: tension=N claridad=N ritmo=N deseo=N emocion=N
VEREDICTO: PASA
```

`VEREDICTO: PASA` solo si ninguna dimensión focal está por debajo de 7. Si no, `VEREDICTO: VUELVE`.

## Bloqueantes (vuelven al escritor aunque los puntajes pasen)
Se arreglan como correcciones, sin juez (ver `workflow.md`, "Creación y corrección").
- Problema de tono: un nazi o heredero se lee glamoroso, genial o admirable.
- Violación del sistema del objeto (`BLOQUEANTES` > 0 en continuidad, punto 3).
- Error de continuidad o de punto de vista que el lector notaría (`BLOQUEANTES` > 0 en continuidad).
- Especulación presentada como hecho histórico (`BLOQUEANTES` > 0 en hechos).
- Riesgo ALTO con una persona real o un nombre inventado que coincide con una persona o entidad real (modo riesgos del investigador).
- Ítems `CORREGIR` del informe `-mecanico.md` sin atender.
- Menos del 70 % de la extensión objetivo de la ficha. (Antes era 80 %; se bajó el 2026-11-05 para no premiar el relleno.)
- Una siembra del ledger que desapareció del texto (`libro.py siembras`).

Un bloqueante que sigue abierto después del tope de vueltas no frena la corrida: el capítulo queda `cerrado-con-pendientes` y el bloqueante va a `informes/pendientes.md`, que se resuelve al empezar la alfa y en la postbeta.

Más del 120 % de la extensión objetivo no es bloqueante, pero el lector thriller lo anota como peor pasaje (el tramo que sobra) y se le avisa al editor estructural para que proponga cortes.
