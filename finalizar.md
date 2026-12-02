# Finalizar el libro sin el script de workflow

Desde el 2026-11-30 el orquestador (la sesión principal de Claude Code) termina el libro a mano, paso por paso, y guarda el estado en `finalizar.json`. Antes de cada paso lee el JSON; después de cada paso lo actualiza y commitea. Si la sesión se corta, se retoma desde el JSON.

**Quién hace qué**
- La prosa la escribe solo Claude, con un subagente `escritor` (Agent tool) en modo 2 (revisión, va al juez) o modo 3 (corrección, sin juez). Lo mismo vale para el diseño: `arquitecto` y `epigrafista` son subagentes de Claude.
- El resto lo hace Codex, que no escribe prosa. Se llama así: `codex exec -m <modelo> -s workspace-write --skip-git-repo-check "<prompt>" < /dev/null`.
  - `gpt-6.2-sol` (500k): panel de lectores, continuidad, hechos, corrector y lecturas del libro entero.
  - `gpt-6.2-astra`: el juez a ciegas, que así corre en un modelo distinto del escritor.
- Cada prompt de Codex empieza diciendo que es el agente `X` y que su rol y su formato están en `.claude/agents/X.md`. Le pide escribir solo los archivos indicados y no tocar git.
- Codex corre en paralelo entre capítulos. El escritor también, salvo en los cierres, porque ledger, quien-sabe-que y resúmenes tienen un solo escritor y van en serie.

## Beta (Partes Dos a Cinco): una vuelta por capítulo

Para cada ID, `paso` en el JSON avanza así:
1. **panel.**
   - `libro.py contexto ID`; `base` = `mejor` de `consulta.py capitulos ID`.
   - Si faltan o están incompletas las notas `ID-v<base>-notas-{thriller,literario,editorial}.md`, una sola llamada a Codex sol hace los tres lectores. Cada informe debe terminar con `ANCLAS:`, `PUNTAJES:` y `VEREDICTO:`.
2. **escritor.**
   - `nueva` = `libro.py nueva-version ID v<base>`.
   - El subagente escritor trabaja en modo 2 con las notas del panel y los pendientes del capítulo (`consulta.py pendientes`). Prioridad de Fran: que avance y se lea de corrido; cortar antes que agregar.
   - `consulta.py cambio ID base nueva`: si cambió más del 35 % sin `REESCRITURA JUSTIFICADA:`, se descarta (`consulta.py descartar`) y se repite como edición mínima.
3. **juez.**
   - `libro.py juicio ID v<base> v<nueva>`.
   - Codex astra hace las dos rondas, cada una en su carpeta y por separado: `texto-A.md`, `texto-B.md` y `pasajes.md`, y escribe `veredicto.md` con `Hxx: A|B|IGUAL` y `GANADOR:`.
   - Se corre `libro.py veredicto ID v<base> v<nueva>` y el resultado va a `ganador`. Si gana `base`, es meseta: `final = base` y se salta a hecho.
4. **correcciones.**
   - Codex sol revisa la ganadora con continuidad (`-continuidad.md`, BLOQUEANTES/AJUSTA) y hechos (`-hechos.md`, BLOQUEANTES, sin web, contra el dossier).
   - Además, una copia nueva pasa por el corrector mecánico (`-mecanico.md`, CORREGIR), que corrige ahí la forma.
   - `consulta.py siembras-version ID v`.
   - Si hay bloqueantes, CORREGIR o siembras perdidas, va una versión nueva y el escritor en modo 3 con la lista exacta. Hay hasta dos vueltas; lo que queda va a `informes/pendientes.md` (`consulta.py pendiente ID "<línea>"`).
   - `final` es la última versión.
5. **cierre.**
   - `libro.py cerrar ID v<final>`.
   - Codex sol hace continuidad en modo cierre: rehace el resumen, las filas de quien-sabe-que, el ledger con anclas exactas y la foto `escaleta/estado-hilos/ID.md`.
   - `consulta.py resolver ID` si se atendieron pendientes; `libro.py siembras` tiene que dar 0 perdidas.
   - Commit `Beta ID (v<final>)`.
6. **hecho.**

**Al cerrar cada Parte** (`cierre_parte`):
- Codex sol lee los epígrafes de la Parte (literario y editorial) y el epigrafista (Claude) corrige.
- `libro.py repeticiones`, `metricas`, `siembras` y `tablero`.
- Se escribe el marcador `informes/fase-5-beta-parte-N.md`, se hace commit y Fran recibe una muestra corta.

## Postbeta
1. **Lecturas del libro entero:**
   - Codex sol con el libro compilado (si no entra en 272k, en dos mitades con un resumen de la primera): estructura (GRAVES) y continuidad (epígrafes contra capítulos, cronología, quién sabe qué).
   - `herramientas/lectura-completa.sh` con Claude: thriller y fluidez/avance.
   - Los informes van a `informes/lectura-completa-*-postbeta.md` y `informes/continuidad-postbeta.md`.
2. **Plan:** el arquitecto (Claude) escribe `informes/plan-post-beta.md`, con los pendientes abiertos (cap-02 incluido) y con FLUIDEZ o AVANCE si dan menos de 7.
3. **Aplicar:**
   - prosa: escritor en modo 2 y juez Codex;
   - trama: escritor en modo 3 y sin juez;
   - en los dos casos, después, correcciones y cierre como en la beta.
4. Marcador `informes/fase-6-postbeta.md`.

## Gamma
1. **Pruebas:** Codex sol en modo pruebas del corrector, por tramos del manuscrito, escribe `informes/pruebas-manuscrito-parte-N.md`. El escritor en modo 3 aplica lo que sea error. Lo de forma lo aplica el corrector de Codex en una versión nueva, y se cierra.
2. **Paratexto:**
   - el arquitecto escribe `capitulos/personajes.md` e `informes/contratapa.md`;
   - el investigador revisa `capitulos/nota-del-autor.md` (Claude, porque es prosa);
   - Codex hace la auditoría de fuentes.
3. **Lecturas del libro entero** antes de compilar, como en la postbeta. Si dan menos de 7, una última ronda de cortes.
4. **Cierre:** `libro.py compilar` (sin `--borrador`), `git tag manuscrito-v1`, `informes/final.md` (notas, muestras y lo que quedó), y a Fran le llegan las muestras y las evaluaciones.
