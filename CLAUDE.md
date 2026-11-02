# Anomalía — reglas del proyecto

## Fuente de verdad
- La biblia (`biblia/`) manda. Si un capítulo contradice la biblia, se corrige el capítulo. La biblia solo cambia por decisión registrada en `decisiones.md`.
- `biblia/estilo.md` gobierna toda la prosa. Si está vacío o dice PENDIENTE, NO se escribe prosa final.
- `biblia/rubrica.md` define qué es bueno. `biblia/lecciones.md` es lo aprendido capítulo a capítulo.

## Orquestación
La sesión principal es el **orquestador**: lanza a los agentes (los subagentes no lanzan otros agentes), corre las herramientas, decide qué sigue, actualiza `estado.md` y commitea. Los agentes se comunican solo por archivos.

Los agentes están definidos en `.claude/agents/`. Si un agente no está registrado en la sesión, se lanza uno de propósito general con la instrucción de leer su archivo de definición y actuar según él.

## Herramientas
- `python3 herramientas/lint.py ARCHIVO` → informe de lint (errores de reglas duras y avisos). El orquestador guarda la salida en `...-lint.md` junto al borrador.
- `python3 herramientas/libro.py tablero` → `informes/tablero.md`: estado, palabras, lint y puntajes por capítulo.
- `python3 herramientas/libro.py repeticiones` → `informes/repeticiones.md`: frases repetidas entre capítulos y tics del registro culto.
- `python3 herramientas/libro.py compilar` → `manuscrito/anomalia.md`: el libro armado con epígrafes.

## Archivos por capítulo
`<carpeta>` es `prologo`, `parte-N` o `epilogo`; `NN` es la numeración global (prólogo 00, epílogo 99).

| archivo | quién |
|---|---|
| `investigacion/<tema>.md` | investigador |
| `escaleta/alternativas/<decision>.md` | arquitecto |
| `escaleta/<carpeta>/cap-NN.md` | arquitecto |
| `escaleta/<carpeta>/cap-NN-sistema.md` | guardian-sistema |
| `dossiers/cap-NN.md` | investigador |
| `borradores/<carpeta>/cap-NN-vX.md` | escritor |
| `borradores/<carpeta>/cap-NN-vX-cambios.md` | escritor (revisiones) |
| `borradores/<carpeta>/cap-NN-vX-lint.md` | orquestador |
| `borradores/<carpeta>/cap-NN-vX-notas-{thriller,literario,editorial}.md` | panel de lectores |
| `borradores/<carpeta>/cap-NN-vX-{continuidad,sistema,hechos}.md` | continuidad, guardian-sistema, investigador |
| `borradores/<carpeta>/cap-NN-juez-vX-vY.md` | juez |
| `informes/*.md` | orquestador, editor-estructural, abogado-del-diablo |
| `capitulos/cap-NN.md` | texto canónico del capítulo cerrado |
| `resumenes/cap-NN.md` | continuidad |

## Fases
El flujo completo está en `workflow.md` y se sigue al pie de la letra. Resumen:

0. Investigación de fondo (`investigacion/`).
1. Diseño de la historia por capas: núcleo, historia secreta, sistema, personajes y facciones, final y revelaciones, hilos, plan general, fichas; con crítica del diseño entre capas.
2. Piloto: prólogo y capítulo 1 con el bucle completo, para calibrar.
3. Borrador completo, Parte por Parte, con bucle liviano.
4. Revisión estructural (alfa) del libro entero.
5. Revisión profunda (beta): el bucle de mejora con panel y juez, capítulo por capítulo.
6. Pulido (gamma) y manuscrito final.

## Corrida sin frenos
El libro se escribe de punta a punta sin detenerse a preguntarle a Fran. Nadie frena para esperar respuesta.

- **Puntos de control → informes.** Al cierre de cada fase y de cada Parte se escribe `informes/NN-<nombre>.md` con: qué se hizo, decisiones tomadas, problemas abiertos, puntajes del panel y qué revisaría Fran primero. Se commitea y se sigue.
- **Decisiones de trama fuera de la biblia.** Las toma el arquitecto, con criterio de la biblia y de la guía de estilo, y las registra en `decisiones.md` (fecha, decisión, alternativas descartadas, archivos afectados). Si la decisión cambia algo de la biblia, se actualiza la biblia en el mismo commit y se anota en `decisiones.md`. Fran las revisa a la mañana.
- **Estado.** `estado.md` dice siempre en qué fase y capítulo está la corrida y qué paso sigue, para poder retomar si la sesión se corta. Se actualiza en cada commit.
- **Commits frecuentes.** Commit al cerrar cada capítulo, cada informe y cada decisión de biblia. Todo es local: sin remoto, sin push.

## Reglas duras
- Nunca presentar especulación como hecho histórico. Todo dossier separa: HECHO (con fuente) / LEYENDA / INVENCIÓN NUESTRA.
- El objeto obedece sus reglas (ver biblia): solo funciona fuerte dentro de la Anomalía del Atlántico Sur y cada uso cuesta tiempo perdido. Ninguna excepción sin decisión registrada.
- Ningún pago sin promesa previa en el ledger.
- Los nazis no se presentan como genios glamorosos. El objeto es un testigo que los juzga.
- Ningún capítulo se cierra con errores de lint.
- Las versiones anteriores de un borrador nunca se sobrescriben.
