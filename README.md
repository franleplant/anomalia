# Anomalía

**Una novela de unas 107.000 palabras, en castellano rioplatense, escrita de punta a punta por un pipeline de agentes de IA en 34 días.** Este repo tiene el libro terminado y todo lo que lo hizo: la biblia, las fichas, los 1.453 borradores, los informes de cada crítica y las herramientas.

> **English summary.** *Anomalía* is a ~107,000-word Spanish-language (Rioplatense) techno-thriller written end to end by AI agents between 1 November and 5 December 2026, directed by one person (Fran) who set the rules, read samples and gave notes, but wrote no prose. Claude Code subagents (Opus 5.5 for prose and design, Haiku 5.5 for mechanical passes and shell steps, Sonnet 5.5 as a blind judge) did research, design, drafting and revision; from 30 November, OpenAI's Codex CLI took over criticism, verification and blind judging. Measured from local transcripts: **≈9.4 billion tokens in total** (≈8.5 billion Claude + ≈0.8 billion Codex; about 92% are cache reads), **≈81,000 Claude API responses, ≈10,400 subagent runs, ≈780 Codex sessions, 780 commits**, about **166 hours of machine activity** spread over 18 days, and **91 messages typed by the human**. The finished book is [`manuscrito/anomalia.md`](manuscrito/anomalia.md). Every number below says how it was measured.

---

## De qué trata

Bariloche, otoño de 2026. Lucía Etchart, física del Centro Atómico, cataloga cajas olvidadas de la isla Huemul, el proyecto nuclear fallido de Perón, y encuentra una muestra con una firma isotópica que nadie podía fabricar en 1952. En Mar del Plata, Pedro Freire, capitán de navío retirado, encuentra entre los papeles de su padre un recibo de julio de 1945, el mes en que un submarino alemán se rindió en ese puerto. En el Nahuel Huapi, un lanchero de noventa años le sirve el té, cada primer domingo de mayo, a un oficial de la Armada. Los tres viven dentro de la Anomalía del Atlántico Sur, donde el campo magnético de la Tierra es más débil. (Resumen de la contratapa, [`informes/contratapa.md`](informes/contratapa.md).)

## TL;DR en números

| | |
|---|---|
| **Libro** | 38 capítulos (prólogo, 5 Partes, epílogo) · **102.421 palabras** de capítulos · **108.004** con epígrafes, índice, nota del autor y lista de personajes |
| **Calendario** | primer commit 1/11/2026 21:08 → último 5/12/2026 19:02 (**34 días**), con actividad en **18** de ellos |
| **Tokens en total** | **≈ 9.400 millones (9,4 mil millones)** entre Claude y Codex; el 92 % son lecturas de caché |
| **Tokens de Claude** | **≈ 8.500 millones (8,5 mil millones)** (Opus 5.5: 7.080 M · Haiku 5.5: 1.446 M · Sonnet 5.5: 20 M); **92 %** son lecturas de caché |
| **Tokens de Codex** | **≈ 830 millones** en 783 sesiones (desde el 30/11); **92 %** es entrada cacheada |
| **Tokens de salida** (lo que los modelos escribieron) | **≈ 98 millones** (Claude 92 M + Codex 6 M) |
| **Agentes** | **≈ 10.400** corridas de subagentes de Claude · **≈ 81.000** respuestas de la API · **≈ 96.000** llamadas a herramientas |
| **Borradores** | **1.453** versiones de capítulo en el repo (**4,39 millones de palabras**, unas 43 veces el libro) · hasta 55 versiones de un mismo capítulo |
| **Horas** | **≈ 166 h** de actividad de la máquina · **≈ 290 h-agente** sumando agentes en paralelo · **91 mensajes** escritos por Fran |
| **Costo a precio de lista** | **≈ US$ 5.500** solo la parte de Claude (estimación gruesa, ver abajo). Codex no está cotizado |
| **Commits** | **780**, más 9 tags `manuscrito-v1` … `manuscrito-v9` |

---

## Cómo se hizo, en una imagen

```mermaid
flowchart TD
    F([Fran: reglas, notas, muestras]) -.-> O
    O[Orquestador<br/>sesión principal de Claude Code] --> W[Script de workflow<br/>.claude/workflows/anomalia.js]

    W --> I[0 · Investigación<br/>investigador]
    I --> D[1 · Diseño<br/>arquitecto + juez]
    D --> P[2 · Piloto<br/>voz ancla]
    P --> B[3 · Borrador<br/>una corrida por Parte]
    B --> A[4 · Alfa<br/>lecturas del libro entero]
    A --> BE[5 · Beta<br/>panel + juez a ciegas]
    BE --> PB[6 · Postbeta]
    PB --> G[7 · Gamma<br/>pulido, manuscrito-v1]
    G --> R[Refinado de diciembre<br/>coherencia · fluidez · claridad<br/>relecturas Codex: GRAVES 6→4→3→2→0]
    R --> M[(manuscrito/anomalia.md<br/>manuscrito-v9)]

    subgraph Capítulo["Cada capítulo, en el borrador y la beta"]
      direction LR
      E[escritor<br/>vN] --> L[panel: thriller,<br/>literario, editorial]
      L --> E2[escritor<br/>vN+1]
      E2 --> J{juez a ciegas<br/>A contra B}
      J --> C[continuidad, hechos,<br/>corrector]
      C --> X[libro.py cerrar<br/>ledger con anclas]
    end
    B -.-> Capítulo
    BE -.-> Capítulo
```

La idea central: **crear de arriba hacia abajo** (investigación → libro → trama → ficha de capítulo → plan de escenas → prosa) y **revisar empezando por lo grande** (estructura del libro → capítulo → párrafo → letra), para no pulir párrafos que después se cortan. El detalle completo está en [`workflow.md`](workflow.md).

## Las fases y cuándo terminó cada una

Fechas tomadas del commit que creó cada informe de fase (`informes/fase-*.md`).

| # | Fase | Qué produce | Terminó |
|---|---|---|---|
| 0 | Investigación | 12 informes de fondo (102.702 palabras), 53 auditorías de fuentes | 2/11 00:18 |
| 1 | Diseño | `biblia/` (núcleo, historia secreta, sistema del objeto, personajes, final, revelaciones), escaleta y fichas | 2/11 11:41 |
| 2 | Piloto | prólogo y capítulo 1, voz ancla, muestra para Fran | 4/11 01:52 |
| 3 | Borrador | las 5 Partes, una corrida cada una, con epígrafes | Parte Uno 4/11 · Dos 12/11 · Tres 13/11 · Cuatro 21/11 · Cinco 22/11 |
| 4 | Alfa | lecturas del libro entero, plan de revisión estructural aplicado | 24/11 |
| 5 | Beta | cada capítulo: panel de tres lectores, nueva versión, juez a ciegas, correcciones | Parte Uno 25/11 · Dos a Cinco 1/12 |
| 6 | Postbeta | plan post-beta aplicado | 2/12 03:17 |
| 7 | Gamma | pulido, compilado, `manuscrito-v1` | 2/12 04:44 |
| — | Cortes del 2/12 | lector de thriller, codas, meseta de la Parte Cuatro (`manuscrito-v2` a `v4`) | 2/12 18:26 |
| — | Refinado del 5/12 | 7 vueltas (abajo), `manuscrito-v5` a `v9` | 5/12 19:02 |

La Parte Uno se escribió **tres veces** y la Parte Dos **dos**: las evaluaciones de Parte y las notas de Fran mandaron rehacer las fichas y reescribir de cero (las entradas están en `decisiones.md`; el texto descartado se archivó fuera del repo).

### El refinado de diciembre

Fran leyó `manuscrito-v4` y pidió menos procedimiento de laboratorio, más coherencia interna por capítulo y que todo se entendiera. Eso dio siete vueltas sobre los 38 capítulos ([`informes/refinado/informe-para-fran.md`](informes/refinado/informe-para-fran.md)):

| Vuelta | Qué | Resultado |
|---|---|---|
| 1 | Coherencia y anclas: crítica Codex por capítulo, plan del arquitecto por Parte, arreglos | 38 cerrados, 0 siembras perdidas |
| 2 | Fluidez: cortes de procedimiento; **juez a ciegas** pasaje por pasaje, dos rondas | 38 cerrados |
| 3 | Claridad: un lector Codex «de primera vez» marca dónde se pierde | 81 bloqueantes de claridad marcados y atendidos |
| 4–6 | Relectura Codex del libro entero y arreglos dirigidos | **GRAVES: 6 → 4 → 3 → 2 → 0** |
| 7 | Pulido de los menores | 9 capítulos |

Los conteos de GRAVES salen de la línea `GRAVES: N` de cada `informes/refinado/libro-entero*.md`.

---

## Los agentes

Cada rol es un archivo en [`.claude/agents/`](.claude/agents/). Desde el 30 de noviembre, la prosa y el diseño siguieron en Claude y **todo lo que critica, verifica o juzga pasó a Codex** ([`finalizar.md`](finalizar.md)).

| Agente | Qué hace | Modelo |
|---|---|---|
| `investigador` | investigación de fondo, dossiers por capítulo, auditoría de fuentes, nota del autor | Claude Opus 5.5 |
| `arquitecto` | diseño en capas, alternativas de decisiones grandes, fichas de capítulo, planes de revisión | Claude Opus 5.5 |
| `escritor` | la prosa: capítulo nuevo (modo 1), revisión creativa (modo 2, va al juez), correcciones (modo 3) | Claude Opus 5.5 |
| `epigrafista` | epígrafes documentales de cada Parte (memos, bitácoras, notas) y sus pistas | Claude Opus 5.5 |
| `juez` | elige entre dos textos presentados **a ciegas** como A y B, pasaje por pasaje | Sonnet 5.5 (pipeline) · Codex `gpt-6.2-astra` (desde 30/11) |
| `lector-thriller`, `lector-literario`, `editor-editorial` | el panel de tres lectores: tensión, prosa, cazador de marcas de texto de máquina | Opus 5.5 · Codex `gpt-6.2-sol` |
| `continuidad` | coherencia y memoria: resúmenes, quién-sabe-qué, cronología, glosario, **ledger con anclas** | Opus 5.5 · Codex `gpt-6.2-sol` |
| `editor-estructural` | estructura del libro y de cada Parte, agujeros de trama | Opus 5.5 · Codex |
| `editor-estilo` | aplica la guía de estilo y destila `biblia/lecciones.md` | Opus 5.5 |
| `corrector` | tipografía, muletillas, calcos, voseo mezclado | Haiku 5.5 (modo mecánico) |
| `evaluador` | juicio frío de cada Parte cerrada | Opus 5.5 |
| pasos de shell | corren `libro.py`, `consulta.py` y `git` dentro del workflow y devuelven la línea `JSON:` | Haiku 5.5 |

Las lecturas del libro entero (~110.000 palabras de una vez) no entraban en un subagente, así que [`herramientas/lectura-completa.sh`](herramientas/lectura-completa.sh) abre una sesión aparte con contexto de 1M y la retoma en varios turnos hasta haber leído todo.

## Las reglas que lo mantuvieron honesto

Están en [`CLAUDE.md`](CLAUDE.md) y [`workflow.md`](workflow.md). Las más importantes:

- **La biblia manda.** Si un capítulo contradice `biblia/`, se corrige el capítulo. La biblia solo cambia con una entrada en [`decisiones.md`](decisiones.md) (1.785 filas fechadas, cada una con lo decidido, lo descartado y los archivos afectados).
- **Ninguna siembra se pierde.** [`ledger.md`](ledger.md) registra **231 promesas** (algo sembrado que el libro tiene que pagar), cada una con su **ancla**: la frase exacta del capítulo donde se siembra. `libro.py siembras` coteja cada ancla, carácter por carácter, contra el texto vigente; una siembra perdida es un bloqueante y el escritor la repone palabra por palabra. Estado final: 0 perdidas ([`informes/siembras.md`](informes/siembras.md)).
- **Nunca se pisa un borrador.** Cada versión es un archivo nuevo (`ID-vN.md`, creado por `libro.py nueva-version`); borrar es mover a una carpeta ignorada por git.
- **Juez a ciegas, en otro modelo.** Una edición creativa siempre compite contra la versión anterior. El juez ve `texto-A` y `texto-B` sin saber cuál es cuál (la clave queda aparte), decide pasaje por pasaje en dos rondas con el orden invertido, y `libro.py veredicto` arma la versión ganadora. Las correcciones puntuales no pasan por el juez.
- **Hecho, leyenda e invención, separados.** Cada dossier separa HECHO (con fuente), LEYENDA e INVENCIÓN NUESTRA; lo no verificado dice NO VERIFICADO. La nota del autor al final del libro hace lo mismo para el lector.
- **El objeto obedece sus reglas** (solo funciona fuerte dentro de la Anomalía y cada uso cuesta tiempo perdido) y **los nazis nunca son glamorosos**: el objeto es un testigo que los juzga.
- **Ningún capítulo cierra con bloqueantes**, salvo que quede anotado en `informes/pendientes.md`.

## Las herramientas

| Archivo | Qué hace |
|---|---|
| [`herramientas/libro.py`](herramientas/libro.py) (2.141 líneas) | no juzga prosa: cuenta, mide, compara, arma y ordena. Versiones, juicios a ciegas, veredictos, cierres, siembras, métricas, repeticiones, compilado. Cada comando termina en una línea `JSON:` |
| [`herramientas/consulta.py`](herramientas/consulta.py) | lee los informes (BLOQUEANTES, PUNTAJES, VEREDICTO…) y el estado de cada capítulo para el workflow |
| [`.claude/workflows/anomalia.js`](.claude/workflows/anomalia.js) (1.700 líneas) | el script que corre una fase (o una Parte) por corrida, con pasos idempotentes y reanudables |
| [`herramientas/lectura-completa.sh`](herramientas/lectura-completa.sh) | lectura del libro entero en una sesión de 1M de contexto |
| [`herramientas/refinado/`](herramientas/refinado/) | los scripts de diciembre que llaman a Codex: `critica.sh`, `fluidez.sh`, `juez.sh`, `verifica*.sh`, `claridad.sh`, `continuidad-v*.sh` |
| [`herramientas/audiolibro_qwen.py`](herramientas/audiolibro_qwen.py) | el audiolibro (ver abajo) |

---

## Los números en detalle

### Tokens de Claude, por modelo

| Modelo | Respuestas | Entrada sin caché | Escritura de caché | Lectura de caché | Salida | **Total** |
|---|---:|---:|---:|---:|---:|---:|
| Opus 5.5 | 58.367 | 0,12 M | 353,1 M | 6.666,5 M | 60,4 M | **7.080 M** |
| Haiku 5.5 | 22.597 | 0,05 M | 228,1 M | 1.186,1 M | 31,3 M | **1.446 M** |
| Sonnet 5.5 | 321 | 0,00 M | 4,5 M | 14,8 M | 0,3 M | **20 M** |
| **Total** | **81.285** | 0,16 M | 585,6 M | 7.867,4 M | 92,1 M | **8.545 M** |

Casi todo es contexto releído: cada vuelta de un agente reenvía la biblia, la ficha, el dossier y el borrador, y la caché lo cobra como lectura. Los tokens «nuevos» (entrada sin caché, escritura de caché y salida) suman **≈ 678 M**.

**Quién gastó qué.** De las ≈ 10.400 corridas de subagentes, unas **6.600 son pasos de shell** del workflow (Haiku: corren `libro.py`, `consulta.py` o `git` y devuelven el JSON) y unas **3.800 son trabajo**: unas 2.970 de Opus (escritor, arquitecto, lectores, continuidad, investigador…), unas 690 de Haiku (sobre todo el corrector mecánico) y 81 del juez en Sonnet. Las de trabajo en Opus se llevan **≈ 6.620 M** de los 8.545 M; los pasos de shell, ≈ 566 M; las sesiones principales (el orquestador y las lecturas del libro entero), ≈ 463 M.

### Tokens de Codex, por modelo (30/11 al 5/12)

| Modelo | Sesiones | Entrada | de la cual cacheada | Salida (incl. razonamiento) | **Total** |
|---|---:|---:|---:|---:|---:|
| `gpt-6.2-sol` (lectores, continuidad, hechos, críticas, relecturas) | 418 | 597,1 M | 556,2 M | 4,18 M | **601,2 M** |
| `gpt-6-sol` (lo mismo, antes de actualizar el modelo) | 196 | 178,1 M | 166,1 M | 1,72 M | **179,9 M** |
| `gpt-6.2-astra` (juez a ciegas) | 103 | 24,4 M | 21,2 M | 0,14 M | **24,6 M** |
| `gpt-6-astra` | 64 | 21,8 M | 18,8 M | 0,08 M | **21,9 M** |
| revisión automática | 2 | 0,08 M | 0,05 M | 0,00 M | **0,08 M** |
| **Total** | **783** | 821,5 M | 762,5 M | 6,12 M | **827,7 M** |

### Tokens por etapa

Separados por fecha (hora de Buenos Aires); las etapas se superponen un poco en los bordes.

| Fechas | Etapa | Claude | Codex |
|---|---|---:|---:|
| 1–3 nov | investigación, diseño, piloto | 972 M | — |
| 4–5 nov | Parte Uno (tres veces) y primera Parte Dos | 2.089 M | — |
| 12–14 nov | Parte Dos reescrita, Parte Tres | 1.367 M | — |
| 21–22 nov | Partes Cuatro y Cinco | 1.296 M | — |
| 23–25 nov | alfa, beta de la Parte Uno | 2.147 M | — |
| 30 nov – 3 dic | beta 2–5, postbeta, gamma, cortes, audiolibro | 370 M | 601 M |
| 5 dic | refinado (7 vueltas) | 305 M | 227 M |
| **Total** | | **8.545 M** | **828 M** |

### Palabras escritas contra palabras que quedaron

| | Palabras |
|---|---:|
| Libro final, solo capítulos | 102.421 |
| Libro final compilado (`wc -w manuscrito/anomalia.md`) | 108.004 |
| Todas las versiones de capítulo en `borradores/` (1.453 archivos) | 4.388.209 |
| Versiones archivadas fuera del repo (reescrituras de las Partes Uno y Dos y otras; 402 archivos) | ≈ 1.790.000 |
| Investigación de fondo (`investigacion/`, 12 archivos) | 102.702 |
| Dossiers por capítulo (`dossiers/`, 40 archivos) | 160.755 |
| Biblia y decisiones (`biblia/*.md` + `decisiones.md`) | 501.351 |

Por Parte (solo capítulos, `manuscrito-v9`):

| Parte | Capítulos | Palabras |
|---|---:|---:|
| Prólogo | 1 | 4.135 |
| Parte Uno | 7 | 16.998 |
| Parte Dos | 8 | 15.345 |
| Parte Tres | 8 | 22.596 |
| Parte Cuatro | 7 | 19.119 |
| Parte Cinco | 6 | 22.094 |
| Epílogo | 1 | 2.134 |
| **Total** | **38** | **102.421** |

El plan original era de 200.000 palabras. Quedó en la mitad porque en cada vuelta se cortó para que el libro avance, que fue la prioridad que Fran repitió en sus notas. Cada capítulo pasó en promedio por **37 versiones** dentro del repo (mínimo 21, máximo 55 en cap-02).

### Horas

Hay tres medidas distintas y no hay que sumarlas:

| Medida | Horas | Cómo se midió |
|---|---:|---|
| **Calendario** | 34 días | primer commit (1/11 21:08) a último (5/12 19:02) |
| **Actividad de la máquina** | **≈ 166 h** | se juntaron en una sola línea de tiempo los timestamps de cada respuesta de Claude, cada evento de tokens de Codex y cada commit; se sumó cada intervalo entre eventos consecutivos **menor a 30 minutos** (con 15 minutos da 161 h). Es el tiempo en que *algo* estaba trabajando |
| **Horas-agente** | **≈ 290 h** | suma de la duración de cada corrida (primer a último mensaje): subagentes de Claude 218 h, sesiones de Codex 40 h, sesiones principales del orquestador 31 h (estas con la regla de 30 min). Es mayor que la anterior porque muchos agentes corrían en paralelo |
| Commits solos | 76 h | la misma regla de 30 min, solo con los 780 commits |

**El humano.** Fran escribió **91 mensajes** (sin contar notificaciones de tareas, resúmenes automáticos de contexto ni los prompts que arman los scripts), repartidos en **16 días**, con unas **2.400 palabras** en total contando los handoffs pegados. Además dejó 740 palabras de notas en [`informes/notas-de-fran.md`](informes/notas-de-fran.md). No hay forma de medir desde los registros cuánto tiempo pasó leyendo; como referencia, leer `manuscrito-v4` entero a 250 palabras por minuto lleva unas 7 horas (estimación, no medida).

### Costo (estimación gruesa)

Solo la parte de Claude, a precios de lista de la API: Opus 5.5 a US$ 4 / 20 por millón (entrada / salida), lectura de caché US$ 0,20, escritura de caché a 2× la entrada (TTL de 1 hora, el que usa Claude Code); Sonnet 5.5 a US$ 2 / 10 con lectura de caché a 0,10; Haiku 5.5 a US$ 0,10 / 0,50 con lectura de caché a 0,1×.

| Modelo | Salida | Escritura de caché | Lectura de caché | Total |
|---|---:|---:|---:|---:|
| Opus 5.5 | US$ 1.208 | US$ 2.825 | US$ 1.333 | **US$ 5.367** |
| Haiku 5.5 | US$ 16 | US$ 46 | US$ 12 | **US$ 73** |
| Sonnet 5.5 | US$ 3 | US$ 18 | US$ 1 | **US$ 23** |
| **Total** | | | | **≈ US$ 5.460** |

Rango razonable: **US$ 4.400 a 5.800**. El piso supone que todas las escrituras de caché fueron de 5 minutos (1,25×); el techo, que todo Haiku cayó en el tramo de prompts de más de 100.000 tokens (5× más caro). Sin caché, el mismo trabajo habría costado varias veces más. Esto es lo que valdría por API: el libro se hizo con suscripciones, no pagando por token. **Codex no está cotizado** porque no tengo precios confiables para esos modelos.

### Cómo se midió (para reproducirlo)

- **Claude Code:** se recorrieron todos los `.jsonl` de `~/.claude/projects/<este proyecto>/` (20 sesiones principales y 10.352 transcripciones de subagentes, 5,1 GB). Cada respuesta del asistente trae `message.usage` (`input_tokens`, `output_tokens`, `cache_creation_input_tokens`, `cache_read_input_tokens`) y `message.model`; se deduplicó por `message.id`, porque una misma respuesta aparece en varias líneas. Las llamadas a herramientas se deduplicaron por el id de cada bloque `tool_use`. El tipo de cada subagente sale de su `.meta.json`.
- **Una sesión de otro proyecto.** El 5 de diciembre a la mañana, la primera vuelta del refinado se corrió por error desde una sesión abierta en otro repo. Se sumaron sus 35 subagentes que trabajan sobre este libro y las respuestas de su sesión principal entre las 8:07 y las 16:16 de ese día (≈ 184 M tokens). Puede haber algún mensaje de ese otro proyecto mezclado en esa ventana.
- **Codex:** de `~/.codex/sessions/` (41 GB, todos los proyectos) se tomaron las 805 sesiones cuyo `session_meta` tiene como `cwd` este repo; 783 tienen eventos de tokens. De cada una se tomó el **último** `total_token_usage` acumulado (no la suma de eventos, que contaría doble). El modelo sale del `turn_context`. En el formato de OpenAI, la entrada cacheada es parte de la entrada y el razonamiento es parte de la salida.
- **Qué falta:** la conversación de planificación previa al primer commit (el proyecto arrancó desde un handoff de otra charla) y el tiempo humano de lectura. Los totales de Claude incluyen unos minutos de la sesión que escribió este README.

---

## Lo que hizo el humano

Fran no escribió prosa. Lo que hizo, según los mensajes registrados:

- **Fijó el marco** (a partir de un handoff inicial): la voz («argentina en el tono, castellano cuidado»), las referencias (Borges como economía, Sanderson para el sistema), que el final fuera el mejor posible, que la investigación usara el material especulativo de Jason Jorjani para atar hechos históricos con temas de ciencia ficción, y que no hubiera lector de sensibilidad.
- **Diseñó el proceso con los agentes:** pidió revisar el ciclo de retroalimentación, reemplazar lints deterministas por subagentes chicos, lecturas del libro entero en una sola sesión de 1M, un paso que verifique que «el libro se mueva y se lea fluido», commits chicos, borrar moviendo a una carpeta, todo local.
- **Leyó muestras y dio notas:** «demasiado descriptivo», «¿se mueve el plot?», la escena de la escalera, el capítulo de la casa del Puerto, «durito, no fluye», «se excede en detalles de laboratorio», «se tiene que entender lo que decimos». Varias de esas notas mandaron reescribir Partes enteras.
- **Cambió de herramienta** cuando se agotaba la cuota: desde el 30 de noviembre, Codex pasó a hacer críticas, verificaciones y juicios.
- **Eligió el título:** *Anomalía*, en lugar de *Para su destrucción*, que quedó como la frase del recibo dentro del libro.

## Audiolibro

Hay un audiolibro de unas **12 horas**, generado localmente con **Qwen3-TTS** (modelo de 1,7 B en MLX) clonando una voz de referencia, con pausas distintas para párrafo, título, cambio de escena y epígrafe ([`herramientas/audiolibro_qwen.py`](herramientas/audiolibro_qwen.py)). Antes se probaron voces del sistema y otras variantes que Fran descartó. Es de `manuscrito-v4` y **los archivos de audio no están en el repo**.

## Cómo leerlo

El libro está en **[`manuscrito/anomalia.md`](manuscrito/anomalia.md)**: un solo archivo de texto plano con índice, prólogo, cinco Partes con sus epígrafes, epílogo, nota del autor (qué es documentado, qué es leyenda y qué es invención) y lista de personajes. Es la versión del tag `manuscrito-v9`.

Para ver cómo cambió: `git diff manuscrito-v4 manuscrito-v9 -- manuscrito/anomalia.md`, o los borradores de un capítulo en `borradores/<parte>/cap-NN-vX.md` junto con sus notas, juicios y correcciones.

## Mapa del repo

| Carpeta / archivo | Qué hay |
|---|---|
| `manuscrito/anomalia.md` | **el libro** |
| `capitulos/` | la versión cerrada de cada capítulo, nota del autor, personajes |
| `borradores/<parte>/` | todas las versiones (`cap-NN-vX.md`), planes, notas del panel, juicios a ciegas, informes de continuidad, hechos, estilo y corrección (3.860 archivos) |
| `biblia/` | la fuente de verdad: núcleo, historia secreta, sistema, personajes, facciones, lugares, final, revelaciones, estilo, lecciones, rúbrica, cronología, glosario |
| `escaleta/` | orden de lectura, plan general, hilos, relaciones y la ficha de cada capítulo |
| `investigacion/`, `dossiers/` | investigación de fondo y dossier por capítulo (HECHO / LEYENDA / INVENCIÓN NUESTRA) |
| `epigrafes/` | epígrafes de cada Parte y las pistas que siembran |
| `ledger.md` | promesas y pagos, con anclas |
| `decisiones.md`, `decisiones/` | cada cambio a la biblia o al plan, con lo descartado |
| `resumenes/`, `quien-sabe-que.md` | memoria del libro: qué pasó y qué sabe cada personaje en cada punto |
| `informes/` | 426 informes: fases, evaluaciones, lecturas del libro entero, auditorías de fuentes, refinado, bitácora (911 eventos) |
| `.claude/agents/`, `.claude/workflows/` | los roles de los agentes y el script del pipeline |
| `herramientas/` | `libro.py`, `consulta.py`, lecturas completas, scripts del refinado, audiolibro |
| `CLAUDE.md`, `workflow.md`, `finalizar.md` | reglas del proyecto, flujo por fase y la receta para terminar sin el script |
