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
| `escaleta/<carpeta>/cap-NN.md` | arquitecto |
| `escaleta/<carpeta>/cap-NN-sistema.md` | guardian-sistema |
| `dossiers/cap-NN.md` | investigador |
| `borradores/<carpeta>/cap-NN-vX.md` | escritor |
| `borradores/<carpeta>/cap-NN-vX-cambios.md` | escritor (revisiones) |
| `borradores/<carpeta>/cap-NN-vX-lint.md` | orquestador |
| `borradores/<carpeta>/cap-NN-vX-notas-{thriller,literario,editorial}.md` | panel de lectores |
| `borradores/<carpeta>/cap-NN-vX-{continuidad,sistema,hechos}.md` | continuidad, guardian-sistema, investigador |
| `borradores/<carpeta>/cap-NN-juez-vX-vY.md` | juez |
| `capitulos/cap-NN.md` | texto canónico del capítulo cerrado |
| `resumenes/cap-NN.md` | continuidad |

## Fases
- **Fase 0 Biblia** → **Fase 1 Escaleta** → **Fase 2 Escritura por Parte** → **Fase 3 Revisión global** → **Fase 4 Pulido**.
- Los dossiers pueden adelantarse: el investigador trabaja en paralelo varios capítulos por delante del escritor.

### Fase 1: Escaleta
1. Arquitecto: plan general (`escaleta/plan-general.md`, `biblia/personajes.md`, `biblia/final.md`, ledger inicial).
2. Arquitecto: fichas por capítulo (pueden repartirse por Parte en paralelo).
3. Guardián del sistema sobre todas las fichas; contador de promesas sobre la escaleta completa; el arquitecto corrige.
4. Informe `informes/01-escaleta.md` y commit.

### Fase 2: pipeline por capítulo (el bucle de mejora)
1. **Borrador**: escritor, modo 1 → `vX` (X = 1).
2. **Lint**: orquestador corre `lint.py` → `-lint.md`.
3. **Revisión en paralelo**, todos sobre la misma versión, sin ver las notas de los otros:
   - lector-thriller, lector-literario, editor-editorial (el panel);
   - continuidad (modo 1), guardian-sistema (borrador), investigador (verificación de hechos).
4. **¿Pasa?** Pasa si: los tres lectores dan `VEREDICTO: PASA`, no hay bloqueantes (ver rúbrica) y el lint no tiene errores. Si pasa, ir al paso 7.
5. **Revisión dirigida**: escritor, modo 2 → `v(X+1)` + `-cambios.md`. Lint y revisión en paralelo de nuevo sobre la versión nueva (pasos 2 y 3).
6. **Juez**: compara a ciegas la versión nueva con la mejor anterior (orden aleatorio, presentadas como Texto A y Texto B). La ganadora pasa a ser la mejor versión; sus regresiones van al escritor si hay otra vuelta.
   - Máximo **tres revisiones** por capítulo (hasta v4).
   - **Meseta**: si la versión nueva pierde o empata contra la mejor anterior, se corta el bucle y se queda la mejor.
   - Si después del bucle quedan bloqueantes, una revisión extra solo para ellos (sin juez: los bloqueantes no se negocian).
7. **Cierre**: la mejor versión se copia a `capitulos/cap-NN.md`, y sobre ese archivo, en orden:
   - editor-estilo (lint a cero errores, línea por línea, lecciones);
   - corrector;
   - lint final: cero errores;
   - continuidad, modo 2 (resumen, quién-sabe-qué, cronología, glosario);
   - contador-promesas (ledger).
8. `libro.py tablero`, actualizar `estado.md`, commit: `Cap NN: <título> (vX, puntajes mínimos t/l/e)`.

### Cierre de cada Parte
1. Epigrafista → `epigrafes/parte-N.md`; lint y lector-literario + editor-editorial sobre los epígrafes; revisión si hace falta.
2. `libro.py repeticiones` y `libro.py tablero`.
3. Editor estructural sobre la Parte → `informes/estructura-parte-N.md` con plan de revisión.
4. Los cambios ALTA del plan se aplican: los de trama pasan por el arquitecto (ficha y decisiones) y después escritor; los de prosa, escritor en modo 2 sobre `capitulos/cap-NN.md` (nueva versión en borradores, juez contra el canónico, el ganador vuelve a `capitulos/` y pasa por editor-estilo, corrector y lint).
5. Contador de promesas: auditoría de la Parte.
6. Editor de estilo: consolida `biblia/lecciones.md`.
7. Informe `informes/NN-parte-N.md`, commit.

### Fase 3: Revisión global
1. `libro.py compilar`, `repeticiones`, `tablero`.
2. Editor estructural sobre el libro entero → `informes/estructura-libro.md`.
3. Contador de promesas: auditoría final; ninguna promesa ABIERTA.
4. Continuidad: pasada de libro completo contra cronología, glosario y quién-sabe-qué.
5. Panel de lectores sobre el libro completo, por Partes, con foco en lo que solo se ve de corrido (ritmo global, arcos, final).
6. Se aplica el plan de revisión con el mismo mecanismo del cierre de Parte. Si el plan toca el final o la Parte Cuatro, se revisan las siembras hacia atrás.
7. Informe, commit.

### Fase 4: Pulido
Por cada capítulo, en orden: editor-estilo, corrector, lint con cero errores y avisos revisados. Después: `repeticiones` (ningún tic por encima de umbral), `compilar`, y una lectura final del manuscrito completo por el lector-literario y el editor-editorial buscando solo erratas, repeticiones y marcas de IA. Informe final `informes/final.md` con el tablero, las decisiones y qué revisaría Fran primero. Commit.

## Corrida sin frenos
El libro se escribe de punta a punta sin detenerse a preguntarle a Fran. Nadie frena para esperar respuesta.

- **Puntos de control → informes.** Después de la escaleta completa, al cierre de cada Parte y antes del pulido se escribe `informes/NN-<nombre>.md` (por ejemplo `informes/01-escaleta.md`, `informes/02-parte-1.md`) con: qué se hizo, decisiones tomadas, problemas abiertos, puntajes del panel y qué revisaría Fran primero. Se commitea y se sigue.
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
