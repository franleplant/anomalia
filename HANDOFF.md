# Handoff: Anomalía, refinado (2026-12-05)

Repo: `/Users/franguijarro/code/libro-anomalia`. Leé `CLAUDE.md` antes de nada. Reglas:
- No le preguntes nada a Fran: decidí, anotá en `decisiones.md` y seguí.
- Hablale en rioplatense.
- Todo local, sin push.
- Borrar es mover a `.thrash/`, y nunca se pisa un borrador.
- Commits chicos.
- Codex se llama así: `codex exec -m gpt-6.2-sol|gpt-6.2-astra -s workspace-write --skip-git-repo-check "…" < /dev/null`.
- La prosa la escriben solo subagentes Claude que leen `.claude/agents/escritor.md`. Esos agentes no están registrados como tipo: se lanzan como general-purpose con «leé `.claude/agents/X.md`».

El handoff anterior quedó en `.thrash/HANDOFF-2026-12-05-anterior.md`.

## Qué pidió Fran
Fran leyó manuscrito-v4. Sus notas están en `informes/notas-de-fran.md`, última sección:
- cap-02: revista o teléfono.
- cap-04: las cuentas de Malena y la libreta.
- cap-05: «durito, no fluye».
- Pidió: «en el procedimiento de laboratorio se excede en detalles… revisá todo, usá codex para críticas, cada capítulo tiene que tener estructura, cohesión y coherencia interna, revisá todo el libro, seguí refinándolo».

El libro tiene 38 capítulos: cap-00..34, cap-37, cap-38 y cap-99. cap-35 se retiró el 2026-12-02 y cap-36 no existe.

## Cómo se trabaja (los scripts están en `herramientas/refinado/`)
Los logs van a `.trabajo/logs/`. Las consignas están en `informes/refinado/consigna-*.md`.

**Vuelta 1 (coherencia y anclas): HECHA en los 38 y cerrada.** Hizo la crítica Codex, el plan del arquitecto por Parte, el escritor en modo 3, la verificación, los arreglos y el cierre de continuidad (`informes/continuidad-refinado.md`). `siembras` da 0.

**Vuelta 2 (fluidez)**, por capítulo:
1. `fluidez.sh ID` escribe `informes/refinado/fluidez-ID.md`.
2. `libro.py nueva-version ID`, y después el escritor en modo 2 con `consigna-escritor-fluidez.md`.
3. `juez.sh ID vBase vNueva` corre dos rondas ciegas y después `libro.py veredicto … --corte`. El desempate a favor del corte está decidido en `decisiones.md`, 2026-12-05. Imprime el JSON con `ganador`, que es la versión ensamblada.
4. `verifica2.sh ID vGanador x` escribe `informes/refinado/verifica2-ID.md` (BLOQUEANTE/AJUSTA).
5. Un agente arreglador con este prompt: «Leé `informes/refinado/consigna-arreglos.md` y seguila, con una diferencia: esta es la vuelta de fluidez, así que el informe de cada capítulo es `informes/refinado/verifica2-ID.md`, y no reponés lo cortado salvo que un BLOQUEANTE lo pida». Le pasás la lista de capítulo → versión. Lanzá hasta unos 4 capítulos por agente y hasta 3 agentes a la vez.
6. `python3 herramientas/consulta.py siembras-version ID N`. Si un ancla se perdió, **reponela palabra por palabra** con la cita de `ledger.md`. Ya pasó cuatro veces (P-116, P-066, P-515, P-164): los arregladores tocan anclas.
7. `python3 herramientas/libro.py cerrar ID vN`, y commit «Refinado vuelta 2: cierre de cap-…».

## Dónde quedé
- **Cerrados en vuelta 2:** cap-00..19, todo commiteado.
- **cap-20..23:** ensamblados y verificados (los `verifica2-*.md` ya están). **Sigue el paso 5** (arreglos), después el 6 y el 7.

| cap | versión a arreglar y cerrar | verifica2 |
|---|---|---|
| cap-20 | `borradores/parte-3/cap-20-v24.md` | 2 BLOQ, 3 AJ |
| cap-21 | `borradores/parte-3/cap-21-v29.md` | 0 BLOQ, 5 AJ |
| cap-22 | `borradores/parte-3/cap-22-v40.md` | 1 BLOQ, 9 AJ |
| cap-23 | `borradores/parte-3/cap-23-v28.md` | 0 BLOQ, 8 AJ |

- **cap-24..34, 37, 38, 99:** juez terminado y ensamblado. **Siguen los pasos 4 a 7.** Los ensamblados de cap-33 y cap-34 estaban sin commitear y van en el commit de este handoff.

| cap | ganador (ensamblado) | palabras (canónico → nuevo) |
|---|---|---|
| cap-24 | `borradores/parte-4/cap-24-v37.md` | 2645 → 2453 |
| cap-25 | `borradores/parte-4/cap-25-v32.md` | 1690 → 1545 |
| cap-26 | `borradores/parte-4/cap-26-v42.md` | 3509 → 3196 |
| cap-27 | `borradores/parte-4/cap-27-v41.md` | 2851 → 2626 |
| cap-28 | `borradores/parte-4/cap-28-v43.md` | 2654 → 2516 |
| cap-29 | `borradores/parte-4/cap-29-v45.md` | 3081 → 2896 |
| cap-30 | `borradores/parte-4/cap-30-v39.md` | 3097 → 2963 |
| cap-31 | `borradores/parte-5/cap-31-v45.md` | 2916 → 2601 |
| cap-32 | `borradores/parte-5/cap-32-v28.md` | 3587 → 3286 |
| cap-33 | `borradores/parte-5/cap-33-v41.md` | 3860 → 3398 |
| cap-34 | `borradores/parte-5/cap-34-v32.md` | 4238 → 4023 |
| cap-37 | `borradores/parte-5/cap-37-v45.md` | 4637 → 4472 |
| cap-38 | `borradores/parte-5/cap-38-v39.md` | 3593 → 3365 |
| cap-99 | `borradores/epilogo/cap-99-v32.md` | 2129 → **1977** |

**Ojo con cap-99:** quedó debajo del piso de 2000 palabras del epílogo. En los arreglos, reponé lo mínimo (de lo que el juez cortó) hasta pasar 2000, o anotá en `decisiones.md` por qué queda así.

Para lanzar la verificación en paralelo:
`for x in 24:37 25:32 26:42 27:41 28:43 29:45 30:39 31:45 32:28 33:41 34:32 37:45 38:39 99:32; do IFS=: read n v <<< "$x"; herramientas/refinado/verifica2.sh cap-$n $v x & done; wait`
Hay que usar `IFS=: read`, porque en zsh `set -- $a` no parte las palabras. Si querés no saturar Codex, mandalos de a 4 o 5.

## Cuando cierren los 38
1. **Cierre de continuidad de la vuelta 2**, con Codex sol y el rol `continuidad`. Actualiza las citas de progreso del ledger, el glosario, los resúmenes y `quien-sabe-que`. `python3 herramientas/libro.py siembras` tiene que dar 0 perdidas y 0 sin ancla. Usá de modelo `informes/continuidad-refinado.md`.
2. En `finalizar.json`, `refinado.vuelta2_fluidez` hoy dice `"pendiente"`: anotá ahí las versiones cerradas por capítulo.
3. Corré `python3 herramientas/libro.py compilar`, que escribe `manuscrito/anomalia.md`. Commit y tag `manuscrito-v5`.
4. **Relectura Codex del libro entero:** estructura, cohesión y coherencia por capítulo, y fluidez, sobre todo si el procedimiento sigue excediéndose. Si salen GRAVES, se hace otra vuelta. Fran dijo «seguí refinándolo».
5. Informe a Fran en castellano:
   - cuánto bajó cada Parte;
   - qué se resolvió de sus tres notas (cap-02 revista o teléfono; cap-04 las cuentas y la libreta; cap-05);
   - dos o tres muestras antes y después de pasajes de laboratorio.

## Cuidado
- **Otra sesión de Claude pudo haber trabajado en este repo al mismo tiempo**: hay outputs de verificación y de juez de cap-04..07 que no son de esta sesión. Antes de seguir, mirá `git log` y `git status`, y no pises trabajo ajeno sin commitear.
- Arreglos no tocan anclas: grep en `ledger.md` antes de editar una oración.
- Las versiones ensambladas no se editan a mano salvo para reponer anclas o hacer arreglos de verificación. Todo lo demás se edita en el archivo de la versión, y `cerrar` lo copia a `capitulos/`.
