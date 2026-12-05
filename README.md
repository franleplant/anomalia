# Anomalía

**A novel of about 106,000 words, written end to end by a pipeline of AI agents in 34 days.** The novel itself is written in Rioplatense Spanish; this README is in English. The repo holds the finished book and everything that made it: the bible, the chapter cards, the 1,453 drafts, the reports from every round of criticism, and the tools.

> One person, Fran, set the rules, read samples and gave notes, but wrote no prose. Everything else was done by agents, and every number below says how it was measured.

---

## What it's about

Bariloche, autumn 2026. Lucía Etchart, a physicist at the Centro Atómico, is cataloguing forgotten boxes from Huemul Island, Perón's failed nuclear project, and finds a sample with an isotopic signature nobody could have produced in 1952. In Mar del Plata, Pedro Freire, a retired navy captain, finds among his father's papers a receipt from July 1945, the month a German submarine surrendered in that port. On Lake Nahuel Huapi, a ninety-year-old boatman serves tea to a navy officer on the first Sunday of every May. All three live inside the South Atlantic Anomaly, where the Earth's magnetic field is weakest. (Back-cover summary, [`informes/contratapa.md`](informes/contratapa.md).)

## TL;DR in numbers

| | |
|---|---|
| **Book** | 38 chapters (prologue, 5 Parts, epilogue) · **100,822 words** of chapters · **106,405** with epigraphs, table of contents, author's note and list of characters |
| **Calendar** | first commit Nov 1, 2026 21:08 → last Dec 5, 2026 19:02 (**34 days**), with activity on **18** of them |
| **Total tokens** | **≈9.4 billion** across Claude and Codex; 92% are cache reads |
| **Claude tokens** | **≈8.5 billion** (Opus 5.5: 7,080 M · Haiku 5.5: 1,446 M · Sonnet 5.5: 20 M); **92%** are cache reads |
| **Codex tokens** | **≈0.83 billion** in 783 sessions (from Nov 30); **92%** is cached input |
| **Output tokens** (what the models wrote) | **≈98 million** (Claude 92 M + Codex 6 M) |
| **Agents** | **≈10,400** Claude subagent runs · **≈81,000** API responses · **≈96,000** tool calls |
| **Drafts** | **1,488** chapter versions in the repo (**4.49 million words**, about 45 times the book) · up to 55 versions of a single chapter |
| **Hours** | **≈166 h** of machine activity · **≈290 agent-hours** counting parallel agents · **91 messages** written by Fran |
| **Cost at list price** | **≈US$5,500** for the Claude part alone (rough estimate, see below). Codex is not priced |
| **Commits** | **780**, plus 11 tags `manuscrito-v1` … `manuscrito-v11` |

---

## How it was made, in one picture

```mermaid
flowchart TD
    F([Fran: rules, notes, samples]) -.-> O
    O[Orchestrator<br/>main Claude Code session] --> W[Workflow script<br/>.claude/workflows/anomalia.js]

    W --> I[0 · Research<br/>investigador]
    I --> D[1 · Design<br/>arquitecto + juez]
    D --> P[2 · Pilot<br/>anchor voice]
    P --> B[3 · Draft<br/>one run per Part]
    B --> A[4 · Alpha<br/>whole-book readings]
    A --> BE[5 · Beta<br/>panel + blind judge]
    BE --> PB[6 · Post-beta]
    PB --> G[7 · Gamma<br/>polish, manuscrito-v1]
    G --> R[December refinement<br/>coherence · flow · clarity<br/>Codex rereads: GRAVES 6→4→3→2→0]
    R --> M[(manuscrito/anomalia.md<br/>manuscrito-v11)]

    subgraph Chapter["Each chapter, in the draft and the beta"]
      direction LR
      E[escritor<br/>vN] --> L[panel: thriller,<br/>literary, editorial]
      L --> E2[escritor<br/>vN+1]
      E2 --> J{blind judge<br/>A versus B}
      J --> C[continuity, facts,<br/>copyeditor]
      C --> X[libro.py cerrar<br/>ledger with anchors]
    end
    B -.-> Chapter
    BE -.-> Chapter
```

(Agent roles keep their Spanish names: `investigador` is the researcher, `arquitecto` the architect, `juez` the judge, `escritor` the writer. The full list is under [The agents](#the-agents).)

The core idea: **create top-down** (research → book → plot → chapter card → scene plan → prose) and **revise starting from the large scale** (book structure → chapter → paragraph → letter), so as not to polish paragraphs that later get cut. The full detail is in [`workflow.md`](workflow.md).

## The phases and when each one ended

Dates taken from the commit that created each phase report (`informes/fase-*.md`).

| # | Phase | What it produces | Ended |
|---|---|---|---|
| 0 | Research | 12 background reports (102,702 words), 53 source audits | Nov 2 00:18 |
| 1 | Design | `biblia/` (core, secret history, the object's system, characters, ending, revelations), outline and chapter cards | Nov 2 11:41 |
| 2 | Pilot | prologue and chapter 1, anchor voice, sample for Fran | Nov 4 01:52 |
| 3 | Draft | the 5 Parts, one run each, with epigraphs | Part One Nov 4 · Two Nov 12 · Three Nov 13 · Four Nov 21 · Five Nov 22 |
| 4 | Alpha | whole-book readings, structural revision plan applied | Nov 24 |
| 5 | Beta | each chapter: three-reader panel, new version, blind judge, corrections | Part One Nov 25 · Two to Five Dec 1 |
| 6 | Post-beta | post-beta plan applied | Dec 2 03:17 |
| 7 | Gamma | polish, compile, `manuscrito-v1` | Dec 2 04:44 |
| — | Dec 2 cuts | thriller reader, codas, Part Four plateau (`manuscrito-v2` to `v4`) | Dec 2 18:26 |
| — | Dec 5 refinement | 9 passes (below), `manuscrito-v5` to `v11` | Dec 5 |

Part One was written **three times** and Part Two **twice**: the Part evaluations and Fran's notes sent the chapter cards back to be redone and the prose rewritten from scratch (the entries are in `decisiones.md`; the discarded text was archived outside the repo).

### The December refinement

Fran read `manuscrito-v4` and asked for less lab procedure, more internal coherence within each chapter, and for everything to be understandable. That led to nine passes over the 38 chapters ([`informes/refinado/informe-para-fran.md`](informes/refinado/informe-para-fran.md)):

| Pass | What | Result |
|---|---|---|
| 1 | Coherence and anchors: Codex critique per chapter, architect's plan per Part, fixes | 38 closed, 0 setups lost |
| 2 | Flow: procedure cuts; **blind judge** passage by passage, two rounds | 38 closed |
| 3 | Clarity: a "first-time" Codex reader marks where they get lost | 81 clarity blockers marked and addressed |
| 4–6 | Codex rereads of the whole book and targeted fixes | **GRAVES: 6 → 4 → 3 → 2 → 0** |
| 7 | Polish of the minor issues | 9 chapters |
| 8–9 | **Scissors**: two whole-book Claude 1M readings (thriller reader 8/10 PASS; literary reader FLOW 8, PACE 7) found the clarity pass had over-glossed the last third; cuts of reminders, narrator analysis and arithmetic in prose | 24 + 11 chapters; PACE **7 → 8** |

The GRAVES (serious issues) counts come from the `GRAVES: N` line of each `informes/refinado/libro-entero*.md`.

---

## The agents

Each role is a file in [`.claude/agents/`](.claude/agents/). From November 30, prose and design stayed on Claude and **everything that criticizes, verifies or judges moved to Codex** ([`finalizar.md`](finalizar.md)).

| Agent | What it does | Model |
|---|---|---|
| `investigador` (researcher) | background research, per-chapter dossiers, source audits, author's note | Claude Opus 5.5 |
| `arquitecto` (architect) | layered design, alternatives for big decisions, chapter cards, revision plans | Claude Opus 5.5 |
| `escritor` (writer) | the prose: new chapter (mode 1), creative revision (mode 2, goes to the judge), corrections (mode 3) | Claude Opus 5.5 |
| `epigrafista` (epigraph writer) | documentary epigraphs for each Part (memos, logbooks, notes) and the clues they plant | Claude Opus 5.5 |
| `juez` (judge) | chooses between two texts presented **blind** as A and B, passage by passage | Sonnet 5.5 (pipeline) · Codex `gpt-6.2-astra` (from Nov 30) |
| `lector-thriller`, `lector-literario`, `editor-editorial` (thriller reader, literary reader, publishing-house editor) | the three-reader panel: tension, prose, hunter of machine-text tells | Opus 5.5 · Codex `gpt-6.2-sol` |
| `continuidad` (continuity) | coherence and memory: summaries, who-knows-what, chronology, glossary, **ledger with anchors** | Opus 5.5 · Codex `gpt-6.2-sol` |
| `editor-estructural` (structural editor) | structure of the book and of each Part, plot holes | Opus 5.5 · Codex |
| `editor-estilo` (style editor) | applies the style guide and distills `biblia/lecciones.md` | Opus 5.5 |
| `corrector` (copyeditor) | typography, verbal tics, calques, mixed voseo | Haiku 5.5 (mechanical mode) |
| `evaluador` (evaluator) | cold judgment of each closed Part | Opus 5.5 |
| shell steps | run `libro.py`, `consulta.py` and `git` inside the workflow and return the `JSON:` line | Haiku 5.5 |

Whole-book readings (~110,000 words at once) didn't fit in a subagent, so [`herramientas/lectura-completa.sh`](herramientas/lectura-completa.sh) opens a separate session with a 1M context and resumes it over several turns until it has read everything.

## The rules that kept it honest

They are in [`CLAUDE.md`](CLAUDE.md) and [`workflow.md`](workflow.md). The most important:

- **The bible rules.** If a chapter contradicts `biblia/`, the chapter is fixed. The bible only changes with an entry in [`decisiones.md`](decisiones.md) (1,785 dated rows, each with what was decided, what was discarded and the files affected).
- **No setup is ever lost.** [`ledger.md`](ledger.md) records **231 promises** (something planted that the book has to pay off), each with its **anchor**: the exact sentence in the chapter where it is planted. `libro.py siembras` checks each anchor, character by character, against the current text; a lost setup is a blocker and the writer restores it word for word. Final state: 0 lost ([`informes/siembras.md`](informes/siembras.md)).
- **A draft is never overwritten.** Each version is a new file (`ID-vN.md`, created by `libro.py nueva-version`); deleting means moving to a git-ignored folder.
- **Blind judge, on a different model.** A creative edit always competes against the previous version. The judge sees `texto-A` and `texto-B` without knowing which is which (the key is kept apart), decides passage by passage in two rounds with the order reversed, and `libro.py veredicto` assembles the winning version. Point corrections don't go through the judge.
- **Fact, legend and invention, kept apart.** Each dossier separates HECHO (fact, with source), LEYENDA (legend) and INVENCIÓN NUESTRA (our invention); anything unverified says NO VERIFICADO. The author's note at the end of the book does the same for the reader.
- **The object obeys its rules** (it only works strongly inside the Anomaly and every use costs lost time) and **the Nazis are never glamorous**: the object is a witness that judges them.
- **No chapter closes with blockers**, unless it is logged in `informes/pendientes.md`.

## The tools

| File | What it does |
|---|---|
| [`herramientas/libro.py`](herramientas/libro.py) (2,141 lines) | doesn't judge prose: it counts, measures, compares, assembles and sorts. Versions, blind judgments, verdicts, closings, setups, metrics, repetitions, compiling. Every command ends with a `JSON:` line |
| [`herramientas/consulta.py`](herramientas/consulta.py) | reads the reports (BLOQUEANTES, PUNTAJES, VEREDICTO…) and each chapter's state for the workflow |
| [`.claude/workflows/anomalia.js`](.claude/workflows/anomalia.js) (1,700 lines) | the script that runs one phase (or one Part) per run, with idempotent, resumable steps |
| [`herramientas/lectura-completa.sh`](herramientas/lectura-completa.sh) | whole-book reading in a 1M-context session |
| [`herramientas/refinado/`](herramientas/refinado/) | the December scripts that call Codex: `critica.sh`, `fluidez.sh`, `juez.sh`, `verifica*.sh`, `claridad.sh`, `continuidad-v*.sh` |
| [`herramientas/audiolibro_qwen.py`](herramientas/audiolibro_qwen.py), [`audiolibro_m4b.py`](herramientas/audiolibro_m4b.py) | the audiobook ([how it's made](herramientas/AUDIOBOOK.md)) |

---

## The numbers in detail

### Claude tokens, by model

| Model | Responses | Uncached input | Cache write | Cache read | Output | **Total** |
|---|---:|---:|---:|---:|---:|---:|
| Opus 5.5 | 58,367 | 0.12 M | 353.1 M | 6,666.5 M | 60.4 M | **7,080 M** |
| Haiku 5.5 | 22,597 | 0.05 M | 228.1 M | 1,186.1 M | 31.3 M | **1,446 M** |
| Sonnet 5.5 | 321 | 0.00 M | 4.5 M | 14.8 M | 0.3 M | **20 M** |
| **Total** | **81,285** | 0.16 M | 585.6 M | 7,867.4 M | 92.1 M | **8,545 M** |

Almost all of it is reread context: every turn of an agent resends the bible, the chapter card, the dossier and the draft, and the cache bills it as a read. The "new" tokens (uncached input, cache writes and output) add up to **≈678 M**.

**Who spent what.** Of the ≈10,400 subagent runs, about **6,600 are workflow shell steps** (Haiku: they run `libro.py`, `consulta.py` or `git` and return the JSON) and about **3,800 are actual work**: about 2,970 on Opus (writer, architect, readers, continuity, researcher…), about 690 on Haiku (mostly the mechanical copyeditor) and 81 of the judge on Sonnet. The Opus work runs take **≈6,620 M** of the 8,545 M; the shell steps, ≈566 M; the main sessions (the orchestrator and the whole-book readings), ≈463 M.

### Codex tokens, by model (Nov 30 to Dec 5)

| Model | Sessions | Input | of which cached | Output (incl. reasoning) | **Total** |
|---|---:|---:|---:|---:|---:|
| `gpt-6.2-sol` (readers, continuity, facts, critiques, rereads) | 418 | 597.1 M | 556.2 M | 4.18 M | **601.2 M** |
| `gpt-6-sol` (the same, before the model update) | 196 | 178.1 M | 166.1 M | 1.72 M | **179.9 M** |
| `gpt-6.2-astra` (blind judge) | 103 | 24.4 M | 21.2 M | 0.14 M | **24.6 M** |
| `gpt-6-astra` | 64 | 21.8 M | 18.8 M | 0.08 M | **21.9 M** |
| automatic review | 2 | 0.08 M | 0.05 M | 0.00 M | **0.08 M** |
| **Total** | **783** | 821.5 M | 762.5 M | 6.12 M | **827.7 M** |

### Tokens by stage

Split by date (Buenos Aires time); the stages overlap a little at the edges.

| Dates | Stage | Claude | Codex |
|---|---|---:|---:|
| Nov 1–3 | research, design, pilot | 972 M | — |
| Nov 4–5 | Part One (three times) and first Part Two | 2,089 M | — |
| Nov 12–14 | Part Two rewritten, Part Three | 1,367 M | — |
| Nov 21–22 | Parts Four and Five | 1,296 M | — |
| Nov 23–25 | alpha, beta of Part One | 2,147 M | — |
| Nov 30 – Dec 3 | beta 2–5, post-beta, gamma, cuts, audiobook | 370 M | 601 M |
| Dec 5 | refinement (7 passes) | 305 M | 227 M |
| **Total** | | **8,545 M** | **828 M** |

### Words written versus words kept

| | Words |
|---|---:|
| Final book, chapters only | 100,822 |
| Final compiled book (`wc -w manuscrito/anomalia.md`) | 106,405 |
| All chapter versions in `borradores/` (1,488 files) | 4,489,518 |
| Versions archived outside the repo (rewrites of Parts One and Two and others; 402 files) | ≈1,790,000 |
| Background research (`investigacion/`, 12 files) | 102,702 |
| Per-chapter dossiers (`dossiers/`, 40 files) | 160,755 |
| Bible and decisions (`biblia/*.md` + `decisiones.md`) | 501,351 |

By Part (chapters only, `manuscrito-v11`):

| Part | Chapters | Words |
|---|---:|---:|
| Prologue | 1 | 4,135 |
| Part One | 7 | 16,951 |
| Part Two | 8 | 15,212 |
| Part Three | 8 | 22,321 |
| Part Four | 7 | 18,554 |
| Part Five | 6 | 21,645 |
| Epilogue | 1 | 2,004 |
| **Total** | **38** | **100,822** |

The original plan was 200,000 words. It ended up at half because every pass cut so the book would move forward, which was the priority Fran kept repeating in their notes. Each chapter went through an average of **37 versions** inside the repo (minimum 21, maximum 55 in cap-02).

### Hours

There are three different measures and they should not be added together:

| Measure | Hours | How it was measured |
|---|---:|---|
| **Calendar** | 34 days | first commit (Nov 1 21:08) to last (Dec 5 19:02) |
| **Machine activity** | **≈166 h** | the timestamps of every Claude response, every Codex token event and every commit were merged into a single timeline; every interval between consecutive events **shorter than 30 minutes** was summed (with 15 minutes it gives 161 h). It is the time during which *something* was working |
| **Agent-hours** | **≈290 h** | sum of the duration of each run (first to last message): Claude subagents 218 h, Codex sessions 40 h, main orchestrator sessions 31 h (these with the 30-minute rule). It is larger than the previous one because many agents ran in parallel |
| Commits only | 76 h | the same 30-minute rule, with the 780 commits alone |

**The human.** Fran wrote **91 messages** (not counting task notifications, automatic context summaries or the prompts the scripts assemble), spread over **16 days**, about **2,400 words** in total including pasted handoffs. Fran also left 740 words of notes in [`informes/notas-de-fran.md`](informes/notas-de-fran.md). There is no way to measure from the logs how long they spent reading; for reference, reading all of `manuscrito-v4` at 250 words per minute takes about 7 hours (an estimate, not a measurement).

### Cost (rough estimate)

Only the Claude part, at API list prices: Opus 5.5 at US$4 / 20 per million (input / output), cache read US$0.20, cache write at 2× input (1-hour TTL, the one Claude Code uses); Sonnet 5.5 at US$2 / 10 with cache read at 0.10; Haiku 5.5 at US$0.10 / 0.50 with cache read at 0.1×.

| Model | Output | Cache write | Cache read | Total |
|---|---:|---:|---:|---:|
| Opus 5.5 | US$1,208 | US$2,825 | US$1,333 | **US$5,367** |
| Haiku 5.5 | US$16 | US$46 | US$12 | **US$73** |
| Sonnet 5.5 | US$3 | US$18 | US$1 | **US$23** |
| **Total** | | | | **≈US$5,460** |

Reasonable range: **US$4,400 to 5,800**. The floor assumes all cache writes were 5-minute ones (1.25×); the ceiling, that all of Haiku fell in the tier for prompts over 100,000 tokens (5× more expensive). Without caching, the same work would have cost several times more. This is what it would be worth through the API: the book was made on subscriptions, not paying per token. **Codex is not priced** because I have no reliable prices for those models.

### How it was measured (to reproduce it)

- **Claude Code:** every `.jsonl` in `~/.claude/projects/<this project>/` was walked (20 main sessions and 10,352 subagent transcripts, 5.1 GB). Each assistant response carries `message.usage` (`input_tokens`, `output_tokens`, `cache_creation_input_tokens`, `cache_read_input_tokens`) and `message.model`; it was deduplicated by `message.id`, because the same response appears on several lines. Tool calls were deduplicated by the id of each `tool_use` block. Each subagent's type comes from its `.meta.json`.
- **A session from another project.** On the morning of December 5, the first refinement pass was run by mistake from a session opened in another repo. Its 35 subagents that worked on this book were added, along with the responses from its main session between 8:07 and 16:16 that day (≈184 M tokens). Some message from that other project may be mixed into that window.
- **Codex:** from `~/.codex/sessions/` (41 GB, all projects), the 805 sessions whose `session_meta` has this repo as `cwd` were taken; 783 have token events. From each, the **last** cumulative `total_token_usage` was taken (not the sum of events, which would double count). The model comes from the `turn_context`. In OpenAI's format, cached input is part of input and reasoning is part of output.
- **What's missing:** the planning conversation before the first commit (the project started from a handoff from another chat) and human reading time. The Claude totals include a few minutes of the session that wrote this README.

---

## What the human did

Fran wrote no prose. What Fran did, according to the logged messages:

- **Set the frame** (starting from an initial handoff): the voice («argentina en el tono, castellano cuidado», Argentine in tone, careful Spanish), the references (Borges as economy, Sanderson for the system), that the ending be the best possible, that the research use Jason Jorjani's speculative material to tie historical facts to science-fiction themes, and that there be no sensitivity reader.
- **Designed the process with the agents:** asked to review the feedback loop, to replace deterministic lints with small subagents, whole-book readings in a single 1M session, a step that checks that "the book moves and reads smoothly", small commits, deleting by moving to a folder, everything local.
- **Read samples and gave notes:** "too descriptive", "is the plot moving?", the staircase scene, the chapter at the house in Puerto, "stiff, it doesn't flow", "goes overboard on lab details", "what we're saying has to be understood". Several of those notes sent entire Parts back to be rewritten.
- **Switched tools** when quota ran out: from November 30, Codex took over criticism, verification and judging.
- **Chose the title:** *Anomalía*, instead of *Para su destrucción* ("For its destruction"), which remained as the phrase on the receipt inside the book.

## Audiobook

There is an audiobook of about **12 hours**, generated locally on a Mac with **Qwen3-TTS** (a 1.7 B model on MLX) that clones one 17.6-second reference voice ([`herramientas/voz/narrador.wav`](herramientas/voz/narrador.wav)) for the whole book. Five engines were tried first (Piper, macOS `say`, Chatterbox, Voxtral, Qwen3 VoiceDesign); Fran picked the voice by ear. The full method, setup and commands are in **[`herramientas/AUDIOBOOK.md`](herramientas/AUDIOBOOK.md)**. The audio files are not in the repo (about 500 MB per version).

## How to read it

The book is in **[`manuscrito/anomalia.md`](manuscrito/anomalia.md)**: a single plain-text file with table of contents, prologue, five Parts with their epigraphs, epilogue, author's note (what is documented, what is legend and what is invention) and list of characters. It is the version at tag `manuscrito-v9`.

To see how it changed: `git diff manuscrito-v4 manuscrito-v11 -- manuscrito/anomalia.md`, or a chapter's drafts in `borradores/<parte>/cap-NN-vX.md` along with their notes, judgments and corrections.

## Repo map

| Folder / file | What's there |
|---|---|
| `manuscrito/anomalia.md` | **the book** |
| `capitulos/` | the closed version of each chapter, author's note, characters |
| `borradores/<parte>/` | every version (`cap-NN-vX.md`), plans, panel notes, blind judgments, continuity, fact, style and copyediting reports (3,860 files) |
| `biblia/` | the source of truth: core, secret history, system, characters, factions, places, ending, revelations, style, lessons, rubric, chronology, glossary |
| `escaleta/` | reading order, general plan, threads, relationships and each chapter's card |
| `investigacion/`, `dossiers/` | background research and per-chapter dossier (HECHO / LEYENDA / INVENCIÓN NUESTRA) |
| `epigrafes/` | each Part's epigraphs and the clues they plant |
| `ledger.md` | promises and payoffs, with anchors |
| `decisiones.md`, `decisiones/` | every change to the bible or the plan, with what was discarded |
| `resumenes/`, `quien-sabe-que.md` | the book's memory: what happened and what each character knows at each point |
| `informes/` | 426 reports: phases, evaluations, whole-book readings, source audits, refinement, log (911 events) |
| `.claude/agents/`, `.claude/workflows/` | the agent roles and the pipeline script |
| `herramientas/` | `libro.py`, `consulta.py`, whole-book readings, refinement scripts, audiobook |
| `CLAUDE.md`, `workflow.md`, `finalizar.md` | project rules, per-phase flow and the recipe for finishing without the script |
