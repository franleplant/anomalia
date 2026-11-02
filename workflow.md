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
| 2. Piloto | prólogo y cap. 1 terminados; `biblia/voz-ancla.md` | voz elegida por el juez; panel PASA; guía y lecciones ajustadas |
| 3. Borrador completo | `capitulos/` con el libro entero en primera versión | todos los capítulos sin bloqueantes; escaleta actualizada al cierre de cada Parte |
| 4. Revisión estructural (alfa) | `informes/estructura-libro.md` y cambios aplicados | el editor estructural no tiene cambios ALTA pendientes |
| 5. Revisión profunda (beta) | capítulos mejorados según triage | panel PASA o meseta; relevo posterior sin problemas ALTA |
| 6. Pulido (gamma) | `manuscrito/anomalia.md` con nota del autor | sin bloqueantes, siembras intactas, repeticiones bajo umbral, maqueta revisada |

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

Por capas, de lo más grande a lo más chico. Cada capa se critica antes de pasar a la siguiente. Lo que exista de un diseño previo (el plan general del 2026-11-01, escrito antes de la investigación) se toma como borrador y se revisa a la luz de la investigación.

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
**Después de las capas 1 a 5**, en paralelo:
- **abogado-del-diablo**: agujeros de trama, motivaciones que no cierran, preguntas obvias que nadie se hace ("¿por qué no lo publican y listo?"), giros previsibles, casualidades, antagonistas tontos.
- **editor-estructural**: si el final cumple los nueve requisitos, si las revelaciones están bien escalonadas, si la Parte Cuatro reinterpreta de verdad.
- **guardian-sistema**: el sistema y cada uso planeado del objeto.
- **lector-sensibilidad**: víctimas, dictadura y Armada, pueblos originarios, demencia, creyentes (`informes/sensibilidad-diseno.md`).
- **lector-thriller**, leyendo solo `biblia/nucleo.md` como si fuera una contratapa y la lista de revelaciones como sinopsis: ¿lo compraría? ¿qué adivina, y en qué momento?

**Durante las capas 6 a 8**, por Parte a medida que se escriben las fichas (una crítica de 40 fichas juntas se lee por arriba): abogado-del-diablo, guardián (fichas con "Reglas del objeto en juego") y contador de promesas sobre las fichas de esa Parte. Al final, editor-estructural sobre el plan completo (curva de tensión, alternancia de hilos, caída).

El arquitecto responde a cada crítica y corrige. Hasta dos vueltas por tanda. Informe `informes/01-diseno.md`. Commit.

---

## Fase 2 — Piloto: elegir la voz

El piloto fija la voz del libro antes de escribir 38 capítulos.

1. Ficha, dossier y plan de escenas del prólogo y del capítulo 1.
2. **Dos variantes de voz**: el escritor escribe el capítulo 1 dos veces, con dos énfasis de la guía (por ejemplo, una más cargada al registro culto y otra más al claro). Revisores mecánicos sobre las dos.
3. El juez elige a ciegas (dos rondas con el orden invertido, `libro.py juicio`). Si la guía tiene que moverse hacia la variante ganadora, se ajusta `biblia/estilo.md`.
4. El prólogo se escribe en la voz ganadora. Los dos capítulos pasan por el bucle completo de la Fase 5.
5. Se arma `biblia/voz-ancla.md`: unas 1.500 palabras de los mejores pasajes del piloto. No cambia más. Pesa más que el capítulo anterior para el escritor. El pasaje de mayor puntaje se copia como "ancla de 8" en `biblia/rubrica.md`.
6. Se siembran las primeras entradas de `biblia/lecciones.md`.
7. **Muestra para Fran**: `informes/muestra.md` con las cerca de 100 mejores líneas que produjo el piloto, tal cual salieron del bucle, con una nota corta de qué pasó en cada paso (variantes, veredictos del juez, puntajes). La corrida no espera: Fran la lee cuando quiera, y si deja notas en el archivo, se aplican a la guía y a las lecciones antes de seguir con la prosa siguiente.

Commit.

---

## Fase 3 — Borrador completo

Parte por Parte, capítulo por capítulo en orden de lectura (la prosa necesita la continuidad del anterior). Los dossiers van adelantados: el investigador trabaja dos o tres capítulos por delante, en paralelo.

Principio: en esta fase **solo se arreglan bloqueantes**. Las notas de prosa se cosechan como lecciones, no se aplican: la revisión estructural puede tirar el capítulo.

**Por capítulo:**
1. Dossier (a partir de `investigacion/`, más búsqueda puntual).
2. `libro.py contexto ID`. Escritor, modo 1 → `ID-plan.md` y `v1`. Si existe `ID-problemas.md`, el arquitecto corrige la ficha y se vuelve a empezar.
3. Extensión: si `v1` tiene menos del 80 % del objetivo, el escritor completa (Edit sobre una copia) antes de seguir.
4. En paralelo: revisor-tipografia (primero, porque edita) y después revisor-muletillas, continuidad; lector-sensibilidad solo si la ficha marca "Material sensible"; guardian-sistema solo si la ficha tiene "Reglas del objeto en juego" o el texto usa el objeto; investigador (hechos) solo si el capítulo usa HECHOS del dossier.
5. Si hay bloqueantes: `libro.py nueva-version ID` y escritor, modo 2, solo sobre bloqueantes y CORREGIR. Revisores mecánicos de nuevo. Máximo dos vueltas.
6. La última versión → `capitulos/ID.md`. En paralelo: continuidad modo 2 (resumen, quién-sabe-qué, cronología, glosario); contador de promesas (con frase ancla); editor-estilo en modo lecciones; **cronista** (`escaleta/estado-hilos.md`).
7. Si el cronista marca deriva ROMPE o AJUSTA: el arquitecto decide si se corrige el capítulo (revisión dirigida) o se actualizan el plan y las fichas futuras, y lo registra en `decisiones.md`.
8. `libro.py tablero`, `estado.md`, commit.

**Al cierre de cada Parte:**
1. Epigrafista → `epigrafes/parte-N.md` y `parte-N-pistas.md`; revisores mecánicos y editor-editorial sobre los epígrafes; contador pasa las pistas al ledger.
2. `repeticiones`, `siembras`, `tablero`.
3. Editor estructural sobre la Parte → `informes/estructura-parte-N.md`.
4. Lo que afecta a Partes futuras se resuelve ya: el arquitecto actualiza las fichas que vienen (la escaleta es viva), y el guardián y el contador revisan las fichas cambiadas. Lo que es solo prosa de esta Parte queda para la Fase 5.
5. Contador: auditoría de la Parte. Editor de estilo: consolida lecciones.
6. Informe `informes/NN-parte-N.md`. Commit.

---

## Fase 4 — Revisión estructural (alfa)

Con el libro entero en borrador. Las lecturas de libro completo se hacen **en relevo** (ver los agentes editor-estructural y abogado-del-diablo): un agente por Parte, en orden, con un archivo de notas continuas, y una síntesis final.

1. `compilar --borrador`, `repeticiones`, `siembras`, `tablero`.
2. Relevos (cada uno con su archivo de notas continuas, en paralelo entre sí):
   - editor-estructural → `informes/estructura-libro.md`;
   - abogado-del-diablo → `informes/abogado-libro.md`;
   - lector-thriller de corrido: dónde dejaría el libro, qué adivinó y cuándo;
   - continuidad: pasada de libro completo contra cronología, glosario y quién-sabe-qué.
3. Contador de promesas: auditoría final. Investigador en modo riesgos → `informes/riesgos-personas-reales.md`. Lector-sensibilidad en relevo → `informes/sensibilidad-libro.md`.
4. El arquitecto consolida un plan de revisión único (`informes/plan-revision.md`), por capítulo, con prioridad, y actualiza fichas, biblia y `escaleta/orden.md` (capítulos nuevos con ID nuevo, cortados fuera del orden, movidos sin cambiar de ID).
5. Se aplican los cambios con el mecanismo de la Fase 3 (escenas nuevas, cortes, reescrituras con escritor modo 2 sobre `libro.py nueva-version`). Si el cambio toca la Parte Cuatro o el final, se revisan las siembras hacia atrás.
6. Segunda pasada del editor estructural, en relevo, para verificar. Commit.

---

## Fase 5 — Revisión profunda (beta): el bucle de mejora

**Triage.** Primero, una lectura barata de todos los capítulos por el panel (thriller, literario, editorial) sobre el canónico. Se ordenan por el puntaje focal más bajo. Van al bucle completo los capítulos con algún puntaje focal menor que 7 o con bloqueantes, y siempre el prólogo, el capítulo 1, la revelación de mitad, el vuelco de la Parte Cuatro, el clímax y el epílogo. Los demás reciben una sola revisión dirigida sobre sus tres peores pasajes, con juez.

**Bucle completo, por capítulo, en orden:**
1. `libro.py nueva-version ID` (copia del canónico) y `libro.py contexto ID`.
2. Escritor, modo 2, con las notas del panel del triage → edita la copia.
3. `libro.py diff`: si cambió más del 35 % sin justificación en `-cambios.md`, se rechaza y se repite.
4. Revisores mecánicos sobre la versión nueva. Continuidad, guardián o hechos solo si `-cambios.md` dice que la revisión `TOCA` conocimiento, el objeto o hechos.
5. **Juez a ciegas**: `libro.py juicio ID vMejor vNueva` → dos jueces (uno por ronda, orden invertido, en paralelo) → `libro.py veredicto`. Los pasajes nuevos entran solo si ganan en las dos rondas; el resultado puede ser una versión ensamblada.
6. Si hubo mejora, el panel lee la nueva mejor versión y da notas para la vuelta siguiente. Máximo tres vueltas. **Meseta**: si el veredicto deja la versión anterior, se corta.
7. Bloqueantes pendientes: una revisión extra solo para ellos, sin juez.
8. La mejor versión vuelve a `capitulos/ID.md`. Continuidad modo 2 si cambió información; cronista si cambió trama. `libro.py siembras`.
9. Tablero, commit: `Beta ID (vX, mín t/l/e)`.

Al terminar cada Parte: epígrafes por lector-literario y editor-editorial, revisión si hace falta; `repeticiones`.

**Relevo posterior.** Al terminar la beta, un relevo de continuidad y uno de editor-estructural sobre el libro completo, para encontrar lo que 40 revisiones independientes rompieron entre capítulos. Se arregla con el mecanismo de la Fase 3.

---

## Fase 6 — Pulido (gamma)

1. Por cada capítulo: `nueva-version`; editor-estilo (modo pulido, solo lo señalado y lo que viola la guía); `diff` (más del 10 % es señal de que está reescribiendo la voz: se revisa); corrector; revisor-tipografia final. Juez a ciegas contra la versión de la beta: los pasajes del pulido entran solo si ganan las dos rondas. `siembras`. El resultado → `capitulos/ID.md`.
2. Epígrafes: editor-estilo, corrector, revisor-tipografia.
3. Investigador, modo nota histórica → `capitulos/nota-del-autor.md`; editor-estilo y corrector.
4. `repeticiones`: ningún tic por encima del umbral, ninguna imagen repetida entre capítulos sin intención.
5. Prueba de la contratapa: lector-thriller lee solo `biblia/nucleo.md` (la contratapa), el prólogo y el capítulo 1, como en una librería.
6. `compilar` (falla si falta algo; genera EPUB y DOCX con pandoc, que se instala con `brew install pandoc` si falta). Corrector en modo maqueta, por tramos, en paralelo. Revisor-tipografia por tramos.
7. Lectura final en relevo: lector-literario y editor-editorial buscando solo erratas, repeticiones y marcas de IA; corrector sobre lo que encuentren.
8. Informe final `informes/final.md`: tablero, decisiones, riesgos con personas reales, puntajes por capítulo, qué revisaría Fran primero. Commit.

---

## Reglas del orquestador
- **Las herramientas deciden lo verificable**: qué existe, qué falta, cuál versión ganó, cuánto cambió. Antes de cada paso, `libro.py inventario ID`; no confíes en tu memoria de la conversación.
- **Paralelizar lo independiente**: investigación por temas, críticas del diseño, fichas por Parte, revisiones de un mismo borrador, dossiers adelantados, las dos rondas del juez. Nunca dos agentes editando el mismo archivo a la vez.
- **Secuencial lo dependiente**: la prosa de un capítulo necesita el capítulo anterior cerrado.
- **El escritor también lee `escaleta/estado-hilos.md`** antes de cada capítulo: es el estado real de la trama, que puede diferir del plan.
- **Brief completo**: cada agente recibe qué archivo trabajar, qué versión, en qué modo y dónde escribir. Los agentes no tienen memoria entre llamadas.
- **Respuestas cortas**: los agentes responden en cinco líneas como máximo; el detalle está en sus archivos. No los leas enteros si no hace falta: leé las líneas de veredicto.
- **Una sesión por fase** (y por Parte en las Fases 3 y 5). Cada sesión arranca limpia desde los archivos.
- **`estado.md` siempre al día**: fase, capítulo, paso y qué sigue.
- **Protocolo de reanudación**: (1) `git status`; (2) lo que no está commiteado del paso en curso se mueve a `.thrash/`; (3) leer `estado.md` y `libro.py inventario` del capítulo en curso; (4) releer la sección de esta guía que corresponde a la fase; (5) seguir.
- **Commit por unidad de trabajo**: cada tema de investigación, cada capa del diseño, cada capítulo cerrado, cada informe.
- **Si un agente falla o entrega algo incompleto** (texto cortado, informe sin línea de veredicto, relevo que no leyó todo), se le repite el pedido con el problema explicado; si falla dos veces, se anota en el informe de la fase y se sigue.
