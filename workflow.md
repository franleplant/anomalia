# Flujo de trabajo: Anomalía

Cómo se hace el libro, de la investigación al manuscrito final. Lo ejecuta el script `.claude/workflows/anomalia.js`, una fase (o una Parte) por corrida; cómo se lanza y se reanuda está en `CLAUDE.md`. Los agentes no se hablan entre sí: se comunican por archivos.

---

## Vista general

### Crear: de arriba hacia abajo

| nivel | qué se decide | quién | dónde queda |
|---|---|---|---|
| investigación | qué pasó de verdad y qué se dice | investigador | `investigacion/`, `dossiers/` |
| libro | premisa, pregunta moral, historia secreta, sistema, final, título | arquitecto (juez entre alternativas) | `biblia/`, `escaleta/alternativas/` |
| trama | hilos, relaciones, plan por Partes, revelaciones y pistas, escalada | arquitecto | `escaleta/`, `biblia/revelaciones.md` |
| capítulo | ficha: objetivo, escenas, emoción, promesas, apertura y cierre | arquitecto | `escaleta/<carpeta>/ID.md` |
| escena | plan de escenas con palabras, qué quiere y qué oculta cada uno | escritor | `borradores/<carpeta>/ID-plan.md` |
| párrafo | la prosa | escritor | `borradores/<carpeta>/ID-vX.md` |

### Revisar: de abajo hacia arriba, pero empezando por lo grande

| nivel | qué se revisa | quién |
|---|---|---|
| libro y Parte | estructura, lógica, tema, agencia, pistas, riesgos con personas reales | editor-estructural, lector-thriller (de corrido), continuidad (relevo), investigador (riesgos) |
| capítulo | tensión, emoción, voz, marcas de IA, continuidad, hechos | lector-thriller, lector-literario, editor-editorial, continuidad, investigador |
| párrafo | la guía de estilo, línea por línea | editor-estilo |
| letra | tipografía, norma, hoja de estilo | corrector |

Las revisiones van en ese orden: no se pule un párrafo que la revisión estructural va a cortar.

### Los doce agentes, por nivel

| nivel | agentes |
|---|---|
| investigación | `investigador` |
| diseño | `arquitecto`, `juez` (elige entre alternativas) |
| prosa | `escritor`, `epigrafista` |
| memoria y coherencia | `continuidad` |
| libro y Parte | `editor-estructural` |
| capítulo (panel de lectores) | `lector-thriller`, `lector-literario`, `editor-editorial` |
| selección | `juez` (a ciegas, en otro modelo: sonnet) |
| párrafo | `editor-estilo` |
| letra | `corrector` (modo mecánico en haiku) |

### Fases

| n | fase | corridas | qué produce | marcador de fin |
|---|---|---|---|---|
| 0 | investigación | una | `investigacion/`, auditoría de fuentes, puentes, índice | `informes/fase-0-investigacion.md` |
| 1 | diseño | una | `biblia/`, `escaleta/`, fichas, título | `informes/fase-1-diseno.md` |
| 2 | piloto | una | prólogo y capítulo 1 cerrados, voz elegida, `biblia/voz-ancla.md`, `informes/muestra.md` | `informes/fase-2-piloto.md` |
| 3 | borrador | una por Parte | todos los capítulos de la Parte en `capitulos/`, epígrafes | `informes/fase-3-borrador-parte-N.md` |
| 4 | alfa | una para los informes y el plan, y una por tanda de cambios | `informes/plan-revision.md` aplicado | `informes/fase-4-alfa.md` |
| 5 | beta | una por Parte | capítulos mejorados con panel y juez | `informes/fase-5-beta-parte-N.md` |
| 6 | postbeta | una (o por tandas) | `informes/plan-post-beta.md` aplicado | `informes/fase-6-postbeta.md` |
| 7 | gamma | una | `manuscrito/anomalia.md`, tag `manuscrito-v1` | `informes/fase-7-gamma.md` |

El marcador de fin es también el informe de la fase: qué se hizo, decisiones, pendientes, puntajes y qué revisaría Fran primero. Cada fase empieza con `libro.py fase-lista <anterior>` (`investigacion`, `diseno`, `piloto`, `borrador-parte-N`, `alfa`, `beta-parte-N`, `postbeta`) y no arranca si la anterior no terminó.

---

## Reglas comunes a todas las fases

### Principios
1. **De lo grueso a lo fino.** Investigación, historia en capas, borrador completo, y recién entonces el pulido.
2. **Lo barato primero.** Arreglar un agujero de trama en el diseño cuesta un archivo; en el texto cuesta diez capítulos.
3. **Divergir y elegir.** En las decisiones grandes el arquitecto propone tres alternativas y el juez elige.
4. **Comparar antes que puntuar.** Los puntajes orientan; entre versiones decide el juez a ciegas.
5. **La vara es humana.** `biblia/referencias-humanas.md` (Borges, Sanderson) es el techo de la rúbrica. La leen los lectores y el juez; el escritor no.
6. **Memoria en archivos.** Ningún agente lee el libro entero de una vez: lee resúmenes, fotos del estado y lo que arma `libro.py contexto`.

### Creación y corrección (dos caminos distintos)
- **Creación**: escritor modo 2 (revisión dirigida) y editor-estilo (pulido). Cambian el texto por gusto, así que pasan por el **juez a ciegas**.
- **Corrección**: corrector (mecánico y pruebas), arreglos de continuidad, de punto de vista, de sistema y de hechos (escritor modo 3), restauración de siembras y marcas de IA del borrador. Se aplican **después** del juez, sobre la versión ganadora, como una versión nueva, **sin juez**. Un IGUAL del juez nunca descarta una corrección.

### Versiones
`ID` es estable (`cap-00`, `cap-17`, `cap-17b`, `cap-99`); el orden de lectura vive en `escaleta/orden.md`. Toda edición trabaja sobre una versión nueva (`libro.py nueva-version ID [vX]`): ninguna versión se sobrescribe. El canónico `capitulos/ID.md` solo lo escribe `libro.py cerrar ID vX`, que verifica la copia.

### Juicio a ciegas
1. `libro.py juicio ID vA vB` arma `.trabajo/juicio-…/ronda-1/` y `ronda-2/` con los textos como A y B (orden invertido en la segunda) y los pasajes distintos.
2. Dos jueces en paralelo, uno por ronda, con `model: 'sonnet'`.
3. `libro.py veredicto ID vA vB` lee los dos veredictos y escribe `borradores/<carpeta>/ID-juez-vA-vB.md`. Un pasaje nuevo entra salvo que alguna ronda prefiera el viejo (IGUAL no lo descarta); el resultado puede ser una versión ensamblada. Un veredicto que falta o no se puede leer es un error, nunca una meseta.
4. Con `--global` (voces del piloto) solo cuenta el GANADOR; si las rondas no coinciden, decide un tercer juez.
5. Después de un ensamble, continuidad revisa las costuras en la pasada de corrección.

### Panel de lectores
- Lectura a ciegas: cada lector lee el texto, `.trabajo/contexto-previo-ID.md`, la rúbrica y `biblia/referencias-humanas.md` (los literarios, también la guía). Nunca `capitulos/`, `resumenes/`, `escaleta/` ni `dossiers/`, salvo en un relevo.
- **Calibración**: cada informe trae `ANCLAS: 5=N ref=M`. Si un lector le pone 7 o más al ancla de 5, se repite esa lectura una vez; si vuelve a pasar, sus puntajes de ese capítulo se descartan y se anota en la bitácora.
- **Citas**: después de cada informe de lector, del editor editorial y de continuidad, `libro.py citas INFORME TEXTO`. Si falta más del 20 % de las citas de seis palabras o más, el informe se rehace una vez.
- Un lector que muere se reintenta; si muere otra vez, el paso se detiene (ver "Fallas"). Un lector caído nunca cuenta como cero.

### Siembras
`libro.py siembras` verifica que cada ancla del ledger (columna `ancla`, entre « » o comillas, incluidas las de epígrafes) siga en el texto. Una siembra perdida es bloqueante: el escritor la restaura en modo 3 (corrección), sobre una versión nueva.

### Contexto del escritor y de los lectores
`libro.py contexto ID` escribe `.trabajo/contexto-previo-ID.md`, con un objetivo de menos de 25.000 tokens:
- los tres últimos resúmenes completos y los anteriores en tres líneas;
- la foto del estado de los hilos del capítulo **anterior** a ID en orden de lectura (`escaleta/estado-hilos/<anterior>.md`), nunca la última del libro;
- `libro.py sabe ID`: lo que cada personaje sabe antes de ID;
- para cada promesa que la ficha paga, el párrafo de su siembra en el texto canónico;
- las líneas de voz de los personajes del capítulo.

Además, el escritor lee la ficha, el dossier, la última escena del capítulo anterior y, solo si la ficha dice **Revelación**, esa pieza de `biblia/historia-secreta.md`.

### Medir sin bloquear
`libro.py metricas` y el tablero muestran por capítulo: largo medio y coeficiente de variación de las oraciones, largo medio de los párrafos, proporción de diálogo, símiles, palabras de la sección 1.2 de la guía (con conjugaciones, por capítulo y en el libro), marcas de cautela, adverbios en *-mente*, palabras contra el objetivo de la ficha, tipos de apertura y de cierre. Cada capítulo se compara con la media del libro y con la referencia humana; más de 2σ se le avisa al editor editorial y al editor de estilo, nunca bloquea. `libro.py repeticiones` agrega ecos de cinco palabras o más entre dos capítulos, familias de imágenes y manías de personaje. Un capítulo por encima del 120 % de su objetivo se le avisa al editor estructural para cortes.

### Archivos compartidos
- El ledger lo escribe solo continuidad; las lecciones, solo el editor de estilo; la hoja de estilo, solo el corrector en modo hoja. Esos pasos corren de a uno.
- En el diseño, las fichas de cada Parte se escriben en paralelo, pero cada arquitecto escribe solo en su carpeta y sus decisiones van a `decisiones/<parte>.md`; un paso serializado las une en `decisiones.md`.
- Los commits nombran las rutas exactas cuando hay agentes en paralelo; `git add -A` solo en los puntos serializados. El mensaje va por archivo (`git commit -F`).

### Bloqueantes y pendientes
Los bloqueantes están en `biblia/rubrica.md`. Un capítulo no se cierra con bloqueantes abiertos, salvo que se agote el tope de vueltas: entonces queda `cerrado-con-pendientes`, y cada bloqueante va a `informes/pendientes.md`, una línea con el ID del capítulo y el motivo. Los pendientes se resuelven al empezar la alfa y en la postbeta; una línea resuelta se marca `RESUELTO`.

### Notas de Fran
Nadie frena para esperar a Fran. Él lee `informes/muestra.md`, los informes de fase y la bitácora cuando quiere. Si deja notas en `informes/muestra.md`, en `informes/notas-de-fran.md` o en cualquier `informes/*.md` bajo un encabezado `## Notas de Fran`, la fase siguiente empieza aplicándolas: el editor de estilo (modo notas de Fran) las pasa a la guía, las lecciones o la hoja de estilo, las registra en `decisiones.md` y las marca `APLICADA`; las de trama van a `informes/pendientes.md` para el arquitecto.

### Preguntas para Fran
`libro.py preguntas` arma `informes/preguntas-para-fran.md` buscando en el repo cada `NO VERIFICADO`, cada `DUDA` del corrector sin resolver, cada pendiente y cada `PROPUESTA`. Corre al cierre de cada fase.

### Bitácora, estado y commits
- `libro.py bitacora "mensaje"` agrega una línea con fecha a `informes/bitacora.md`. El script la llama al empezar y terminar cada fase, al cerrar cada capítulo y ante cada falla.
- `libro.py estado` reescribe `estado.md` desde los archivos (fase, Parte, último capítulo cerrado, siguiente). Ningún agente lo escribe a mano.
- Commit al cerrar cada capítulo, cada informe y cada decisión de biblia. Push a `origin` solo cuando Fran lo pide (nunca force-push). Borrar es mover a `.thrash/`.

### Pasos idempotentes
Antes de cada paso, el script consulta si la salida ya existe (`herramientas/consulta.py`, con la misma lógica que `libro.py estado-paso ID PASO`: `dossier`, `v1`, `mecanico-vX`, `continuidad-vX`, `hechos-vX`, `notas-vX`, `juicio-vX-vY`, `cerrado`, `resumen`, `sabe`, `ledger`, `estado-hilos`, `lecciones`). Si la salida ya existe, el paso se saltea. Los pasos de cierre de un capítulo que no tienen archivo propio, y los pasos de fase, dejan una marca en `.trabajo/hecho/` (`ID-PASO`, la misma que `libro.py marcar ID PASO`), así que un corte entre `cerrar` y la memoria se repara al relanzar.

### Fallas
- Cada paso de shell termina en `EXIT=$?` y en una línea `JSON: {…}`; si falta `EXIT=0` o el JSON, el paso falla.
- Un agente que falla se reintenta una vez. Si falla de nuevo, se anota en la bitácora y la fase se detiene limpia. El arreglo es relanzar con `resumeFromRunId` (ver `CLAUDE.md`).
- Tope de 1.000 agentes por corrida: la alfa se parte en tandas (`desde`, `hasta`), y cada corrida anota su estimación en la bitácora.

---

## Fase 0: Investigación de fondo

Antes de diseñar la trama. Los hechos reales generan trama: un bote de goma que falta, un tripulante que no figura, una fecha que no cierra.

**Entrada**: nada. **Corrida**: `{fase: 'investigacion'}` (o `temas: [...]` para algunos).

**Temas** (un investigador por tema, en paralelo; cada uno escribe `investigacion/<tema>.md`):
1. `u-boats`: U-530 y U-977. Fechas, rutas, comandantes, tripulaciones, interrogatorios argentinos, británicos y estadounidenses, faltantes (botes, tripulantes, bitácora), controversias, bibliografía.
2. `mar-del-plata-1945`: la ciudad y la Base Naval en 1945; Armada Argentina de la época (organización, rangos, uniformes, guardia, conscripción); política (octubre de 1945); la costa sur hasta Mar del Sur y Necochea.
3. `huemul`: Proyecto Huemul y Ronald Richter. Cronología 1948–1952, la isla y sus edificios, el anuncio del 24 de marzo de 1951, la comisión investigadora de 1952, qué quedó; las ruinas hoy.
4. `fisica`: lo que Lucía haría y mediría hoy. Centro Atómico Bariloche, Instituto Balseiro, CNEA; espectrometría de masas, relaciones isotópicas, qué sería "imposible" para un proceso terrestre; vocabulario y rutinas de laboratorio.
5. `anomalia-atlantico-sur`: la AAS real. Extensión, evolución, efectos en satélites y equipos, ciencia y leyenda. Qué lugares de la novela quedan dentro.
6. `nazis-en-argentina`: ratlines, Bariloche, Casa Inalco, Villa La Angostura, archivos del FBI, desclasificaciones, CEANA, Paperclip.
7. `uritorco`: Capilla del Monte y el cerro Uritorco; grupos contactados, historia del fenómeno, turismo ovni, cómo se radicaliza un grupo así.
8. `leyendas`: Magenta 1933, el tiempo perdido en la ufología, la mitología nazi-ovni (y por qué la novela la rechaza). Todo como LEYENDA, con quién lo sostiene.
9. `patagonia-hoy`: Bariloche, Villa La Angostura, el Nahuel Huapi, rutas, clima por estación, distancias; la Armada hoy y sus retirados; geriátricos en Mar del Plata.
10. `jorjani`: la obra de Jason Reza Jorjani sobre ovnis, Magenta, la tecnología del Eje, Paperclip, Sudamérica y la Antártida: dónde dice cada cosa, qué hechos invoca, qué fuentes cita (y si dicen eso), qué es conjetura; biografía y contexto ideológico. Sus libros tienen derechos: el libro lo parafrasea.

**Formato de cada tema**: HECHO (con fuente y nivel), LEYENDA (con quién la sostiene), CONTROVERSIA; cronología; **oro narrativo** (los diez detalles reales más raros y útiles, con fuente); textura; riesgos con personas reales.

**Pasos**
1. Temas en paralelo (investigador, modo investigación de fondo).
2. Por cada tema, una llamada **independiente** del investigador en modo auditoría de fuentes → `informes/auditoria-fuentes-<tema>.md`; lo que no se sostiene baja a LEYENDA o NO VERIFICADO en el mismo archivo del tema.
3. Puentes: un investigador escribe `investigacion/puentes.md`: para cada hecho documentado, qué especulación (sobre todo de Jorjani) se le puede colgar y qué uso narrativo tiene.
4. Índice: `investigacion/indice.md` con el oro narrativo de todos los temas.

**Salida**: los temas, sus auditorías, puentes, índice, marcador `informes/fase-0-investigacion.md`. Commit.

---

## Fase 1: Diseño de la historia

Por capas, de lo más grande a lo más chico; cada capa se critica antes de pasar a la siguiente. Lo que ya exista (el plan general, la ficha de cap-00 contrastada) se toma como base.

**Entrada**: `fase-lista investigacion`. **Corrida**: `{fase: 'diseno'}`.

**Capas** (arquitecto, de a una):
1. **Núcleo** `biblia/nucleo.md`: premisa, pregunta moral, tema (memoria, testigo, complicidad, silencio), promesa al lector.
2. **Historia secreta** `biblia/historia-secreta.md`: lo que de verdad pasó entre 1933 y el presente, construido sobre `investigacion/puentes.md` (ver "Especulación" en `biblia/layout.md`).
3. **Sistema** `biblia/sistema.md`: reglas completas del objeto, límites, costos, qué cree cada facción, en qué orden lo descubre el lector.
4. **Personajes y facciones** `biblia/personajes.md`, `biblia/facciones.md` (con cronología entre bambalinas) y `biblia/lugares.md`. Al terminar, `libro.py nombres`: el arquitecto resuelve cada par de nombres parecidos, y el investigador (modo riesgos) busca en la web cada nombre inventado ligado a un delito, cuando renombrar todavía es barato.
5. **Final y revelaciones** `biblia/final.md` (los nueve requisitos de `layout.md`, la primera y la última línea) y `biblia/revelaciones.md` (mapa de pistas, pistas falsas, puesta en escena de cada revelación).

**Alternativas**: para el final, el sacrificio, la revelación de mitad, el vuelco de la Parte Cuatro y el giro del epílogo, el arquitecto escribe tres alternativas en `escaleta/alternativas/<decision>.md`. Dos jueces en paralelo con el orden invertido; si no coinciden, un tercero. La elegida va a `decisiones.md`.

**Título**: el arquitecto propone cinco en `escaleta/alternativas/titulo.md`; el investigador (modo títulos) anota los libros existentes con títulos parecidos; el juez elige con el mismo procedimiento.

**Crítica de las capas 1 a 5** (en paralelo):
- editor-estructural → `informes/estructura-diseno.md`: estructura y lógica (agujeros, motivaciones, preguntas obvias, casualidades, antagonistas, previsibilidad);
- continuidad (modo diseño) → `informes/critica-continuidad-diseno.md`: el sistema y cada uso planeado del objeto, promesas;
- lector-thriller (prueba de contratapa), leyendo solo `biblia/nucleo.md` como contratapa.

El arquitecto responde en `informes/respuesta-<critica>.md` y corrige. Hasta dos vueltas; la segunda solo si quedan críticas graves (`GRAVES` > 0).

**Capas 6 a 8**:
6. **Hilos** `escaleta/hilos.md` y **relaciones** `escaleta/relaciones.md`.
7. **Plan general** `escaleta/plan-general.md` (capítulos por Parte, escalada, escenas grandes, plan de epígrafes, orden de aprendizaje de las reglas) y `escaleta/orden.md`.
8. **Fichas** por Parte, en paralelo: un arquitecto por Parte, solo en su carpeta, decisiones en `decisiones/<parte>.md`. Después, un paso serializado une esos archivos en `decisiones.md` y resuelve los pedidos entre Partes.

**Crítica de las fichas**, por Parte: editor-estructural y continuidad (modo diseño: sistema y promesas; pasa las promesas nuevas al ledger, de a una Parte por vez). Al final, editor-estructural sobre el plan completo → `informes/estructura-plan.md`. El arquitecto responde y corrige; hasta dos vueltas.

**Salida**: `biblia/`, `escaleta/`, `ledger.md` con las promesas, marcador `informes/fase-1-diseno.md`. Commit.

---

## Fase 2: Piloto

Fija la voz del libro antes de escribir cuarenta capítulos.

**Entrada**: `fase-lista diseno`. **Corrida**: `{fase: 'piloto'}`.

**Pasos**
1. Dossiers de cap-00 y cap-01 (si faltan), cada uno con su auditoría de fuentes.
2. `libro.py contexto cap-01`. El escritor (modo 1) escribe el capítulo 1 dos veces, con dos énfasis de la guía: v1 más cargada al registro culto, v2 más al claro.
3. Corrector mecánico sobre una copia de cada una.
4. **Juez de voz**: `libro.py juicio cap-01 vA vB --global`, dos rondas con el orden invertido; si no coinciden, un tercer juez. No se ensamblan pasajes: gana una voz entera.
5. Editor de estilo (modo piloto): si la guía tiene que moverse hacia la voz ganadora, ajusta `biblia/estilo.md` con entrada en `decisiones.md`.
6. El escritor escribe cap-00 en la voz ganadora. Cap-00 sigue el mecanismo del borrador (Fase 3) hasta cerrarse.
7. Cap-01 (la versión ganadora) se cierra con el mecanismo del borrador: correcciones, `cerrar` y los pasos de cierre (memoria, ledger con anclas, foto del estado, lecciones).
8. Los dos capítulos pasan por el bucle completo de la beta (Fase 5).
9. Corrector (modo pruebas y después modo hoja) sobre los dos: siembra `biblia/hoja-de-estilo.md`.
10. Editor de estilo (modo piloto): `biblia/voz-ancla.md`, las primeras lecciones e `informes/muestra.md`, con el encabezado `## Notas de Fran` al final.
11. Editor estructural: sección `## Piloto` de `informes/muestras.md` (las mejores líneas de los dos capítulos, copiadas exactas, con su ID).

**Salida**: cap-00 y cap-01 en `capitulos/`, voz ancla, muestra, marcador `informes/fase-2-piloto.md`. Commit.

---

## Fase 3: Borrador completo (una corrida por Parte)

Capítulo por capítulo en orden de lectura: la prosa necesita la continuidad del anterior. En esta fase solo se corrige (bloqueantes, `CORREGIR`, marcas de IA); no hay juez.

**Entrada**: parte-1 pide `fase-lista piloto`; parte-N pide `fase-lista borrador-parte-(N-1)`. **Corrida**: `{fase: 'borrador', parte: 'parte-N'}`.

**Al empezar**: editor de estilo, modo notas de Fran (si hay notas nuevas).

**Bucle**: `libro.py ids parte-N` (el prólogo va con la parte-1 y el epílogo con la parte-5), primer capítulo sin cerrar, y después de cada cierre se vuelve a leer la lista: si el arquitecto insertó un capítulo, entra.

**Por capítulo**
1. **Dossier** (investigador), con su auditoría de fuentes en otra llamada → `informes/auditoria-fuentes-ID.md`. Los dossiers van dos o tres capítulos adelantados, en paralelo.
2. **Primera versión**: `libro.py contexto ID`; escritor modo 1 → `ID-plan.md` y `ID-v1.md`. Si escribe `ID-problemas.md`, el arquitecto corrige la ficha y se repite. Si no existe `v1`, el paso falla.
3. **Extensión**: si `v1` tiene menos del 70 % del objetivo, el escritor completa sobre una versión nueva.
4. **Revisión**, en paralelo sobre la última versión, que nadie edita mientras tanto:
   - continuidad (modo revisión) → `ID-vX-continuidad.md`;
   - investigador (verificación de hechos) → `ID-vX-hechos.md`;
   - editor-editorial → `ID-vX-notas-editorial.md`: la única señal de prosa del borrador; sus marcas de IA se corrigen y sus notas alimentan las lecciones;
   - corrector mecánico (haiku), sobre una versión nueva → `ID-vY-mecanico.md`.

   `libro.py citas` sobre los informes de continuidad y del editor editorial.
5. **Correcciones**: si hay bloqueantes, `CORREGIR` o marcas de IA, versión nueva y escritor modo 3 con la lista exacta; corrector mecánico de nuevo y, si había bloqueantes de continuidad o de hechos, esos revisores de nuevo. Máximo dos vueltas; lo que queda va a `informes/pendientes.md` y el capítulo se cierra `cerrado-con-pendientes`.
6. **Cierre**: `libro.py cerrar ID vX`. Después, cada uno salteado si ya está hecho:
   - continuidad, modo cierre: resumen, filas de quién-sabe-qué, cronología, glosario, ledger con anclas, foto `escaleta/estado-hilos/ID.md`;
   - si continuidad marcó deriva ROMPE o AJUSTA: el arquitecto decide si se corrige el capítulo (escritor modo 3) o se ajustan las fichas futuras, y lo registra en `decisiones.md`;
   - editor de estilo, modo lecciones;
   - `libro.py bitacora`, `estado`, commit.

**Cierre de la Parte**
1. Epigrafista → `epigrafes/parte-N.md` y `parte-N-pistas.md`.
2. Sobre los epígrafes: corrector mecánico (`epigrafes/parte-N-mecanico.md`), editor-editorial (`epigrafes/parte-N-notas-editorial.md`) y continuidad en modo epígrafes (`epigrafes/parte-N-continuidad.md`, y las pistas al ledger). El epigrafista corrige lo señalado.
3. Continuidad, auditoría de la Parte en el ledger.
4. `libro.py siembras`, `repeticiones`, `metricas`, `bordes`, `nombres`, `tablero`.
5. Editor estructural sobre la Parte → `informes/estructura-parte-N.md`.
6. Arquitecto: responde, y lo que afecta a Partes futuras se resuelve ya (fichas, `escaleta/orden.md`); continuidad revisa las fichas cambiadas (modo diseño). Lo que es solo prosa de esta Parte queda para la beta.
7. Editor de estilo, modo consolidación (incluye las lecciones de oficio del informe estructural).
8. Editor estructural: sección `## Parte N` de `informes/muestras.md` (entre 60 y 100 de las mejores líneas de la Parte, copiadas exactas, con su ID).
9. `libro.py preguntas`. Marcador `informes/fase-3-borrador-parte-N.md`. Commit.

---

## Fase 4: Revisión estructural (alfa)

Con el libro entero en borrador.

**Entrada**: `fase-lista borrador-parte-5`.

**Corrida 1**: `{fase: 'alfa'}`
1. Editor de estilo, modo notas de Fran. Pendientes: cada línea de `informes/pendientes.md` se resuelve con una corrección (escritor modo 3) o pasa al plan.
2. `libro.py compilar --borrador`, `siembras`, `repeticiones`, `metricas`, `bordes`, `tablero`.
3. **Relevos**, en paralelo entre sí; cada uno, un agente por tramo en orden (Partes Uno y Dos juntas, después Tres, Cuatro y Cinco) más una síntesis:
   - editor-estructural → notas `informes/relevo-estructura-libro.md`, síntesis `informes/estructura-libro.md`;
   - lector-thriller de corrido → `informes/relevo-thriller-alfa.md`, síntesis `informes/lectura-thriller-alfa.md` (dónde lo dejaría, qué adivinó y cuándo, reglas tal como las entiende, pistas que recuerda);
   - continuidad → `informes/relevo-continuidad-alfa.md`, síntesis `informes/continuidad-libro.md`, y la auditoría final del ledger;
   - investigador, modo riesgos, con los epígrafes → `informes/relevo-riesgos-alfa.md`, síntesis `informes/riesgos-personas-reales.md` e `informes/citas-y-permisos.md`.

   Cada sección de relevo termina en `LEIDOS:`; `libro.py verificar-relevo` la controla y, si falta un capítulo, ese tramo se repite.
4. Arquitecto → `informes/plan-revision.md`: cambios numerados, uno por capítulo, con tipo (prosa, trama, nuevo, corte) y prioridad; actualiza fichas, biblia y `escaleta/orden.md`. La corrida anota en la bitácora cuántos agentes estima por cambio y cómo partir el plan en tandas.

**Corridas siguientes**: `{fase: 'alfa', desde: N, hasta: M}` aplica los cambios N a M del plan:
- **prosa**: versión nueva, escritor modo 2, juez a ciegas, correcciones sobre la ganadora, `cerrar`, pasos de cierre;
- **trama**: el arquitecto ya cambió la ficha; el escritor aplica el cambio en modo 2 y la versión pasa por correcciones (continuidad, hechos, corrector) y por `cerrar` sin juez, porque la decisión ya la tomó el arquitecto;
- **nuevo**: dossier, mecanismo del borrador completo y, después, continuidad sobre el capítulo siguiente en el orden;
- **corte**: lo resolvió el arquitecto (mueve a `.thrash/` y registra en `decisiones.md`).

Si un cambio toca la Parte Cuatro o el final, `libro.py siembras` sobre todo el libro. Cada cambio aplicado deja su marca y no se repite al relanzar.

**La corrida que aplica el último cambio** hace la verificación: segundo relevo del editor estructural (`informes/relevo-estructura-verificacion.md` → `informes/estructura-verificacion.md`). Marcador `informes/fase-4-alfa.md`. Commit.

---

## Fase 5: Revisión profunda (beta, una corrida por Parte)

**Entrada**: parte-1 pide `fase-lista alfa`; parte-N pide `fase-lista beta-parte-(N-1)`. **Corrida**: `{fase: 'beta', parte: 'parte-N'}`.

**Al empezar**: editor de estilo, modo notas de Fran.

**Triaje**: el panel (thriller, literario, editorial) lee el canónico de cada capítulo de la Parte, con calibración y control de citas. Las notas se guardan con la versión que coincide con el canónico (`ID-vX-notas-*.md`). Van al **bucle completo** los capítulos con algún puntaje focal menor que 7, los que tienen pendientes y siempre los clave (prólogo, capítulo 1, revelación de mitad, vuelco de la Parte Cuatro, clímax, epílogo). Los demás reciben **una vuelta corta**: una revisión dirigida sobre los tres peores pasajes de cada lector y todas las marcas de IA del informe editorial, con juez y correcciones.

**Bucle completo, por capítulo** (máximo tres vueltas):
1. `libro.py contexto ID`; versión nueva desde la mejor.
2. Escritor modo 2 con las notas del panel y las regresiones del juez anterior. `libro.py diff`: más del 35 % sin `REESCRITURA JUSTIFICADA:` en `-cambios.md` descarta la versión, y se repite una vez como edición mínima.
3. Juez a ciegas entre la mejor y la nueva. Si gana la anterior, es **meseta** y el bucle termina.
4. **Correcciones sobre la ganadora**, como versión nueva y sin juez: corrector mecánico; continuidad (con revisión de costuras si fue ensamblada) e investigador (hechos); `libro.py siembras`. Bloqueantes y siembras perdidas: escritor modo 3, hasta dos vueltas, y lo que queda a `informes/pendientes.md`.
5. El panel lee la nueva mejor versión y deja las notas para la vuelta siguiente.
6. `libro.py cerrar ID vX`, pasos de cierre (continuidad modo cierre rehace el resumen, las filas y la foto de este ID), bitácora, estado, commit: `Beta ID (vX, mín t/l/e)`.

**Al cerrar la Parte**: lector-literario y editor-editorial sobre los epígrafes; el epigrafista corrige lo señalado; continuidad en modo epígrafes; `libro.py repeticiones`, `metricas`, `siembras`, `tablero`. Marcador `informes/fase-5-beta-parte-N.md`. Commit.

---

## Fase 6: Postbeta

Lo que cuarenta revisiones independientes rompieron entre capítulos.

**Entrada**: `fase-lista beta-parte-5`. **Corrida**: `{fase: 'postbeta'}` (si el plan es grande, también en tandas con `desde` y `hasta`, como la alfa).

1. Editor de estilo, modo notas de Fran. Pendientes, como en la alfa.
2. Relevos: continuidad (`informes/relevo-continuidad-postbeta.md` → `informes/continuidad-postbeta.md`, con epígrafes contra capítulos), editor-estructural (`informes/relevo-estructura-postbeta.md` → `informes/estructura-postbeta.md`) y lector-thriller de corrido (`informes/relevo-thriller-postbeta.md` → `informes/lectura-thriller-postbeta.md`, comparado con la lectura de la alfa: qué se volvió adivinable, qué regla dejó de entenderse).
3. Arquitecto → `informes/plan-post-beta.md`, aplicado con el mecanismo de la alfa.
4. Marcador `informes/fase-6-postbeta.md`. Commit.

---

## Fase 7: Pulido (gamma)

**Entrada**: `fase-lista postbeta`. **Corrida**: `{fase: 'gamma'}`.

1. Editor de estilo, modo notas de Fran. Pendientes que queden: se resuelven ahora o pasan a las preguntas para Fran.
2. **Por capítulo**, en paralelo:
   1. versión nueva; editor-estilo (modo pulido) con las rutas exactas del último `-mecanico.md` y del último `-notas-editorial.md`; `libro.py diff`: más del 10 % se rehace una vez, solo lo señalado;
   2. juez a ciegas entre el canónico y la versión pulida;
   3. sobre la ganadora, como versión nueva y sin juez: corrector modo pruebas y modo mecánico; `diff` (más del 3 % se anota en la bitácora: el corrector está reescribiendo); `siembras`;
   4. `cerrar`.
3. Editor de estilo, modo consolidación, con las notas de todos los `-estilo.md`. Corrector, modo hoja, con las propuestas de todos los informes.
4. **Epígrafes**: editor-estilo, corrector (pruebas) y continuidad en modo epígrafes.
5. **Nota del autor**: investigador (modo nota histórica) → `capitulos/nota-del-autor.md`; otra llamada del investigador la audita (modo auditoría de fuentes, contra el texto final); corrector en modo pruebas, sin tocar datos.
6. **Personajes y contratapa**: el arquitecto escribe `capitulos/personajes.md` (sin spoilers) e `informes/contratapa.md` (contratapa y sinopsis); continuidad revisa los dos contra `biblia/revelaciones.md`. Prueba de contratapa: el lector-thriller lee la contratapa y el comienzo del libro, como en una librería.
7. **Riesgos sobre el texto final**: investigador en relevo por Parte, con epígrafes, nota del autor y contratapa → `informes/riesgos-personas-reales.md` actualizado. Un riesgo ALTO se corrige como bloqueante.
8. `libro.py repeticiones`, `metricas`, `siembras`, `compilar` (falla si falta algo).
9. **Pruebas del manuscrito**: corrector en modo pruebas, por tramos, en paralelo, sobre `manuscrito/anomalia.md`.
10. **Lectura final en relevo**: lector-literario y editor-editorial, por Parte, buscando solo erratas, repeticiones y marcas de IA.
11. Lo que encuentran los pasos 9 y 10 se aplica por capítulo como corrección: versión nueva, corrector, `diff` (tope 3 %), `siembras`, `cerrar`.
12. `compilar` final, `libro.py preguntas`, `libro.py versiones-finales` → `informes/versiones-finales.md` (la versión ganadora de cada capítulo), `git tag manuscrito-v1`. Marcador e informe final `informes/fase-7-gamma.md`. Commit.

**Salida**: `manuscrito/anomalia.md`, texto plano. `compilar` arma portada, página de créditos con el aviso de ficción, índice, prólogo y epílogo con su encabezado, cada Parte con su título, los epígrafes, y al final la nota del autor y la lista de personajes. No se generan otros formatos.

**Después del cierre**: los cambios de Fran van en `informes/notas-de-fran.md` bajo `## Notas de Fran`; una corrida nueva de la gamma los aplica primero.
