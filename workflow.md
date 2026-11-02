# Flujo de trabajo — Anomalía

Cómo se hace el libro, de la investigación al manuscrito final. Lo ejecuta el orquestador (la sesión principal); los agentes se comunican por archivos.

## Principios
1. **De lo grueso a lo fino.** Primero investigación, después la historia en capas (de la frase al capítulo), después un borrador completo, y recién entonces el pulido. Pulir un capítulo que la revisión estructural va a cambiar es trabajo tirado.
2. **Lo barato primero.** Arreglar un agujero de trama en el diseño cuesta un archivo; en el texto cuesta diez capítulos. Por eso el diseño se critica e itera antes de escribir una línea de prosa.
3. **Divergir y elegir.** En las decisiones grandes (final, giros, revelación de mitad, sacrificio) el arquitecto propone tres alternativas y el juez elige. Una sola idea es la primera idea, no la mejor.
4. **Comparar antes que puntuar.** Los puntajes orientan; las decisiones entre versiones las toma el juez comparando a ciegas.
5. **Memoria en archivos.** Ningún agente lee el libro entero si puede leer resúmenes, cronología, glosario y lecciones. Esos archivos se mantienen al día.
6. **Cada pasada tiene un dueño y un foco.** Así nadie hace todo a medias.

## Mapa de fases

| fase | qué produce | criterio de salida |
|---|---|---|
| 0. Investigación de fondo | `investigacion/` | todos los temas cubiertos, con HECHO/LEYENDA separados y oro narrativo |
| 1. Diseño de la historia | `biblia/` completa y `escaleta/` | el diseño pasa la crítica (abogado del diablo, editor estructural, guardián, contador) |
| 2. Piloto | prólogo y cap. 1 terminados | panel ≥ 7 en todo; guía y lecciones ajustadas |
| 3. Borrador completo | `capitulos/` con el libro entero en primera versión revisada | todos los capítulos sin bloqueantes; escaleta actualizada al cierre de cada Parte |
| 4. Revisión estructural (alfa) | `informes/estructura-libro.md` y cambios aplicados | el editor estructural no tiene cambios ALTA pendientes |
| 5. Revisión profunda (beta) | cada capítulo trepado con el bucle completo | panel ≥ 7 en todo, o meseta |
| 6. Pulido (gamma) | `manuscrito/anomalia.md` | lint en cero, repeticiones bajo umbral, lectura final limpia |

---

## Fase 0 — Investigación de fondo

Antes de diseñar la trama. Los hechos reales generan trama: un bote de goma que falta, un tripulante que no figura, una fecha que no cierra. La novela tiene que salir de esas costuras.

**Temas** (un investigador por tema, en paralelo; cada uno escribe `investigacion/<tema>.md`):

1. `u-boats`: U-530 y U-977. Fechas, rutas, comandantes, tripulaciones, interrogatorios argentinos, británicos y estadounidenses, faltantes (botes, tripulantes, bitácora), controversias, bibliografía.
2. `mar-del-plata-1945`: la ciudad y la Base Naval en 1945; Armada Argentina de la época (organización, rangos, uniformes, guardia, conscripción); política (el año de Perón: octubre de 1945); la costa sur hasta Mar del Sur y Necochea.
3. `huemul`: Proyecto Huemul y Ronald Richter. Cronología 1948–1952, la isla y sus edificios, el anuncio del 24 de marzo de 1951, la comisión investigadora de 1952, quiénes la integraron, qué quedó; las ruinas hoy.
4. `fisica`: lo que Lucía haría y mediría hoy. Centro Atómico Bariloche, Instituto Balseiro, CNEA; espectrometría de masas, relaciones isotópicas, qué sería "imposible" para un proceso terrestre y cómo se detectaría; cómo se catalogan muestras de archivo; vocabulario y rutinas de laboratorio.
5. `anomalia-atlantico-sur`: la AAS real. Extensión, evolución en el tiempo, efectos en satélites y equipos, qué dice la ciencia y qué dice la leyenda. Mapa: qué lugares de la novela quedan dentro.
6. `nazis-en-argentina`: ratlines, Bariloche (Priebke y otros casos reales), Casa Inalco, Villa La Angostura, archivos del FBI sobre Hitler en Argentina, desclasificaciones (CIA, Argentina), Comisión para el Esclarecimiento de las Actividades del Nazismo en la Argentina (CEANA), Paperclip.
7. `uritorco`: Capilla del Monte y el Cerro Uritorco; grupos contactados, historia del fenómeno (desde los años ochenta), la economía del turismo ovni, personajes y prácticas reales, cómo se radicaliza un grupo así.
8. `leyendas`: Magenta 1933, tiempo perdido ("missing time") en la ufología, la mitología nazi-ovni (y por qué la novela la rechaza), los autores de esa tradición. Todo como LEYENDA, con quién lo sostiene.
9. `patagonia-hoy`: Bariloche, Villa La Angostura, el Nahuel Huapi, rutas, clima por estación, distancias y tiempos de viaje, vida cotidiana; la Armada hoy y sus retirados; geriátricos en Mar del Plata.
10. `jorjani`: la obra y la especulación de Jason Reza Jorjani sobre ovnis, Magenta 1933, la tecnología del Eje, Paperclip, Sudamérica y la Antártida, y la geopolítica del ocultamiento: libros, ensayos, conferencias y entrevistas, con cita exacta de dónde dice cada cosa. Para cada tesis: qué hechos documentados invoca, qué fuentes cita él (y si existen y dicen eso), qué es pura conjetura. Más las fuentes en las que se apoya o con las que dialoga (ufología italiana sobre Magenta, literatura sobre la tecnología nazi y la Antártida, divulgación de Paperclip), clasificadas igual. Biografía y contexto ideológico del autor, porque afecta la nota de tono.

**Formato de cada archivo de investigación:**
- HECHO (con fuente), LEYENDA (con quién la sostiene), CONTROVERSIA (versiones en conflicto).
- Cronología del tema.
- **Oro narrativo**: los diez detalles reales más raros, específicos o inquietantes que la trama podría usar, cada uno con su fuente y una línea de cómo podría servir.
- Textura: lugares, objetos, vocabulario, sensaciones de época.
- Riesgos: personas reales o descendientes a los que no se puede atribuir nada inventado.

**Síntesis: puentes.** Con todos los temas listos, un investigador escribe `investigacion/puentes.md`: para cada hecho documentado de la novela, qué especulación (sobre todo de Jorjani) se le puede colgar, cómo une ese hecho con los temas de ciencia ficción y ovnis, y qué uso narrativo tiene (historia secreta, creencia de una facción, pista de epígrafe). Es la materia prima de la Capa 2 del diseño.

**Salida:** `investigacion/indice.md` (el orquestador lo arma con el oro narrativo de todos los temas) y `investigacion/puentes.md`. Commit.

---

## Fase 1 — Diseño de la historia

Por capas, de lo más grande a lo más chico. Cada capa se critica antes de pasar a la siguiente. Lo que exista de un diseño previo se toma como borrador y se revisa a la luz de la investigación.

### Capa 1: núcleo
`biblia/nucleo.md`, del arquitecto:
- La premisa en una frase y en un párrafo.
- La pregunta moral del libro (la que la elección final responde).
- El tema: qué dice el libro sobre la memoria, el testigo, la complicidad y el silencio.
- La promesa al lector: qué tipo de experiencia es (lo que diría una buena contratapa).

### Capa 2: la historia secreta
Se construye sobre `investigacion/puentes.md`: los hechos documentados son los postes y la especulación (Jorjani en primer lugar) es el alambre entre ellos. Ver "Especulación" en `biblia/layout.md`.

`biblia/historia-secreta.md`: lo que **de verdad** pasó entre 1933 y el presente, en orden cronológico, sin importar cuándo ni si el lector se entera. Qué es el objeto y de dónde viene; quién lo tuvo; qué hicieron con él; qué grabó; qué pasó la noche de 1945 en la costa; qué vio Richter; qué decidió Perón y quién ejecutó; qué guardaron las facciones desde entonces. Es el iceberg. La novela es la punta, y la punta solo es creíble si el iceberg es sólido.

### Capa 3: el sistema
`biblia/sistema.md`: las reglas completas del objeto. Qué hace, cómo se activa, qué límites tiene y por qué, qué cuesta y cómo se mide el costo, casos límite, qué sabe y qué cree cada facción del objeto (y en qué se equivoca), en qué orden lo descubre el lector. El guardián del sistema lo revisa buscando contradicciones y usos que rompan el libro.

### Capa 4: personajes y facciones
- `biblia/personajes.md`: para cada personaje principal, deseo, necesidad, herida, mentira que cree, arco (dónde empieza y dónde termina), voz (cómo habla, con tres líneas de diálogo de ejemplo), relación con los demás.
- `biblia/facciones.md`: para cada facción, líder y operativos, objetivo, recursos, método, qué saben, y su **cronología entre bambalinas**: qué hace la facción en cada momento del libro aunque no esté en escena. Los antagonistas actúan; no esperan a que el protagonista llegue.

### Capa 5: el final y las revelaciones
- `biblia/final.md`: el final según los nueve requisitos de `biblia/layout.md`. Diseñado antes que el medio, porque todo lo demás siembra hacia él.
- `biblia/revelaciones.md`: qué sabe el lector en cada punto del libro. Para cada revelación grande: qué la promete, qué la prepara, dónde se paga, y por qué será sorpresiva e inevitable a la vez.

**Divergir y elegir:** para el final, el sacrificio, la revelación de mitad, el vuelco de la Parte Cuatro y el giro del epílogo, el arquitecto escribe tres alternativas en `escaleta/alternativas/<decision>.md`. El juez las compara con el criterio de la rúbrica más "sorpresivo e inevitable" y "deja con hambre de más", y elige (o combina). La decisión va a `decisiones.md`.

### Capa 6: hilos
`escaleta/hilos.md`: cada hilo de la trama contado por separado, de principio a fin, como si fuera una novela corta:
- A. Lucía y el objeto (la ciencia, las reglas).
- B. Pedro, Javier y la Armada.
- C. Las facciones (la persecución, la convergencia).
- D. El viejo de Villa La Angostura.
- E. Los epígrafes (la segunda historia).
Cada hilo tiene su propio arco de tensión. Después se trenzan.

### Capa 7: plan general
`escaleta/plan-general.md`: los hilos trenzados en una lista de capítulos por Parte (POV, lugar, fecha, qué pasa, hilos que avanza, extensión). Más el mapa de promesas (al ledger), el plan de epígrafes y el orden de aprendizaje de las reglas.

### Capa 8: fichas
`escaleta/<carpeta>/cap-NN.md`: una por capítulo, a nivel de escena (ver `.claude/agents/arquitecto.md`). Se reparten por Parte en paralelo.

### Crítica del diseño
Después de las capas 1 a 5, y otra vez después de las capas 6 a 8, en paralelo:
- **abogado-del-diablo**: agujeros de trama, motivaciones que no cierran, preguntas obvias que nadie se hace ("¿por qué no lo publican y listo?"), giros previsibles, casualidades, antagonistas tontos.
- **editor-estructural**: curva de tensión del plan, alternancia de hilos, arcos, si la Parte Cuatro reinterpreta de verdad, si la caída es generosa.
- **guardian-sistema**: el sistema y cada uso planeado del objeto.
- **contador-promesas**: cada pago con su siembra; promesas huérfanas.
- **lector-thriller**, leyendo solo `biblia/nucleo.md` y el plan como si fuera la sinopsis de un libro: ¿lo compraría? ¿qué adivina?

El arquitecto corrige. Hasta dos vueltas de crítica por tanda. Informe `informes/01-diseno.md`. Commit.

---

## Fase 2 — Piloto

Prólogo y capítulo 1 con el bucle completo de la Fase 5 (es la versión más exigente). Sirve para calibrar antes de escribir 38 capítulos de la misma manera:
- Si el panel encuentra problemas de voz, se ajusta `biblia/estilo.md` (no el capítulo solo).
- Se siembran las primeras entradas de `biblia/lecciones.md`.
- Se verifica que la rúbrica discrimina (si todo da 8 en la primera versión, la rúbrica está floja).
Informe `informes/02-piloto.md`. Commit.

---

## Fase 3 — Borrador completo

Parte por Parte, capítulo por capítulo en orden (la prosa necesita la continuidad del anterior). Los dossiers van adelantados: el investigador trabaja dos o tres capítulos por delante, en paralelo.

**Por capítulo (bucle liviano):**
1. Dossier del capítulo (a partir de `investigacion/`, más búsqueda puntual).
2. Escritor, modo 1 → `v1`.
3. Lint.
4. En paralelo: continuidad, guardian-sistema, investigador (hechos), editor-editorial.
5. Escritor, modo 2 → `v2`, atendiendo bloqueantes, lint y marcas de IA.
6. Si quedan bloqueantes, una vuelta más solo para ellos.
7. `v2` (o la última) → `capitulos/cap-NN.md`. Continuidad modo 2 (resumen, quién-sabe-qué, cronología, glosario). Contador de promesas. Lecciones si las hubo.
8. Tablero, `estado.md`, commit.

**Al cierre de cada Parte:**
1. Epigrafista → `epigrafes/parte-N.md`.
2. Repeticiones y tablero.
3. Editor estructural sobre la Parte → `informes/estructura-parte-N.md`.
4. Lo que afecta a Partes futuras se resuelve ya: el arquitecto actualiza las fichas que vienen (la escaleta es viva). Lo que es solo prosa de esta Parte se anota para la Fase 5.
5. Contador: auditoría de la Parte. Editor de estilo: consolida lecciones.
6. Informe `informes/NN-parte-N.md`. Commit.

---

## Fase 4 — Revisión estructural (alfa)

Con el libro entero en borrador:
1. `libro.py compilar`, `repeticiones`, `tablero`.
2. En paralelo:
   - editor-estructural sobre el libro completo → `informes/estructura-libro.md`;
   - abogado-del-diablo sobre el libro completo (agujeros que solo aparecen escritos);
   - contador-promesas: auditoría final;
   - continuidad: pasada de libro completo;
   - lector-thriller leyendo de corrido, por Partes: dónde dejaría el libro.
3. El arquitecto consolida un plan de revisión único (`informes/plan-revision.md`), por capítulo, con prioridad, y actualiza fichas y biblia.
4. Se aplican los cambios: escenas nuevas, cortes, reordenamientos y reescrituras con escritor modo 2 sobre `capitulos/cap-NN.md`, con el bucle liviano. Si el cambio toca la Parte Cuatro o el final, se revisan las siembras hacia atrás.
5. Una segunda pasada del editor estructural para verificar. Commit.

---

## Fase 5 — Revisión profunda (beta): el bucle de mejora

Capítulo por capítulo, en orden. Acá se trepa la calidad.

1. Punto de partida: `capitulos/cap-NN.md` como versión `vB` (base) en borradores.
2. Lint.
3. En paralelo, todos sobre la misma versión y sin ver las notas de los otros:
   - panel: lector-thriller, lector-literario, editor-editorial;
   - continuidad, guardian-sistema, investigador (hechos).
4. **¿Pasa?** Los tres lectores `VEREDICTO: PASA`, sin bloqueantes, lint sin errores → paso 7.
5. Escritor, modo 2 → versión nueva + `-cambios.md`. Lint y revisión en paralelo sobre la versión nueva.
6. **Juez** a ciegas: versión nueva contra la mejor anterior. La ganadora es la nueva mejor; sus regresiones van al escritor.
   - Máximo tres revisiones por capítulo.
   - **Meseta**: si la nueva pierde o empata, se corta y se queda la mejor.
   - Bloqueantes pendientes: una revisión extra solo para ellos, sin juez.
7. La mejor versión vuelve a `capitulos/cap-NN.md`. Continuidad modo 2 si cambió información.
8. Tablero, commit: `Beta cap NN (vX, mín t/l/e)`.

Al terminar cada Parte: epígrafes por el panel (lector-literario y editor-editorial) y revisión si hace falta; repeticiones; si aparecen tics entre capítulos, se corrigen.

---

## Fase 6 — Pulido (gamma)

1. Por cada capítulo, en orden: editor-estilo (lint a cero, línea por línea, lecciones), corrector, lint final con cero errores y avisos revisados.
2. Epígrafes: editor-estilo y corrector.
3. `repeticiones`: ningún tic por encima del umbral, ninguna imagen repetida entre capítulos sin intención.
4. `compilar`.
5. Lectura final del manuscrito completo, por Partes, en paralelo: lector-literario y editor-editorial buscando solo erratas, repeticiones y marcas de IA; corrector sobre lo que encuentren.
6. Informe final `informes/final.md`: tablero, decisiones, puntajes por capítulo, lo que revisaría Fran primero. Commit.

---

## Reglas del orquestador
- **Paralelizar lo independiente**: investigación por temas, críticas del diseño, fichas por Parte, revisiones de un mismo borrador, dossiers adelantados. Nunca dos agentes editando el mismo archivo a la vez.
- **Secuencial lo dependiente**: la prosa de un capítulo necesita el capítulo anterior cerrado.
- **Brief completo**: cada agente recibe qué archivo trabajar, qué versión, en qué modo y dónde escribir. Los agentes no tienen memoria entre llamadas.
- **`estado.md` siempre al día**: fase, capítulo, paso, y qué sigue. Si la sesión se corta, la siguiente arranca desde ahí.
- **Commit por unidad de trabajo**: cada tema de investigación, cada capa del diseño, cada capítulo cerrado, cada informe.
- **Si un agente falla o entrega algo incompleto**, se le repite el pedido con el problema explicado; si falla dos veces, se anota en el informe de la fase y se sigue.
