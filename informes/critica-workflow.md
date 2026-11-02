> Nota: esta crítica es anterior a la reescritura del pipeline (noviembre de 2026); describe archivos y agentes retirados, como `lint.py`. Es historia, no instrucción vigente: ver `workflow.md`.

# Critique of the *Anomalía* workflow

Reviewer: "workflow" (critical review). Scope: `workflow.md` (formerly `flujo.md`), `CLAUDE.md`, `.claude/agents/*.md`, `biblia/estilo.md`, `biblia/rubrica.md`, `biblia/lecciones.md`, `biblia/layout.md`, `herramientas/lint.py`, `herramientas/libro.py`. Story-content files were not reviewed.

Lint findings below were checked by running `lint.py` on test samples (in the session scratchpad), not inferred from reading the code.

The design is better than most multi-agent writing pipelines. It has blind reviewers, a comparative judge, a stop-on-plateau rule, memory files, a pilot and a structure-first ordering. The problems below are what will stop it from producing a book a human enjoys. They are ordered by damage.

---

## 1. The writer cannot do a targeted revision: it has no Edit tool

**What's wrong.** `escritor.md` has `tools: Read, Write, Glob`. Mode 2 tells it to "revisá de forma dirigida… no reescribas desde cero", but the only way to produce `cap-NN-v(X+1).md` is to regenerate all ~5,000 words in one `Write`. An LLM regenerating a whole chapter paraphrases everything it touches, including the passages the readers marked "no tocar".

**Why it matters.** This one change produces most of the LLM failure modes the loop is meant to prevent:
- Voice homogenization: every rewrite pulls the prose toward the model's default rhythm.
- Silent regressions: dropped seeds, lost images, changed facts.
- Truncation: long rewrites drift shorter, and scenes turn into summary.
- Judge noise: the judge compares two texts that differ everywhere, so it can't isolate the effect of the requested changes.

**Fix.**
- `escritor.md`: add `Edit` to the tools.
- `workflow.md` (Fases 3–5): the orchestrator runs `cp cap-NN-vX.md cap-NN-v(X+1).md`, and the writer applies edits to the copy in place. A full rewrite is allowed only for scenes the notes mark as structurally broken, and it must be declared in `-cambios.md`.
- `libro.py`: add `diff NN vX vY`, which prints the word-level diff and the percentage of text changed. The orchestrator rejects a "directed revision" that changes more than about 35% of the text unless `-cambios.md` justifies it.

---

## 2. Lint errors that will force writers to contort the prose (and stall the run)

**What's wrong.** `CLAUDE.md` says "Ningún capítulo se cierra con errores de lint". Several rules fire as ERROR on correct, natural Spanish, and some fire on vocabulary this novel cannot avoid. These were verified by running `lint.py` on samples:

| sentence | flagged as | why it's legitimate |
|---|---|---|
| `El U-530 navegaba hacia el sur` | VETADA (`navegar`) | Literal sailing. The guide only bans figurative use. This is a submarine novel. |
| `El submarino seguía sumergido en la bahía` | VETADA (`sumergi… en`) | Literal submersion. |
| `El disparo resonó en el muelle` | VETADA (`resonó`) | Literal sound. |
| `Llevaba un testimonio de la guardia anterior` | VETADA | The book is *about* testimony and witnesses. |
| `una mezcla de agua y sal` | VETADA | Literal mixture. |
| `crujió bajo sus pies` | POSESIVO | `bajo` is a preposition, but the regex reads it as the verb `bajar`. |
| `Si no era el viento, era alguien` | CONTRASTE (ERROR) | A conditional, not a negated contrast. |
| `—Después de todo, vos no viste nada.` | VETADA | This is dialogue, and people talk like that. VETADAS and CALCOS are matched against the whole paragraph, so dialogue is covered too. The guide tolerates these constructions in dialogue. |
| `En ese momento entendió…` | VETADA | Overused by models but grammatical. A hard ban just pushes the model to a replacement tic such as `entonces` or `de pronto`. |

Some warnings are also noise: `tío` (an Argentine word for uncle), `no vale.` (Argentine usage), `coche` (`coche comedor`, `coche fúnebre`), and REPETICION on technical nouns such as `muestra` in a lab scene.

**Why it matters.**
- An LLM told "zero errors" rewrites until the regex is quiet. The output is `el sumergible surcaba` for `navegaba` and contorted syntax around the possessive. That reads as more machine-made, not less.
- The workflow has no exception mechanism, so a correct sentence can block a chapter forever. The rule "si falla dos veces, se anota y se sigue" then gets applied to a tool bug.

**Fix (`lint.py`).**
- Split VETADAS into two lists:
  - Hard: the true clichés (`un tapiz de`, `sonrisa que no llegó a sus ojos`, `aire que no sabía que`…).
  - Context-dependent: `navegar`, `resonar`, `sumergir`, `testimonio de`, `mezcla de`, `en ese momento`, `después de todo`, `de alguna manera`. These become AVISO, and only in narration (use `narr`, not `p`).
- POSESIVO: exclude the preposition `bajo` with a negative lookbehind. Better, require a conjugated verb ending, e.g. `\b(levant|baj)(ó|aba|aron|ando)\b`.
- CONTRASTE rule 1: skip matches preceded by `si ` (`(?<!\bsi )\bno (es|era)`).
- Add an exceptions file, `borradores/<carpeta>/cap-NN-lint-ok.md`. Each line has the exact quote, the code and a one-line justification. `lint.py` reads it and downgrades matching ERRORs to "justificado". The editor-estilo and the corrector may add entries; the editorial reader audits them.
- Change `CLAUDE.md` to: "Ningún capítulo se cierra con errores de lint no justificados".

---

## 3. LLM panel and judge: calibration will fail in predictable ways

### 3a. The PASA gate is noise

**What's wrong.** The PASA gate means 3 readers × 8 dimensions = 24 integers, all of which must be ≥ 7. LLM scores cluster at 6–8 with about ±1 run-to-run noise. Two outcomes are likely:
- Lenient readers give 7–8 everywhere and every chapter passes in beta with zero revisions.
- The editorial rule ("más de cinco marcas de IA → prosa ≤ 5") combined with LLM over-detection means the editorial reader almost never passes. Every chapter then runs the maximum three revisions.

Either way the gate measures nothing. Also, "always three worst passages" guarantees there is always something to fix, so the loop never ends because the work is good. It ends only on plateau or the cap.

**Fix (`rubrica.md`, `workflow.md` Fase 5).**
- Each reader's verdict depends only on its focal dimensions:
  - thriller: tension, claridad, ritmo, deseo
  - literario: prosa, voz, imagen, personajes
  - editorial: prosa, plus the count of AI marks it is *confident* about, with each mark required to be a quote the editor would actually delete
- Replace "≥ 7 en todo" with a triage rule. After the alpha phase, run one cheap scoring pass over all chapters, rank them, and send the bottom half (or anything with a focal score < 6) through the full beta loop. The top half gets one targeted revision on its three worst passages only.
- Add calibration anchors to `rubrica.md`: two short excerpts the readers must score first, one competent-but-generic passage (should be a 5) and one strong passage from the pilot after Fran approves it (should be a 7–8). If a reader scores the 5-anchor ≥ 7, drop its scores for that run.

### 3b. Judge blindness is fake

**What's wrong.** The judge is never really blind:
- `juez.md` says "no mires los nombres de archivo", but the orchestrator passes paths like `cap-12-v3.md`.
- LLM judges have a strong position bias (first or second slot).
- They also prefer the more polished, more "model-like" text. The writer and judge are the same model family, so the judge will reward drift toward the model's own voice: exactly the homogenization Fran wants to avoid.

**Fix.**
- The orchestrator copies the two versions to neutral names (`/…/scratchpad/juicio-NN/texto-A.md`, `texto-B.md`).
- The judge runs twice with the order swapped. A version wins only if it wins both runs; otherwise the result is `empate` and the older version stays.
- Once revisions are Edit-based (problem 1), give the judge the changed hunks side by side, randomized per hunk, instead of two near-identical 5,000-word texts. The judge then rules hunk by hunk ("keep / revert"), and the orchestrator assembles the result. This is a much stronger and cheaper signal than whole-chapter comparison.
- Add a criterion to `juez.md`: "¿cuál suena más a una persona concreta y menos a un modelo? Ante la duda, el texto con más aspereza propia". This counters the self-preference bias.

### 3c. Reviewers can read the future

**What's wrong.** In beta (and alpha), `capitulos/` and `resumenes/` contain the *whole book*. `lector-thriller.md` and `lector-literario.md` say "si te hace falta contexto: `resumenes/` y `capitulos/`", with no limit to earlier chapters. A thriller reader who reads cap-30's summary while judging cap-12 can no longer report "what I guess" or "where I'm lost".

**Fix.** Every brief and both agent files: "solo `resumenes/cap-MM.md` con MM < NN". Better, the orchestrator builds `contexto-previo-NN.md` (the concatenated prior summaries) and the readers read only that.

### 3d. Drift over 40 chapters

**What's wrong.** The writer reads the previous chapter "para continuidad de voz". Each chapter imitates the last one, so tics and register shifts compound. Three things make it worse:
- The preferred-lexicon list in `estilo.md` §1.2 (`acaso`, `columbrar`, `herrumbre`…) is a tic factory, because models sprinkle supplied word lists.
- The guide's example sentences ("paciente herrumbre", "indiferente y exacto", "cigarrillo insomne") will be copied nearly verbatim.
- `repeticiones` measures tics only per 10,000 words across the whole book, so a chapter with eight `acaso` passes.

**Fix.**
- `escritor.md`: also read a fixed **voice anchor**, `biblia/voz-ancla.md`. It holds about 1,500 words from the approved pilot, never changes, and outranks the previous chapter.
- `estilo.md` §1.2: retitle it "ejemplos del registro; ninguna de estas palabras más de una vez por capítulo, ni más de N en el libro".
- `lint.py`: count §1.2 words per chapter (AVISO if any appears more than once), and treat the guide's example phrases as hard-banned verbatim.
- `libro.py tablero`: add drift columns per chapter: mean sentence length, cv, dialogue ratio, §1.2-word density, `-mente` density, words vs ficha target. A chapter more than 2σ off the book mean on any column is flagged.

### 3e. The lessons file will ossify into prohibitions

**What's wrong.** `lecciones.md` collects "ejemplo malo → corrección", and Part-level consolidation pushes lessons into `estilo.md`. By Part 4 the guide is a long list of don'ts, and the safest prose that satisfies all of them is flat.

**Fix.** Each lesson must state what to *do*, with a positive example taken from the book. Every Part consolidation also *removes* or merges at least as many rules as it adds, keeping `estilo.md` §6 under a fixed length.

---

## 4. `quien-sabe-que.md` is a single snapshot, so continuity checks break after Phase 3

**What's wrong.** `continuidad.md` mode 2 keeps "una fila por personaje… con lo que sabe y no sabe al cierre": the latest state only. Once the draft is complete, the file describes what everyone knows at the *end of the book*. In alpha and beta, when cap-08 is revised, the continuity reviewer checks "nadie actúa sobre algo que no sabe" against end-of-book knowledge. That check is useless and actively misleading. Beta's step 7 ("continuidad modo 2 si cambió información") makes it worse, because it rewrites the end-state from a mid-book chapter.

**Fix.** Turn `quien-sabe-que.md` into an append-only ledger with the columns `personaje | dato | lo aprende en cap-NN | cómo`. Knowledge at chapter N is then a filter (`libro.py sabe NN personaje`). Update `continuidad.md` and the `CLAUDE.md` file table. Store cronología and glosario per chapter the same way: they mostly are already, but say so.

---

## 5. Whole-book reads exceed a context window

**What's wrong.** Several agents are told to read the whole book "completos y en orden":
- the editor-estructural in alpha;
- the abogado-del-diablo on the "libro completo";
- the continuity whole-book pass;
- the gamma final read "por Partes".

200,000 Spanish words is roughly 300–400k tokens. With a 200k window the agent will silently read part of the book, then report on everything as though it had read it all. That is the worst failure mode, because it is invisible.

**Fix (`workflow.md` Fase 4, `editor-estructural.md`, `abogado-del-diablo.md`).**
- Run whole-book reviews as a *relay*. One agent per Part reads that Part in full plus the previous agents' running notes file (`informes/lectura-continua.md`: tension curve so far, open questions, guesses, suspicions). It appends its own section.
- A final synthesis agent reads only the relay notes, `resumenes/`, `ledger.md` and the plan.
- The relay also gives the "lector-thriller de corrido" what it needs, a reader's memory: "en el cap 9 adiviné X".
- Each agent states at the end which files it actually read in full. The orchestrator rejects reports that skip chapters.

---

## 6. The orchestrator will lose itself: context bloat and fragile resumption

**What's wrong.**
- The main session launches roughly 1,700–2,100 agents (see section 9). Every agent's final message lands in the orchestrator's context. `corrector.md` and `editor-estilo.md` even ask for "lista de cada corrección" in the response. The session will auto-compact dozens of times, and each compaction loses rules from `workflow.md`.
- `estado.md` is free prose written by the same orchestrator that is forgetting things.
- If the session is cut mid-step, some outputs of that step exist and are uncommitted. Nothing says whether to keep or redo them.

**Fix.**
- Every agent file: "Tu respuesta final: máximo 5 líneas: archivos escritos, veredicto o conteo, y nada más. Todo detalle va al archivo." Move the corrector's and editor-estilo's change lists into `…-correcciones.md` files.
- Add a `libro.py siguiente` command, a deterministic state machine. It inspects files (does v1 exist? do notes for vX exist for all reviewers? is there a juez file? is `capitulos/cap-NN.md` newer than the winner?) and prints the next step, the exact agent, its inputs and its output path. `estado.md` becomes its output, not the orchestrator's memory.
- Resume protocol in `workflow.md`:
  1. Run `git status`.
  2. Delete untracked outputs of the in-flight step.
  3. Run `libro.py siguiente`.
  4. Re-read the relevant `workflow.md` section before each chapter.
- Split the run into one session per phase, or per Part in Phases 3 and 5. Each session starts clean from files.

---

## 7. File naming and versioning conflicts

**What's wrong.** Four separate problems:
- Fase 5 step 1 names the base version `vB`. `libro.py` only parses `v(\d+)`, and Phase 3 already used `v1`/`v2` in the same folder. The tablero ignores `vB`, and beta's "v2" would collide with Phase 3's `v2`.
- Fase 4 step 4 says "escritor modo 2 sobre `capitulos/cap-NN.md`", but the writer writes `cap-NN-v(X+1)`, and X is undefined for a canonical file.
- `tablero` reports the scores of the *highest-numbered version with notes*, not the judge's winner, so the beta commit message "mín t/l/e" may describe a losing version.
- Global numbering `cap-NN` breaks when alpha inserts, cuts or reorders chapters. Every later fichas file, dossier, borrador, resumen, ledger reference and `## cap-NN` epigraph heading would need renumbering, and `compilar` orders by NN.

**Fix.**
- Version numbers always continue: `libro.py nueva-version NN` copies the canonical text to `v(max+1)` and prints the path. Drop `vB`.
- `libro.py` reads `cap-NN-juez-*.md` to know the current best version, and the tablero shows that version.
- Decouple identity from order. Chapter files keep a stable ID (`cap-17`, or `cap-17b` for insertions). A new `escaleta/orden.md` lists IDs in reading order, and `compilar`, `repeticiones` and `tablero` follow it. Display numbering is assigned only at compile time.

---

## 8. Contradictions and gaps between the files

- **Two orchestrators.** `arquitecto.md`'s description says "Orquestador… decidir qué agente trabaja a continuación" and ends with "indicá qué agente sigue". `CLAUDE.md` makes the main session the orchestrator. Remove the orchestration language from the architect.
- **The ledger has two writers.** `contador-promesas.md` says "Sos el único que edita `ledger.md`", but `epigrafista.md` says "Registrá cada pista en `ledger.md`". Fix: the epigraphist writes `epigrafes/parte-N-pistas.md`, and the contador merges it.
- **Lessons have no owner in Phase 3.** `lecciones.md` says the editor-estilo updates it "al cerrar cada capítulo", but Phase 3 never calls the editor-estilo per chapter ("Lecciones si las hubo", with no owner). The editor-estilo first works per chapter in gamma, after the lessons were needed. Fix: in Phase 3 step 7, a short editor-estilo call (lessons only, no editing) reads the notes and lint, and appends lessons.
- **Nobody reads the writer's problem file.** Nothing in `workflow.md` checks `cap-NN-problemas.md`. Add to Phase 3 step 2: "si existe `-problemas.md`, arquitecto antes de seguir".
- **The guardian's ficha review is never scheduled.** The guardian's per-ficha report (`escaleta/…/cap-NN-sistema.md`) is read by the writer "si existe", but no phase calls it. Either schedule it in Capa 8 for chapters where "Reglas del objeto en juego" is non-empty, or drop it.
- **The investigator can't find files.** `investigador.md` has no Glob/Grep, yet must "revisar dossiers anteriores". Add Glob and Grep.
- **The architect's inputs are incomplete.** `arquitecto.md` "Antes de trabajar" omits `biblia/nucleo.md`, `historia-secreta.md`, `sistema.md`, `facciones.md`, `final.md`, `revelaciones.md` and `investigacion/indice.md`. List them.
- **The epigraphs skip a step.** `epigrafista.md` says epigraphs pass "por el mismo panel", but Phase 3 never reviews them; Phase 5 does so only "al terminar cada Parte". Fine, but say so in Phase 3, and run the contador on them at Part close (currently implicit).
- **Promises are never checked in beta.** Beta never runs the contador-promesas, so a beta rewrite can silently delete a seed that is paid 20 chapters later. See problem 10 for a cheap automated check.
- **The "no sobrescribir" rule conflicts with gamma.** In gamma, the editor-estilo and the corrector edit `capitulos/cap-NN.md` in place, with no judge and no version file. Git preserves the history, but nobody checks for regressions after the most invasive pass of all ("línea por línea"). See problem 11.

---

## 9. Scale: estimated agent calls and where to cut

Estimates assume 38 chapters plus the prologue and epilogue (40 units). The beta average is 2 revisions per chapter.

| phase | calls (current design) | notes |
|---|---|---|
| 0 Research | ~10 | 9 topics plus re-asks |
| 1 Design | ~50 | 8 layers, 5 divergent decisions (architect + judge), 2 critique batches × up to 2 rounds × 5 critics, architect responses, about 6 fichas calls |
| 2 Pilot | ~60–70 | 2 chapters × full beta loop (dossier, writer, 6 reviewers, then about 8 per revision × up to 3, plus closing) |
| 3 Draft | ~450–500 | about 11–12 per chapter (dossier, writer, 4 reviewers, writer, about 1.5 for blocker rounds, continuity close, contador, lessons) plus about 5 per Part close |
| 4 Alpha | ~100–130 | 5 whole-book reviews (about 25 if relayed per Part), architect plan, about 15 chapters reworked × about 7 |
| 5 Beta | ~900–1,300 | 6 reviewers on the base, plus per revision writer + 6 reviewers + judge (8), plus closing: about 23–33 per chapter |
| 6 Gamma | ~100 | 2 per chapter, epigraphs, about 10 final reads, fixes |
| **total** | **~1,700–2,100** | beta is about 55% of all calls |

Inputs run about 30–80k tokens per call (style guide, rubric, chapter, summaries…), so the run consumes on the order of 70–120M input tokens. Most of that goes to re-reviewing near-identical texts in beta.

**Cuts that improve quality per call:**
1. **Revision rounds don't re-run the full panel.** In beta, a revision gets the writer, lint and the judge (double, order-swapped) only. Continuity, guardian and facts run once on the base and once on the final winner, and only if the diff touched facts, the object or knowledge (the writer's `-cambios.md` declares this). That saves about 6 calls per revision, roughly 450 calls.
2. **Conditional specialists.** The guardian runs only when the ficha's "Reglas del objeto en juego" is non-empty or the text mentions the object. The facts check runs only when the dossier has HECHO entries used in the chapter. That saves roughly 30% of Phase 3 reviewer calls.
3. **Triage beta** (problem 3a). The full loop runs on the weakest half only.
4. **Phase 3 v2 fixes only blockers and lint errors.** Prose notes from the editorial reader are harvested into lessons, not applied. Principle 1 says not to polish what alpha may cut. That saves one prose-revision pass per chapter that beta would redo anyway.
5. **Merge contador and continuity at chapter close** into one call. Both read the same canonical text and update memory files, with different output files.

These cuts bring the total to about 1,000–1,200 calls, and most of the savings fund better judging (double-judging, hunk-level judging).

**Truncated or short chapters.** LLMs under-deliver on length and summarize scenes ("durante las horas siguientes discutieron…"). The lint only warns below 3,000 words.
- Make "palabras < 0.8 × extensión de la ficha" a blocker.
- Have the writer save its scene plan (`cap-NN-plan.md`, currently "no lo guardes") with a target word count per scene. The orchestrator can then check scene by scene, and a retry after truncation can resume from the plan.
- Write long chapters in two calls (scenes 1–k, then k+1–end, via Edit append) when the ficha targets more than 6,000 words.

---

## 10. Gaps compared with a real publishing process

1. **Human checkpoint after the pilot.** Every calibration decision rests on LLM judges calibrating LLM judges. A real house has an editor who reads the first chapters and says "this is the voice" or "this isn't". "Mostly unattended" can afford one asynchronous gate: after Phase 2, the run continues into Phase 3 research and dossiers, but no prose for Part One is written until Fran has marked `informes/02-piloto.md` with OK or notes. This is the single highest-leverage human minute in the whole run.
2. **Legal and sensitivity read.** The book attributes invented acts to real people (Richter, Perón, the U-530 and U-977 commanders, Priebke) and their identifiable descendants. The investigator flags risks in research, but nobody reviews the *final text* for defamation or misattribution. Add a check in alpha: the investigator in a "riesgos" mode lists every real person in the text and what the novel makes them do, against HECHO/INVENCIÓN.
3. **Historical note.** Historical thrillers of this kind close with a "Nota del autor" separating fact from invention. Given the project's core rule ("nunca presentar especulación como hecho"), this is the honest place to do it. Add it to gamma (the investigator drafts it, the editor-estilo polishes it).
4. **Front and back matter, and a proof of the typeset output.** `compilar` produces Markdown and an EPUB that no one looks at. Nothing checks:
   - title page, table of contents, Part openers;
   - epigraph formatting;
   - `* * *` rendering;
   - italics;
   - consistency of chapter titles (each writer invents a `# Título`, and nobody checks the series as a whole).

   Fix:
   - Add a "maquetación" step: `compilar` fails, rather than skips, when chapters are missing.
   - Add `libro.py verificar-maqueta` to check heading structure, one epigraph per chapter, separator form and title style.
   - The corrector proofs the compiled output in Part-sized slices.
5. **Cold-read hook test.** No one evaluates the first 10 pages as a bookstore browser would, or whether the cover copy matches the book. Add it to gamma: lector-thriller reads only the prologue plus chapter 1 and the `nucleo.md` blurb.
6. **Seeds check (automated).** Each ficha seed gets an anchor phrase (`P-014: «el bote de goma»`). A new `libro.py siembras` greps the canonical text for every seed anchor and every payoff. It runs after any beta or gamma edit and costs nothing.
7. **Post-beta whole-book pass.** Beta changes 40 chapters independently after the last whole-book check (alpha). Gamma's final read looks "solo erratas, repeticiones y marcas de IA". Add a relay continuity and structure pass (problem 5) between beta and gamma to catch cross-chapter breakage from beta.

**Redundancies.** The lector-literario and editor-editorial overlap heavily on prose. Keep both, since diversity helps against anchoring, but each scores only its focal dimensions (3a). The guardian's per-draft review duplicates its design review for chapters that don't use the object (fix 9.2).

---

## 11. Gamma is the riskiest pass and has no safety net

**What's wrong.** The editor-estilo does "frase por frase" edits on the canonical file. This is the pass most likely to sand the voice flat and to introduce factual slips, for example "fixing" a rank or a date. It comes *after* the last judge and the last facts check. Its limits ("no cambiás qué pasa") are good, but nothing verifies them.

**Fix.**
- The editor-estilo writes to a new version (`nueva-version`), and edits only lint hits plus passages flagged in the beta notes, not every sentence.
- After gamma, run a double-judged hunk review against the beta winner (problem 3b) and `libro.py siembras`.
- Cap the change size with `libro.py diff` (for example, no more than 10% of words changed).

---

## 12. The automated tooling: further misses and bugs

**Missed by `lint.py`** (verified with samples):
- Wrong capital letter on the speech verb after a dialogue dash: `—Vamos —Dijo Pedro—,` passes.
- Wrong period before a dialogue tag: `—No. —dijo Javier.` passes.
- Doubled words: `abrió la la caja` passes.
- English quotes “ ” at the first level (should be « »): `Leyó “Kriegsmarine”` passes.
- The scene-break separator variant `***` instead of `* * *` passes. `parrafos()` also skips separators, so the CORTOS and INICIO streaks don't reset across scene breaks.
- Proper nouns not checked against `biblia/glosario.md`. Easy: flag any capitalized token absent from the glossary and from a Spanish common-word list.
- Dialogue acotaciones are joined without sentence punctuation in `narracion_de`, which corrupts the sentence-length statistics (MONOTONIA cv). Compute sentence stats on pure narration paragraphs only.
- No check on heading format (`# Título` exactly once, first line).

**Bugs and gaps in `libro.py`:**
- `FRASES_TIC` uses substring counting on the joined text, so `"no sin"` matches `no sintió`, `no sintieron` and so on (verified). Use word-boundary regexes.
- `repeticiones`: the top 150 n-grams will be dominated by names and fixed terms (`Mar del Plata`, `capitán de navío`, `Centro Atómico Bariloche`). Filter n-grams whose content words are all capitalized or in the glossary, so real repeated images surface.
- `repeticiones` also counts words inside epigraph-free chapter text only. Run it on the epigraphs too, since they repeat formulas by design and that should be measured.
- `compilar` silently drops missing chapters, and the final manuscript should fail instead. It also follows `escaleta/` folder order, which alpha may change (fix 7).
- `tablero` reports the scores of the latest version, not the winner (problem 7).

---

## 13. Phase ordering

The macro order is right: research → layered design → pilot → draft → alpha → beta → gamma. Research before plot is the correct and unusual choice. Designing the ending before the middle is right too. Adjustments:

1. **Promote the pilot into the design phase's last check.** The pilot should test the *voice* (anchor, guide, rubric), not only calibrate the loop. Write the pilot chapters in two rival voice variants (the architect or the writer with two style emphases), have the judge pick, and freeze `voz-ancla.md` from the winner, after Fran's OK (problem 10.1).
2. **Make Phase 3 lighter**, fixing blockers and lint only (problem 9.4). Otherwise Principle 1 is violated at scale.
3. **Insert a relay pass between beta and gamma** (problem 10.7).
4. **Run the critique of layers 6–8 per Part as fichas are written**, rather than once at the end. The abogado-del-diablo on 40 fichas at once will skim. Also move the "lector-thriller sinopsis" test to after layer 5. The most useful question ("¿qué adivina?") is about the twists, which exist by then; asking it after layer 7 is late to change them.
5. **Escaleta updates at Part close.** Phase 3 already updates fichas, which is right. Also re-run the guardian and the contador on the *changed future fichas*, not just the architect's own update.

---

## Top 10 changes, prioritized

1. **Give the writer `Edit` and make revisions copy-then-edit** (`escritor.md`, `workflow.md` Fases 3–5), with `libro.py diff` capping the size of changes. This prevents homogenization, regressions and truncation in every loop.
2. **Fix lint false-positive ERRORs** (`navegar`, `sumergido en`, `resonó`, `testimonio de`, `bajo sus pies`, `si no era…, era`, vetadas in dialogue) and add a per-chapter justified-exceptions file. Change `CLAUDE.md` to "sin errores no justificados".
3. **Make the judge really blind and debiased**: neutral filenames, double run with swapped order (a win counts only when it is consistent), hunk-level comparison of diffs, and a "less model-like" criterion (`juez.md`, `workflow.md` Fase 5).
4. **Replace the 24-number PASA gate** with focal-dimension verdicts, calibration anchors in `rubrica.md`, and triage of beta by ranking, so the loop spends effort where chapters are weak.
5. **Rebuild `quien-sabe-que.md` as an append-only knowledge ledger** keyed by chapter (`continuidad.md`, `CLAUDE.md`). Without it, continuity checks are wrong in alpha and beta.
6. **Add `libro.py siguiente`** (a file-derived state machine), 5-line agent replies with details in files, a resume protocol, and one session per phase or Part to keep the orchestrator coherent across about 1,000+ calls.
7. **Run whole-book reviews as per-Part relays** with a running notes file and a synthesis step. Add one between beta and gamma.
8. **Cut beta cost**: revision rounds get writer, lint and judge only, specialists run conditionally, and Phase 3 fixes blockers only. This brings about 2,000 calls down to about 1,100 with better judging.
9. **Anchor the voice and fight drift**: a frozen `biblia/voz-ancla.md` from the approved pilot, per-chapter caps on the §1.2 lexicon, the guide's example phrases banned verbatim, drift columns in the tablero, and an asynchronous Fran gate after the pilot.
10. **Fix versioning and identity**: drop `vB`, continue the version numbers, have the tablero follow the judge's winner, keep stable chapter IDs with an `escaleta/orden.md` that `compilar` follows. Also add the missing publishing steps: an automated seeds check, a legal/real-person read, a historical note, and a proof of the compiled EPUB.
