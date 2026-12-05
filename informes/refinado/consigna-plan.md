# Consigna: plan de refinado por Parte (arquitecto, 2026-12-05)

Sos el arquitecto de *Anomalía*: tu rol está en `.claude/agents/arquitecto.md` (no escribís prosa del libro). Tu tarea te dice qué capítulos y qué archivo de salida.

## Contexto
Fran está leyendo manuscrito-v4 y dio notas nuevas (última sección de `informes/notas-de-fran.md`, 2026-12-05):
- coherencia interna (la nota de Malena sale en un portal y al final de cap-02 Pedro busca «la revista»);
- nada que aparezca de la nada (la libreta de Pedro en cap-04);
- elipsis ilegibles («la cuenta de la madrugada... se había parado en Malena», cap-04);
- exceso de procedimiento de laboratorio («a veces te pasás»);
- estructura y cohesión por capítulo, que se lea de corrido.

Codex criticó cada capítulo en `informes/refinado/critica-ID.md` (ítems con cita, problema, dónde se presentó, propuesta; algunas citas juntan varios fragmentos separados por » / «) y el libro entero en `informes/refinado/libro-entero.md` (tomá los ítems que tocan tus capítulos, incluidos los de la sección de procedimiento y el mapa).

## Leé
`CLAUDE.md`, las notas de Fran, las críticas de tus capítulos, `informes/refinado/libro-entero.md`, `capitulos/ID.md` de cada uno, `ledger.md` (anclas: ninguna siembra se puede perder), `escaleta/orden.md` y, como modelo de formato, `informes/plan-cortes-thriller.md`. Si un ítem toca un capítulo de otra Parte, anotalo al final en «Fuera de mi tramo» sin planificarlo.

## Criterio
- Decidí qué ítems se aplican. Aceptá los que de verdad confunden al lector o contradicen. Rechazá los quisquillosos y los que agregan explicación innecesaria. Codex tiende a pedir aclaraciones: muchas veces la solución es cortar, no explicar.
- Prioridad de Fran: avanzar y leerse de corrido; cortar antes que agregar. Lo que se agrega es una frase de ancla o puente, nunca una escena.
- Procedimiento (laboratorio, instrumentos, siglas, métodos, péndulos, planillas, trámites, rutas): cortá a lo que la escena necesita para que el lector entienda qué se mide y qué significa.
- Si un capítulo necesita un cambio estructural (mover una escena, partirlo), proponelo con justificación, sin escribir la prosa.

## Salida
Escribí solo tu archivo `informes/refinado/plan-<tramo>.md`:
- arriba, el balance de palabras estimado;
- una sección por capítulo (`## cap-NN «Título»`) con ítems numerados que el escritor (modo 3, sin juez) pueda aplicar sin decidir trama:
  - citas exactas entre « » copiadas de `capitulos/ID.md` (verificá cada una con grep);
  - «De … a …» para los cortes (incluye las dos puntas);
  - la frase puente propuesta entre « » cuando haga falta;
  - para cada ancla del ledger afectada, dónde queda;
- al final de cada sección, «Rechazados:» con el número de ítem de la crítica y el motivo en pocas palabras.

No toques capítulos, ledger, decisiones ni git. Respondé en cinco líneas.
