# Anomalía — reglas del proyecto

## Fuente de verdad
- La biblia (`biblia/`) manda. Si un capítulo contradice la biblia, se corrige el capítulo. La biblia solo cambia por decisión registrada en `decisiones.md`.
- `biblia/estilo.md` gobierna toda la prosa. Si está vacío o dice PENDIENTE, NO se escribe prosa final.
- `biblia/rubrica.md` define qué es bueno. `biblia/lecciones.md` es lo aprendido capítulo a capítulo.

## Orquestación
La sesión principal es el **orquestador**: lanza a los agentes (los subagentes no lanzan otros agentes), corre las herramientas, decide qué sigue, actualiza `estado.md` y commitea. Los agentes se comunican solo por archivos.

Los agentes están definidos en `.claude/agents/`. Si un agente no está registrado en la sesión, se lanza uno de propósito general con la instrucción de leer su archivo de definición y actuar según él.

## Herramientas
`python3 herramientas/libro.py` no juzga prosa: cuenta, compara, arma y ordena. Comandos: `tablero`, `inventario ID`, `contexto ID`, `nueva-version ID`, `diff ID vX vY`, `juicio ID vX vY`, `veredicto ID vX vY`, `sabe ID`, `siembras`, `repeticiones`, `compilar`. Ver el encabezado del script.

La revisión mecánica de la prosa la hacen agentes baratos (`revisor-tipografia`, `revisor-muletillas`, con modelo haiku), no expresiones regulares: distinguen uso literal de muletilla y narración de diálogo.

## Archivos por capítulo
`<carpeta>` es `prologo`, `parte-N` o `epilogo`. `ID` es estable (`cap-00`, `cap-17`, `cap-17b`, `cap-99`) y no cambia si el capítulo se mueve; el orden de lectura vive en `escaleta/orden.md`. Las versiones siempre continúan la numeración (`libro.py nueva-version`); nunca se sobrescribe una versión.

| archivo | quién |
|---|---|
| `investigacion/<tema>.md`, `investigacion/puentes.md` | investigador |
| `escaleta/alternativas/<decision>.md` | arquitecto (y el juez agrega ELEGIDA) |
| `escaleta/<carpeta>/ID.md`, `escaleta/orden.md` | arquitecto |
| `escaleta/<carpeta>/ID-sistema.md` | guardian-sistema |
| `dossiers/ID.md` | investigador |
| `borradores/<carpeta>/ID-plan.md`, `ID-vX.md`, `ID-vX-cambios.md`, `ID-problemas.md` | escritor |
| `borradores/<carpeta>/ID-vX-{tipografia,muletillas}.md` | revisores mecánicos |
| `borradores/<carpeta>/ID-vX-notas-{thriller,literario,editorial}.md` | panel de lectores |
| `borradores/<carpeta>/ID-vX-{continuidad,sistema,hechos,sensibilidad}.md` | continuidad, guardian-sistema, investigador, lector-sensibilidad |
| `borradores/<carpeta>/ID-vX-{estilo,correcciones}.md` | editor-estilo, corrector |
| `borradores/<carpeta>/ID-juez-vX-vY.md` | `libro.py veredicto` (a partir del juez) |
| `capitulos/ID.md` | texto canónico (orquestador) |
| `resumenes/ID.md`, `quien-sabe-que.md`, `biblia/{cronologia,glosario}.md` | continuidad |
| `ledger.md` | contador-promesas |
| `escaleta/estado-hilos.md` | cronista |
| `epigrafes/parte-N.md`, `epigrafes/parte-N-pistas.md` | epigrafista |
| `informes/*.md` | orquestador, editor-estructural, abogado-del-diablo, investigador |
| `.trabajo/` (no versionado) | contexto previo y juicios a ciegas |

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
- Ningún capítulo se cierra con bloqueantes (ver `biblia/rubrica.md`).
- Los agentes responden en no más de cinco líneas; todo detalle va a su archivo.
- Las versiones anteriores de un borrador nunca se sobrescriben.
