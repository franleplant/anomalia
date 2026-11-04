# Handoff: Anomalía (para una sesión nueva de Claude Code)

Repo: `/Users/franguijarro/code/libro-anomalia`. Leé `CLAUDE.md` y `workflow.md` antes de nada. Fran quiere el libro **terminado y pulido sin que le preguntes nada**: si algo te preocupa, arreglalo y seguí.

## Dónde estamos
- **Hechas:** investigación (fase 0), diseño (fase 1), piloto (fase 2) y el borrador de la Parte Uno (cap-00 a cap-07). Además, cap-08 de la Parte Dos.
- **Una evaluación fría e independiente** (`informes/evaluacion-parte-1.md`) dijo que la prosa está muy bien escrita **pero no es el libro pedido**:
  - no hay nada de Borges (es minimalismo de procedimiento);
  - es lento como thriller: el prólogo revela todo y los protagonistas se encuentran recién en el cap-07;
  - todos los personajes perciben igual, y los cierres y la temperatura son uniformes.
- **La corrida de la Parte Dos (`wf_f707b2d5-e36`) se frenó a propósito. NO la retomes**: escribía con la voz vieja.
- **Ya corregido**, en la rama `worktree-agent-a4414c275f8d40e7e`, todavía no integrada a `main`:
  - `a1736cb` (ya en `main`): el juez y la rúbrica miden la voz contra el pedido (Borges y Sanderson) y dejan de premiar lo chato.
  - `2d39824`: `biblia/estilo.md` reescrita (visiones a lo Aleph, ventanas del narrador, documentos con falsa erudición, tics exclusivos por personaje, temperatura y cierres variables), `voz-ancla` suspendida, lecciones retiradas, decisiones.
  - `2bec939`: el agente `evaluador` y su paso en el script al cierre de cada Parte. Sus cinco mejoras se aplican a fichas y guía antes de la Parte siguiente.
- **Quizás sin terminar:** un agente arquitecto estaba rediseñando el prólogo y las fichas de las Partes Uno y Dos. Su tarea:
  - el prólogo se guarda información;
  - antagonismo con cara y un plazo que corra;
  - el encuentro antes y peligro físico;
  - Kreimer menos obvio;
  - Lucía con deseo, miedo y humor; Malena con escena propia;
  - cierres variados y Borges marcado en las fichas.

  Probablemente lo bloqueó el guardia de la sesión en segundo plano. Fijate en `git log` y en `git status` si hizo algo.

## Pasos
1. **Ordená `main`:**
   - `git checkout -- .claude/workflows/anomalia.js`: tiene sin commitear el mismo parche que ya está en la rama.
   - Commiteá el resto de lo pendiente (restos de la corrida frenada: `decisiones.md`, fichas de `escaleta/parte-2` y `parte-4`, `estado.md`, `informes/`) como "WIP: restos de la parte-2 frenada".
   - `git merge worktree-agent-a4414c275f8d40e7e`. En `decisiones.md`, si hay conflicto, quedate con las dos versiones: son filas de tabla.
   - Después, `git worktree remove` de `.claude/worktrees/agent-a4414c275f8d40e7e` y de `.claude/worktrees/evaluacion-parte-1`.
2. **El rediseño del arquitecto:** si no quedó commiteado, lanzá el agente `arquitecto` con la tarea de arriba. Leé la sección 5 de `informes/evaluacion-parte-1.md` y el pedido de `decisiones.md` sobre los choques de tics con `biblia/personajes.md`. Toca:
   - `biblia/personajes.md` (percepción distinta por punto de vista);
   - `escaleta/plan-general.md`;
   - todas las fichas de `escaleta/prologo/`, `parte-1/` y `parte-2/`;
   - `ledger.md` y `decisiones.md`.
3. **Archivá la Parte Uno vieja para reescribirla** (mover a `.thrash/parte-uno-voz-vieja/`, nunca borrar):
   - `capitulos/cap-00.md` a `cap-08.md`;
   - `borradores/prologo/`, `borradores/parte-1/` y los `borradores/parte-2/cap-08-*`;
   - `resumenes/cap-00.md` a `cap-08.md` y `escaleta/estado-hilos/cap-0*.md`;
   - el marcador `informes/fase-3-borrador-parte-1.md`;
   - las marcas de esos capítulos en `.trabajo/hecho/`;
   - `epigrafes/parte-1*`.

   En `quien-sabe-que.md`, `ledger.md` (columna ancla), `biblia/cronologia.md` y `biblia/glosario.md` quedan filas de esos capítulos. Continuidad las reescribe por ID al cerrar cada uno, pero conviene limpiarlas antes con un agente `continuidad`: borrar las filas `cap-00` a `cap-08` de `quien-sabe-que.md` y las anclas de esos capítulos. Dejá el marcador del piloto (`informes/fase-2-piloto.md`).
4. **Reescribí la Parte Uno:** `Workflow({scriptPath: '.claude/workflows/anomalia.js', args: {fase: 'borrador', parte: 'parte-1'}})`. Incluye el prólogo. Al cierre corre el evaluador.
   - Si `informes/evaluacion-parte-1.md` da **NOTA menor que 7** o dice que no es el libro pedido, aplicá sus mejoras (guía y fichas), archivá de nuevo y reescribí.
   - No sigas a la Parte Dos con una Parte Uno floja.
5. **Seguí** con el orden de `CLAUDE.md`: borrador de las Partes 2 a 5, alfa (y sus tandas), beta de las Partes 1 a 5, postbeta y gamma. Al terminar cada corrida, leé `estado.md`, `informes/bitacora.md` y la evaluación de la Parte, y lanzá la siguiente sin preguntar.
6. **Si una corrida se corta** por el límite de 5 horas de uso (el mensaje dice a qué hora vuelve) o por otra falla: relanzá con los mismos `args` y `resumeFromRunId`. La causa queda en `informes/bitacora.md`.
7. **Al final:** `manuscrito/anomalia.md` compilado, el tag `manuscrito-v1` e `informes/final.md`. Mandale a Fran las muestras (`informes/muestras.md`) y las evaluaciones.

## Reglas de Fran (además de `CLAUDE.md`)
- No le preguntes nada: decidí, arreglá, registrá en `decisiones.md` y seguí.
- Español rioplatense con Fran.
- Muestras como **pasajes continuos de 1 o 2 páginas**, nunca frases sueltas.
- Sin lectura de sensibilidad; solo texto; todo local, sin push; borrar es mover a `.thrash/`.
- Commits chicos y frecuentes.
