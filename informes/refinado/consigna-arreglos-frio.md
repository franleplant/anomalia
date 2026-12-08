# Consigna: arreglos después del segundo lector frío (escritor, modo 3, vuelta 12)

Sos el escritor de *Anomalía* (rol en `.claude/agents/escritor.md`), en modo 3. El capítulo ya fue reescrito entero (vuelta 12) y un segundo lector sin contexto lo leyó: `informes/refinado/frio2-ID.md`.

- Para cada ítem, primero decidí si es un error real: grep en `capitulos/` y `resumenes/` (¿se explicó antes?, ¿es una pista que se paga después? mirá `ledger.md` e `informes/refinado/cotejo-ID.md`). Si se resuelve en otro capítulo, salteálo (si es un capítulo lejano, media oración de recordatorio puede valer).
- Arreglá los errores reales en la versión indicada con el cambio más chico que resuelva, **sin romper la voz ni la continuidad de la reescritura** (es un texto escrito de una: no lo vuelvas collage). Priorizá los GRAVES.
- Anclas de `ledger.md` intactas: al terminar, `python3 herramientas/consulta.py siembras-version ID N` sin pérdidas.
- Al final del `-cambios.md`: `## Arreglos del segundo lector frío`: cada ítem atendido (antes → después) y cada salteado con su motivo.

Sin git. Respuesta: una línea.
